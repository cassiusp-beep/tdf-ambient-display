# Print notes: wave box (printed-joinery design, Nov 28)

Everything to print is in this folder, already in print pose: lay each file flat as exported. Each `_xN` file holds **one** copy; print N copies. Build plates are listed in `3_plates/PLATES.md` and regenerated with `cad/tools/make_plates.py`. Superseded files (inserts and screws design) are in `cad/stl/_superseded/pre_printed_joinery/`. **Nothing in this design uses supports.**

**Laser-cut ply (Nov 28, DECISIONS 011):** the top plate (now a lid that sits on top, located by the column pegs) and the shell are now cut from 1/8 in plywood (`cad/laser/`), so `top_plate_x1` and the `shell_*` files are no longer printed. They stay here as an optional printed alternative (plates in `3_plates/optional_printed_alternative/`). New: `ply_dowel_x6.stl` (laminate alignment pins). Active plates: 11 (`3_plates/PLATES.md`).

**Base posts replace the walls (Dec 5, DECISIONS 012):** the printed walls warped and the printed guide plates are replaced by laser-cut ply (`cad/laser/`, sheets 4 to 6). Print **P19_base_posts** (4 posts) instead of P07, P08, P13, P14 (walls) and P09, P10 (guide plates). Those files stay here as a fallback.

| File | Copies | Orientation | Settings | Time |
|---|---|---|---|---|
| `base_post_x3.stl` | 3 (N, S, W) | lying on a side face, as exported (the diamond peg prints with 45 deg faces) | 0.28 mm, 3 walls, 15% gyroid, no supports, no brim needed | about 3.5 to 4.5 h for all 4 (one plate, P19) |
| `base_post_E_x1.stl` | 1 (E) | lying on its north face, as exported: the wire tunnel at the foot opens upward | same | |

- Each post is about 52 cm3 of envelope (157.4 x 18.4 x 24 in print pose), so the plate uses about 100 to 120 g of PLA. Bambu Studio gives the exact time when you slice.
- Check after printing: the diamond peg should drop into a D3.2 hole on the laser test strip (`col 3.2`). If it is tight, scrape its corners with a knife: it only locates.
- Made by `cad/tools/post_gen.py` (needs numpy, trimesh, manifold3d). The Fusion components `Base_Post_N/S/E/W` have the same volumes (checked Dec 5). The E tunnel reaches r 108.5, past the groove's outer edge (r 107.55).

**Simulation status: PASSED (Nov 28).**
- Full 0 to 345 deg sweep through the joints, every part including the ply shell, the ply lid and the electronics. No interference; measured cam heights equal expected (`cad/sim/sweep_lid.csv`).
- Gear mesh: tooth gap 0.117 per side.
- Dog-tooth keys verified.
- Data: `cad/sim/`.

## Bambu Studio settings for this project (Bambu Lab X2D, 0.4 nozzle, PLA)

- **Process:**
  - **0.20 mm Standard** for everything with a fit (coupon, pins, cams, gears, bars, blocks, mount, guide plates, columns, end caps, spacers, tray)
  - **0.28 mm** for the flat frame parts (base, walls; and the optional printed top plate and shell panels)
- **Walls and infill:**
  - default 3 walls, 15% gyroid
  - cams, gears, end caps and spacers: 4 walls, 40%
  - pins: 4 walls
  - (optional printed fallback) shell panels: 3 walls, 100%; top plate: 3 walls, 20%
- **Compensation:**
  - **X-Y hole compensation 0 and X-Y contour compensation 0.** Coupon 1 does the tuning; both settings would double-count it.
  - **Elephant foot compensation 0.15** is fine.
  - Mating bottom edges also carry a 0.4 mm chamfer in the model (cam rims, peg tips; bars have 1 mm).
- **Supports:** none. **Plate:** textured PEI is fine. Use the smooth side for the shell panels if you want a smooth show face; they print show-face down.
- **Seam:** rear or random for the pins, so the stems and D-flats stay smooth.
- **Fit defaults before coupon tuning:**
  - sliding 0.15 to 0.2 per side
  - press -0.05 to 0
  - snap undercut 0.6, with strain under 1%
- **Strong direction:** every snap beam and dog tooth lies in its part's print plane, so layers run along the load. Keep the orientations as exported.

## 1_coupon: print first, about 2 h

`coupon_1_x1.stl` is one plate. Measure on Dec 2 and report the results before printing 2_box parts with fits.

| Test | Values | Sets | If it changes, reprint |
|---|---|---|---|
| 608 seats (9 deep: bearing + end cap) | +.05 / +.10 / +.20 and a 21.95 press | `fit_bearing` | blocks |
| End cap ring | press it into the seat you chose | cap fit | end caps |
| Stem holes with the test stem | .3 / .4 / .5 | `fit_pin` | guide plates |
| D-holes with the test stem | D.15 / D.20 / D.25 (default 0.15) | `fit_dflat` | lower guide plate |
| Round bores on the 8 mm rod | .10 / .15 / .20 | `fit_bore` | cams, gear, spacers |
| Peg holes with the test peg | P.10 / P.15 / P.20 | `fit_peg` | bars |
| Dog teeth (male disc into 3 sockets, rod through both) | B.10 / B.15 / B.20 | `dog_backlash` | cams, gear |
| Snap tabs (3 testers into the 6 mm strip) | undercut 0.4 / 0.6 / 0.8 | `snap_undercut` | blocks, mount, walls (and the optional printed top plate and shell) |

## 2_box: the box (hold fit parts until coupon 1 is measured)

| File | Copies | Orientation | Time |
|---|---|---|---|
| `pin_x16.stl` | 16 | cap down (closed 42.6 box, open end up), peg up; double-D stem | 13 h (all 16 on P02 with the blocks, mount and gauge) |
| `cam_0_x1.stl` .. `cam_5_x1.stl` | 1 each | disc down, hub and dog teeth up | |
| `cam_6_x1.stl` | 1 | label face down, sockets up | |
| (all 7 cams together) | | | 4.5 h |
| `gear_shaft_60T_x1.stl` | 1 | hub up | 1.5 h |
| `gear_pinion_30T_x1.stl` | 1 | hub up | 0.5 h |
| `spacer_end_x2.stl`, `end_cap_x2.stl` | 2 + 2 | standing; cap flange down | 0.3 h |
| `bar_0_and_6_stub_x2.stl`, `bar_1_and_5_x2.stl`, `bar_2_and_4_x2.stl`, `bar_3_x1.stl` | 2 + 2 + 2 + 1 | flat, chamfered face down | 2.5 h |
| `bearing_block_x2.stl` | 2 | outer (seat) face down, snap tabs in plane | 3 h |
| `motor_mount_x1.stl` | 1 | plate down | 0.7 h |
| `mesh_gauge_x1.stl` | 1 | flat (assembly tool: sets the gear centre distance) | 0.2 h |
| `breadboard_tray_x1.stl` | 1 | upside down (pegs up) | 0.5 h |
| `plate_column_lower_x4.stl`, `plate_column_upper_x4.stl` | 4 + 4 | lying on the side | 0.5 h |
| `box_base_x1.stl` | 1 | **right side up** (rabbet and wire groove up; the underside tab recesses are short bridges), 0.28 mm | 2.8 h |
| `box_wall_n_s_x2.stl` | 2 | outer face down, hooks in plane, 0.28 mm | 4.2 h |
| `box_wall_e_port_x1.stl`, `box_wall_w_x1.stl` | 1 + 1 | outer face down, 0.28 mm | 4.2 h |
| `guide_plate_lower_D_holes_x1.stl`, `guide_plate_upper_x1.stl` | 1 + 1 | flat, 0.2 mm | 7 h |
| `ply_dowel_x6.stl` | 6 (4 + 2 spare) | standing, 0.2 mm (on P02); 2.85 x 5, aligns the two ply lid layers | 0.1 h |
| `top_plate_x1.stl` | 1 | **optional printed alternative** (replaced by laser-cut ply); flat, 0.28 mm | 1.4 h |
| `shell_n_s_x2.stl`, `shell_e_port_x1.stl`, `shell_w_x1.stl` | 2 + 1 + 1 | **optional printed alternative** (replaced by the ply hood); show face down, 0.28 mm | 11 h |

Totals (rough):
- coupon about 2 h
- mechanism and frame about 45 h
- **total about 47 h on one printer, 11 plates** (`3_plates/PLATES.md`)
- the optional printed top plate and shell would add about 12.5 h

All parts are under 250 x 250 x 255.

## Hardware (the complete list)
- 1 round 8 mm rod (bought 300 mm), cut to **255 mm**; chamfer both ends
- 2 x 608 bearings
- 4 x M3 x 8 for the NEMA-17
- grease or dry PTFE
- laser parts: 1/8 in plywood, 3 sheets of 12 x 24 in; medium or gel CA glue (see `cad/laser/LASER_NOTES.md`)
- (electronics per `docs/WIRING.md`; the 5 V USB supply and the 12 V adapter stay outside the box)
