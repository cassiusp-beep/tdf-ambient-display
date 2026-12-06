#!/usr/bin/env python3
"""Wave Box base posts (DECISIONS 012): 4 printed posts that carry the lower guide plate, replacing the warped walls.

Usage:  python3 post_gen.py cad/print/2_box
Writes base_post_x3.stl (N, S, W) and base_post_E_x1.stl (with the motor-wire tunnel), in print pose:
lying on a side face, so the profile is on the bed and nothing needs supports.
Needs numpy, trimesh and manifold3d.

Post frame (Wave_Box coordinates, box centre at (0, 400), z up): r = distance out from the box centre,
u = along the edge, z = height. Numbers from the Fusion model (read-only measurements, Dec 5, 2026):
base top z -98; the old wall step drops the base top 2 mm (to z -100) from the riser at r 110.05 out to the
base edge at r 114.35; lower guide plate underside z 55; column holes D3.2 through at r 101.6 mid-edge.
"""
import os, sys
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
# ---- parameters (mirror these as Fusion user parameters, see cad/WAVE_DESIGN.md)
post_w = 24.0            # tangential width (u -12 .. 12)
post_r0, post_r1 = 95.6, 109.6   # radial extent of the body
z_base_top = -98.0       # base top
z_guide_lo = 55.0        # lower guide plate underside = post top
lip_r0, lip_r1 = 110.3, 114.0    # lip in the old wall step (riser 110.05, base edge 114.35)
lip_z0 = -99.9           # lip bottom, 0.1 above the step floor (z -100)
lip_top = -88.0          # top of the lip block
peg_a = 2.2              # square peg side (diagonal 3.11, into the D3.2 column hole)
peg_h = 2.5              # peg height (column peg 3 from above + 2.5 = 5.5, under any laminate 5.8 to 6.4)
col_r = 101.6            # column hole radius from the box centre
tun_r1, tun_u0, tun_u1, tun_h = 108.5, -12.0, 6.0, 5.0   # E post wire tunnel: r 95.6..108.5 (the groove reaches r 107.55), u -12..6, 5 high

profile = [(post_r0, z_base_top), (lip_r0, z_base_top), (lip_r0, lip_z0), (lip_r1, lip_z0), (lip_r1, lip_top),
           (post_r1, lip_top), (post_r1, z_guide_lo), (post_r0, z_guide_lo)]


def post(tunnel):
    # body: profile in (r, z), extruded along u
    body = CrossSection([profile]).extrude(post_w).translate((0, 0, -post_w / 2))   # X = r, Y = z, Z = u
    body = body.rotate((90, 0, 0))            # -> X = r, Y = -u, Z = z
    # diamond peg (the 2.2 square turned 45 deg) so its underside is self-supporting when printed on the side
    d = peg_a / np.sqrt(2)
    peg = CrossSection([[(col_r - d, 0), (col_r, -d), (col_r + d, 0), (col_r, d)]]).extrude(peg_h).translate((0, 0, z_guide_lo))
    m = body + peg
    if tunnel:
        cut = Manifold.cube((tun_r1 - post_r0 + 1, tun_u1 - tun_u0 + 1, tun_h + 1)).translate((post_r0 - 1, -tun_u1, z_base_top - 1))
        m = m - cut                           # Y = -u, so u -12..6 is Y -6..13 (open on the u = -12 face)
    return m


def to_print_pose(m, lie_on_plus_u):
    """lay the post on a side face: z (length) -> X, r -> Y, u -> Z"""
    mesh = m.to_mesh()
    v = np.array(mesh.vert_properties)[:, :3]
    r, u, z = v[:, 0], -v[:, 1], v[:, 2]
    up = (post_w / 2 - u) if lie_on_plus_u else (u + post_w / 2)
    t = trimesh.Trimesh(np.column_stack([z - z.min(), r - r.min(), up]), np.array(mesh.tri_verts), process=True)
    assert t.is_watertight, 'mesh not watertight'
    return t


os.makedirs(OUT, exist_ok=True)
for name, tunnel in (('base_post_x3', False), ('base_post_E_x1', True)):
    m = post(tunnel)
    # the E post lies on its +u face so the tunnel opens upward (no overhang)
    t = to_print_pose(m, lie_on_plus_u=tunnel)
    t.export(os.path.join(OUT, name + '.stl'))
    print('%-16s volume %.1f cm3  print box %.1f x %.1f x %.1f mm' % (name, m.volume() / 1000, *t.extents))
