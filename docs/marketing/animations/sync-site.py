"""Copy an explainer player from docs/ to its site folder, keeping the site copy's share tags.

  python3 sync-site.py <docs player folder> <site player folder>

Copies index.html (re-inserting the site copy's <meta name="description"> ... twitter:card block after
<title>), voiceover.mp3, cohoon-page.jpg and any cut-out heads (*-head.png).
"""
import re, sys, shutil, os, glob
src, dst = sys.argv[1:3]
old = open(os.path.join(dst, 'index.html')).read()
meta = re.search(r'(<meta name="description".*?<meta name="twitter:card"[^>]*>)', old, re.S)
h = open(os.path.join(src, 'index.html')).read()
if meta:
    h = re.sub(r'(<title>[^<]*</title>)', lambda m: m.group(1) + '\n' + meta.group(1), h, count=1)
open(os.path.join(dst, 'index.html'), 'w').write(h)
for f in ['voiceover.mp3', 'cohoon-page.jpg'] + [os.path.basename(x) for x in glob.glob(os.path.join(src, '*-head.png'))]:
    shutil.copyfile(os.path.join(src, f), os.path.join(dst, f))
print('synced', src, '->', dst, '(share tags kept)' if meta else '(no share tags found)')
