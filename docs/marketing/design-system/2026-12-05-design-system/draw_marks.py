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

out.append('<symbol id="m-e" viewBox="0 0 64 64"><text x="32" y="50" text-anchor="middle" font-family="Literata, Georgia, serif" font-weight="500" font-size="54" fill="currentColor">R</text></symbol>')
out.append('</defs></svg>')
open('marks.svg', 'w').write('\n'.join(out))
