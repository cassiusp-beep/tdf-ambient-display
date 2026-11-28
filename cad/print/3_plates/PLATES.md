# Build plates: 256 x 256 x 256 bed

14 plates, packed Nov 27 from the print-pose files in `1_coupon/` and `2_box/`. Each plate comes in three forms:
- `Pxx_name.3mf`: separate objects, already arranged. **Use this one** (each part stays its own object, so per-object settings such as collar infill work).
- `Pxx_name.stl`: the same plate as one merged mesh (in the slicer, use "split to objects" if needed).
- `Pxx_name_layout.svg`: a top-view map of the plate, to check before slicing.

Layout rules: a 3 mm edge margin and at least 5 mm between parts. Every part is in print pose and keeps its exact volume (checked). Tallest part: the pins at 110.5 mm. The slicer may re-centre the plate; that's fine.

Defaults unless the plate says otherwise: PLA, 0.2 mm layers, 3 walls, 15% gyroid, no supports, no brim.

## Print order (L3 = needed for the Dec 2 line-3 test)

| # | Plate | Parts | Settings | Time (rough) |
|---|---|---|---|---|
| 1 | **P01_coupon** | coupon (fit tests, ring, stem, 21.95 block) | defaults | 1.5 h |
| 2 | **P02_pins_A** (L3) | 8 pins | cap down; 4 walls; Z-seam rear | 6.5 h |
| 3 | **P03_bars_posts** (L3) | 7 bars, 4 posts, 2 collars | collars 100% infill (per object) | 6 h |
| 4 | **P04_cams_blocks** (L3) | 7 cams, 2 bearing blocks, motor mount | cams 4 walls, 40% infill (per object) | 8 h |
| 5 | **P05_box_base** (L3) | base | counterbores up; **0.28 mm layers** | about 2.8 h |
| 6 | **P06_wall_NS_1** (L3) | N/S wall | ledges up; **0.28 mm layers** | about 2.1 h |
| 7 | **P07_wall_NS_2** (L3) | N/S wall | ledges up; **0.28 mm layers** | about 2.1 h |
| 8 | **P08_guide_lower** (L3) | lower guide plate (D-holes) | defaults | 3.5 h |
| 9 | **P09_guide_upper** (L3) | upper guide plate | defaults | 3.5 h |
| 10 | **P10_top_plate** (L3) | top plate | 3 walls, 20%; **0.28 mm layers** | about 1.4 h |
| 11 | P11_pins_B | the other 8 pins | as P02 | 6.5 h |
| 12 | P12_gears | 60T + 30T gears | 0.12 mm layers, 4 walls, 40% | 2.7 h |
| 13 | P13_wall_EW_1 | E/W wall | ledges up; **0.28 mm layers** | about 2.1 h |
| 14 | P14_wall_EW_2 | E/W wall | ledges up; **0.28 mm layers** | about 2.1 h |

- **L3 set (plates 1 to 10):** about 36 h.
- **Everything:** about 48 h.
- **Why 0.28 mm on the base, walls and top plate:** they're flat, with no precision features, so thicker layers cut about 30% of their time. **Keep the guide plates (P08, P09) at 0.2 mm**: their stem holes are the precision fit. Keep pins, cams, bars and blocks at 0.2 mm too.

## Two printers (the biggest time saver)
Roughly balanced; each column runs top to bottom.

| Printer A | Printer B |
|---|---|
| P01 coupon (1.5 h) | P02 pins A (6.5 h) |
| P04 cams + blocks (8 h) | P03 bars + posts (6 h) |
| P08 guide lower (3.5 h) | P05 base (2.8 h) |
| P09 guide upper (3.5 h) | P06 wall N/S 1 (2.1 h) |
| P10 top plate (1.4 h) | P07 wall N/S 2 (2.1 h) |
| P12 gears (2.7 h) | P11 pins B (6.5 h) |
| P13 wall E/W 1 (2.1 h) | P14 wall E/W 2 (2.1 h) |
| **about 23 h** | **about 28 h** |

With two printers, the whole L3 set is done in about 19 h and everything in about 28 h. With one printer, keep the order in the table above.

**If coupon 1 changes a fit on Dec 2**, reprint only:
- **P08 + P09** if `fit_pin` (stem holes) changes
- **P04** if `fit_bore` (cam bores) or `fit_bearing` (blocks) changes
- the affected parts if `insert_d` changes

The fits are re-exported from Fusion first.
