# Print notes: wave box

**Ready-made 256 x 256 build plates are in `3_plates/` (see `3_plates/PLATES.md`); use those.** Everything to print is in this folder, already in print pose: lay each file flat as exported, don't re-orient. Each `_xN` file holds **one** copy; print N copies. Material: PLA. Settings unless noted: 0.2 mm layers, 3 walls, 15% gyroid infill, no supports, no brim.

Exported Nov 27 from the Fusion document "Wave Box". The old assembly-pose rig STLs are in `cad/stl/_superseded/`. **Rig frame parts (Rig_Base, Rig_Post, rig plates) are not for print**: line 3 is tested in the full box's own frame.

## 1_coupon: print now

| File | Copies | Orientation | Time (rough) |
|---|---|---|---|
| `coupon_1_x1.stl` | 1 | Flat as exported. One plate holds the coupon, test ring, test stem and the 21.95 press-fit block | 1.5 h |

What to measure on Dec 2:
- **Stem holes** 0.2 / 0.3 / 0.4 (per side). Use the test stem: pick the smallest that slides freely with no wobble, then set `fit_pin`.
- **608 seats** +0.05 / +0.10 / +0.20, and the separate **21.95** block (a true press fit). `fit_bearing` is meant as a light slip fit, because the collars hold the bearings.
- **Shaft bores** .10 / .15 / .25 (per side) on the 8 mm rod. Pick a snug fit that still slides, then set `fit_bore`.
- **Insert holes** 3.9 / 4.0 / 4.1. Pick the one that melts in straight, then set `insert_d`.
- **Skirt window.** The test ring must drop through it loosely.

## 2_box: hold until coupon 1 is measured

**Simulation status: PASSED (Nov 27).**
- Full-mechanism sweep: camshaft 0 to 360 deg in 15 deg steps, driven through the joints. No interference anywhere.
- Gear mesh: 36 positions over two motor turns. No interference; the minimum tooth gap is 0.056 mm, from real backlash.
- Data: `cad/sim/`.

Print the line-3 subset first (marked **L3**). That's enough for the Dec 2 one-line test in the real frame.

| File | Copies | L3 test | Orientation and settings | Time (rough, all copies) |
|---|---|---|---|---|
| `pin_x16.stl` | 16 (4 for L3) | 4 | Cap down, stem up. 4 walls; Z-seam rear or random so the stem and D-flat stay smooth | 13 h (two plates of 8) |
| `cam_x7.stl` | 7 (cam 3 for L3) | 1 | Disc flat, hub up. 4 walls, 40% infill. All 7 cams are the same part; the phase is set at assembly | 4 h |
| `bar_3_x1.stl` | 1 | 1 | Flat. Countersinks and chamfer face the bed | 0.8 h |
| `bar_2_and_4_x2.stl` | 2 | | Flat | 1.2 h |
| `bar_1_and_5_x2.stl` | 2 | | Flat | 0.7 h |
| `bar_0_and_6_stub_x2.stl` | 2 | | Flat | 0.3 h |
| `guide_plate_lower_D_holes_x1.stl` | 1 | 1 | Flat. 220 square, fits the bed square-on. D-holes are the anti-rotation key | 3.5 h |
| `guide_plate_upper_x1.stl` | 1 | 1 | Flat, round holes | 3.5 h |
| `top_plate_x1.stl` | 1 | 1 | Flat, 228.6 square. 4 mm webs between the windows: 3 walls, 20% infill | 2 h |
| `box_base_x1.stl` | 1 | 1 | Flat, counterbores facing up | 4 h |
| `box_wall_n_s_x2.stl` | 2 | 2 | Flat, ledges up (2 magnet pockets on the outer face, open to the bed) | 6 h |
| `box_wall_e_port_x1.stl` | 1 | 1 | Flat, ledges up. Has the service port (40 x 16, USB-C cable and 12 V inline jack) and 5 vent slots | 3 h |
| `box_wall_w_x1.stl` | 1 | 1 | Flat, ledges up | 3 h |
| `shell_n_s_x2.stl` | 2 | | **Removable shell.** Outer (show) face down, lip rib up. 0.28 mm, 3 walls, 100% | 5.6 h |
| `shell_e_port_x1.stl` | 1 | | Shell E panel with the port and vents, as above | 2.7 h |
| `shell_w_x1.stl` | 1 | | Shell W panel, as above | 2.7 h |
| `box_post_x4.stl` | 4 | 4 | Lying flat. A 10 mm square post 222 long is too slender to print standing | 2.5 h |
| `bearing_block_x2.stl` | 2 | 2 | Outer face down (seat opening on the bed; the Ø14 lip bridges 4 mm). The block is L-shaped, so the inboard face isn't flat | 3 h |
| `collar_x2.stl` | 2 | 2 | Big face down, raised Ø11 face up. 100% infill | 0.4 h |
| `gear_shaft_60T_x1.stl` | 1 | | Hub up. 4 walls, 40% infill, 0.12 mm layers for the teeth | 2 h |
| `gear_pinion_30T_x1.stl` | 1 | | Hub up, same settings | 0.7 h |
| `motor_mount_x1.stl` | 1 | | Mount plate down, foot standing up | 1 h |

Totals (rough):
- **L3 subset:** about 38 h. The four walls (12 h) carry the ledges the guide plates sit on.
- **Full set:** about 56 h, plus about 11 h for the optional shell panels. The four walls (12 h) are the big item. For a quick line-3 test, print two opposite walls first: the plates span between their ledges, and the other pair can follow.
- No part needs rotating 45 deg: the largest parts (228.6 base, top plate and walls) fit a 256 bed square-on.

## Hardware per box
- **608 bearings:** 2.
- **8 mm rod:** cut to 278 mm.
- **M3 x 5.7 heat-set inserts:** 41 (cams 7, pins 16, collars 2, gears 2, blocks 4, posts 8, motor mount 2).
- **M3 x 16 countersunk:** 16 (bars to pin stems, from below).
- **M3 x 8 socket head:** 14. That's 10 from below the base into the blocks, posts and motor mount, plus 4 for the motor.
- **M3 x 10 socket head:** 4 (top plate to posts).
- **M3 x 6 set screws:** 11 (7 cams, 2 collars, 2 gears).
- **6 x 3 mm disc magnets:** 16 for the shell (2 per box wall, 2 per shell panel). Press-fit, no glue; **check polarity** so each panel pair attracts.
