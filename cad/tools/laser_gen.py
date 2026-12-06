#!/usr/bin/env python3
"""Wave Box laser sheets: 4-panel finger-jointed ply hood, the two-layer ply lid (top plate), and (Dec 5, DECISIONS 012)
the two-layer ply guide plates (sheets 4 and 5, one file per stem fit) with the stem-fit test strip (sheet 6).

Usage:  python3 laser_gen.py OUT_DIR [--kerf 0.15] [--t 3.0] [--sheet 609.6x304.8]
Needs text_outlines.json next to this script (Arial Bold outlines, made by fontgen.py with fontTools).
Plain Python 3, no packages.

Conventions (confirm with Jacobs staff):
  cut     = RGB 255,0,0 stroke, hairline 0.001 in (0.072 pt), no fill
  score   = RGB 0,0,255 stroke, hairline
  engrave = black fill (raster); text is already converted to outlines
Units mm. Kerf = full width of the burned line. Outlines grow by kerf/2, holes and slots shrink by kerf/2,
so every part comes out at its nominal size. Geometry matches the Fusion model (Ply_Shell, Ply_Top_Plate = the lid).
"""
import json, math, os, argparse

ap = argparse.ArgumentParser()
ap.add_argument('out')
ap.add_argument('--kerf', type=float, default=0.15)
ap.add_argument('--t', type=float, default=3.175, help='ply thickness (1/8 in = 3.175 nominal; measure with calipers and pass the real value)')
ap.add_argument('--sheet', default='609.6x304.8', help='page = stock sheet size in mm, width x height (default 24 x 12 in landscape)')
A = ap.parse_args()
OUT, K, T = A.out, A.kerf, A.t
SW, SH = (float(v) for v in A.sheet.split('x'))
TXT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'text_outlines.json')))
HAIR = 0.0254            # 0.001 in
# ---- model numbers (Fusion user parameters)
B = 228.6                # box_outer (printed walls)
GAP = 0.5                # ply_gap, hood to wall per side
W = B + 2 * GAP + 2 * T     # hood panel outer width (235.95 at 3.175): inner opening = box + 2 x ply_gap
LID_GAP = 0.4            # ply_lid_gap: hood top edge sits this far under the lid
H = 124.0 - LID_GAP + 104.0   # hood height 227.6: table (base bottom, z -104) to just under the lid (lid underside z 124)
NF = 9                   # finger segments per corner (25.3 mm each)
TAB_W, TAB_U = 20.0, 80.0          # 2 top tabs per wall, centred +-80 from the wall centre
TAB_H = LID_GAP + 2 * T            # tab rises from the shell top edge to flush with the lid top
TAB_CLEAR, LID_BAND = 1.0, 6.0     # lid slot clearance per side around a tab; ply outside the slot
LID = W + 2 * (TAB_CLEAR + LID_BAND)   # lid outline (249.95 at 3.175)
PORT = (31.0, 81.0, 35.0)   # E port slot: v1, v2 (box frame) and height above the table
HOOK_U, HOOK_W, HOOK_T, UNDERCUT = 50.0, 8.0, 1.6, 0.6
PITCH, WIN = 50.0, 47.0  # pin pitch; window = pin_w 44 + 2 x fit_skirt 1.5
COL_R, COL_HOLE = 101.6, 3.2
DOWEL_R, DOWEL_D = 106.0, 3.0
M = 10.0                 # sheet margin


# ---------------- geometry helpers
def area(poly):
    return sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly))) / 2


def clean(poly):
    poly = [p for i, p in enumerate(poly) if math.dist(p, poly[i - 1]) > 1e-9]
    out = []
    for i, p in enumerate(poly):
        a, c = poly[i - 1], poly[(i + 1) % len(poly)]
        if abs((p[0] - a[0]) * (c[1] - p[1]) - (p[1] - a[1]) * (c[0] - p[0])) > 1e-9:
            out.append(p)
    return out if area(out) > 0 else out[::-1]


def offset(poly, dist):
    """offset a polygon with straight edges outward by dist (mitred corners)"""
    poly = clean(poly); n = len(poly); out = []
    for i in range(n):
        p0, p1, p2 = poly[i - 1], poly[i], poly[(i + 1) % n]

        def nrm(a, b):
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
            return (dy / L, -dx / L)
        n1, n2 = nrm(p0, p1), nrm(p1, p2)
        s = dist / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((p1[0] + (n1[0] + n2[0]) * s, p1[1] + (n1[1] + n2[1]) * s))
    return out


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def circle(cx, cy, r, n=48):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def xf(poly, dx=0, dy=0, rot=0, mirror_w=None):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = [(x * c - y * s + dx, x * s + y * c + dy) for x, y in poly]
    if mirror_w is not None:
        out = [(mirror_w - x, y) for x, y in out][::-1]
    return out


# ---------------- text (outlines; baseline at y, cap height h)
def text(s, x, y, h, align='left'):
    loops = [[tuple(p) for p in l[:-1]] for l in TXT[s]]
    xs = [p[0] for l in loops for p in l]
    x0, x1 = min(xs), max(xs)
    sc = h / 10.0
    w = (x1 - x0) * sc
    ox = x - (w if align == 'right' else w / 2 if align == 'center' else 0)
    return [[(ox + (p[0] - x0) * sc, y + p[1] * sc) for p in l] for l in loops], w


# ---------------- parts (local coordinates)
def hood_panel(kind, port=False):
    """Outer-face view, x 0..W, y 0..H (height above the table). NS: corner tabs on even segments,
    EW: on odd segments, so N/S and E/W interlock. port=True adds the open-bottom E port slot."""
    seg = H / NF
    has = (lambda i: i % 2 == 0) if kind == 'NS' else (lambda i: i % 2 == 1)
    pts = [(0 if has(0) else T, 0)]
    if port:   # seen from outside the E face, +v (north) is to the right
        a, b_, h = PORT[0] + W / 2, PORT[1] + W / 2, PORT[2]
        pts += [(a, 0), (a, h), (b_, h), (b_, 0)]
    for i in range(NF):                       # right edge, upwards
        x = W if has(i) else W - T
        pts += [(x, i * seg), (x, (i + 1) * seg)]
    for cx in (W / 2 + TAB_U, W / 2 - TAB_U):  # top edge, right to left, 2 tabs through the lid
        pts += [(cx + TAB_W / 2, H), (cx + TAB_W / 2, H + TAB_H), (cx - TAB_W / 2, H + TAB_H), (cx - TAB_W / 2, H)]
    for i in reversed(range(NF)):             # left edge, downwards
        x = 0 if has(i) else T
        pts += [(x, (i + 1) * seg), (x, i * seg)]
    return clean(pts)


def top_layer(which):
    """The lid, plate frame, centre origin, +v = N. Both layers have the same outline (= the hood's outer face) and holes:
    16 windows, 4 column-peg holes (these locate the lid on the frame), 4 dowel holes, 4 closed clearance slots for the
    unused wall hooks, 8 loose slots for the shell's top tabs (1.0 per side). L1 = bottom layer, L2 = top layer."""
    h = LID / 2
    holes = []
    for r in range(4):
        for c in range(4):
            u, v = (c - 1.5) * PITCH, (1.5 - r) * PITCH
            holes.append(rect(u - WIN / 2, v - WIN / 2, u + WIN / 2, v + WIN / 2))
    v_in, v_out, hw = B / 2 - HOOK_T - UNDERCUT - 0.5, B / 2 + GAP, HOOK_W / 2 + 0.8
    for u0 in (-HOOK_U, HOOK_U):
        holes.append(rect(u0 - hw, v_in, u0 + hw, v_out))
        holes.append(rect(u0 - hw, -v_out, u0 + hw, -v_in))
    a, b_ = B / 2 + GAP - TAB_CLEAR, B / 2 + GAP + T + TAB_CLEAR
    for c in (-TAB_U, TAB_U):
        x0, x1 = c - TAB_W / 2 - TAB_CLEAR, c + TAB_W / 2 + TAB_CLEAR
        holes += [rect(x0, a, x1, b_), rect(x0, -b_, x1, -a), rect(a, x0, b_, x1), rect(-b_, x0, -a, x1)]
    circles = [(0, COL_R, COL_HOLE / 2), (0, -COL_R, COL_HOLE / 2), (COL_R, 0, COL_HOLE / 2), (-COL_R, 0, COL_HOLE / 2)]
    circles += [(sx * DOWEL_R, sy * DOWEL_R, DOWEL_D / 2) for sx in (1, -1) for sy in (1, -1)]
    return rect(-h, -h, h, h), holes, circles


# ---------------- sheet writer
class Sheet:
    def __init__(s, name, title):
        s.name, s.title = name, title
        s.inner, s.outer, s.scores, s.fills = [], [], [], []

    @property
    def cuts(s):   # cut order: holes, windows and slots first, part outlines last (parts stay put until the end)
        return s.inner + s.outer

    def outline(s, poly, k=None):
        s.outer.append(offset(poly, (K if k is None else k) / 2))

    def hole(s, poly, k=None):
        s.inner.append(offset(poly, -(K if k is None else k) / 2))

    def chole(s, cx, cy, r, k=None):
        s.inner.append(circle(cx, cy, r - (K if k is None else k) / 2))

    def txt(s, *a, mirror_w=None, **kw):
        loops, w = text(*a, **kw)
        if mirror_w is not None:
            loops = [xf(l, mirror_w=mirror_w) for l in loops]
        s.fills += loops
        return w

    def svg(s):
        f = lambda p: ' '.join('%s%.3f %.3f' % ('M' if i == 0 else 'L', x, SH - y) for i, (x, y) in enumerate(p))
        o = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<!-- Wave Box. %s. Page = stock sheet %.1f x %.1f mm. Red = cut, blue = score, black fill = raster engrave. Kerf %.2f mm compensated, ply %.3f mm. -->' % (s.title, SW, SH, K, T),
             '<svg xmlns="http://www.w3.org/2000/svg" width="%.2fmm" height="%.2fmm" viewBox="0 0 %.2f %.2f">' % (SW, SH, SW, SH),
             '<g id="engrave_raster_black" fill="#000000" stroke="none" fill-rule="evenodd">']
        if s.fills:
            o.append('<path d="%s"/>' % ' '.join(f(l) + ' Z' for l in s.fills))
        o.append('</g>')
        o.append('<g id="score_vector_blue" fill="none" stroke="#0000FF" stroke-width="%.4f">' % HAIR)
        o += ['<path d="%s"/>' % f(p) for p in s.scores]
        o.append('</g>')
        o.append('<g id="cut_vector_red" fill="none" stroke="#FF0000" stroke-width="%.4f">' % HAIR)
        o += ['<path d="%s Z"/>' % f(p) for p in s.cuts]
        o.append('</g></svg>')
        return '\n'.join(o)

    def pdf(s):
        k = 72 / 25.4
        seq = lambda p: ' '.join('%.3f %.3f %s' % (x * k, y * k, 'm' if i == 0 else 'l') for i, (x, y) in enumerate(p))
        c = []
        if s.fills:
            c.append('0 0 0 rg')
            c += [seq(l) + ' h' for l in s.fills]
            c.append("f*")
        c.append('0 0 1 RG %.4f w' % (HAIR * k))
        c += [seq(p) + ' S' for p in s.scores]
        c.append('1 0 0 RG %.4f w' % (HAIR * k))
        c += [seq(p) + ' h S' for p in s.cuts]
        stream = '\n'.join(c).encode()
        objs = [b'<< /Type /Catalog /Pages 2 0 R >>',
                b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
                ('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.3f %.3f] /Contents 4 0 R /Resources << >> >>' % (SW * k, SH * k)).encode(),
                b'<< /Length %d >>\nstream\n' % len(stream) + stream + b'\nendstream',
                ('<< /Title (Wave Box %s) /Creator (laser_gen.py) >>' % s.name).encode()]
        out = b'%PDF-1.4\n'
        offs = []
        for i, ob in enumerate(objs, 1):
            offs.append(len(out)); out += b'%d 0 obj\n' % i + ob + b'\nendobj\n'
        xref = len(out)
        out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1) + b''.join(b'%010d 00000 n \n' % o for o in offs)
        out += b'trailer\n<< /Size %d /Root 1 0 R /Info 5 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (len(objs) + 1, xref)
        return out

    def write(s):
        os.makedirs(OUT, exist_ok=True)
        pts = [p for g in (s.cuts, s.scores, s.fills) for l in g for p in l]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        assert min(xs) >= 0 and min(ys) >= 0 and max(xs) <= SW and max(ys) <= SH, (s.name, min(xs), min(ys), max(xs), max(ys))
        open(os.path.join(OUT, s.name + '.svg'), 'w').write(s.svg())
        b = s.pdf()
        open(os.path.join(OUT, s.name + '.pdf'), 'wb').write(b)
        open(os.path.join(OUT, s.name + '.ai'), 'wb').write(b)
        cutlen = sum(math.dist(p[i - 1], p[i]) for p in s.cuts for i in range(len(p)))
        return '%-40s cuts %3d  engrave loops %4d  extent x %.0f..%.0f y %.0f..%.0f mm  cut length %.2f m' % (
            s.name, len(s.cuts), len(s.fills), min(xs), max(xs), min(ys), max(ys), cutlen / 1000)


def arrow_up(sh, x, y, L=20, mirror_w=None):
    for p in ([(x, y), (x, y + L)], [(x - 4, y + L - 5), (x, y + L), (x + 4, y + L - 5)]):
        sh.scores.append(xf(p, mirror_w=mirror_w) if mirror_w is not None else p)


report = []
X2 = M + W + 8                     # second panel origin
# ---------------- sheet 1: hood N (back) + S (front), outer faces up
s1 = Sheet('sheet1_hood_N_S', 'Sheet 1: hood N (back) and S (front)')
s1b = Sheet('sheet1_hood_N_S_BACK_engrave_optional', 'Sheet 1 inside labels: optional, engrave only, board flipped left to right')
for ox, nm in ((M, 'N'), (X2, 'S')):
    s1.outline(xf(hood_panel('NS'), ox, M))
    cx = ox + W / 2
    if nm == 'N':
        s1.txt('Wave Box', cx, M + 40, 9.0, align='center')
        s1.txt('Cassius Palacio, TDF PhysComp, Dec 2026', cx, M + 30, 3.6, align='center')
    else:
        s1.txt('iNaturalist observations per minute', cx, M + 40, 5.0, align='center')
        s1.txt('slow < 100    okay 100 to 120    FAST > 120', cx, M + 30, 4.0, align='center')
    s1b.txt('N  BACK' if nm == 'N' else 'S  FRONT', cx, M + H - 40, 8.0, align='center', mirror_w=SW)
    s1b.txt('INSIDE', cx, M + H - 54, 6.0, align='center', mirror_w=SW)
    s1b.txt('this side up', cx, M + H - 66, 5.0, align='center', mirror_w=SW)
    arrow_up(s1b, cx, M + H - 100, 26, mirror_w=SW)
report += [s1.write(), s1b.write()]
# ---------------- sheet 2: hood E (port side) + W
s2 = Sheet('sheet2_hood_E_W', 'Sheet 2: hood E (port side) and W')
s2b = Sheet('sheet2_hood_E_W_BACK_engrave_optional', 'Sheet 2 inside labels: optional, engrave only, board flipped left to right')
for ox, nm in ((M, 'E'), (X2, 'W')):
    s2.outline(xf(hood_panel('EW', port=(nm == 'E')), ox, M))
    cx = ox + W / 2
    if nm == 'E':
        s2.txt('USB-C BOARD', ox + PORT[0] + W / 2 - 3, M + 12, 3.5, align='right')
        s2.txt('12V MOTOR', ox + PORT[1] + W / 2 + 3, M + 12, 3.5, align='left')
    s2b.txt('E  PORT SIDE' if nm == 'E' else 'W  LEFT', cx, M + H - 40, 8.0, align='center', mirror_w=SW)
    s2b.txt('INSIDE', cx, M + H - 54, 6.0, align='center', mirror_w=SW)
    s2b.txt('this side up', cx, M + H - 66, 5.0, align='center', mirror_w=SW)
    arrow_up(s2b, cx, M + H - 100, 26, mirror_w=SW)
report += [s2.write(), s2b.write()]
# ---------------- sheet 3: lid L1 + L2 (L2 turned 90 deg on the board so the two layers' grain crosses)
s3 = Sheet('sheet3_lid_L1_L2', 'Sheet 3: lid L1 (bottom layer) and L2 (top layer, turned 90 deg for cross grain)')
for i, which in enumerate(('L1', 'L2')):
    cx, cy = M + LID / 2 + i * (LID + 8), M + LID / 2
    rot = 0 if which == 'L1' else 90
    outline, holes, circles = top_layer(which)
    s3.outline(xf(outline, cx, cy, rot))
    for hl in holes:
        s3.hole(xf(hl, cx, cy, rot))
    for (u, v, r) in circles:
        (x, y), = xf([(u, v)], cx, cy, rot)
        s3.chole(x, y, r)
    if which == 'L1':        # glue face, hidden once laminated
        s3.txt('L1 BOTTOM LAYER', cx, cy + 104.2, 3.5, align='center')
        s3.txt('glue face up, N edge at top', cx, cy - 108, 3.0, align='center')
        s3.txt('N', cx, cy + 108.5, 3.0, align='center')
    else:                    # visible top face: subtle cam-line numbers (k = row + column) and N
        lab = [('k%d' % c, (c - 1.5) * PITCH, 102.0) for c in range(4)]
        lab += [('k%d' % (3 + r), 104.0, (1.5 - r) * PITCH - 1.25) for r in range(1, 4)]
        lab += [('N', -12.0, 106.0)]
        for s_, u, v in lab:
            loops, w = text(s_, u, v, 2.5, align='center')
            s3.fills += [xf(l, cx, cy, rot) for l in loops]
report.append(s3.write())
# ---------------- sheet 0: test strip, placed in the free end of sheet 1 so it uses the same board
s0 = Sheet('sheet0_TEST_STRIP_cut_first', 'Test strip: kerf finger joints, thickness slots, lid peg and dowel holes (on the sheet-1 board)')
X0 = M + 2 * W + 8 + 8   # free end of the sheet-1 board, right of the shell N and S walls
s0.txt('TEST STRIP: cut this first', X0, SH - M - 4, 3.0)
y = SH - M - 14
for kv in (0.10, 0.15, 0.20):    # finger pair: A has tabs on segments 0 and 2, B on segment 1; push together at 90 deg
    seg = 10.0
    for j, tabs in enumerate(((0, 2), (1,))):
        pts = [(0, 0), (30, 0), (30, 22)]
        for i in reversed(range(3)):
            top = 22 + (T if i in tabs else 0)
            pts += [((i + 1) * seg, top), (i * seg, top)]
        pts += [(0, 22)]
        s0.outline(xf(pts, X0 + j * 33, y - 22 - T), kv)
    s0.txt('k %.2f' % kv, X0 + 66, y - 14, 3.0)
    y -= 34
y -= 4
for j, tt in enumerate((2.9, 3.0, 3.1, 3.2)):   # thickness slots: the one your ply slides into snugly = its thickness
    ox = X0 + j * 23
    s0.outline([(ox, y - 30), (ox + 20, y - 30), (ox + 20, y), (ox + 10 + tt / 2, y), (ox + 10 + tt / 2, y - 14),
                (ox + 10 - tt / 2, y - 14), (ox + 10 - tt / 2, y), (ox, y)])
    s0.txt('T %.1f' % tt, ox + 10, y - 26, 2.8, align='center')
y -= 40
for j, kv in enumerate((0.10, 0.15, 0.20)):  # D3.0 dowel hole + D3.2 lid hole for the column pegs, at each kerf
    ox = X0 + j * 29
    s0.outline(rect(ox, y - 26, ox + 26, y), kv)
    s0.chole(ox + 7, y - 9, DOWEL_D / 2, kv)
    s0.chole(ox + 19, y - 9, COL_HOLE / 2, kv)
    s0.txt('k %.2f' % kv, ox + 13, y - 23, 3.0, align='center')
    s0.txt('D3.0', ox + 7, y - 16, 2.2, align='center')
    s0.txt('D3.2', ox + 19, y - 16, 2.2, align='center')
report.append(s0.write())


# ---------------- guide plates (DECISIONS 012): 2-layer ply laminates that replace the printed guide plates
# Plate frame: centre origin, +v = N, +u = E (same as the lid). 219.6 square, 16 stem holes on the 50 pitch, 4 column holes
# D3.2 at r 101.6 mid-edge. Lower plate: double-D holes (flats facing E and W, as on the printed P09 plate: flats at
# u = +-(stem_d/2 - dflat_depth + fit)). Upper plate: round holes. One stem fit per file (picked from sheet 6).
GP = 219.6                    # guide plate outline (Guide_Plate_Lower / _Upper)
STEM_D, DFLAT = 12.0, 1.0     # stem_d, dflat_depth (WAVE_DESIGN)
FITS = (0.15, 0.25, 0.35)     # stem clearance per side tried on the test strip; the printed plates used fit_pin 0.4


def stem_hole(cx, cy, fit, dd, k=None, n=96):
    """round (dd False) or double-D (dd True) stem hole, kerf-compensated: every edge moves in by kerf/2"""
    kk = (K if k is None else k) / 2
    R = STEM_D / 2 + fit - kk
    if not dd:
        return circle(cx, cy, R, n)
    xf_ = STEM_D / 2 - DFLAT + fit - kk          # flat distance from the centre
    a0 = math.acos(xf_ / R)
    pts = []
    for side in (0, 1):                          # arc on +y between the flats, then arc on -y
        a_start = a0 + side * math.pi
        a_end = math.pi - a0 + side * math.pi
        m = max(8, int(n * (a_end - a_start) / (2 * math.pi)))
        pts += [(cx + R * math.cos(a_start + (a_end - a_start) * i / m), cy + R * math.sin(a_start + (a_end - a_start) * i / m)) for i in range(m + 1)]
    return pts


def guide_layer(sh, cx, cy, rot, dd, fit, label, fit_label):
    sh.outline(xf(rect(-GP / 2, -GP / 2, GP / 2, GP / 2), cx, cy, rot))
    for r in range(4):
        for c in range(4):
            u, v = (c - 1.5) * PITCH, (1.5 - r) * PITCH
            sh.inner.append(xf(stem_hole(u, v, fit, dd), cx, cy, rot))
    for (u, v) in ((0, COL_R), (0, -COL_R), (COL_R, 0), (-COL_R, 0)):
        (x, y), = xf([(u, v)], cx, cy, rot)
        sh.chole(x, y, COL_HOLE / 2)
    for s_, u, v, h in ((label, -50.0, -101.0, 4.0), (fit_label, 55.0, -101.0, 3.5), ('N', 0.0, 86.0, 6.0)):
        loops, w = text(s_, u, v, h, align='center')
        sh.fills += [xf(l, cx, cy, rot) for l in loops]


PW = GP + K + 8               # pitch of the two layers on the board
for fit in FITS:
    # ---------------- sheet 4: lower guide plate L1 + L2 (double-D), L2 turned 90 deg for cross grain
    s4 = Sheet('sheet4_guide_lower_L1_L2_D%.2f' % fit, 'Sheet 4: lower guide plate L1 and L2, double-D stem holes, fit %.2f per side' % fit)
    for i, lab in enumerate(('LOWER GUIDE  L1', 'LOWER GUIDE  L2')):
        guide_layer(s4, M + GP / 2 + i * PW, M + GP / 2, 90 * i, True, fit, lab, 'D %.2f' % fit)
    report.append(s4.write())
    # ---------------- sheet 5: upper guide plate U1 + U2 (round)
    s5 = Sheet('sheet5_guide_upper_U1_U2_R%.2f' % fit, 'Sheet 5: upper guide plate U1 and U2, round stem holes, fit %.2f per side' % fit)
    for i, lab in enumerate(('UPPER GUIDE  U1', 'UPPER GUIDE  U2')):
        guide_layer(s5, M + GP / 2 + i * PW, M + GP / 2, 90 * i, False, fit, lab, 'R %.2f' % fit)
    report.append(s5.write())

# ---------------- sheet 6: stem-fit test strip, in the free end of the sheet-4 board (cut it first, like sheet 0)
s6 = Sheet('sheet6_STEM_TEST_cut_first', 'Stem-fit test strip: round and double-D stem holes at 3 clearances, column holes D3.2 and D3.4 (on the sheet-4 board)')
X6 = M + 2 * PW + 4           # right of the two lower-plate layers
SW6, SH6 = 84.0, 74.0
y6 = SH - M - SH6
s6.outline(rect(X6, y6, X6 + SW6, y6 + SH6))
s6.txt('STEM TEST: cut first', X6 + SW6 / 2, y6 + SH6 - 7, 3.0, align='center')
for j, fit in enumerate(FITS):
    hx = X6 + 14 + j * 28
    s6.inner.append(stem_hole(hx, y6 + 47, fit, False))
    s6.txt('R %.2f' % fit, hx, y6 + 37, 2.6, align='center')
    s6.inner.append(stem_hole(hx, y6 + 25, fit, True))
    s6.txt('D %.2f' % fit, hx, y6 + 15, 2.6, align='center')
for j, dh in enumerate((3.2, 3.4)):
    hx = X6 + 14 + j * 28
    s6.chole(hx, y6 + 6.5, dh / 2)
    s6.txt('col %.1f' % dh, hx + 10, y6 + 5.5, 2.4, align='center')
report.append(s6.write())
# ---------------- sheet 7: laser cross posts (DECISIONS 012 addendum), cut into the spare ply of the CUT_2 board
# Backup to the printed P19 posts. Each post = fin A (radial) + fin B (tangential) slotted into a "+", standing in a
# glued foot pad. Post frame: r out from the box centre, t along the edge, z up (base top -98, lower plate underside 55).
SLOT = 3.6                    # cross-slot width before kerf (ply 3.175)
ZMID = -21.5                  # fin A slot (from the top) and fin B slot (from the bottom) meet here
RS = 102.6                    # fin B sits at this radius


def fin_a(e):
    """(r, z): body r 95.6..110.1 up to z 55, fence r 110.1..113.1 up to 61.0 (hugs the plate edge at r 109.8),
    lip r 110.3..113.1 down to -99.9 in the old wall step. e = E post: 5 high wire notch r 95.6..108.5."""
    a, b = RS - SLOT / 2, RS + SLOT / 2
    foot = [(95.6, -93.0), (108.5, -93.0), (108.5, -98.0)] if e else [(95.6, -98.0)]
    return foot + [(110.3, -98.0), (110.3, -99.9), (113.1, -99.9), (113.1, 61.0), (110.1, 61.0), (110.1, 55.0),
                   (b, 55.0), (b, ZMID), (a, ZMID), (a, 55.0), (95.6, 55.0)]


def fin_b(e):
    """(t, z): t -12..12, z -98..55, slot from the bottom at t 0. e = E post: notch t -12..8, 5 high (over the groove)."""
    h = SLOT / 2
    if e:
        return [(-12.0, -93.0), (-h, -93.0), (-h, ZMID), (h, ZMID), (h, -93.0), (8.0, -93.0), (8.0, -98.0),
                (12.0, -98.0), (12.0, 55.0), (-12.0, 55.0)]
    return [(-12.0, -98.0), (-h, -98.0), (-h, ZMID), (h, ZMID), (h, -98.0), (12.0, -98.0), (12.0, 55.0), (-12.0, 55.0)]


def pad(e):
    """(r, t): r 88..110, t -15..15, open "+" slot for the fins. e = E pad: open cut-out r 95..110, t -12..8 over the groove."""
    a, b, h, w = RS - SLOT / 2, RS + SLOT / 2, SLOT / 2, 12.0 + 0.3
    if e:
        return [(88, -15), (110, -15), (110, -12), (95, -12), (95, 8), (a, 8), (a, w), (b, w), (b, 8), (110, 8), (110, 15), (88, 15)]
    return [(88, -15), (110, -15), (110, -h), (b, -h), (b, -w), (a, -w), (a, -h), (95.3, -h), (95.3, h), (a, h), (a, w),
            (b, w), (b, h), (110, h), (110, 15), (88, 15)]


def arrow(sh, x, y, L, rot):
    for p in ([(0, 0), (L, 0)], [(L - 4, -3), (L, 0), (L - 4, 3)]):
        sh.scores.append(xf(p, x, y, rot))


s7 = Sheet('sheet7_laser_posts', 'Sheet 7: laser cross posts (fin A, fin B, foot pad x 4), in the spare ply of the CUT_2 board')
SIDES = 'NSEW'
boxes = []
for i, sd in enumerate(SIDES):          # fin A upright in the right block, z up the page
    x0, y0 = 466.0 + i * 21.0, 12.0
    s7.outline(xf(fin_a(sd == 'E'), x0 - 95.6, y0 + 99.9))
    boxes.append((x0, y0, x0 + 17.5, y0 + 160.9))
    s7.txt(sd + ' A', x0 + 102.85 - 95.6, y0 + 99.9 - 60.0, 3.5, align='center')
    s7.txt('UP', x0 + 102.85 - 95.6, y0 + 99.9 - 80.0, 3.0, align='center')
    arrow(s7, x0 + 102.85 - 95.6, y0 + 99.9 - 52.0, 18.0, 90)
for i, sd in enumerate(SIDES):          # fin B flat in the bottom strip, z along +x
    x0, yc = 12.0 + (i % 2) * 158.0, 250.0 + (i // 2) * 27.0
    s7.outline(xf(fin_b(sd == 'E'), x0 + 98.0, yc, -90))
    boxes.append((x0, yc - 12, x0 + 153.0, yc + 12))
    s7.txt(sd + ' B', x0 + 98.0 - 4.0, yc - 1.75, 3.5, align='center')    # above the slot top (z -21.5)
    s7.txt('UP', x0 + 98.0 + 12.0, yc - 1.5, 3.0, align='center')
    arrow(s7, x0 + 98.0 + 20.0, yc, 20.0, 0)
for j, sd in enumerate(SIDES):          # pads stacked right of the fins, r up the page
    xc, y0 = 567.0, 12.0 + j * 25.0
    s7.outline(xf(pad(sd == 'E'), xc, y0 - 88.0, 90))   # (r, t) -> (-t, r): pad turned so the r 88 strip is at the bottom
    boxes.append((xc - 15, y0, xc + 15, y0 + 22))
    s7.txt('PAD ' + sd, xc, y0 + 2.3, 3.0, align='center')
# layout checks: 3 mm between parts, clear of the CUT_2 guide layers (x <= M + PW + GP, y <= M + GP) by 5 mm, 5 mm to the edge
g = K + 0.01
for i, a in enumerate(boxes):
    assert a[0] >= 5 and a[1] >= 5 and a[2] <= SW - 5 and a[3] <= SH - 5, a
    assert not (a[0] < M + PW + GP + 5 and a[1] < M + GP + 5), ('overlaps CUT_2', a)
    for b in boxes[i + 1:]:
        assert a[2] + 3 - g <= b[0] or b[2] + 3 - g <= a[0] or a[3] + 3 - g <= b[1] or b[3] + 3 - g <= a[1], (a, b)
report.append(s7.write())
print('kerf %.2f  ply %.3f  sheet %.1f x %.1f' % (K, T, SW, SH))
for r in report:
    print(r)
