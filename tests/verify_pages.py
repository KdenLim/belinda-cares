"""Serve the Pages bundle on loopback under a project subpath and verify it."""
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]

class PreviewHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass
    def do_GET(self):
        prefix = '/belinda-care-centre/'
        if not self.path.startswith(prefix):
            self.send_error(404)
            return
        self.path = '/' + self.path[len(prefix):]
        super().do_GET()

handler = functools.partial(PreviewHandler, directory=str(root / 'docs'))
server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
url = f'http://127.0.0.1:{server.server_port}/belinda-care-centre/'
checks = []
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width in (390, 1440):
            page = browser.new_page(viewport={'width': width, 'height': 844 if width == 390 else 1000}, reduced_motion='reduce')
            failures = []
            remote = []
            page.on('response', lambda r: failures.append({'url': r.url, 'status': r.status}) if r.status >= 400 else None)
            page.on('request', lambda r: remote.append(r.url) if not r.url.startswith(url) else None)
            response = page.goto(url)
            assert response.status == 200
            image = page.locator('.hero-photo img')
            image.evaluate('(img) => img.decode()')
            assert image.evaluate('(img) => img.naturalWidth') > 0
            assert image.evaluate('(img) => img.currentSrc').startswith(url + 'assets/')
            assert page.locator('body').evaluate('(el) => el.scrollWidth <= innerWidth')
            box = page.locator('.primary').bounding_box()
            assert box['y'] + box['height'] < page.viewport_size['height']
            page.locator('.primary').click()
            assert page.evaluate('location.hash') == '#contact'
            assert page.evaluate('document.activeElement.id') == 'contact'
            assert not failures, failures
            assert not remote, remote
            checks.append({'width': width, 'project_subpath': '/belinda-care-centre/', 'status': 'PASS', 'image_loaded': True, 'http_failures': failures, 'third_party_requests': remote})
            page.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()
report = {'status': 'PASS', 'publicly_deployed': False, 'checks': checks}
(root / 'review/pages-check.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
