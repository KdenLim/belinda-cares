Belinda Elderly Care Centre — homepage redesign proposal

PURPOSE
An unofficial design concept for a prospective client to review. This is not
the centre's official website and no endorsement or commission is implied.
The original Wix site has not been changed. This repository contains the
proposal; enabling GitHub Pages and sharing the concept are separate steps.

OPEN AND REVIEW
Open index.html directly in a browser; keep the assets folder beside it.
No build, internet connection or JavaScript is needed to display the page.
The map, phone, email and photo-credit links intentionally open external
destinations or handlers when a viewer chooses to use them.

Latest mobile screenshot:
review/Homepage concept.png
Desktop screenshot:
review/desktop-1440.png

PHOTO UPDATE
The user selected this Pexels photo of two people holding hands:
https://www.pexels.com/photo/close-up-of-elderly-hands-holding-in-comfort-33525563/

It replaces the room illustration. The photo is served locally, not hotlinked,
with 640 px and 1200 px WebP versions (15,256 and 37,336 bytes respectively).
The visible caption says “Stock photo · not taken at the centre”. No claim
is made about the subjects' relationship to the centre. The footer links to
the source and states that this is an unofficial redesign concept.
Full provenance: assets/PHOTO-CREDIT.txt
Pexels license reference: https://www.pexels.com/license/

GITHUB PAGES — PREPARED, NOT PUBLISHED
The docs folder is a ready-to-serve static bundle containing only index.html,
.nojekyll, two photo sizes and the photo credit. Reports, screenshots and
working files are outside that publishing folder. Total bundle: 63,632 bytes.
All local asset URLs are relative, so GitHub project subpaths work.

When you choose to publish:
1. Push these files, including docs/, to your intended GitHub repository.
2. In the repository's Settings > Pages, select “Deploy from a branch”.
3. Select the branch containing these files and the /docs folder, then Save.
   The current local branch is master; choose the actual branch you push.
4. Wait for GitHub's deployment, open its resulting URL and check the page.

Only select /docs as the publishing folder, not the repository root.
To refresh the bundle after editing index.html or assets:
python3 scripts/prepare_pages.py

Privacy: standard GitHub Pages sites are publicly accessible, not private
client portals. The noindex/nofollow/noarchive tag is retained to discourage
indexing, but it is not access control or a guarantee of exclusion. Use an
access-controlled host instead if this must remain genuinely confidential.
Do not use the centre's real domain or imply this is its official live site.

GitHub's publishing instructions:
https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

CONTENT PROVENANCE
Original reference read on December 11, 2026:
https://16066193.wixsite.com/belindacarecentre

The existing site's introduction says the centre started in 2012 and cares
for older people whose families are busy. About is a short paraphrase.
No packages, medical capabilities, testimonials, prices or availability added.

Public contact details from the original site:
Address: No. 2, 2A & 6, Jalan USJ 2/4C, 47610 Subang Jaya
Telephone: 012-606 9248 / 011-1230 2173
Email: Belindalee9248@gmail.com
Map: https://goo.gl/maps/3uYudfq5zcbR96Ra9

Tap-to-call uses the full publicly displayed numbers with Malaysia's +60
country code, rather than the masked href values on the original site.
The map link is retained exactly. The source postcode is 47610, while Google
Maps describes its pin with 47600. The owner can confirm that discrepancy
before any future production use; this concept preserves the requested address.

VERIFICATION OF THIS VERSION
Passed at 390 x 844 and 1440 x 1000 in Chromium:
- Name, location and primary enquiry button visible without scrolling.
- Main enquiry scrolls to Visit & contact and focuses that section.
- About, Location and Contact navigation works.
- Map, phone, email and credit links click-tested without calls or messages.
- Photo decoded successfully at both widths; crops visually inspected.
- Visible links have at least 44 px high tap targets.
- Keyboard skip link and visible focus work.
- No horizontal overflow, console errors or third-party asset requests.
- Main text contrast pairs exceed 4.5:1; primary button contrast 9.1:1.
- Stock-photo caption contrast 5.57:1 on its solid background.
- axe-core 4.10.3: zero detected violations or incomplete items at both widths.
- Pages bundle also served on loopback under a project-style URL subpath:
  photo and navigation work at both widths, with no HTTP failures.

These tests do not certify complete accessibility or verify a live deployment.
Committing or pushing these files does not configure or enable GitHub Pages.
If branch-based Pages is already enabled, a push can trigger its deployment.

REPEAT CHECKS
python3 -m unittest discover -s tests -v

With Python Playwright and its Chromium browser installed (QA tools only):
python tests/verify_browser.py
python tests/verify_pages.py

With an independently installed axe-core distribution:
python tests/audit_accessibility.py /absolute/path/to/axe.min.js

Machine-readable evidence:
review/verification.json
review/accessibility.json
review/pages-check.json
