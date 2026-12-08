"""Step-by-step assembly sheet: laser guide plates, laser cross posts (or printed posts), printed columns.
Usage: python3 assembly_steps_axon.py OUT.png. Heights from cad/WAVE_DESIGN.md (z stack, nominal ply)."""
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


G, S, TT = 109.8, 114.35, 2 * T
PRINTED = '--printed' in sys.argv     # draw the printed P19 posts instead of the laser posts
PROFILE = [(95.6, -98.0), (110.3, -98.0), (110.3, -99.9), (114.0, -99.9), (114.0, -88.0), (109.6, -88.0), (109.6, 55.0), (95.6, 55.0)]
TUNNEL = [(95.6, -93.0), (108.5, -93.0), (108.5, -98.0)] + PROFILE[1:]
PLA, PEGC = '#9cccf2', '#1f4fa0'

def ppost(e):
    m = lambda r, z, w: (w, r, z)
    parts = [(prism(TUNNEL, m, -12, 6), PLA), (prism(PROFILE, m, 6, 12), PLA)] if e else [(prism(PROFILE, m, -12, 12), PLA)]
    d = 2.2 / math.sqrt(2)
    parts.append((prism([(0, 101.6 - d), (d, 101.6), (0, 101.6 + d), (-d, 101.6)], lambda t, r, w: (t, r, w), 55, 57.5), PEGC))
    return parts
STEMS = [((c - 1.5) * 50, (1.5 - r) * 50) for r in range(4) for c in range(4)]
MIDS = [(0, 'N'), (-90, 'E'), (180, 'S'), (90, 'W')]
WOOD1, WOOD2, COL, PEG, GREY = '#f1dcae', '#e2c58e', '#f2a65a', '#1f4fa0', '#dcdcdc'

def sq(h, z0, z1):
    return prism([(-h, -h), (h, -h), (h, h), (-h, h)], lambda x, y, w: (x, y, w), z0, z1)

def oct_(cx, cy, r, z):
    pts = [(cx + r * math.cos(math.pi / 8 + i * math.pi / 4), cy + r * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    return [[(x, y, z) for x, y in pts]]

def layer(z0, col, holes=True):
    out = [[(sq(G, z0, z0 + T), col, 1.0)]]
    if holes:
        hs = [oct_(x, y, 6.25, z0 + T + 0.05) for x, y in STEMS]
        hs += [rot(oct_(0, 101.6, 1.6, z0 + T + 0.05), d) for d, _ in MIDS]
        out.append([(f, '#5a4426', 1.0) for f in hs])
    return out

def columns(z0, h):
    out = []
    for d, _ in MIDS:
        out.append((rot(prism([(-4, 101.6 - 2.3), (4, 101.6 - 2.3), (4, 101.6 + 2.3), (-4, 101.6 + 2.3)], lambda x, y, w: (x, y, w), z0, z0 + h), d), COL, 1.0))
        out.append((rot(prism(oct_(0, 101.6, 1.5, 0)[0][:8] and [(p[0], p[1]) for p in oct_(0, 101.6, 1.5, 0)[0]], lambda x, y, w: (x, y, w), z0 - 3, z0), d), PEG, 1.0))
    return out

def posts():
    out = []
    for d, sd in MIDS:
        for faces, c in (ppost(sd == 'E') if PRINTED else post(sd == 'E')):
            out.append((rot(faces, d), c, 1.0))
    return out

v = View(-40, 26)
fig, axs = plt.subplots(2, 3, figsize=(21, 14))
plt.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.02, wspace=0.02, hspace=0.12)
fig.suptitle('Wave Box: guide frame assembly with %s posts (motor, cams, shaft and pins left out)' % ('PRINTED' if PRINTED else 'LASER'), fontsize=17)

def room(ax, frac=0.62):
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    ax.set_ylim(y0 - frac * (y1 - y0), y1 + 0.04 * (y1 - y0))

def panel(ax, n, title, layers, note):
    draw(ax, v, layers); room(ax)
    ax.set_title('%d. %s' % (n, title), fontsize=14, fontweight='bold', loc='left')
    ax.text(0.02, 0.02, note, transform=ax.transAxes, fontsize=11.5, va='bottom', linespacing=1.4,
            bbox=dict(fc='white', ec='#bbb', boxstyle='round,pad=0.4'))

# 1 glue layers
panel(axs[0, 0], 1, 'Glue each plate: 2 layers into 1',
      layer(0, WOOD1) + layer(45, WOOD2),
      'L2 onto L1 with PVA (U2 onto U1 the same way).\nEngraved N marks on the same edge.\nPush a pin stem through 2 holes to line them up,\nthen clamp flat or weigh down until dry.')
# 2 build posts
ax = axs[0, 1]
if PRINTED:
    draw(ax, View(-40, 20), [[(f, c, 1.0) for f, c in ppost(True)]]); room(ax, 0.42)
    ax.set_title('2. The 4 printed posts (P19)', fontsize=14, fontweight='bold', loc='left')
    note2 = ('Print P19_base_posts.3mf: 3 plain posts + 1 E post.\nNothing to assemble: each post is one piece.\n'
             'Blue peg on top, lip at the foot on the OUTSIDE.\nThe E post has a tunnel at its foot for the motor wires.')
else:
    draw(ax, View(-72, 16), [[(f, c, 1.0) for f, c in post(False, (-45, 0, 175))]]); room(ax, 0.42)
    ax.set_title('2. Build 4 laser posts', fontsize=14, fontweight='bold', loc='left')
    note2 = ('Slide fin B (slot at the bottom) DOWN onto fin A\n(slot at the top) to make a "+".\nThen stand the "+" in its PAD.\n'
             'Match the letters: N A + N B + PAD N, and so on.\nE pieces have the wire notch.')
ax.text(0.02, 0.02, note2, transform=ax.transAxes, fontsize=11.5, va='bottom', linespacing=1.4, bbox=dict(fc='white', ec='#bbb', boxstyle='round,pad=0.4'))
# 3 posts on base
base = [[(sq(S, -104, -98), GREY, 1.0)]]
panel(axs[0, 2], 3, 'Stand the posts on the base',
      base + [posts()],
      ('One at the middle of each edge.\nLip faces OUT (toward the shell), in the old wall step.\nE post (tunnel) goes over the motor-wire groove.\n'
       'Dry fit with the plate first (step 4), then glue\nthe feet to the base with CA.\n\nLASER POSTS instead? Same 4 spots. Use one set, not both.')
       if PRINTED else
      ('One at the middle of each edge.\nFence and lip face OUT (toward the shell).\nLip sits in the old wall step.\nE post goes over the motor-wire groove.\nGlue each PAD to the base.\n\n'
       'PRINTED POSTS? They go in these SAME 4 spots\ninstead (peg on top, lip out). Use one set, not both.'))
# 4 lower plate
panel(axs[1, 0], 4, 'Lower plate onto the posts',
      base + [posts()] + layer(55, WOOD1),
      ('Double-D holes = lower plate. N edge to N.\nLower it so each blue post peg goes UP into\nthe small hole at the middle of each edge.\nIt should sit flat and not slide.') if PRINTED else
      'Double-D holes = lower plate. N edge to N.\nLower it straight down: the 4 fences hug its edges.\nIt should sit flat and not slide.')
# 5 lower columns
panel(axs[1, 1], 5, '3D-printed lower columns',
      base + [posts()] + layer(55, WOOD1) + [columns(55 + TT, 29)],
      'The 4 short orange printed columns stand on the\nlower plate, one at the middle of each edge.\nTheir pegs go DOWN into the 4 small holes at\nthe middle of each edge.')
# 6 upper plate + upper columns
panel(axs[1, 2], 6, 'Upper plate, then upper columns',
      base + [posts()] + layer(55, WOOD1) + [columns(55 + TT, 29)] + layer(90.35, WOOD2) + [columns(90.35 + TT, 28)],
      'Round holes = upper plate. Drop it onto the column\npegs (pin stems already through both plates).\nThen the 4 upper printed columns on top.\nThe lid sits on those, then the shell goes over.')
fig.savefig(sys.argv[1], dpi=100)
