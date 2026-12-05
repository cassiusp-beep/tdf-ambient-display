# Laser notes: ply shell and lid (Dec 2, Jacobs)

What to cut, on what, with which settings, in which order. The **shell** is 4 finger-jointed ply walls that slide down over the printed box. The **lid** (the top plate with the 16 windows) is two laminated ply layers that sit on top, located by the 4 printed column pegs. In file names, "hood" means the shell. The step-by-step build with pictures is **[LASER_ASSEMBLY.md](LASER_ASSEMBLY.md)**. Design: `cad/WAVE_DESIGN.md` (ply section) and DECISIONS 011.

## New Dec 5: wood guide plates (DECISIONS 012)

The two guide plates (the plates the pin stems slide through) are now cut from 1/8 in ply too, because the printed ones warp. Each plate is **2 identical layers glued with PVA**. Assembly with pictures: [LASER_ASSEMBLY.md](LASER_ASSEMBLY.md), section "Guide plates".

| Order | File | Board | Cuts | Engraves | Laser time (rough) |
|---|---|---|---|---|---|
| 1 | `sheet6_STEM_TEST_cut_first` | the sheet-4 board, top-right corner (x 469 to 554 mm) | a small strip: round holes R 0.15 / R 0.25 / R 0.35, double-D holes D 0.15 / D 0.25 / D 0.35, column holes D3.2 and D3.4 | labels | 2 min |
| 2 | `sheet4_guide_lower_L1_L2_D0.25` (or `_D0.15`, `_D0.35`) | same board, without moving it | lower plate layers L1 and L2, 219.6 square, 16 double-D holes, 4 column holes D3.2 | "LOWER GUIDE  L1" / "L2", the fit ("D 0.25"), N | 6 min |
| 3 | `sheet5_guide_upper_U1_U2_R0.25` (or `_R0.15`, `_R0.35`) | a new board | upper plate layers U1 and U2, 16 round holes, 4 column holes D3.2 | "UPPER GUIDE  U1" / "U2", the fit ("R 0.25"), N | 6 min |

- **You need 2 more sheets of 12 x 24 in** (one per plate). The test strip shares the sheet-4 board.
- **Pick the fit on the test strip.** Push a real printed pin's stem through each hole. Choose the **smallest round hole** the stem slides through under its own weight without rattling: that number picks the sheet-5 file (`_R0.15`, `_R0.25` or `_R0.35`). Do the same with the double-D holes (turn the stem so its flats match) for sheet 4 (`_D...`). The two numbers can differ.
- **Kerf:** use the same folder as the rest (`cad/laser/`, `kerf_0.10/` or `kerf_0.20/`). Cut the test strip from that same folder, so the number on the strip is the number of the file.
- **Column holes:** a printed column peg (Ø3) and the base post's diamond peg (3.11 across the corners) should both drop into `col 3.2`. If they only fit `col 3.4`, ream the plate holes with a 3.4 mm (or #29) drill bit by hand after gluing; don't recut.
- The second layer of each plate is turned 90 deg on the board, so the grains cross and the laminate stays flat. The hole pattern is the same either way.
- **Laminating:** PVA wood glue, a thin film, with **real pins pushed through the stem holes as the alignment** (no dowels needed). Details in LASER_ASSEMBLY.md.
- Previews: `img/preview_sheet4_*.png`, `img/preview_sheet5_*.png`, `img/preview_sheet6_STEM_TEST_cut_first.png`.
- Regenerate (for example with a measured ply thickness or another kerf): `python3 tools/laser_gen.py laser/custom --kerf 0.15` from `cad/`. The stem fits on the test strip are set by `FITS` in `laser_gen.py`.

## Material

- **1/8 in plywood** (3.175 mm nominal; the real thickness is usually 2.9 to 3.2). Baltic birch or another laser-grade ply. MDF-core "craft ply" also cuts, but it engraves darker and its glue lines can stop the laser.
- **3 sheets of 12 x 24 in.** The layout is drawn for 12 x 24 in landscape (609.6 x 304.8 mm). That's the minimum: every part is 236 to 250 mm across, so only two fit on a 12 x 24 sheet.
- A 4th sheet is a good spare, in case a panel needs recutting.
- **Measure the thickness with calipers** at 3 or 4 spots on each sheet, and write the average down. The files work as they are for anything from 2.9 to 3.2 (see "Thickness" below).

## Files (all in this folder; each sheet as `.svg`, `.pdf` and `.ai`)

The `.ai` files are the same PDF renamed: Illustrator opens them directly. Use whichever format the Jacobs laser computer prefers.

| Order | File | Cuts | Engraves | Laser time (rough) |
|---|---|---|---|---|
| 1 | `sheet0_TEST_STRIP_cut_first` | finger pairs at kerf 0.10 / 0.15 / 0.20, thickness slots 2.9 / 3.0 / 3.1 / 3.2, D3.0 (dowel) and D3.2 (column peg) holes at each kerf | labels | 3 min |
| 4 | `sheet3_lid_L1_L2` | lid bottom layer L1 and top layer L2, 249.95 square (L2 is turned 90 deg so the grain crosses); 8 loose slots for the shell's top tabs | "L1 BOTTOM LAYER", "glue face up, N edge at top", N (L1); k0 to k6 and N (L2, small) | 15 min |
| 2 | `sheet1_hood_N_S` | shell N (back) and S (front), each with 2 top tabs | N: "Wave Box", "Cassius Palacio, TDF PhysComp, Dec 2026". S: "iNaturalist observations per minute", "slow < 100    okay 100 to 120    FAST > 120" | 8 min |
| 3 | `sheet2_hood_E_W` | shell E (open-bottom port slot) and W | E: "USB-C BOARD" left of the slot, "12V MOTOR" right of it | 6 min |
| optional | `sheet1_hood_N_S_BACK_engrave_optional`, `sheet2_hood_E_W_BACK_engrave_optional` | nothing | inside labels: "N  BACK", "S  FRONT", "E  PORT SIDE", "W  LEFT", "INSIDE", "this side up" and an up arrow (vector score) | 3 min each |

- The test strip sits in the empty right-hand end of sheet 1 (x 498 to 587 mm), so it uses the same board: put the sheet-1 board in, cut the test strip file, measure, then run sheet 1 on that board without moving it.
- Previews of every sheet: `img/preview_*.png`. The sheet outline in the preview is the 12 x 24 in board.
- Each file's page is the whole board. Line up the page's top-left corner with the board's top-left corner (the laser's home corner).

## Colour and line conventions

These are the requested conventions. **Jacobs hasn't published its own, so check with the shop staff before cutting.** In particular, ask whether a 0.001 in red stroke registers as a vector cut on their ULS driver (some setups need 0.001 pt or a specific "hairline" setting; if so, set the stroke weight in Illustrator before printing to the laser).

| Colour | Meaning | How it's drawn |
|---|---|---|
| RGB 255, 0, 0 (red) | Vector **cut** | 0.001 in (0.072 pt) stroke, no fill |
| RGB 0, 0, 255 (blue) | Vector **score** (only the arrows on the optional inside-label files) | 0.001 in stroke |
| Black fill | **Raster engrave** | filled shapes; all text is already outlines (Arial Bold), so no fonts are needed |

Cut order inside each file: holes, windows and slots first, outlines last (the files are drawn in that order). Keep the driver's vector sorting set to "inside first" so the parts don't shift before their holes are cut.

## Starting settings (Universal Laser Systems, as at Jacobs)

Jacobs runs Universal Laser Systems cutters: 32 x 18 in beds in studios 110 and 120, and a 48 x 25 in machine. The ULS driver has a materials database:
- **Easiest:** choose Natural > Wood > Plywood (or Baltic Birch), enter the **measured thickness**, and let the driver set power and speed for red (cut), blue (score) and black (raster).
- If you have to set values by hand, start here. These are typical for 1/8 in birch ply on a 50 to 60 W ULS; **confirm with Jacobs staff and the test strip**.

| Operation | Power | Speed | PPI / DPI | Notes |
|---|---|---|---|---|
| Cut (red) | 100% | 8 to 12% | 500 to 1000 PPI | 1 pass. If it doesn't drop out, do a second pass rather than slowing right down (less charring) |
| Score (blue) | 20 to 30% | 50% | 500 PPI | only on the optional inside-label files |
| Raster engrave (black) | 40 to 60% | 60 to 100% | 500 DPI | the text is 2.5 to 9 mm tall: 500 DPI keeps the small k numbers crisp |

- Air assist on, focus set to the ply surface.
- Put masking tape on the show faces before cutting if you want a cleaner finish (raster through the tape, then peel it). Otherwise wipe the smoke off with a barely damp cloth, and sand lightly with 220 grit.

## Kerf (decide from the test strip)

- Every cut is shifted by half the kerf: outlines grow by kerf/2, holes and slots shrink by kerf/2, so parts come out at their drawn size.
- **Default kerf 0.15 mm** (the files in this folder). Matching sets are in `kerf_0.10/` (looser) and `kerf_0.20/` (tighter).

How to read the test strip:
1. **Finger pairs.** Push each pair together at 90 deg by hand.
   - The right one goes in with firm thumb pressure and holds itself up, with no daylight in the joint.
   - If the 0.15 pair is loose, use `kerf_0.20/`. If you'd need a hammer, use `kerf_0.10/`.
2. **Holes.** **D3.2** should let a printed column peg (Ø3, on an upper column) drop in with no force: these holes locate the lid. **D3.0** should let a printed dowel (2.85) slide in with slight play; the glue does the holding.
3. **Thickness slots.** The slot your ply slides into snugly confirms the caliper reading.

## Thickness

- The shell's inside opening is always box + 1.0 mm, because the panel width is drawn from the thickness used to make the files. The lid's outline matches the shell's outside, so regenerate both together.
- With the default files (made for 3.175): with 2.9 ply the finger tips stand **0.275 proud** of the face (sand them flush); with 3.2 ply they sit 0.025 short. Below about 3.05, regenerate with `--t` (below) for flush corners. The shell's top tabs follow the same rule: with the default files they stand about **0.55 proud** of the lid top on 2.9 ply, 0.25 proud on 3.05, and sit 0.05 low on 3.2 (a glue line lowers them a little more). Sand proud tabs flush, or regenerate with `--t` and they come out flush.
- For flush corners, regenerate with the measured thickness (any Mac with Python 3, no installs):

```bash
cd tdf-ambient-display/cad
python3 tools/laser_gen.py laser/custom --kerf 0.15 --t 3.05
```

- The lid doesn't snap onto anything, so its thickness doesn't matter for the fit. The column pegs (3 tall) engage any laminate from 5.8 to 6.4.

## If your sheets aren't 12 x 24 in

- **Bigger** (24 x 18, 32 x 18, or a full bed): use the files as they are, with the page's top-left corner at the board's top-left corner. Or regenerate with the real page size so the preview matches:

```bash
python3 tools/laser_gen.py laser/custom --sheet 609.6x457.2
```

  The value is width x height in mm. The layout stays in the top-left 12 x 24 in area.
- **Smaller** (12 x 12): each shell wall (236 x 234 with tabs) and each lid layer (250 square) fits one per 12 x 12 sheet, so you need 6 sheets.
  1. Open the file in Illustrator (or the laser computer's software).
  2. Window-select one part with its engraving.
  3. Move it to the top-left of a 12 x 12 artboard.
  4. Delete the other part, and save as a new file.
  - Keep at least 5 mm from the board edge.
- **The optional inside-label files are mirrored about the 24 in page width**, for a board flipped left to right. On any other board width, regenerate them with `--sheet` set to that width, or skip them.
- Never scale a file when you re-nest it. Check that a known dimension still measures true (each window is 47.0 mm square).

## Cut order for the day

1. Test strip on the sheet-1 board. Measure it and choose the kerf folder (5 minutes of fitting).
2. Sheet 1 (shell N and S) on the same board, without moving it.
3. Sheet 2 (shell E and W).
4. Sheet 3 (lid).
5. Optional inside labels (before step 3 or 4: flip that board, run the BACK file, flip it back, then run the front file).

## Gluing (CA): summary

The full steps are in LASER_ASSEMBLY.md.

- **Lid laminate: PVA wood glue (recommended).** A thin, even film rolled or spread on L1, then L2 on the dowels and weights on top for 30 minutes. It has open time for a 250 mm frame and doesn't fog. CA alternative: gel or slow-set CA, glued one half at a time (50-odd dots take longer than CA's open time, so the first dots would skin over).
- **Shell corners: medium or gel CA, in dots, not a film.** Thin CA wicks into the end grain and runs onto the faces.
- **Optional accelerator:** mist it on the other face for a 5 to 10 s set. It can leave a white bloom on show faces, so use it only inside.
- **Self-locating joints:** every glued joint is fully located before any glue goes on.
  - The shell corners are finger joints.
  - The laminate is registered by 4 dowels in the corner holes, plus the 4 column-peg holes.
- **Dry fit everything first.** Glue only after the dry fit closes square.
- **CA fogs** (white haze) on nearby faces. Glue from the hidden side (inside the shell, and between the laminate layers), and mask the engraved faces with tape near the joints.
- **Hold times:**
  - 30 to 60 s of hand pressure per joint (10 s with accelerator).
  - Handle gently after 10 minutes.
  - Full strength after a few hours. Leave it overnight if you can, but the box can be assembled after 30 minutes.
