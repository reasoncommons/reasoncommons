"""Build index.html (mockup C: our own tree, drawn and growing).
usage: python3 build-tree-mockup.py <template.html> <out.html>
The trees are generated here so twigs and leaves sit exactly on their branches."""
import math, random, sys

random.seed(7)
LEAF = "M0 0 C5 -7 14 -8 20 0 C14 7 5 7 0 0Z"

def B(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    u = 1 - t
    return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)

def T(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    u = 1 - t
    return (3*u*u*(x1-x0) + 6*u*t*(x2-x1) + 3*t*t*(x3-x2), 3*u*u*(y1-y0) + 6*u*t*(y2-y1) + 3*t*t*(y3-y2))

def d(p):
    return "M%.0f %.0f C%.0f %.0f %.0f %.0f %.0f %.0f" % tuple(c for pt in p for c in pt)

def attrs(stage, delay, dur=None):
    a = ' style="--d:%.2fs%s"' % (delay, (";--t:%.2fs" % dur) if dur else "")
    if stage is not None:
        a += ' data-stage="%d"' % stage
    return a

def stroke(p, w, stage, delay, dur=0.9, cls="bark"):
    return '<path class="g %s" pathLength="1" d="%s" stroke-width="%s"%s/>' % (cls, d(p), w, attrs(stage, delay, dur))

def leaf(x, y, ang, s, stage, delay, cls=None):
    cls = cls or random.choice(["leaf", "leaf", "leaf2"])
    return '<path class="f %s" d="%s" transform="translate(%.1f %.1f) rotate(%.0f) scale(%.2f)"%s/>' % (cls, LEAF, x, y, math.degrees(ang), s, attrs(stage, delay))

def twig(p, t, side, length, stage, delay, w=2.4, cls="bark", leafcls=None):
    x, y = B(p, t); tx, ty = T(p, t)
    ang = math.atan2(ty, tx) + side * math.radians(random.uniform(32, 55))
    ex, ey = x + length*math.cos(ang), y + length*math.sin(ang)
    ca = ang - side*0.4
    cx, cy = x + 0.55*length*math.cos(ca), y + 0.55*length*math.sin(ca)
    out = ['<path class="g %s" pathLength="1" d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke-width="%s"%s/>' % (cls, x, y, cx, cy, ex, ey, w, attrs(stage, delay, 0.5))]
    out.append(leaf(ex, ey, ang, random.uniform(0.85, 1.1), stage, delay + 0.45, leafcls))
    mx, my = (x + 2*cx + ex)/4, (y + 2*cy + ey)/4
    out.append(leaf(mx, my, ang - side*math.radians(70), random.uniform(0.6, 0.8), stage, delay + 0.6, leafcls))
    return "".join(out)

def label(x, y, lines, stage, delay, cls="lab", anchor="middle", lh=21):
    t = "".join('<tspan x="%s" dy="%s">%s</tspan>' % (x, 0 if i == 0 else lh, l) for i, l in enumerate(lines))
    return '<text class="f %s" x="%s" y="%s" text-anchor="%s"%s>%s</text>' % (cls, x, y, anchor, attrs(stage, delay), t)

def dot(p, kind, stage, delay):
    x, y = B(p, 1)
    return '<circle class="f %s" cx="%.0f" cy="%.0f" r="6.5"%s/>' % (kind, x, y, attrs(stage, delay))

GROUND = '<path class="ground" d="M%d %d C%d %d %d %d %d %d S%d %d %d %d"/>'

def hero():
    trunk = [(260, 452), (256, 420), (262, 380), (258, 340)]
    L = [(258, 350), (240, 300), (170, 285), (118, 222)]
    M = [(258, 344), (256, 290), (282, 220), (268, 150)]
    R = [(259, 358), (285, 315), (355, 300), (408, 240)]
    o = [GROUND % (40, 452, 140, 446, 220, 457, 300, 451, 440, 448, 485, 453)]
    for rd in ["M258 452 C250 462 236 466 224 472", "M262 452 C270 463 284 466 298 471", "M260 452 C259 460 262 468 259 476"]:
        o.append('<path class="root" d="%s"/>' % rd)
    o.append(stroke(trunk, 9, None, 0, 0.7))
    for br, w in [(L, 5), (M, 5.5), (R, 5)]:
        o.append(stroke(br, w, None, 0.5, 1.0))
    for br in (L, M, R):
        for t, side in [(0.45, 1), (0.62, -1), (0.8, 1)]:
            o.append(twig(br, t, side, random.uniform(22, 32), None, 1.0 + t))
    o.append(label(112, 172, ["What could", "go wrong?"], None, 1.6))
    o.append(label(270, 100, ["What do we gain", "by going faster?"], None, 1.6))
    o.append(label(412, 190, ["Who decides,", "and how?"], None, 1.6))
    o.append(label(260, 508, ["How fast should we go with AI?"], None, 0.2, "root-q"))
    o.append(dot(L, "differ", None, 2.0)); o.append(dot(M, "differ", None, 2.0)); o.append(dot(R, "open", None, 2.0))
    return '<svg class="tree-svg hero-tree" viewBox="0 0 520 530" role="img" aria-label="A drawn tree. At its foot, the question: How fast should we go with AI? Three branches: What could go wrong? What do we gain by going faster? Who decides, and how? Two branches are marked where views differ; one is still open.">%s</svg>' % "".join(o)

def story():
    trunk = [(260, 470), (257, 440), (262, 400), (258, 360)]
    FL = [(258, 372), (235, 335), (160, 325), (100, 268)]   # oversight
    ML = [(258, 364), (250, 300), (200, 230), (172, 150)]   # capabilities
    MR = [(259, 362), (268, 300), (320, 230), (352, 150)]   # safeguards
    FR = [(259, 376), (285, 338), (360, 325), (420, 268)]   # autonomy
    o = [GROUND % (30, 470, 140, 464, 220, 475, 300, 469, 440, 466, 495, 471)]
    o.append('<ellipse class="seed" cx="260" cy="468" rx="9" ry="6"/>')
    o.append(stroke(trunk, 9, 1, 0, 0.7))
    for br, w in [(FL, 5), (ML, 5.5), (MR, 5.5), (FR, 5)]:
        o.append(stroke(br, w, 1, 0.5, 1.0))
    for br in (FL, ML, MR, FR):
        for t, side in [(0.5, 1), (0.74, -1)]:
            o.append(twig(br, t, side, random.uniform(20, 28), 1, 1.0 + t))
    o.append(label(96, 218, ["Would they", "evade oversight?"], 1, 1.5))
    o.append(label(160, 104, ["Could they gain", "dangerous abilities?"], 1, 1.5))
    o.append(label(368, 104, ["Could safeguards", "stop them?"], 1, 1.5))
    o.append(label(432, 218, ["Would they be", "given autonomy?"], 1, 1.5))
    # stage 2: the AI's pushback, hung on the oversight branch
    nx, ny = B(FL, 0.45)
    o.append('<path class="f tie" d="M%.0f %.0f C%.0f %.0f 96 372 100 388" data-stage="2" style="--d:0s"/>' % (nx, ny + 3, nx - 12, ny + 30))
    o.append(label(14, 408, ["AI: this assumes they", "have goals of their own.", "Is that one to test?"], 2, 0.3, "note ai-t", "start", 22))
    # stage 3: a new report grows on the autonomy branch, and the tree fills out
    sx, sy = B(FR, 0.5)
    shoot = [(sx, sy), (sx + 14, sy + 18), (sx + 34, sy + 30), (392, 378)]
    o.append(stroke(shoot, 3, 3, 0, 0.7, "new"))
    o.append(twig(shoot, 0.55, -1, 20, 3, 0.5, 2, "new", "leaf-new"))
    o.append(leaf(392, 378, 0.6, 1.1, 3, 0.7, "leaf-new"))
    o.append(label(296, 402, ["+ METR report, May 2026", "supports autonomy;", "limits robustness"], 3, 0.8, "note new-t", "start", 22))
    for br in (FL, ML, MR, FR):
        o.append(twig(br, 0.62, 1, 18, 3, 0.3))
        o.append(twig(br, 0.36, -1, 22, 3, 0.5))
    o.append(dot(FL, "differ", 1, 1.9)); o.append(dot(FR, "differ", 1, 1.9))
    o.append(label(260, 300, ["&#8220;If anyone builds superhuman AI,", "everyone dies.&#8221;"], None, 0, "claim", "middle", 32))
    o.append(label(260, 520, ["Would advanced AI cause human extinction?"], 1, 0.2, "root-q"))
    return '<svg class="tree-svg st" id="st" viewBox="0 0 520 545" role="img" aria-label="A tree that grows as you read. It starts as a claim, becomes the question Would advanced AI cause human extinction, with four branches; the AI adds a question on one branch; then a new report grows on another.">%s</svg>' % "".join(o)

def small(n):
    """Three sizes of young tree for 'your own thinking, and your team's'."""
    random.seed(20 + n)
    o = ['<path class="ground" d="M14 112 C50 109 100 114 146 111"/>']
    if n == 0:
        tr = [(80, 112), (79, 100), (82, 90), (80, 78)]
        o.append('<path class="bark sm" d="%s" stroke-width="3.5"/>' % d(tr))
        o.append(leaf(80, 80, -2.2, 1.0, None, 0)); o.append(leaf(80, 80, -0.9, 1.0, None, 0))
    else:
        top = 62 if n == 1 else 50
        tr = [(80, 112), (78, 98), (82, 84), (80, top + 14)]
        o.append('<path class="bark sm" d="%s" stroke-width="%s"/>' % (d(tr), 4 if n == 1 else 5))
        brs = [[(80, top + 20), (70, top + 8), (56, top + 4), (44, top - 8)], [(80, top + 18), (90, top + 6), (104, top + 2), (116, top - 10)]]
        if n == 2:
            brs.append([(80, top + 16), (79, top), (84, top - 14), (81, top - 28)])
        for br in brs:
            o.append('<path class="bark sm" d="%s" stroke-width="%s"/>' % (d(br), 2.6 if n == 1 else 3))
            x, y = B(br, 1); tx, ty = T(br, 1)
            o.append(leaf(x, y, math.atan2(ty, tx), 0.9, None, 0))
            for t, side in ([(0.6, 1)] if n == 1 else [(0.45, 1), (0.75, -1)]):
                o.append(twig(br, t, side, 12, None, 0, 1.6).replace(' class="g ', ' class="sm '))
    return '<svg class="tree-svg small" viewBox="0 0 160 124" aria-hidden="true">%s</svg>' % "".join(o)

tpl = open(sys.argv[1], encoding="utf-8").read()
for k, v in {"{{HERO_TREE}}": hero(), "{{STORY_TREE}}": story(), "{{SMALL0}}": small(0), "{{SMALL1}}": small(1), "{{SMALL2}}": small(2)}.items():
    assert k in tpl, k
    tpl = tpl.replace(k, v)
open(sys.argv[2], "w", encoding="utf-8").write(tpl)
print(len(tpl))
