# URGENT: new parts for the wood guide plates and base posts (Dec 5)

Copies of the files for DECISIONS 012. The originals live in `cad/print/` and `cad/laser/`; if those change, re-copy.

## 1. Print first (about 3.5 to 4.5 h)
`1_PRINT_posts/P19_base_posts.3mf`: all 4 posts, lying on their sides, no supports. The E post has the wire tunnel. `base_post_section.png` shows how a post sits in the box.

## 2. Laser (2 sheets of 12 x 24 in, 1/8 in ply, plus a scrap)
Use the kerf folder you picked from the earlier test strip (0.15 is the default).

1. Cut `sheet6_STEM_TEST_cut_first` on scrap. Push a pin stem into each hole and pick the size that slides freely with no rattle: one round size, one double-D size.
2. Cut `sheet4_guide_lower_..._D<your size>` (lower plate, double-D holes).
3. Cut `sheet5_guide_upper_..._R<your size>` (upper plate, round holes).

Only cut the one sheet4 and one sheet5 file that match your pick.

## 3. Build
- Gluing the plates: `cad/laser/LASER_ASSEMBLY.md`, steps G1 to G18.
- Posts and motor mount: `docs/ASSEMBLY.md`, step 6 and step 5.5.

`3_previews/` has pictures of each laser sheet.
