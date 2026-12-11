"""Optional axe-core audit: python tests/audit_accessibility.py /path/to/axe.min.js"""
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
axe_path = Path(sys.argv[1]).resolve()
reports = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width in (390, 1440):
        page = browser.new_page(viewport={'width': width, 'height': 844 if width == 390 else 1000})
        page.goto((root / 'index.html').as_uri())
        page.add_script_tag(path=str(axe_path))
        audit = page.evaluate("""async () => await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}})""")
        reports.append({'width': width, 'axe_version': audit['testEngine']['version'], 'violations': audit['violations'], 'passes': len(audit['passes']), 'manual_review_items': [{'id': x['id'], 'description': x['description']} for x in audit['incomplete']]})
        page.close()
    browser.close()
(root / 'review' / 'accessibility.json').write_text(json.dumps(reports, indent=2) + '\n')
print(json.dumps(reports, indent=2))
assert all(not r['violations'] for r in reports), 'Accessibility violations found'
