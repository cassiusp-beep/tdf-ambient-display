import sys, os, struct, zipfile, math
sys.path.insert(0, os.path.dirname(__file__))
from stlio import read_stl, bbox

SRC = sys.argv[1]            # cad/print
OUT = os.path.join(SRC, "3_plates")
BED, MARGIN, GAP = 256.0, 3.0, 5.0
USE = BED - 2 * MARGIN

# (plate name, purpose, [(file, copies)]) in print order
PLATES = [
 ("P01_coupon",            "Print first. Fit tests (measure on Dec 2).", [("1_coupon/coupon_1_x1.stl",1)]),
 ("P02_pins_all_blocks",   "L3 test: all 16 pins (cap down, peg up, 4 walls, Z-seam rear) + 2 bearing blocks, motor mount, mesh gauge, 6 ply laminate dowels (3 walls).", [("2_box/pin_x16.stl",16),("2_box/bearing_block_x2.stl",2),("2_box/motor_mount_x1.stl",1),("2_box/mesh_gauge_x1.stl",1),("2_box/ply_dowel_x6.stl",6)]),
 ("P03_stack",             "L3 test: cams 0-6, 60T gear, 30T pinion, end spacers, end caps (4 walls, 40% infill).", [("2_box/cam_0_x1.stl",1),("2_box/cam_1_x1.stl",1),("2_box/cam_2_x1.stl",1),("2_box/cam_3_x1.stl",1),("2_box/cam_4_x1.stl",1),("2_box/cam_5_x1.stl",1),("2_box/cam_6_x1.stl",1),("2_box/gear_shaft_60T_x1.stl",1),("2_box/gear_pinion_30T_x1.stl",1),("2_box/spacer_end_x2.stl",2),("2_box/end_cap_x2.stl",2)]),
 ("P04_bars_columns_tray", "L3 test: all 7 bars, 8 plate columns, breadboard tray.", [("2_box/bar_3_x1.stl",1),("2_box/bar_2_and_4_x2.stl",2),("2_box/bar_1_and_5_x2.stl",2),("2_box/bar_0_and_6_stub_x2.stl",2),("2_box/plate_column_lower_x4.stl",4),("2_box/plate_column_upper_x4.stl",4),("2_box/breadboard_tray_x1.stl",1)]),
 ("P06_box_base",          "L3 test: base, right side up. 0.28 mm.", [("2_box/box_base_x1.stl",1)]),
 ("P07_wall_NS_1",         "L3 test: N/S wall with top-plate hooks. 0.28 mm.", [("2_box/box_wall_n_s_x2.stl",1)]),
 ("P08_wall_NS_2",         "L3 test: second N/S wall. 0.28 mm.", [("2_box/box_wall_n_s_x2.stl",1)]),
 ("P09_guide_lower",       "L3 test: lower guide plate with D-holes. 0.2 mm.", [("2_box/guide_plate_lower_D_holes_x1.stl",1)]),
 ("P10_guide_upper",       "L3 test: upper guide plate. 0.2 mm.", [("2_box/guide_plate_upper_x1.stl",1)]),
 ("P13_wall_E_port",       "Full box: E wall with USB-C / 12 V port and vents. 0.28 mm.", [("2_box/box_wall_e_port_x1.stl",1)]),
 ("P14_wall_W",            "Full box: W wall. 0.28 mm.", [("2_box/box_wall_w_x1.stl",1)]),
 ("P19_base_posts",        "DECISIONS 012: 4 base posts (N, S, W + E with wire tunnel), lying on the side. 0.28 mm.", [("2_box/base_post_x3.stl",3),("2_box/base_post_E_x1.stl",1)]),
]
# Optional printed alternative to the laser-cut ply (DECISIONS 011); not in the active list, build with --optional
OPTIONAL = [
 ("P11_top_plate",         "OPTIONAL printed top plate. 0.28 mm.", [("2_box/top_plate_x1.stl",1)]),
 ("P15_shell_NS_1",        "OPTIONAL printed shell: N/S panel, show face down. 0.28 mm, 100%.", [("2_box/shell_n_s_x2.stl",1)]),
 ("P16_shell_NS_2",        "OPTIONAL printed shell: second N/S panel.", [("2_box/shell_n_s_x2.stl",1)]),
 ("P17_shell_E_port",      "OPTIONAL printed shell: E panel with port and labels.", [("2_box/shell_e_port_x1.stl",1)]),
 ("P18_shell_W",           "OPTIONAL printed shell: W panel.", [("2_box/shell_w_x1.stl",1)]),
]
# Hand layouts (x, y, rotated 90) in the order the pieces are listed, used where the packer's heuristic fails
P = 42.6 + GAP
MANUAL = {"P02_pins_all_blocks":
    [(c * P, r * P, False) for r in range(4) for c in range(4)]                  # 4 x 4 pins, 185.4 square
    + [(190.4, 0, True), (0, 194.1, False)]                                      # bearing blocks
    + [(190.4, 128.3, True)]                                                     # motor mount (50 x 60.8)
    + [(128.3, 194.1, False)]                                                    # mesh gauge (58.4 x 37)
    + [(195.0 + 8.0 * (k % 3), 200.0 + 8.0 * (k // 3), False) for k in range(6)]}   # ply dowels
if "--optional" in sys.argv:
    PLATES = OPTIONAL
    OUT = os.path.join(OUT, "optional_printed_alternative")

cache = {}
def part(f):
    if f not in cache:
        t = read_stl(os.path.join(SRC, f)); b = bbox(t)
        t = [tuple((p[0]-b[0], p[1]-b[1], p[2]-b[2]) for p in tri) for tri in t]
        cache[f] = (t, b[3]-b[0], b[4]-b[1], b[5]-b[2])
    return cache[f]

def rot90(tris, w):  # rotate about Z by 90 deg, keep in +quadrant: (x,y)->(h - y... ) use (x,y)->(-y,x) then shift by w? (new x = -y + h)
    return [tuple((-p[1], p[0], p[2]) for p in tri) for tri in tris]

class MaxRects:
    def __init__(s, W, H): s.free = [(0, 0, W, H)]
    def insert(s, w, h):
        best = None
        for (fx, fy, fw, fh) in s.free:
            for (rw, rh, r) in ((w, h, False), (h, w, True)):
                if rw <= fw + 1e-6 and rh <= fh + 1e-6:
                    score = (min(fw - rw, fh - rh), max(fw - rw, fh - rh))
                    if best is None or score < best[0]: best = (score, fx, fy, rw, rh, r)
        if not best: return None
        _, x, y, rw, rh, r = best
        new = []
        for (fx, fy, fw, fh) in s.free:
            if x >= fx + fw or x + rw <= fx or y >= fy + fh or y + rh <= fy:
                new.append((fx, fy, fw, fh)); continue
            if x > fx: new.append((fx, fy, x - fx, fh))
            if x + rw < fx + fw: new.append((x + rw, fy, fx + fw - x - rw, fh))
            if y > fy: new.append((fx, fy, fw, y - fy))
            if y + rh < fy + fh: new.append((fx, y + rh, fw, fy + fh - y - rh))
        s.free = [a for a in new if not any(a != b and a[0] >= b[0] and a[1] >= b[1] and a[0]+a[2] <= b[0]+b[2] and a[1]+a[3] <= b[1]+b[3] for b in new)]
        return x, y, r

def write_stl(path, objs):
    tris = [t for o in objs for t in o["tris"]]
    with open(path, "wb") as f:
        f.write(b"wave box plate".ljust(80, b" ")); f.write(struct.pack("<I", len(tris)))
        for t in tris:
            f.write(struct.pack("<3f", 0, 0, 0))
            for p in t: f.write(struct.pack("<3f", *p))
            f.write(b"\0\0")

def write_3mf(path, objs):
    res, items = [], []
    for i, o in enumerate(objs, 1):
        idx, verts, tri_idx = {}, [], []
        for t in o["tris"]:
            ids = []
            for p in t:
                k = (round(p[0], 4), round(p[1], 4), round(p[2], 4))
                if k not in idx: idx[k] = len(verts); verts.append(k)
                ids.append(idx[k])
            if len(set(ids)) == 3: tri_idx.append(ids)
        v = "".join(f'<vertex x="{a:.4f}" y="{b:.4f}" z="{c:.4f}"/>' for a, b, c in verts)
        tr = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in tri_idx)
        res.append(f'<object id="{i}" name="{o["name"]}" type="model"><mesh><vertices>{v}</vertices><triangles>{tr}</triangles></mesh></object>')
        items.append(f'<item objectid="{i}"/>')
    model = ('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'
             + "".join(res) + "</resources><build>" + "".join(items) + "</build></model>")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model", model)

def write_svg(path, title, rects):
    s = 2.0; W = BED * s
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+20}" height="{W+50}" font-family="Helvetica" font-size="11">',
           f'<text x="10" y="18" font-size="14">{title} (256 x 256 bed, top view)</text>',
           f'<rect x="10" y="30" width="{W}" height="{W}" fill="#f4f4f4" stroke="#333"/>']
    for (x, y, w, h, name) in rects:
        X, Y = 10 + x * s, 30 + (BED - y - h) * s
        out.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{w*s:.1f}" height="{h*s:.1f}" fill="#9fc5e8" stroke="#1c4587"/>')
        out.append(f'<text x="{X+3:.1f}" y="{Y+13:.1f}">{name}</text>')
    out.append("</svg>"); open(path, "w").write("\n".join(out))

if "--only" in sys.argv:   # rebuild just one plate, keep the others and the summary as they are
    ONLY = sys.argv[sys.argv.index("--only") + 1]
    PLATES = [p for p in PLATES + OPTIONAL if p[0] == ONLY]
os.makedirs(OUT, exist_ok=True)
summary = []
for name, purpose, items in PLATES:
    pieces = []
    for f, n in items:
        t, w, h, z = part(f)
        if z > BED: raise SystemExit(f"{f} too tall: {z}")
        base = os.path.basename(f).rsplit("_x", 1)[0]
        for k in range(n): pieces.append((f, base + (f"_{k+1}" if n > 1 else ""), w, h, z))
    single = len(pieces) == 1
    if name in MANUAL:
        placed = [(f, nm, x, y, rot, w, h, z) for (f, nm, w, h, z), (x, y, rot) in zip(pieces, MANUAL[name])]
        assert len(placed) == len(pieces)
        maxx = max(p[2] + (p[6] if p[4] else p[5]) for p in placed); maxy = max(p[3] + (p[5] if p[4] else p[6]) for p in placed)
        assert maxx <= USE + 0.01 and maxy <= USE + 0.01, (name, maxx, maxy)
    else:
        placed = None
    pieces.sort(key=lambda p: -(max(p[2], p[3]) * 1000 + p[2] * p[3]))
    W = H = (BED if single else USE + GAP)   # GAP padding trick: pad each piece by GAP
    mr = MaxRects(W, H)
    for f, nm, w, h, z in ([] if placed else pieces):
        pw, ph = (w, h) if single else (w + GAP, h + GAP)
        r = mr.insert(pw, ph)
        if r is None: raise SystemExit(f"{name}: {nm} ({w:.1f} x {h:.1f}) does not fit")
        x, y, rot = r; placed = placed or []; placed.append((f, nm, x, y, rot, w, h, z))
    # centre the layout on the bed
    maxx = max(p[2] + (p[6] if p[4] else p[5]) for p in placed); maxy = max(p[3] + (p[5] if p[4] else p[6]) for p in placed)
    ox, oy = (BED - maxx) / 2, (BED - maxy) / 2
    objs, rects, zmax = [], [], 0
    for f, nm, x, y, rot, w, h, z in placed:
        t = part(f)[0]
        if rot:
            t = [tuple((-p[1] + h, p[0], p[2]) for p in tri) for tri in t]; ww, hh = h, w
        else: ww, hh = w, h
        t = [tuple((p[0] + x + ox, p[1] + y + oy, p[2]) for p in tri) for tri in t]
        b = bbox(t)
        assert b[0] >= -0.01 and b[1] >= -0.01 and b[3] <= BED + 0.01 and b[4] <= BED + 0.01, (name, nm, b)
        objs.append({"name": nm, "tris": t}); rects.append((x + ox, y + oy, ww, hh, nm)); zmax = max(zmax, z)
    # overlap check (with gap) between placed footprints
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            a, c = rects[i], rects[j]
            if not (a[0] + a[2] + GAP - 0.01 <= c[0] or c[0] + c[2] + GAP - 0.01 <= a[0] or a[1] + a[3] + GAP - 0.01 <= c[1] or c[1] + c[3] + GAP - 0.01 <= a[1]):
                raise SystemExit(f"{name}: overlap {a[4]} / {c[4]}")
    write_stl(os.path.join(OUT, name + ".stl"), objs)
    write_3mf(os.path.join(OUT, name + ".3mf"), objs)
    write_svg(os.path.join(OUT, name + "_layout.svg"), name, rects)
    summary.append((name, purpose, len(objs), maxx, maxy, zmax, ", ".join(sorted({o["name"].rsplit("_",1)[0] if o["name"][-1].isdigit() and "_" in o["name"] else o["name"] for o in objs}))))
for s in summary: print(f"{s[0]:18s} parts={s[2]:2d} footprint={s[3]:6.1f}x{s[4]:6.1f} height={s[5]:6.1f} | {s[6]}")
import json
if "--only" in sys.argv:
    old = json.load(open(os.path.join(OUT, "_summary.json")))
    summary = [o for o in old if o[0] != ONLY] + [list(x) for x in summary]
json.dump(summary, open(os.path.join(OUT, "_summary.json"), "w"))
