"""Build index.html for the design system page. usage: python3 build.py"""
marks = {
 '1': ('Three branches', 'Three fairly equal branches in pen, each tip a dab of paint: green, red, green. The tab uses a cut with shorter branches and bigger fruit.',
       'Says: thought drawn by hand, in ink and a little paint.', 'Risk: could be read as a plant; the drawing has to keep its hand.', True),
 '2': ('With a twig', 'The same, with one small bare twig low on the left, as in the first pen sketch.',
       'Says: a little more alive, less tidy.', 'Risk: the twig is lost at small sizes.', False),
 '3': ('A wider crown', 'The fork sits lower and the branches spread wider, nearer the shape of Cohoon’s tree.',
       'Says: a tree more than a sprig.', 'Risk: wider than it is tall, so it sits less neatly beside the name.', False),
}
symbols = open('marks.svg').read()
small = {'1':'m-s','2':'m-s','3':'m-s'}
def card(k):
    name, what, says, risk, rec = marks[k]
    filt = ''
    big = f'<svg class="big" viewBox="0 0 64 64"><use href="#m-{k}"/></svg>'
    navmark = '<svg viewBox="0 0 64 64"><use href="#m-s"/></svg>'
    s = small[k]
    return f'''<div class="mark{' rec' if rec else ''}">
<p class="label">{k} · {name}{' · recommended' if rec else ''}</p>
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
SIZES = '''<div class="mark">
<p class="label">The tab cut, at five sizes</p>
<div class="stage sizes"><svg viewBox="0 0 64 64" width="96" height="96"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="48" height="48"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="32" height="32"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="22" height="22"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="16" height="16"><use href="#m-s"/></svg></div>
<p class="what">Shorter, thicker branches and much bigger fruit, so the green and the red still read at the size of a browser tab. It is used wherever the mark is smaller than about 40 pixels, including beside the name.</p>
</div>'''
ASK = '''<div class="mark ask-cell"><p class="label">Your call</p><div class="ask"><b>Is this the mark?</b><p>I recommend 1. It is what you described: three fairly equal branches, painted tips, red in the middle. If yes, the next step is to draw it with a real pen and brush and trace that, so the line has a hand in it that code cannot fake, then put it in the top bar and the browser tab.</p></div></div>'''
now = '''<div class="mark">
<p class="label">Now · the tree emoji</p>
<div class="stage"><span style="font-size:104px;line-height:1">🌳</span></div>
<div class="bar mini"><span class="name"><span style="font-size:18px;line-height:1">🌳</span><span><b>Reason Commons</b> · trees of thought</span></span></div>
<div class="tabs"><span class="tab"><span style="font-size:13px;line-height:1">🌳</span>Reason Commons</span></div>
<p class="what">What the browser tab shows today. It looks different on every device, and it is nobody’s in particular.</p>
</div>'''
html = open('index.tpl.html').read().replace('{{SYMBOLS}}', symbols).replace('{{MARKS}}', now + ''.join(card(k) for k in '123') + SIZES + ASK).replace('{{SWATCHES}}', swh)
open('index.html','w').write(html); print(len(html))
