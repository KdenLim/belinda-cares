"""Local contract test. Run: python3 -m unittest discover -s tests -v"""
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        if tag == 'a':
            self.links.append(a)

class HomepageTests(unittest.TestCase):
    def test_supplied_photo_is_local_and_explicitly_not_the_centre(self):
        source = (ROOT / 'index.html').read_text()
        self.assertIn('src="assets/comfort-hands-1200.webp"', source)
        self.assertTrue((ROOT / 'assets/comfort-hands-1200.webp').is_file())
        self.assertIn('Stock photo · not taken at the centre', source)
        self.assertIn('Unofficial redesign concept', source)
        self.assertNotIn('Private · for owner review', source)

    def test_pages_bundle_contains_only_the_site_and_credited_assets(self):
        docs = ROOT / 'docs'
        self.assertTrue((docs / 'index.html').is_file(), 'Pages folder is not prepared yet')
        self.assertEqual((docs / 'index.html').read_bytes(), (ROOT / 'index.html').read_bytes())
        expected = {'index.html', '.nojekyll', 'assets/comfort-hands-640.webp', 'assets/comfort-hands-1200.webp', 'assets/PHOTO-CREDIT.txt'}
        self.assertEqual({p.relative_to(docs).as_posix() for p in docs.rglob('*') if p.is_file()}, expected)
        for asset in (ROOT / 'assets').iterdir():
            self.assertEqual((docs / 'assets' / asset.name).read_bytes(), asset.read_bytes())

    def test_tap_to_call_uses_complete_public_numbers(self):
        page = Page()
        page.feed((ROOT / 'index.html').read_text())
        numbers = [a['href'] for a in page.links if a.get('href', '').startswith('tel:')]
        self.assertEqual(numbers, ['tel:+60126069248', 'tel:+601112302173'])

    def test_visit_enquiry_has_a_real_local_destination(self):
        path = ROOT / 'index.html'
        self.assertTrue(path.is_file(), 'The local homepage has not been built yet')
        page = Page()
        page.feed(path.read_text())
        enquiry = [a for a in page.links if a.get('class') == 'button primary']
        self.assertEqual(len(enquiry), 1)
        self.assertEqual(enquiry[0]['href'], '#contact')
        self.assertIn('contact', page.ids)

if __name__ == '__main__':
    unittest.main()
