import re, sys, html

src = open(sys.argv[1]).read()
body = re.search(r'## The script\n(.*?)## Pedigree: sources', src, re.S).group(1)
secs = re.findall(r'\*\*(\d)\. (.*?)\*\*\n\n> (.*?)\n\n\*On screen:\* (.*?)\n', body, re.S)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]*?)\]\(([^)]*?\)?)\)', r'<a href="\2">\1</a>', t)
    return re.sub(r'\*(.*?)\*', r'<em>\1</em>', t)


def vo(t):
    t = html.escape(t, quote=False)
    t = t.replace('[Could advanced AI be bad for humanity?]', '<span class="ex">Could advanced AI be bad for humanity?</span>')
    t = re.sub(r'\s*//\s*', ' <span class="p2" title="full pause">//</span> ', t)
    t = re.sub(r'\s+/\s+', ' <span class="p1" title="short breath">/</span> ', t)
    return t.strip()


parts = []
for n, title, v, scr in secs:
    parts.append(f'<section class="pass"><h2><span class="n">{n}</span>{html.escape(title)}</h2><p class="vo">{vo(v)}</p><p class="scr"><span>On screen</span>{inline(scr)}</p></section>')

rows = re.search(r'\| Line \| Source \| Note \|\n\|---\|---\|---\|\n(.*?)\n\n', src, re.S).group(1).strip().split('\n')
trs = ''
for r in rows:
    cells = [c.strip() for c in r.strip().strip('|').split(' | ')]
    trs += '<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells) + '</tr>'

plain = ' '.join(re.sub(r'\s*/+\s*', ' ', v).replace('[', '').replace(']', '').strip() for _, _, v, _ in secs)

tpl = open(sys.argv[2]).read()
out = tpl.replace('{{PASSAGES}}', ''.join(parts)).replace('{{ROWS}}', trs).replace('{{PLAIN}}', html.escape(plain, quote=False))
open(sys.argv[3], 'w').write(out)
print(len(secs), 'passages,', len(rows), 'source rows')
