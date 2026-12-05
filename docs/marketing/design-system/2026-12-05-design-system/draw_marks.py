"""Draw the logo sketches as ink: tapered strokes with an uneven edge, and dabs of paint.
Writes marks.svg. usage: python3 draw_marks.py"""
import math, random

def smooth(pts):
    n = len(pts); mid = lambda a, b: ((a[0]+b[0])/2, (a[1]+b[1])/2)
    m = mid(pts[0], pts[1]); d = f'M{m[0]:.1f} {m[1]:.1f}'
    for i in range(1, n+1):
        p = pts[i % n]; m = mid(p, pts[(i+1) % n]); d += f' Q{p[0]:.1f} {p[1]:.1f} {m[0]:.1f} {m[1]:.1f}'
    return d + 'Z'

def stroke(pts, rnd, wob=0.3, sub=3):
    """pts: [(x, y, width)]. A pen stroke: kinked, tapering, a little uneven."""
    fine = []
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        for k in range(sub):
            t = k / sub; fine.append((x0+(x1-x0)*t, y0+(y1-y0)*t, w0+(w1-w0)*t))
    fine.append(pts[-1])
    left, right = [], []
    for i, (x, y, w) in enumerate(fine):
        a = fine[max(i-1, 0)]; b = fine[min(i+1, len(fine)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L, dx/L
        j = rnd.uniform(-wob, wob) if 0 < i < len(fine)-1 else 0
        h = w/2 * (1 + rnd.uniform(-0.1, 0.1))
        left.append((x+nx*(h+j), y+ny*(h+j))); right.append((x-nx*(h-j), y-ny*(h-j)))
    # round the two ends by pushing a point out past each
    (x0, y0, w0), (x1, y1, _) = fine[0], fine[1]; L = math.hypot(x1-x0, y1-y0) or 1
    start = (x0-(x1-x0)/L*w0*0.45, y0-(y1-y0)/L*w0*0.45)
    (xa, ya, wa), (xb, yb, _) = fine[-1], fine[-2]; L = math.hypot(xa-xb, ya-yb) or 1
    end = (xa+(xa-xb)/L*wa*0.45, ya+(ya-yb)/L*wa*0.45)
    return smooth([start] + left + [end] + right[::-1])

def blob(cx, cy, r, rnd, n=9, un=0.11, sq=1.0, rot=0):
    pts = []
    for i in range(n):
        a = 2*math.pi*i/n + rot; rr = r * (1 + rnd.uniform(-un, un))
        pts.append((cx+math.cos(a)*rr, cy+math.sin(a)*rr*sq))
    return smooth(pts)

def diamond(cx, cy, r, rnd):
    pts = []
    for i in range(4):
        a = math.pi/2*i - math.pi/2; rr = r*(1+rnd.uniform(-0.06, 0.06))
        px, py = cx+math.cos(a)*rr, cy+math.sin(a)*rr
        t = (-math.sin(a)*0.7, math.cos(a)*0.7)   # two points per corner: a soft corner, not a sharp one
        pts += [(px-t[0], py-t[1]), (px+t[0], py+t[1])]
    return smooth(pts)

def sym(id, ink, paint):
    s = f'<symbol id="{id}" viewBox="0 0 64 64">'
    s += ''.join(f'<path d="{d}" style="fill:var(--{c})"/>' for d, c in paint if c.endswith('-under'))
    s += ''.join(f'<path d="{d}" fill="currentColor"/>' for d in ink)
    s += ''.join(f'<path d="{d}" style="fill:var(--{c})"/>' for d, c in paint if not c.endswith('-under'))
    return s + '</symbol>'

out = ['<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>']

# Round two (6 Dec): three fairly equal branches in ink, each tip a dab of paint: green, red, green.
def tree(id, seed, strokes, blobs):
    r = random.Random(seed)
    out.append(sym(id, [stroke(p, r) for p in strokes], [(blob(x, y, rad, r), c) for x, y, rad, c in blobs]))

TRUNK = [(31.5, 61, 7.4), (32.4, 52.5, 6.8), (31.7, 44.5, 6.2)]
LEFT = [(31.5, 46, 5.6), (24.5, 38.5, 5.0), (19, 31.5, 4.4), (15.8, 23.5, 3.6)]
MID = [(32, 45.5, 5.6), (33.1, 36, 5.0), (31.6, 27, 4.2), (32.4, 19.5, 3.6)]
RIGHT = [(32.4, 46, 5.6), (39.8, 39, 5.0), (45.4, 32, 4.4), (48.4, 24, 3.6)]
FRUIT = [(14.2, 15.4, 7.6, 'green'), (32.6, 10.6, 7.6, 'red'), (50.2, 15.8, 7.6, 'green')]
tree('m-1', 31, [TRUNK, LEFT, MID, RIGHT], FRUIT)
# the same with one small bare twig low on the left, as in the first sketch
tree('m-2', 31, [TRUNK, LEFT, MID, RIGHT, [(25.5, 39.8, 3.6), (18.5, 41.5, 3.0), (12, 39.5, 2.5)]], FRUIT)
# a wider, lower crown, nearer Cohoon's tree
tree('m-3', 44, [[(31.6, 61, 7.4), (32.3, 54, 6.8), (31.8, 48.5, 6.2)],
                 [(31.5, 50, 5.6), (22.5, 44, 5.0), (15, 37.5, 4.4), (10.5, 29.5, 3.6)],
                 [(32, 49.5, 5.6), (33, 39, 5.0), (31.6, 29.5, 4.2), (32.3, 22, 3.6)],
                 [(32.4, 50, 5.6), (41.5, 44, 5.0), (49, 37.5, 4.4), (53.5, 29.5, 3.6)]],
     [(9.4, 20.8, 7.8, 'green'), (32.5, 12.6, 7.8, 'red'), (54.6, 21, 7.8, 'green')])
# the cut for a browser tab: shorter, thicker branches and much bigger fruit
tree('m-s2', 7, [[(32, 62, 9.5), (32, 47, 8.6)],
                [(31.5, 49, 8.0), (23, 40, 7.2), (17, 31, 6.4)],
                [(32, 48, 8.0), (32.2, 30, 6.4)],
                [(32.5, 49, 8.0), (41, 40, 7.2), (47, 31, 6.4)]],
     [(11.8, 21.5, 10.2, 'green'), (32, 12.4, 10.2, 'red'), (52.2, 21.5, 10.2, 'green')])

# Round one (5 Dec), kept for comparison
# A · the sketch: a leaning pen tree, five strokes and two cross-bars, one painted tip
r = random.Random(11)
A = [
 [(29.5, 60, 7.4), (30.5, 51, 6.8), (33, 43.5, 6.2), (32, 37, 5.6)],
 [(32.6, 42, 5.4), (25, 34.5, 4.8), (19.5, 30, 4.2), (12, 15.5, 3.2)],
 [(32, 38, 5.0), (34.5, 28, 4.2), (32.5, 19, 3.6), (34, 8.5, 3.0)],
 [(32.6, 40.5, 5.2), (41.5, 33.5, 4.6), (46, 31.5, 4.0), (53.5, 20.5, 3.2)],
 [(21, 31.5, 3.6), (14, 32.5, 3.2), (6.5, 29, 2.8)],
 [(8.2, 17.6, 2.8), (15.6, 13.2, 2.8)],
 [(4.6, 25.6, 2.6), (7.6, 32.6, 2.6)],
]
out.append(sym('m-a', [stroke(p, r) for p in A], [(blob(55.6, 15.2, 5.4, r), 'green')]))

# B · the branch, by hand: the ├ and └ of a text tree, with a dab of green and a dab of red
r = random.Random(5)
B = [
 [(13.5, 6.5, 6.0), (14.8, 20, 6.4), (13.6, 34, 6.0), (14.4, 47.5, 5.6)],
 [(14.6, 21.5, 5.6), (24, 22.8, 5.2), (34.5, 21.4, 4.6)],
 [(14.2, 47.2, 5.6), (24.5, 46, 5.2), (34.5, 47.4, 4.6)],
]
out.append(sym('m-b', [stroke(p, r) for p in B], [(blob(48.5, 21.5, 8.2, r), 'green'), (diamond(48.5, 46.5, 10.6, r), 'red')]))

# C · ink and paint: a three-stroke fork carrying two round fruits, painted a little off the line
r = random.Random(23)
C = [
 [(30.5, 60.5, 7.6), (32, 50, 7.0), (31, 41, 6.4)],
 [(31.2, 43.5, 6.0), (24.5, 34, 5.2), (21.5, 22.5, 4.2)],
 [(31.5, 44.5, 6.0), (40, 37, 5.2), (44.5, 28, 4.2)],
]
out.append(sym('m-c', [stroke(p, r) for p in C], [(blob(18.6, 13.2, 10.2, r), 'green'), (blob(48.4, 18.4, 9.4, r), 'red')]))

# Round three (6 Dec): Hannah Cohoon's Tree of Life, stripped back. A stout trunk on a mound of ground,
# thin arching branches, and round fruit with a scalloped edge and a pattern of dots.
def qb(p0, c, p1, w0, w1, n=6):
    pts = []
    for k in range(n + 1):
        t = k / n; u = 1 - t
        pts.append((u*u*p0[0] + 2*u*t*c[0] + t*t*p1[0], u*u*p0[1] + 2*u*t*c[1] + t*t*p1[1], w0 + (w1 - w0) * t))
    return pts

def fruit(cx, cy, r, colour, rnd, rings):
    n = 40; k = max(9, round(r * 1.7)); ph = rnd.uniform(0, 6.28)
    edge = [(cx + math.cos(2*math.pi*i/n) * r * (1 + 0.05*math.cos(k*2*math.pi*i/n + ph)) * (1 + rnd.uniform(-0.012, 0.012)),
             cy + math.sin(2*math.pi*i/n) * r * (1 + 0.05*math.cos(k*2*math.pi*i/n + ph)) * (1 + rnd.uniform(-0.012, 0.012))) for i in range(n)]
    s = f'<path d="{smooth(edge)}" style="fill:var(--{colour})"/>'
    for frac, count, dr in rings:
        off = rnd.uniform(0, 6.28)
        for i in range(count):
            a = off + 2*math.pi*i/max(count, 1)
            x = cx + math.cos(a)*r*frac + rnd.uniform(-0.12, 0.12); y = cy + math.sin(a)*r*frac + rnd.uniform(-0.12, 0.12)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*dr:.2f}" class="dot"/>'
    return s

def mound(x0, x1, base, h, rnd, bumps=7):
    pts = [(x0 - 1, base), (x0 - 0.5, base - h*0.35)]
    n = bumps * 4
    for i in range(n + 1):
        t = i / n; x = x0 + (x1 - x0) * t
        y = base - h*0.45 - h*0.55*math.sin(math.pi*t) - 0.8*abs(math.sin(math.pi*bumps*t)) + rnd.uniform(-0.15, 0.15)
        pts.append((x, y))
    pts += [(x1 + 0.5, base - h*0.35), (x1 + 1, base)]
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'
    return f'<path d="{d}" style="fill:var(--green)" stroke-linejoin="round"/>'

def leaf(x, y, ang, ln, rnd):
    a = math.radians(ang); c, s_ = math.cos(a), math.sin(a); w = ln * 0.3
    tip = (x + c*ln, y + s_*ln); m = (x + c*ln*0.5, y + s_*ln*0.5)
    l = (m[0] - s_*w, m[1] + c*w); r_ = (m[0] + s_*w, m[1] - c*w)
    return f'<path d="M{x:.1f} {y:.1f} Q{l[0]:.1f} {l[1]:.1f} {tip[0]:.1f} {tip[1]:.1f} Q{r_[0]:.1f} {r_[1]:.1f} {x:.1f} {y:.1f}Z" style="fill:var(--green)"/>'

def cohoon(id, seed, trunk, branches, fruits, ground, rings, leaves=()):
    r = random.Random(seed)
    s = f'<symbol id="{id}" viewBox="0 0 64 64">'
    s += mound(*ground, r)
    s += ''.join(leaf(x, y, a, ln, r) for x, y, a, ln in leaves)
    s += ''.join(f'<path d="{stroke(b, r, wob=0.12, sub=1)}" class="wood"/>' for b in branches)
    s += f'<path d="{stroke(trunk, r, wob=0.2)}" class="wood"/>'
    s += ''.join(fruit(x, y, rad, c, r, rings) for x, y, rad, c in fruits)
    out.append(s + '</symbol>')

RINGS_FULL = [(0.72, 11, 0.085), (0.42, 6, 0.085), (0, 1, 0.085)]
RINGS_SMALL = [(0.58, 6, 0.13), (0, 1, 0.13)]
T5 = [(31.2, 57, 8.4), (32.6, 50.5, 5.4), (32, 44, 4.2), (32.3, 40.5, 3.4)]
B5 = [qb((31.4, 44.5), (19, 46), (13.5, 37), 2.6, 1.5),
      qb((31.8, 42), (23.5, 35.5), (21.8, 21), 2.6, 1.5),
      qb((32.3, 41), (30.5, 27), (35.4, 16.5), 2.6, 1.5),
      qb((32.6, 42.5), (42.5, 35.5), (49.6, 24.5), 2.6, 1.5),
      qb((32.8, 45), (45.5, 47.5), (51.6, 41.8), 2.6, 1.5)]
F5 = [(10.4, 31.4, 7.3, 'red'), (20.6, 13.6, 7.5, 'green'), (36.8, 9.3, 7.6, 'red'), (52.4, 18.2, 7.4, 'green'), (54.6, 36.4, 6.9, 'red')]
cohoon('m-t', 3, T5, B5, F5, (17, 47.5, 62, 6.2), RINGS_FULL)
cohoon('m-tl', 3, T5, B5, F5, (17, 47.5, 62, 6.2), RINGS_FULL,
       leaves=[(24.5, 36.5, 200, 6.5), (26.8, 31.5, 320, 6), (41, 36, 345, 6.5), (39.5, 33.5, 235, 5.5), (30.8, 30.5, 195, 5.5), (33.2, 26, 350, 5.5), (22.5, 45, 110, 5.5), (43, 46.2, 70, 5.5)])
# the cut for small sizes: three big fruit, a thicker trunk and branches, fewer dots
cohoon('m-s', 9, [(31, 57.5, 10.5), (32.8, 50, 7.2), (32, 42.5, 5.8)],
       [qb((31.2, 45), (21, 46), (16.5, 34.5), 4.6, 3.4), qb((32, 43), (30.5, 32), (33.6, 23), 4.6, 3.4), qb((32.8, 45.5), (43.5, 46.5), (48.6, 37.5), 4.6, 3.4)],
       [(13, 24, 10.6, 'green'), (34.2, 12.6, 10.8, 'red'), (52, 28.5, 9.8, 'green')], (15.5, 49.5, 63, 6.6), RINGS_SMALL)

out.append('<symbol id="m-e" viewBox="0 0 64 64"><text x="32" y="50" text-anchor="middle" font-family="Literata, Georgia, serif" font-weight="500" font-size="54" fill="currentColor">R</text></symbol>')
out.append('</defs></svg>')
open('marks.svg', 'w').write('\n'.join(out))
