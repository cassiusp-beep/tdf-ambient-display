# Wave Box exterior render scene for Rhino 8 (IronPython, run through the rhinomcp socket).
# Exterior only: ply shell with finger joints, two-layer ply lid, 16 gradient pins in the diagonal wave.
# Dimensions are the designed values in cad/WAVE_DESIGN.md (shell 235.95 sq x 227.6, lid 249.95 sq x 6.35,
# caps 42.6 sq x 35 on a 50 pitch, pin tops 4 to 29 above the lid, cam_ecc 12.5, phase_step 360/7).
# z = 0 is the table. Textures come from render_textures.py (cad/rhino/tex).
# Set THETA (camshaft angle, deg) and MODE before running: MODE 'all' builds everything, 'pins' rebuilds only the pins.
import json, math, os
import Rhino, System, scriptcontext as sc
from Rhino.Geometry import Point3d, Vector3d, Plane, Interval, Box, Brep, BoundingBox
from System.Drawing import Color

TEX = r'__TEX__'
THETA = __THETA__
MODE = '__MODE__'
doc = sc.doc
O, T, H = 235.95 / 2, 3.175, 227.6          # shell outer half-width, ply, wall height
SEG = 25.3                                  # finger segment height (9 per corner)
LID, LID_T, LID_Z = 249.95, 6.35, 228.7     # lid square, laminate, underside above the table
WIN, PITCH = 47.0, 50.0
CAP, CAP_H = 42.6, 35.0
TOP_MID, AMP = 251.5, 12.5                  # pin top centre and amplitude above the table (135..160 frame + 104)
TAB_W, TAB_U = 20.0, 80.0
SKIN = 0.06
GAP = 0.04                                  # skins float this far off the core: no coplanar faces

def layer(name, col):
    i = doc.Layers.FindByFullPath(name, -1)
    if i < 0:
        L = Rhino.DocObjects.Layer(); L.Name = name; L.Color = col; i = doc.Layers.Add(L)
    return i

def hexcol(h): return Color.FromArgb(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))

_mats = {}
def pbr(name, rgb, rough, tex=None, bump=None, sheen=0.0, clearcoat=0.0):
    if name in _mats: return _mats[name]
    for ex in doc.RenderMaterials:
        if ex.Name == name: _mats[name] = ex; return ex
    m = Rhino.DocObjects.Material(); m.Name = name
    m.ToPhysicallyBased()
    p = m.PhysicallyBased
    p.BaseColor = Rhino.Display.Color4f(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0, 1.0)
    p.Roughness = rough; p.Metallic = 0.0
    if sheen: p.Sheen = sheen
    if clearcoat: p.Clearcoat = clearcoat; p.ClearcoatRoughness = 0.3
    if tex:
        t = Rhino.DocObjects.Texture(); t.FileName = os.path.join(TEX, tex)
        p.SetTexture(t, Rhino.DocObjects.TextureType.PBR_BaseColor)
    if bump:
        t = Rhino.DocObjects.Texture(); t.FileName = os.path.join(TEX, bump)
        p.SetTexture(t, Rhino.DocObjects.TextureType.Bump)
    rm = Rhino.Render.RenderMaterial.FromMaterial(m, doc)
    rm.Name = name
    doc.RenderMaterials.Add(rm)
    for ex in doc.RenderMaterials:
        if ex.Name == name: rm = ex
    _mats[name] = rm
    return rm

def add(brep, lay, rm, mapping=None):
    a = Rhino.DocObjects.ObjectAttributes(); a.LayerIndex = lay
    g = doc.Objects.AddBrep(brep, a)
    o = doc.Objects.FindId(g); o.RenderMaterial = rm; o.CommitChanges()
    if mapping is not None:
        doc.Objects.ModifyTextureMapping(g, 1, mapping)
    return g

def box(x0, x1, y0, y1, z0, z1):
    return Box(Plane.WorldXY, Interval(min(x0, x1), max(x0, x1)), Interval(min(y0, y1), max(y0, y1)), Interval(min(z0, z1), max(z0, z1))).ToBrep()

def planemap(origin, xaxis, w, h):
    pl = Plane(origin, xaxis, Vector3d(0, 0, 1)) if xaxis.Z == 0 and abs(xaxis.X) + abs(xaxis.Y) > 0 and origin is not None else None
    return Rhino.Render.TextureMapping.CreatePlaneMapping(pl, Interval(0, w), Interval(0, h), Interval(-1, 1))

def clear(layers):
    for nm in layers:
        i = doc.Layers.FindByFullPath(nm, -1)
        if i >= 0:
            for o in doc.Objects.FindByLayer(doc.Layers[i]) or []:
                doc.Objects.Delete(o, True)

layers = json.load(open(os.path.join(TEX, 'pin_layers.json')))
L_SHELL = layer('Shell', Color.Tan); L_LID = layer('Lid', Color.Wheat); L_PINS = layer('Pins', Color.MediumSeaGreen); L_IN = layer('Interior', Color.DimGray)

def build_box():
    global edge
    edge = pbr('ply_laser_edge', (255, 255, 255), 0.88, tex='edge_char_v13.png')
    face = {}
    for nm in 'NSEW':
        face[nm] = pbr('ply_face_' + nm, (255, 255, 255), 0.72, tex='shell_%s_v13.png' % nm)
    # wall bodies (dark cut core) and textured outer skins. N/S own the even corner segments, E/W the odd.
    nseg = 9
    for k in range(nseg):
        z0, z1 = k * SEG, min(H, (k + 1) * SEG)
        ns = (k % 2 == 0)
        for sx in (-1, 1):
            for sy in (-1, 1):
                add(box(sx * O, sx * (O - T), sy * O, sy * (O - T), z0, z1), L_SHELL, edge)
                if ns:   # corner belongs to the N or S wall: its N/S face is ply face
                    nm = 'N' if sy > 0 else 'S'
                    add(box(sx * O, sx * (O - T), sy * (O + GAP), sy * (O + GAP + SKIN), z0, z1), L_SHELL, face[nm], MAPS[nm])
                else:
                    nm = 'E' if sx > 0 else 'W'
                    add(box(sx * (O + GAP), sx * (O + GAP + SKIN), sy * O, sy * (O - T), z0, z1), L_SHELL, face[nm], MAPS[nm])
    for sy, nm in ((1, 'N'), (-1, 'S')):
        add(box(-(O - T), O - T, sy * O, sy * (O - T), 0, H), L_SHELL, edge)
        add(box(-(O - T), O - T, sy * (O + GAP), sy * (O + GAP + SKIN), 0, H), L_SHELL, face[nm], MAPS[nm])
    for sx, nm in ((1, 'E'), (-1, 'W')):
        add(box(sx * O, sx * (O - T), -(O - T), O - T, 0, H), L_SHELL, edge)
        add(box(sx * (O + GAP), sx * (O + GAP + SKIN), -(O - T), O - T, 0, H), L_SHELL, face[nm], MAPS[nm])
    # top tabs through the lid, flush with its top (end grain on top)
    mid = O - T / 2
    endg = pbr('ply_tab_endgrain', (176, 140, 96), 0.85)
    for u in (-TAB_U, TAB_U):
        for sy in (-1, 1):
            add(box(u - TAB_W / 2, u + TAB_W / 2, sy * O, sy * (O - T), H, LID_Z + LID_T), L_SHELL, endg)
        for sx in (-1, 1):
            add(box(sx * O, sx * (O - T), u - TAB_W / 2, u + TAB_W / 2, H, LID_Z + LID_T), L_SHELL, endg)
    # lid: dark core with windows, slots and dowel holes, plus a textured top skin with the same holes
    cutters = []
    for i in range(4):
        for j in range(4):
            cx, cy = -75 + PITCH * i, -75 + PITCH * j
            cutters.append(box(cx - WIN / 2, cx + WIN / 2, cy - WIN / 2, cy + WIN / 2, LID_Z - 1, LID_Z + LID_T + 1))
    for u in (-TAB_U, TAB_U):
        for s in (-1, 1):
            cutters.append(box(u - 11, u + 11, s * (mid - 2.5875), s * (mid + 2.5875), LID_Z - 1, LID_Z + LID_T + 1))
            cutters.append(box(s * (mid - 2.5875), s * (mid + 2.5875), u - 11, u + 11, LID_Z - 1, LID_Z + LID_T + 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = Rhino.Geometry.Cylinder(Rhino.Geometry.Circle(Plane(Point3d(sx * 106, sy * 106, LID_Z - 1), Vector3d.ZAxis), 1.5), LID_T + 2)
            cutters.append(c.ToBrep(True, True))
    tol = doc.ModelAbsoluteTolerance
    core = Brep.CreateBooleanDifference([box(-LID / 2, LID / 2, -LID / 2, LID / 2, LID_Z, LID_Z + LID_T)], cutters, tol)
    if not core: raise Exception('lid boolean failed')
    for b in core: add(b, L_LID, edge)
    lidface = pbr('ply_lid_top', (255, 255, 255), 0.8, tex='lid_top_v13.png')
    skin = Brep.CreateBooleanDifference([box(-LID / 2, LID / 2, -LID / 2, LID / 2, LID_Z + LID_T + GAP, LID_Z + LID_T + GAP + SKIN)], cutters, tol)
    if not skin: raise Exception('lid skin boolean failed')
    lm = Rhino.Render.TextureMapping.CreatePlaneMapping(Plane(Point3d(-LID / 2, -LID / 2, 0), Vector3d.XAxis, Vector3d.YAxis), Interval(0, LID), Interval(0, LID), Interval(-1, 1))
    for b in skin: add(b, L_LID, lidface, lm)
    # interior: the upper guide plate in shadow, seen through the window gaps
    add(box(-O + T, O - T, -O + T, O - T, 196, 200), L_IN, pbr('interior_ply', (120, 105, 80), 0.8))

R_CORNER, R_TOP = 1.2, 0.8                  # printed caps: rounded vertical corners and a soft top edge (IMG_4873 close-up)
_profile = {}
def rounded_slice(cx, cy, z0, z1, is_top):
    tol = doc.ModelAbsoluteTolerance
    key = 'p'
    if key not in _profile:
        rc = Rhino.Geometry.Rectangle3d(Plane.WorldXY, Interval(-CAP / 2, CAP / 2), Interval(-CAP / 2, CAP / 2)).ToNurbsCurve()
        _profile[key] = Rhino.Geometry.Curve.CreateFilletCornersCurve(rc, R_CORNER, tol, math.radians(1))
    crv = _profile[key].DuplicateCurve()
    crv.Translate(Vector3d(cx, cy, z0))
    b = Rhino.Geometry.Extrusion.Create(crv, z1 - z0, True).ToBrep()
    bb = b.GetBoundingBox(True)
    if abs(bb.Min.Z - z0) > 0.01: raise Exception('slice extruded the wrong way: %.3f' % bb.Min.Z)
    if is_top:
        ztop = bb.Max.Z
        edges = [e.EdgeIndex for e in b.Edges if abs(e.PointAtStart.Z - ztop) < 1e-3 and abs(e.PointAtEnd.Z - ztop) < 1e-3]
        r = [R_TOP] * len(edges)
        f = Brep.CreateFilletEdges(b, edges, r, r, Rhino.Geometry.BlendType.Fillet, Rhino.Geometry.RailType.RollingBall, tol)
        if not f: raise Exception('top fillet failed')
        b = f[0]
    return b

def build_pins(theta):
    # PLA: satin, with 0.2 mm FDM layer ridges as a bump on the sides (box mapping, one tile = 2 mm of height)
    # PLA tops: satin (roughness 0.34) so the studio HDRI shows as a soft sheen; four slight filament tints
    tops = [pbr('pin_top_%d' % k, (255, 255, 255), 0.34, tex='pin_top_col%d_v13.png' % k, bump='pin_top_lines_b_v13.png', sheen=0.25) for k in range(4)]
    lay_m = [pbr('pin_layer_%02d' % i, tuple(c), 0.36, bump='pla_layer_lines_v13.png', sheen=0.25) for i, c in enumerate(layers['colours'])]
    lmap = Rhino.Render.TextureMapping.CreateBoxMapping(Plane.WorldXY, Interval(0, 8), Interval(0, 8), Interval(0, 2.0), True)
    dz = layers['layer_mm']
    for i in range(4):
        for j in range(4):
            k = i + (3 - j)                      # anti-diagonal index, k = 0 at the NW corner
            ztop = TOP_MID + AMP * math.cos(math.radians(theta + k * 360.0 / 7))
            cx, cy = -75 + PITCH * i, -75 + PITCH * j
            h = CAP / 2
            for n in range(len(lay_m)):
                if n in (1, 2): continue                 # the top cap covers the first 1.5 mm (all green)
                z1 = ztop - n * dz; z0 = z1 - dz
                if n == 0: z0 = ztop - 3 * dz
                if z1 < LID_Z - 2: break
                add(rounded_slice(cx, cy, z0, z1, n == 0), L_PINS, tops[(i * 7 + j * 3) % 4] if n == 0 else lay_m[n], lmap)  # top uses the same 8 mm box map for its print lines

MAPS = {
    'N': Rhino.Render.TextureMapping.CreatePlaneMapping(Plane(Point3d(O, O, 0), Vector3d(-1, 0, 0), Vector3d.ZAxis), Interval(0, 2 * O), Interval(0, H), Interval(-1, 1)),
    'S': Rhino.Render.TextureMapping.CreatePlaneMapping(Plane(Point3d(-O, -O, 0), Vector3d(1, 0, 0), Vector3d.ZAxis), Interval(0, 2 * O), Interval(0, H), Interval(-1, 1)),
    'E': Rhino.Render.TextureMapping.CreatePlaneMapping(Plane(Point3d(O, -O, 0), Vector3d(0, 1, 0), Vector3d.ZAxis), Interval(0, 2 * O), Interval(0, H), Interval(-1, 1)),
    'W': Rhino.Render.TextureMapping.CreatePlaneMapping(Plane(Point3d(-O, O, 0), Vector3d(0, -1, 0), Vector3d.ZAxis), Interval(0, 2 * O), Interval(0, H), Interval(-1, 1)),
}

doc.Views.RedrawEnabled = False
edge = None
if MODE == 'all':
    clear(['Shell', 'Lid', 'Pins', 'Interior'])
    for rm in list(doc.RenderMaterials): doc.RenderMaterials.Remove(rm)
    _mats.clear()
    edge = pbr('ply_laser_edge', (255, 255, 255), 0.88, tex='edge_char_v13.png')
    build_box()
clear(['Pins'])
build_pins(THETA)
doc.Views.RedrawEnabled = True
doc.Views.Redraw()
print('objects', doc.Objects.Count, 'theta', THETA)
