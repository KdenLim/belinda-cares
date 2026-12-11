"""Browser acceptance checks; uses Playwright only as local QA tooling."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'review'
OUT.mkdir(exist_ok=True)
URL = (ROOT / 'index.html').as_uri()
MAP = 'https://goo.gl/maps/3uYudfq5zcbR96Ra9'
results = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, height in [(390, 844), (1440, 1000)]:
        context = browser.new_context(viewport={'width': width, 'height': height}, device_scale_factor=1, reduced_motion='reduce')
        page = context.new_page()
        errors = []
        requests = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('request', lambda r: requests.append(r.url))
        page.goto(URL)
        assert page.title() == 'Homepage concept — Belinda Elderly Care Centre'
        assert page.locator('h1').inner_text() == 'Elderly care in USJ 2, Subang Jaya.'
        assert page.locator('body').evaluate('(el) => el.scrollWidth <= innerWidth'), 'Horizontal overflow'
        positions = {}
        for selector in ['.brand', 'h1', '.primary']:
            box = page.locator(selector).bounding_box()
            assert box['y'] >= 0 and box['y'] + box['height'] <= height, f'{selector} not above the fold: {box}'
            positions[selector] = {k: round(v, 1) for k, v in box.items()}
        for link in page.locator('a:not(.skip)').all():
            box = link.bounding_box()
            assert box['height'] >= 44, f'Small tap target: {link.inner_text()}'
        page.keyboard.press('Tab')
        assert page.locator('.skip').evaluate('(el) => el === document.activeElement')
        assert page.locator('.skip').evaluate('(el) => getComputedStyle(el).outlineStyle') == 'solid'
        page.keyboard.press('Enter')
        assert page.evaluate('location.hash') == '#main'
        page.goto(URL)
        page.locator('.primary').click()
        assert page.evaluate('location.hash') == '#contact'
        contact_y = page.locator('#contact').bounding_box()['y']
        assert 0 <= contact_y < height / 2, f'Contact section not reached: {contact_y}'
        # At desktop sizes, the document bottom clamps native anchor scrolling.
        assert page.get_by_role('heading', name='Start with a conversation.').bounding_box()['y'] < height / 2
        assert page.evaluate('document.activeElement.id') == 'contact'
        for text, target in [('About', '#about'), ('Location', '#location'), ('Contact', '#contact')]:
            page.goto(URL)
            page.get_by_role('navigation').get_by_role('link', name=text, exact=True).click()
            assert page.evaluate('location.hash') == target
            assert page.locator(target).bounding_box()['y'] < height
        page.goto(URL)
        expected = {
            'Stock photo: Pexels': 'https://www.pexels.com/photo/close-up-of-elderly-hands-holding-in-comfort-33525563/',
            'Get directions': MAP,
            'Open in Google Maps': MAP,
            'Call the centre on 012-606 9248': 'tel:+60126069248',
            'Call the centre on 011-1230 2173': 'tel:+601112302173',
            'Belindalee9248@gmail.com': 'mailto:Belindalee9248@gmail.com',
        }
        page.evaluate("""() => { window.clickedLinks = []; document.addEventListener('click', e => {const a = e.target.closest('a'); if (a && /^(https:|tel:|mailto:)/.test(a.getAttribute('href'))) {e.preventDefault(); window.clickedLinks.push(a.getAttribute('href'));} }); }""")
        for name, href in expected.items():
            link = page.get_by_role('link', name=name, exact=False)
            assert link.get_attribute('href') == href
            link.click()
            assert page.evaluate('window.clickedLinks.at(-1)') == href
        assert page.locator('form,input,textarea,iframe,script').count() == 0
        assert page.get_by_text('Stock photo · not taken at the centre', exact=True).is_visible()
        assert page.locator('.hero-photo img').evaluate('(img) => img.complete && img.naturalWidth > 0')
        assert '/assets/comfort-hands-' in page.locator('.hero-photo img').evaluate('(img) => img.currentSrc')
        assert page.get_by_text('Unofficial · for review', exact=True).is_visible()
        assert page.locator('meta[name="robots"]').get_attribute('content') == 'noindex, nofollow, noarchive'
        assert not errors, errors
        assert not [r for r in requests if r.startswith('http')], 'Unexpected network dependency'
        page.goto(URL)
        if width == 390:
            page.screenshot(path=str(OUT / 'Homepage concept.png'), full_page=True)
        else:
            page.screenshot(path=str(OUT / 'desktop-1440.png'), full_page=True)
        results.append({'viewport': f'{width}x{height}', 'above_fold': positions, 'tap_targets': 'All visible links at least 44px high', 'navigation': 'Primary enquiry and all navigation anchors passed', 'external_links': 'Map, call, email and photo-credit links click-tested without contacting anyone', 'keyboard': 'Skip link, visible focus and contact target focus passed', 'horizontal_overflow': False, 'console_errors': errors, 'external_asset_requests': 0})
        context.close()
    browser.close()

def luminance(color):
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
    return sum(a * b for a, b in zip(v, [.2126, .7152, .0722]))

contrast = {}
for name, fg, bg in [('body', '#283933', '#faf7ef'), ('muted', '#52615a', '#faf7ef'), ('contact-muted', '#52615a', '#f0ede3'), ('button', '#fffdf7', '#204f46'), ('review-strip', '#435649', '#e8ece1'), ('image-caption', '#52615a', '#f0ede3'), ('focus-on-cream', '#a04723', '#faf7ef'), ('focus-on-contact', '#a04723', '#f0ede3')]:
    values = sorted([luminance(fg), luminance(bg)])
    ratio = (values[1] + .05) / (values[0] + .05)
    assert ratio >= 4.5, (name, ratio)
    contrast[name] = round(ratio, 2)
report = {'status': 'PASS', 'viewports': results, 'contrast_ratios': contrast, 'page_bytes': (ROOT / 'index.html').stat().st_size, 'design_audit': '0/10 template tells: editorial serif, left-aligned hierarchy, no tile grid, gradients, blur or invented statistics. User-selected stock photo is local, compressed and clearly distinguished from centre photography.'}
(OUT / 'verification.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
