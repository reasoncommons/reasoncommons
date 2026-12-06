"""Copy an explainer player from docs/ to its site folder, keeping the site copy's share tags.

  python3 sync-site.py <docs player folder> <site player folder>

Copies index.html (re-inserting the site copy's <meta name="description"> ... twitter:card block after
<title>), voiceover.mp3 and cohoon-page.jpg.
"""
import re, sys, shutil, os
src, dst = sys.argv[1:3]
old = open(os.path.join(dst, 'index.html')).read()
meta = re.search(r'(<meta name="description".*?<meta name="twitter:card"[^>]*>)', old, re.S)
h = open(os.path.join(src, 'index.html')).read()
if meta:
    h = re.sub(r'(<title>[^<]*</title>)', lambda m: m.group(1) + '\n' + meta.group(1), h, count=1)
open(os.path.join(dst, 'index.html'), 'w').write(h)
for f in ('voiceover.mp3', 'cohoon-page.jpg'):
    shutil.copyfile(os.path.join(src, f), os.path.join(dst, f))
print('synced', src, '->', dst, '(share tags kept)' if meta else '(no share tags found)')
