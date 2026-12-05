"""Build index.html for the design system page. usage: python3 build.py"""
marks = {
 't': ('After Cohoon', 'Hannah Cohoon’s tree, stripped back: a stout trunk on a mound of ground, five thin arching branches, and round fruit with her scalloped edge and pattern of dots. Not symmetrical; no two fruit sit alike.',
       'Says: something made by hand, with care, a long time ago and still alive.', 'Risk: the dots and fine branches need room; below about 40 pixels it hands over to the small cut.', True),
 'tl': ('With leaves', 'The same tree with a few of her leaves along the branches.',
        'Says: fuller, more of a living tree.', 'Risk: busier; the leaves crowd the fruit, which are the point.', False),
}
symbols = open('marks.svg').read()
def card(k):
    name, what, says, risk, rec = marks[k]
    return f'''<div class="mark{' rec' if rec else ''}">
<p class="label">{name}{' · recommended' if rec else ''}</p>
<div class="stage tall"><svg class="big" viewBox="0 0 64 64"><use href="#m-{k}"/></svg></div>
<div class="bar mini"><span class="name"><svg viewBox="0 0 64 64"><use href="#m-s"/></svg><span><b>Reason Commons</b> · trees of thought</span></span></div>
<div class="tabs"><span class="tab"><svg viewBox="0 0 64 64" width="16" height="16"><use href="#m-s"/></svg>Reason Commons</span><svg viewBox="0 0 64 64" width="48" height="48"><use href="#m-{k}"/></svg><span class="inv"><svg viewBox="0 0 64 64" width="32" height="32"><use href="#m-s"/></svg></span></div>
<p class="what">{what}</p>
<p class="note">{says}</p><p class="note">{risk}</p>
</div>'''
SIZES = '''<div class="mark">
<p class="label">The small cut, at five sizes</p>
<div class="stage tall sizes"><svg viewBox="0 0 64 64" width="104" height="104"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="48" height="48"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="32" height="32"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="22" height="22"><use href="#m-s"/></svg><svg viewBox="0 0 64 64" width="16" height="16"><use href="#m-s"/></svg></div>
<p class="what">The same tree with three big fruit, a thicker trunk and fewer dots, so the ground, the green and the red still read in a browser tab. Used beside the name and anywhere smaller than about 40 pixels.</p>
</div>'''
def mini(id, name):
    return f'<div><svg viewBox="0 0 64 64"><use href="#{id}"/></svg><span class="label">{name}</span></div>'
EARLIER = '<div class="earlier"><p class="label">Earlier sketches, kept to compare</p><div class="minis">' + ''.join(mini(i, n) for i, n in [
    ('m-1', 'Round two · three branches'), ('m-2', 'Round two · with a twig'), ('m-3', 'Round two · wider crown'),
    ('m-a', 'Round one · the sketch'), ('m-b', 'Round one · the branch'), ('m-c', 'Round one · ink and paint'), ('m-e', 'Round one · words only')]) + '</div></div>'
ASK = '''<div class="mark ask-cell"><p class="label">Your call</p><div class="ask"><b>Is this nearer?</b><p>I recommend the first, without leaves: the trunk, the ground and the dotted fruit carry it, and it stays clear. This is still drawn in code. If the direction is right, the finished mark should be traced from the painting itself, or drawn by hand from it, so it keeps her line.</p></div></div>'''
now = '''<div class="mark">
<p class="label">Now · the tree emoji</p>
<div class="stage tall"><span style="font-size:104px;line-height:1">🌳</span></div>
<div class="bar mini"><span class="name"><span style="font-size:18px;line-height:1">🌳</span><span><b>Reason Commons</b> · trees of thought</span></span></div>
<div class="tabs"><span class="tab"><span style="font-size:13px;line-height:1">🌳</span>Reason Commons</span></div>
<p class="what">What the browser tab shows today. It looks different on every device, and it is nobody’s in particular.</p>
</div>'''
html = open('index.tpl.html').read().replace('{{SYMBOLS}}', symbols).replace('{{MARKS}}', now + card('t') + card('tl') + SIZES + ASK + '</div>' + EARLIER + '<div>')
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
html = html.replace('{{SWATCHES}}', swh)
open('index.html','w').write(html); print(len(html))
