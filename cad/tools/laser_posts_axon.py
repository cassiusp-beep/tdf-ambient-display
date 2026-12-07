"""Axon of the laser cross posts (sheet7 / CUT_3): left, one post exploded; right, all four on the base under the
lower guide plate. Usage: python3 laser_posts_axon.py OUT.png"""
import sys, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

T, SLOT, ZMID, RS = 3.175, 3.6, -21.5, 102.6
h = SLOT / 2
def fin_a(e):
    a, b = RS - h, RS + h
    foot = [(95.6, -93.0), (108.5, -93.0), (108.5, -98.0)] if e else [(95.6, -98.0)]
    return foot + [(110.3, -98.0), (110.3, -99.9), (113.1, -99.9), (113.1, 61.0), (110.1, 61.0), (110.1, 55.0),
                   (b, 55.0), (b, ZMID), (a, ZMID), (a, 55.0), (95.6, 55.0)]
def fin_b(e):
    if e:
        return [(-12, -93), (-h, -93), (-h, ZMID), (h, ZMID), (h, -93), (8, -93), (8, -98), (12, -98), (12, 55), (-12, 55)]
    return [(-12, -98), (-h, -98), (-h, ZMID), (h, ZMID), (h, -98), (12, -98), (12, 55), (-12, 55)]
def pad(e):
    a, b, w = RS - h, RS + h, 12.3
    if e:
        return [(88, -15), (110, -15), (110, -12), (95, -12), (95, 8), (a, 8), (a, w), (b, w), (b, 8), (110, 8), (110, 15), (88, 15)]
    return [(88, -15), (110, -15), (110, -h), (b, -h), (b, -w), (a, -w), (a, -h), (95.3, -h), (95.3, h), (a, h), (a, w),
            (b, w), (b, h), (110, h), (110, 15), (88, 15)]

def prism(poly, m, w0, w1):
    """poly in 2D, m(a, b, w) -> (x, y, z); returns faces"""
    top = [m(a, b, w1) for a, b in poly]; bot = [m(a, b, w0) for a, b in poly]
    f = [top, bot]
    n = len(poly)
    for i in range(n):
        j = (i + 1) % n
        f.append([bot[i], bot[j], top[j], top[i]])
    return f

def rot(f, deg, dz=0):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[(x * c - y * s, x * s + y * c, z + dz) for x, y, z in p] for p in f]

FA, FB, PD = '#e3b873', '#c99a55', '#a8d08d'
def post(e, ex=(0, 0, 0), dx=(0, 0, 0)):
    """N post in box frame: r along +y, t along x. ex = z offsets (pad, fin A, fin B); dx = x offsets"""
    A = prism(fin_a(e), lambda r, z, w: (w + dx[1], r, z + ex[1]), -T / 2, T / 2)
    B = prism(fin_b(e), lambda t, z, w: (t + dx[2], w + RS, z + ex[2]), -T / 2, T / 2)
    P = prism(pad(e), lambda r, t, w: (t + dx[0], r, w + ex[0]), -98.0, -98.0 + T)
    return [(A, FA), (B, FB), (P, PD)]

class View:
    def __init__(v, az, el):
        a, e = math.radians(az), math.radians(el)
        v.u = (math.cos(a), math.sin(a), 0)                                   # screen right
        v.d = (-math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e))  # into the screen (away from viewer)
        v.up = (v.u[1] * v.d[2] - v.u[2] * v.d[1], v.u[2] * v.d[0] - v.u[0] * v.d[2], v.u[0] * v.d[1] - v.u[1] * v.d[0])
    def p(v, q):
        return (sum(a * b for a, b in zip(q, v.u)), sum(a * b for a, b in zip(q, v.up)))
    def depth(v, f):
        return sum(sum(a * b for a, b in zip(q, v.d)) for q in f) / len(f)

def shade(c, f):
    import matplotlib.colors as mc
    (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = f[0], f[1], f[2]
    n = ((y1 - y0) * (z2 - z0) - (z1 - z0) * (y2 - y0), (z1 - z0) * (x2 - x0) - (x1 - x0) * (z2 - z0), (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0))
    L = math.sqrt(sum(a * a for a in n)) or 1
    k = 0.62 + 0.38 * abs(n[0] * -0.35 + n[1] * -0.55 + n[2] * 0.76) / L
    r, g, b = mc.to_rgb(c)
    return (r * k, g * k, b * k)

def draw(ax, v, layers):
    """layers: list of lists of (faces, colour, alpha); each layer drawn after the previous, faces depth-sorted inside it"""
    for layer in layers:
        fs = [(f, c, al) for faces, c, al in layer for f in faces]
        fs.sort(key=lambda t: -v.depth(t[0]))
        for f, c, al in fs:
            ax.add_patch(Polygon([v.p(q) for q in f], closed=True, fc=shade(c, f), ec='#333', lw=0.5, alpha=al))
    ax.set_aspect('equal'); ax.axis('off'); ax.autoscale_view()

fig = plt.figure(figsize=(18, 10.5))
# ---- left: one post exploded (fin B lifted, pad dropped)
v = View(-40, 22)
ax = fig.add_axes([0.0, 0.03, 0.34, 0.86])
draw(ax, v, [[(f, c, 1.0) for f, c in post(False, (-45, 0, 175))]])
def lab(q, s, dx=0, dy=0, ha='left'):
    x, y = v.p(q); ax.annotate(s, (x, y), (x + dx, y + dy), fontsize=11, ha=ha, va='center', arrowprops=dict(arrowstyle='-', color='#888', lw=0.8))
lab((0, RS, 175 + 30), 'fin B\nslot from the bottom:\nslide it DOWN onto fin A', 45)
lab((0, 113.1, 58), 'fence: hugs the\nplate edge (outside)', 45)
lab((0, 113.1, -99), 'lip: sits in the\nold wall step', 45)
lab((0, RS, 20), 'fin A\nslot from the top', -45, ha='right')
lab((-15, 92, -140), 'PAD: glue to the base,\nthen the "+" drops in', -40, -15, ha='right')
ax.set_title('One post, exploded', fontsize=14)
# ---- right: all four posts on the base, plate lifted
v = View(-40, 26)
ax = fig.add_axes([0.33, 0.0, 0.67, 0.93])
S = 114.35
base = prism([(-S, -S), (S, -S), (S, S), (-S, S)], lambda x, y, w: (x, y, w), -104, -98)
posts = []
for deg, side in ((0, 'N'), (-90, 'E'), (180, 'S'), (90, 'W')):
    for faces, c in post(side == 'E'):
        posts.append((rot(faces, deg), c, 1.0))
G, Lft = 109.8, 70
plate = prism([(-G, -G), (G, -G), (G, G), (-G, G)], lambda x, y, w: (x, y, w), 55 + Lft, 61.35 + Lft)
draw(ax, v, [[(base, '#dcdcdc', 1.0)], posts, [(plate, '#f1dcae', 0.35)]])
for deg, side in ((0, 'N'), (-90, 'E'), (180, 'S'), (90, 'W')):
    q = rot([[(0, 135, 0)]], deg)[0][0]
    x, y = v.p(q); ax.text(x, y, side + ('\n(wire notch)' if side == 'E' else ''), fontsize=13, fontweight='bold', ha='center', va='center')
x, y = v.p((0, 0, 61.35 + Lft)); ax.text(x, y + 25, 'lower guide plate (lifted 70 mm here)\nlowers onto the post tops; the 4 fences hug its edges', fontsize=11, ha='center')
ax.set_title('All four posts at the mid-edges of the base', fontsize=14)
fig.savefig(sys.argv[1], dpi=110)
