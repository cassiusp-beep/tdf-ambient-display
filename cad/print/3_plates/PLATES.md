# Build plates: Bambu Lab X2D, 256 x 256 (packed with a 3 mm margin)

**Updated Nov 28 for the laser-cut ply shell and top plate (DECISIONS 011) and for fewer, bigger jobs on one printer.** 11 plates, regenerated from `../1_coupon/` and `../2_box/` with `cad/tools/make_plates.py`: no overlaps or fit errors, and each plate's volume equals the sum of its parts (checked for the merged P02: 531137.4 mm3 both ways). Each plate comes as `Pxx_name.3mf` (use this), `.stl` and `_layout.svg`. Plate numbers are kept from the previous list so nothing you already printed changes name; the gaps (P05, P11, P12, P15 to P18) are plates that were merged or moved to ply. The previous 18-plate files are in `cad/stl/_superseded/plates_pre_laser_nov28/`.

Settings: see `../PRINT_NOTES.md` (Bambu Studio section). No part uses supports. Layer heights are never mixed on one plate.

## Dec 5 update (DECISIONS 012): P19 replaces the walls and printed guide plates

| Plate | Parts (copies) | Layer | Footprint (mm) | Time (rough) |
|---|---|---|---|---|
| **P19_base_posts** | base_post x3 (N, S, W), base_post_E (wire tunnel) | 0.28, 3 walls, 15% | 181 x 157, 24 tall | 3.5 to 4.5 h |

- **Retired:** P07, P08, P13, P14 (walls, warped) and P09, P10 (printed guide plates; the guide plates are now laser-cut ply, `cad/laser/` sheets 4 to 6). Their files stay as a fallback.
- Rebuild only this plate with `python3 cad/tools/make_plates.py cad/print --only P19_base_posts`.

## Plate list (L3 = needed for the line-3 test on Dec 2)

| # | Plate | Parts (copies) | Layer | Footprint (mm) | Time (rough) |
|---|---|---|---|---|---|
| 1 | **P01_coupon** | coupon_1 (plate, test stem, peg, dog disc, end cap, snap strip, 3 testers) | 0.20 | 241 x 95 | 2 h |
| 2 | **P02_pins_all_blocks** (L3) | pin x16 (42.6 caps, 4 x 4 block), bearing_block x2, motor_mount, mesh_gauge, ply_dowel x6 | 0.20 | 240 x 231, 118 tall | 17 h |
| 3 | **P03_stack** (L3) | cam_0 .. cam_6, gear_shaft_60T, gear_pinion_30T, spacer_end x2, end_cap x2 | 0.20, 4 walls, 40% | 203 x 247 | 6.5 h |
| 4 | **P04_bars_columns_tray** (L3) | bar_3, bar_2_and_4 x2, bar_1_and_5 x2, bar_0_and_6_stub x2, plate_column_lower x4, plate_column_upper x4, breadboard_tray | 0.20 | 247 x 250 | 3.5 h |
| 5 | **P06_box_base** (L3) | box_base (right side up) | 0.28 | 229 x 229 | 2.8 h |
| 6 | **P07_wall_NS_1** (L3) | box_wall_n_s (copy 1) | 0.28 | 229 x 230 | 2.1 h |
| 7 | **P08_wall_NS_2** (L3) | box_wall_n_s (copy 2) | 0.28 | 229 x 230 | 2.1 h |
| 8 | **P09_guide_lower** (L3) | guide_plate_lower_D_holes | 0.20 | 220 x 220 | 3.5 h |
| 9 | **P10_guide_upper** (L3) | guide_plate_upper | 0.20 | 220 x 220 | 3.5 h |
| 10 | P13_wall_E_port | box_wall_e_port | 0.28 | 224 x 224 | 2.1 h |
| 11 | P14_wall_W | box_wall_w | 0.28 | 224 x 224 | 2.1 h |

- **Total:** about 47 h on one printer (was about 59 h with the printed shell and top plate).
- **L3 set (P01 to P10):** about 43 h.
- **P02 per-object settings:** select the 16 pins and give them 4 walls and a rear Z-seam (Bambu Studio: right-click, per-object settings). The blocks, mount, gauge and dowels keep the 3-wall default. It is the longest job (17 h); start it overnight. If it fails partway, the pins and the blocks are also in `../2_box/` to reprint separately.
- **Why these merges:** the 16 pins fit as one 4 x 4 block (185 x 185). The old P05 parts (blocks, mount, gauge) fill the L-shaped strip beside it, so P05 disappears. Nothing else can merge without mixing 0.20 and 0.28 or overflowing the bed: P03 and P04 are full, the guide plates and walls are 220 to 230 square each.
- **ply_dowel_x6:** 6 small pins (2.85 x 5) that align the two ply lid layers before gluing (4 needed, 2 spare).

## Optional, printed alternative (not in the active list)

The laser-cut ply shell and lid replace these. The files stay in `optional_printed_alternative/` (and the STLs in `../2_box/`) in case the laser day goes wrong. Build them with `python3 cad/tools/make_plates.py cad/print --optional`.

| Plate | Parts | Layer | Time |
|---|---|---|---|
| P11_top_plate | top_plate (the snaps are unchanged, so it still fits) | 0.28 | 1.4 h |
| P15_shell_NS_1, P16_shell_NS_2 | shell_n_s x2 | 0.28, 100% | 2.8 h each |
| P17_shell_E_port | shell_e_port | 0.28, 100% | 2.7 h |
| P18_shell_W | shell_w | 0.28, 100% | 2.7 h |

**If coupon 1 changes a fit, reprint only:**

| Fit | Plates |
|---|---|
| `fit_pin` / `fit_dflat` | P09 + P10 (now laser-cut: recut sheets 4 and 5 with another fit) |
| `fit_bore` / `dog_backlash` | P03 |
| `fit_peg` | P04 |
| `fit_bearing` | P02 (blocks only: reprint `bearing_block_x2` from `../2_box/`) and the end caps on P03 |
| `snap_undercut` | blocks and mount (from `../2_box/`) + P07 + P08 + P13 + P14 |

Regenerate from Fusion first.
