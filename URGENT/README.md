# URGENT: new parts for the wood guide plates and base posts (Dec 5)

Copies of the files for DECISIONS 012. The originals live in `cad/print/` and `cad/laser/`; if those change, re-copy.

## 1. Print first (about 3.5 to 4.5 h)
`1_PRINT_posts/P19_base_posts.3mf`: all 4 posts, lying on their sides, no supports. The E post has the wire tunnel. `base_post_section.png` shows how a post sits in the box.

## 2. Laser: cut these 2 files, nothing else
Folder `2_LASER_CUT_THESE_2/`. Open the `.ai` in Illustrator (or the `.pdf` if Illustrator gives trouble). Each one is a full 12 x 24 in sheet of 1/8 in ply.

1. `CUT_1_lower_plate`: the lower guide plate, 2 layers (holes with two flat sides).
2. `CUT_2_upper_plate`: the upper guide plate, 2 layers (round holes).

These are the middle stem-hole size (0.25 mm of clearance) at the default kerf (0.15). Other sizes exist in `cad/laser/` but are not needed.

## 3. Build
- Gluing the plates: `cad/laser/LASER_ASSEMBLY.md`, steps G1 to G18.
- Posts and motor mount: `docs/ASSEMBLY.md`, step 6 and step 5.5.

Each cut file has a `_preview.png` next to it.

## CUT_3_laser_posts (Dec 6): laser backup to the printed P19 posts

Cut it on the **same board as CUT_2, right after CUT_2, without moving the board.** The parts sit only in the spare ply (right block and the strip above the plates), 5 mm or more clear of the plates. If the board has moved, drag the parts onto any scrap in Illustrator.

Per side (N, S, E, W): fin A (radial, with the fence and lip), fin B (tangential) and a foot pad. The E pieces have the wire notch and cut-out.

1. Slide fin A (slot from the top) and fin B (slot from the bottom) together into a "+". Arrows point UP.
2. Drop the "+" into its PAD, PAD label side up and on the inside (box centre side).
3. Stand all 4 on the base, mid-edge, with fin A's lip in the old wall step and the fence on the outside.
4. Lower the lower plate in: the 4 fences hug its edges. Then glue the pads to the base and the fins to the pads.
