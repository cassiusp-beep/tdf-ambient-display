# Build plates: Bambu Lab X2D, 256 x 256 (packed with a 3 mm margin)

**Updated Nov 28 for the printed-joinery design (DECISIONS 009). All 18 plates were regenerated from `../1_coupon/` and `../2_box/` with `cad/tools/make_plates.py`: no overlaps or fit errors, and each plate's volume equals the sum of its parts.** Each plate comes as `Pxx_name.3mf` (use this), `.stl` and `_layout.svg`.

Settings: see `../PRINT_NOTES.md` (Bambu Studio section). No part uses supports.

## Plate composition (L3 = needed for the line-3 test on Dec 2)

| # | Plate | Parts (file x copies on this plate) | Settings | Time (rough) |
|---|---|---|---|---|
| 1 | **P01_coupon** | coupon_1_x1 (plate, test stem, peg, dog disc, end cap, snap strip, 3 testers) | 0.2 mm | 2 h |
| 2 | **P02_pins_A** (L3) | pin x8 (42.6 caps) | 0.2 mm, 4 walls, seam rear | 6.5 h |
| 3 | **P03_stack** (L3) | cam_0 .. cam_6 (1 each), gear_shaft_60T, gear_pinion_30T, spacer_end x2, end_cap x2 | 0.2 mm, 4 walls, 40% | 6.5 h |
| 4 | **P04_bars_columns_tray** (L3) | bar_3, bar_2_and_4 x2, bar_1_and_5 x2, bar_0_and_6_stub x2, plate_column_lower x4, plate_column_upper x4, breadboard_tray | 0.2 mm | 3.5 h |
| 5 | **P05_blocks_mount** (L3) | bearing_block x2, motor_mount, mesh_gauge | 0.2 mm | 3.9 h |
| 6 | **P06_box_base** (L3) | box_base (right side up) | 0.28 mm | 2.8 h |
| 7 | **P07_wall_NS_1** (L3) | box_wall_n_s (copy 1) | 0.28 mm | 2.1 h |
| 8 | **P08_wall_NS_2** (L3) | box_wall_n_s (copy 2) | 0.28 mm | 2.1 h |
| 9 | **P09_guide_lower** (L3) | guide_plate_lower_D_holes | 0.2 mm | 3.5 h |
| 10 | **P10_guide_upper** (L3) | guide_plate_upper | 0.2 mm | 3.5 h |
| 11 | **P11_top_plate** (L3) | top_plate | 0.28 mm | 1.4 h |
| 12 | P12_pins_B | pin x8 | as P02 | 6.5 h |
| 13 | P13_wall_E_port | box_wall_e_port | 0.28 mm | 2.1 h |
| 14 | P14_wall_W | box_wall_w | 0.28 mm | 2.1 h |
| 15 | P15_shell_NS_1 | shell_n_s (copy 1) | 0.28 mm, 100%, show face down | 2.8 h |
| 16 | P16_shell_NS_2 | shell_n_s (copy 2) | as P15 | 2.8 h |
| 17 | P17_shell_E_port | shell_e_port | as P15 | 2.7 h |
| 18 | P18_shell_W | shell_w | as P15 | 2.7 h |

- **L3 set (plates 1 to 11):** about 38 h. The line-3 test needs the whole cam stack anyway: the stack is one keyed unit, and every cam is a different part.
- **Everything:** about 59 h.
- **With two printers:** about 31 h.

**If coupon 1 changes a fit, reprint only:**

| Fit | Plates |
|---|---|
| `fit_pin` / `fit_dflat` | P09 + P10 |
| `fit_bore` / `dog_backlash` | P03 |
| `fit_peg` | P04 |
| `fit_bearing` | P05 (and the end caps on P03) |
| `snap_undercut` | P05 + P07 + P08 + P13 + P14 (+ shell) |

Regenerate from Fusion first.
