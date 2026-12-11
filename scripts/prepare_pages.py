"""Refresh the static /docs Pages bundle. This does not publish anything."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parents[1]
destination = root / 'docs'
files = ('index.html', 'assets/comfort-hands-640.webp',
         'assets/comfort-hands-1200.webp', 'assets/PHOTO-CREDIT.txt')
for name in files:
    source = root / name
    target = destination / name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
(destination / '.nojekyll').touch()
print(f'Prepared {len(files) + 1} static files in {destination}. Nothing published.')
