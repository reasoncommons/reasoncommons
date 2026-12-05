"""Build index.html for the design system page. usage: python3 build.py"""
marks = {
 'a': ('The sketch', 'A small tree drawn in pen, leaning, after the one Darwin drew in his notebook under the words “I think”. One tip is painted green.',
       'Says: a thought, caught by hand.', 'Risk: at tab size the fine tips thin out, and it could be read as a twig.', False),
 'b': ('The branch, by hand', 'Our trees are text. This is two rows of one, inked by hand: a dab of green where people agree, a dab of red where they differ.',
       'Says: this is what you get.', 'Risk: can be read as a letter E; the coolest of the four.', False),
 'c': ('Ink and paint', 'Three pen strokes carrying two round fruits, one green and one red, painted a little off the line as in Hannah Cohoon’s Tree of Life.',
       'Says: thought drawn by hand, in ink and a little paint.', 'Risk: the simplest, so it depends most on being drawn well.', True),
 'e': ('Words only', 'No picture at all: the name set in Literata, and a plain R in the tab.',
       'Says: a well-set page needs no badge.', 'Risk: nothing to recognise at a glance.', False),
}
symbols = open('marks.svg').read()
small = {'a':'m-a','b':'m-b','c':'m-c','e':'m-e'}
def card(k):
    name, what, says, risk, rec = marks[k]
    filt = ''
    big = f'<svg class="big" viewBox="0 0 64 64"{filt}><use href="#m-{k}"/></svg>' if k != 'e' else '<div class="big words"><span>Reason</span><span>Commons</span></div>'
    navmark = f'<svg viewBox="0 0 64 64"><use href="#m-{k}"/></svg>' if k != 'e' else ''
    s = small[k]
    return f'''<div class="mark{' rec' if rec else ''}">
<p class="label">{k.upper()} · {name}{' · recommended' if rec else ''}</p>
<div class="stage">{big}</div>
<div class="bar mini"><span class="name">{navmark}<span><b>Reason Commons</b> · trees of thought</span></span></div>
<div class="tabs"><span class="tab"><svg viewBox="0 0 64 64" width="16" height="16"><use href="#{s}"/></svg>Reason Commons</span><svg class="t32" viewBox="0 0 64 64" width="32" height="32"><use href="#{s}"/></svg><span class="inv"><svg viewBox="0 0 64 64" width="32" height="32"><use href="#{s}"/></svg></span></div>
<p class="what">{what}</p>
<p class="note">{says}</p><p class="note">{risk}</p>
</div>'''
sw = [('Paper','#f6f6f3','The page. Grey off-white, never cream.','', 'paper'),('Paper 2','#ecece7','Trees, prompts, things said.','', 'paper-2'),('Rule','#d8d8d1','Fine lines between parts.','', 'rule'),
      ('Ink','#1c1c1a','Text, and the one strong rule under the name.','15.8 : 1','ink'),('Muted','#66665f','Label lines, second-rank text.','5.3 : 1','muted'),
      ('Green','#2c6a3b','Links, step numbers, where people agree, what is new.','6.0 : 1','green'),('Red','#b94124','Only where views differ.','5.0 : 1','red')]
dk = {'paper':'#131312','paper-2':'#1d1d1b','rule':'#303030','ink':'#e8e7e1','muted':'#a3a29a','green':'#8cc496','red':'#ee8a69'}
swh = ''.join(f'<div class="sw"><span class="chip" style="background:var(--{v})"></span><b>{n}</b><span class="label">{h} · dark {dk[v]}{(" · " + c) if c else ""}</span><span class="use">{u}</span></div>' for n,h,u,c,v in sw)
ASK = '''<div class="mark ask-cell"><p class="label">Your call</p><div class="ask"><b>Which one, if any?</b><p>I recommend C, ink and paint. It is the feel in one picture, it is the same drawing at every size, and its two colours are the two signs already inside every tree. A is the closest to Darwin’s notebook; B says most plainly what the product makes. These are sketches made in code to choose a direction; the one you pick should then be drawn with a real pen and traced.</p></div></div>'''
now = '''<div class="mark">
<p class="label">Now · the tree emoji</p>
<div class="stage"><span style="font-size:104px;line-height:1">🌳</span></div>
<div class="bar mini"><span class="name"><span style="font-size:18px;line-height:1">🌳</span><span><b>Reason Commons</b> · trees of thought</span></span></div>
<div class="tabs"><span class="tab"><span style="font-size:13px;line-height:1">🌳</span>Reason Commons</span></div>
<p class="what">What the browser tab shows today. It looks different on every device, and it is nobody’s in particular.</p>
</div>'''
html = open('index.tpl.html').read().replace('{{SYMBOLS}}', symbols).replace('{{MARKS}}', now + ''.join(card(k) for k in 'abce') + ASK).replace('{{SWATCHES}}', swh)
open('index.html','w').write(html); print(len(html))
