"""Axon of the printed base posts (P19, post_gen.py): left, one post close up; right, all four on the base under the
lower guide plate. Usage: python3 printed_posts_axon.py OUT.png"""
import sys, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# from post_gen.py
PROFILE = [(95.6, -98.0), (110.3, -98.0), (110.3, -99.9), (114.0, -99.9), (114.0, -88.0), (109.6, -88.0), (109.6, 55.0), (95.6, 55.0)]
TUNNEL = [(95.6, -93.0), (108.5, -93.0), (108.5, -98.0)] + PROFILE[1:]
COL_R, PEG_A, PEG_H = 101.6, 2.2, 2.5
PLA, PEG = '#9cccf2', '#1f4fa0'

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


def post(e):
    """N post: r along +y, t along x. E post: wire tunnel r 95.6..108.5, t -12..6, 5 high"""
    m = lambda r, z, w: (w, r, z)
    if e:
        parts = [(prism(TUNNEL, m, -12, 6), PLA, 1.0), (prism(PROFILE, m, 6, 12), PLA, 1.0)]
    else:
        parts = [(prism(PROFILE, m, -12, 12), PLA, 1.0)]
    d = PEG_A / math.sqrt(2)
    peg = prism([(0, COL_R - d), (d, COL_R), (0, COL_R + d), (-d, COL_R)], lambda t, r, w: (t, r, w), 55, 55 + PEG_H)
    return parts + [(peg, PEG, 1.0)]

def lab(ax, v, q, s, dx=0, dy=0, ha='left'):
    x, y = v.p(q); ax.annotate(s, (x, y), (x + dx, y + dy), fontsize=11, ha=ha, va='center', arrowprops=dict(arrowstyle='-', color='#888', lw=0.8))

fig = plt.figure(figsize=(18, 10.5))
# ---- left: the E post close up (the one with the tunnel), base slab under it
v = View(-40, 20)
ax = fig.add_axes([0.04, 0.03, 0.30, 0.84])
slab = prism([(-25, 80), (25, 80), (25, 110.05), (-25, 110.05)], lambda x, y, w: (x, y, w), -104, -98)
step = prism([(-25, 110.05), (25, 110.05), (25, 118), (-25, 118)], lambda x, y, w: (x, y, w), -104, -100)
draw(ax, v, [[(slab, '#dcdcdc', 1.0), (step, '#c8c8c8', 1.0)], post(True)])
lab(ax, v, (0, COL_R, 57), 'peg: plugs into the\ncolumn hole of the plate', 60, 0)
lab(ax, v, (12, 102, 20), 'post body\n24 x 14 x 153 mm', 60)
lab(ax, v, (12, 114, -94), 'lip: sits in the\nold wall step', 60, -5)
lab(ax, v, (-12, 101, -95.5), 'E post only: tunnel\nfor the motor wires', -10, 45, ha='center')
lab(ax, v, (-25, 90, -101), 'base', -35, -10, ha='right')
ax.set_title('One printed post (the E one, with the wire tunnel)', fontsize=14, pad=30)
# ---- right: all four on the base, plate lifted
v = View(-40, 26)
ax = fig.add_axes([0.33, 0.0, 0.67, 0.93])
S = 114.35
base = prism([(-S, -S), (S, -S), (S, S), (-S, S)], lambda x, y, w: (x, y, w), -104, -98)
posts = []
for deg, side in ((0, 'N'), (-90, 'E'), (180, 'S'), (90, 'W')):
    for faces, c, al in post(side == 'E'):
        posts.append((rot(faces, deg), c, al))
G, Lft = 109.8, 70
plate = prism([(-G, -G), (G, -G), (G, G), (-G, G)], lambda x, y, w: (x, y, w), 55 + Lft, 61.35 + Lft)
holes = []
for deg in (0, 90, 180, 270):
    holes.append((rot(prism([(-1.8, COL_R - 1.8), (1.8, COL_R - 1.8), (1.8, COL_R + 1.8), (-1.8, COL_R + 1.8)],
                             lambda x, y, w: (x, y, w), 61.36 + Lft, 61.4 + Lft), deg), '#222', 1.0))
draw(ax, v, [[(base, '#dcdcdc', 1.0)], posts, [(plate, '#f1dcae', 0.35)], holes])
for deg, side in ((0, 'N'), (-90, 'E'), (180, 'S'), (90, 'W')):
    q = rot([[(0, 135, 0)]], deg)[0][0]
    x, y = v.p(q); ax.text(x, y, side + ('\n(wire tunnel)' if side == 'E' else ''), fontsize=13, fontweight='bold', ha='center', va='center')
x, y = v.p((0, 0, 61.35 + Lft)); ax.text(x, y + 25, 'lower guide plate (lifted 70 mm here)\nlowers onto the post tops; each blue peg goes into a column hole (black)', fontsize=11, ha='center')
ax.set_title('All four printed posts at the mid-edges of the base', fontsize=14)
fig.savefig(sys.argv[1], dpi=110)
