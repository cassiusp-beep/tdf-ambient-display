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
