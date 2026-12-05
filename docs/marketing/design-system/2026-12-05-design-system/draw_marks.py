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
tree('m-s', 7, [[(32, 62, 9.5), (32, 47, 8.6)],
                [(31.5, 49, 8.0), (23, 40, 7.2), (17, 31, 6.4)],
                [(32, 48, 8.0), (32.2, 30, 6.4)],
                [(32.5, 49, 8.0), (41, 40, 7.2), (47, 31, 6.4)]],
     [(11.8, 21.5, 10.2, 'green'), (32, 12.4, 10.2, 'red'), (52.2, 21.5, 10.2, 'green')])

out.append('<symbol id="m-e" viewBox="0 0 64 64"><text x="32" y="50" text-anchor="middle" font-family="Literata, Georgia, serif" font-weight="500" font-size="54" fill="currentColor">R</text></symbol>')
out.append('</defs></svg>')
open('marks.svg', 'w').write('\n'.join(out))
