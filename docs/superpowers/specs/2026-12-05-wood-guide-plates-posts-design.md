# Wood guide plates and printed posts (replaces the warped walls)

Approved by Cassius, Dec 5, 2026. Showcase Tue Dec 8.

## Why

The 4 printed walls (P07, P08, P13, P14) came out warped. Their only structural job was to carry the lower guide plate on ledges; the lower columns, upper plate, upper columns and lid already stack on top of that plate, and the ply shell and lid hide everything. The printed guide plates are also to be replaced (the "square with circles"), because large flat PLA plates warp and the stems should not rattle. The motor mount's snap tabs snapped off.

## Design

### 1. Four printed base posts (`Base_Post_N/S/E/W`)

- Section 24 (tangential) x 14 (radial), at the middle of each edge, r 95.6 to 109.6 from the box centre (the same spots as the existing plate columns, r 101.6).
- From the base top (z -98) to the underside of the lower guide plate (z 55): 153 tall.
- Top: a square peg 2.2 x 2.2, 2.5 tall, into the lower plate's column hole (Ø3.2, through). The lower column pegs into the same hole from above (3 long), so peg total 5.5 is below the laminate thickness (5.8 to 6.4).
- Foot: the post itself, glued with CA to the base (24 x 14 plus the lip). Lip: from r 110.3 to 114.0, dropping 2 into the old wall step (riser at r 110.05, base edge at r 114.35), so it locates the post radially. The 4 lips together centre the plate.
- E post only: a wire tunnel under its foot (about 16 x 22 footprint, 5 high) over the motor-wire groove, which bends under that spot (x 96 to 102, y 388 to 402 in Wave_Box coordinates).
- Printed lying on a side face (the profile is one extrusion), no supports. About 4 to 5 h for all 4.
- Clearance checked in Fusion (read-only, Dec 5): every post clears every cam, gear, end cap and spacer through a full turn in 15 deg steps, and every bar and pin over ±30 mm of travel. The static parts (motor, mount, bearing blocks, electronics) are clear too.

### 2. Laser-cut guide plates (1/8 in ply, 2 layers each)

- Outline 219.6 square (same as the printed plates). Each plate is a laminate of 2 identical layers glued with PVA.
- Upper plate: 16 round stem holes. Lower plate: 16 double-D holes (flats as `dflat_depth`, `fit_dflat`). Both: 4 column holes Ø3.2 at r 101.6.
- Stem fit is picked on the day from a test strip with 3 hole sizes (round and double-D), so the pins slide without rattling.
- Layer alignment while gluing: push real pins through the stem holes (no dowels).
- Engraved labels: plate name, layer, N mark.
- 2 sheets of 12 x 24 in ply (2 layers per sheet), plus scrap for the test strip.
- z: the lower plate's underside stays at 55. With a laminate of thickness T, the lid lands at 112 + 2T (124.7 at nominal ply); the shell top is 123.6, so the lid never sits on the shell for T of 5.8 or more.

### 3. Assembly (self-jigging)

Peg the 4 posts into the lower plate, lower the assembly onto the base so the lips drop into the wall step, check that it turns freely, then CA the feet. Then the lower columns, upper plate, upper columns and lid as before.

### 4. Motor mount

Glued (CA or epoxy) over its old slots, after the gear mesh is set with the mesh gauge. The ±1.5 motor slots absorb any placement error.

## Not changing

Cams, stack, shaft, bars, pins, bearing blocks, base, columns, shell, lid. The warped walls and printed guide plates are hidden in Fusion, not deleted.
