# Wave box: mechanism design (source of truth for CAD)

A 9 x 9 in box with a 4 x 4 grid of square pins that rise and fall in a **diagonal sine wave**. One stepper motor turns **one camshaft**; the data sets only the **speed** (three tiers: slow, okay, FAST; since Dec 7 only okay and FAST run, DECISIONS 013). Approved Nov 27, 2026 (DECISIONS 003 to 005).

Anyone modelling this in Fusion (the human by hand, or Claude through the Fusion MCP) builds from this file. If a value changes in Fusion, change it here too.

## Wood guide plates and base posts (Dec 5, 2026; DECISIONS 012): read this first

The 4 printed walls warped. They are **replaced by 4 printed base posts** at the middle of each edge, and **both guide plates are now laser-cut 2-layer ply laminates**. The motor mount (snap tabs broken) is glued. Spec: `docs/superpowers/specs/2026-12-05-wood-guide-plates-posts-design.md`. Everything else (cams, stack, shaft, bars, pins, bearing blocks, base, columns, shell, lid) is unchanged.

**Fusion status (Dec 5, evening): MODELLED and saved.** New components inside `Wave_Box` (none of the existing occurrences was moved):
- `Base_Post_N`, `Base_Post_S`, `Base_Post_W` (body `post_N/S/W`) and `Base_Post_E` (body `post_E`, with the wire tunnel), appearance WAVE_frame. Sketches `post_profile`, `peg_diamond`, `wire_tunnel`. Volumes equal `post_gen.py` (52644.8 and 51483.8 mm3).
- `Laser_Guide_Plate_Lower` (bodies `GPL_L1` z 55 to 58.175, `GPL_L2` to 61.35, double-D holes at fit 0.25) and `Laser_Guide_Plate_Upper` (`GPU_U1` z 90.35 to 93.525, `GPU_U2` to 96.7, round holes at fit 0.25), appearance WAVE_ply. Thickness and heights follow `ply_t`, `z_guide_lo` and `z_guide_hi + 2 ply_t - plate_t`; the hole sizes are drawn at fit 0.25 (the files the human cuts: D0.25 and R0.25), not yet driven by `fit_stem_ply`.
- `Box_Walls`, `Guide_Plate_Lower` and `Guide_Plate_Upper` are hidden, not deleted.
- New user parameters (after the ply group): `fit_stem_ply`, `post_w`, `post_r0`, `post_r1`, `post_lip_r0`, `post_lip_r1`, `post_lip_z0`, `post_lip_top`, `post_peg_a`, `post_peg_h`, `post_tun_r1`, `post_tun_u1`, `post_tun_h`. The extrude depths use them (`post_w`, `post_peg_h`, `post_tun_h`, `ply_t`); the sketch outlines were drawn from their values.
- **Known modelling offset:** `Plate_Columns` was not moved (a single occurrence with 8 bodies). With the 6.35 laminate the lower columns should sit 0.35 higher and the upper columns 0.7 higher, so in the model the lower column bodies overlap `GPL_L2` by 0.35 and the upper column bodies overlap `GPU_U2` by 0.7. On the real box the columns simply rest on the plates.
- Screenshot (shell and lid hidden, view "Wave Box upright"): `cad/renders/guide_posts_fusion.png`.

| Item | Design | Parameters (to add to Fusion, next to the other fit and ply values) |
|---|---|---|
| Base posts | 4 posts, section 24 (along the edge) x 14 (radial, r 95.6 to 109.6 from the box centre), from the base top (z -98) to the lower plate's underside (z 55), 153 tall. Same spots as the plate columns (r 101.6). Printed lying on a side face (the profile is one extrusion), no supports. Feet glued to the base with CA | `post_w` 24, `post_r0` 95.6, `post_r1` 109.6 |
| Post peg | A 2.2 square peg turned 45 deg (a diamond, 3.11 across the corners, so it prints with no overhang), 2.5 tall, into the plate's D3.2 column hole from below. The lower column pegs 3 into the same hole from above: 5.5 in total, under any laminate (5.8 to 6.4) | `post_peg_a` 2.2, `post_peg_h` 2.5 |
| Post lip | r 110.3 to 114.0, from z -99.9 up to z -88. It drops 1.9 into the old wall step (riser r 110.05, step floor z -100, base edge r 114.35), so each post locates radially, and the 4 lips together centre the plate (0.25 clear to the riser) | `post_lip_r0` 110.3, `post_lip_r1` 114.0, `post_lip_z0` -99.9, `post_lip_top` -88 |
| E post wire tunnel | The motor-wire groove (2.5 deep, 4.5 wide) bends under the E mid-edge (x 96 to 102, y 388 to 402). The E post has a 5 high tunnel at its foot, r 95.6 to 108.5 (the groove reaches r 107.55, found in the Fusion check) and from its south face (u -12) to u +6, open on the inner and south faces, so it never pinches the wires. The E post prints lying on its north face so the tunnel opens upward | `post_tun_r1` 108.5, `post_tun_u1` 6, `post_tun_h` 5 |
| Clearance (checked Dec 5, read-only, before modelling) | Post footprints 24 x 14 at N (x ±12, y 495.6 to 509.6), S (y 290.4 to 304.4), E (x 95.6 to 109.6, y 388 to 412), W (x -109.6 to -95.6), z -97.9 to 55: clear of every cam, the gear, end caps, spacers and shaft through a full turn in 15 deg steps, every bar and pin over ±30 mm of travel, and every static part (motor, mount, blocks, electronics, tray at x 21.7 to 108.8, y 424.4 to 483.6). **Rechecked in Fusion with the modelled posts (lips, pegs, E tunnel), Dec 5 evening:** 33 static bodies x 4 posts, 0 overlap; 13 rotating bodies (shaft, 7 cams, gear, end caps, spacers) x 4 posts x 24 angles (15 deg steps about the shaft axis) = 1248 checks, 0 overlap; 7 bars + 16 pins at z -30 to +30 in 5 mm steps x 4 posts = 1196 checks, 0 overlap; 16 pins over their full travel (top 135 to 160, 2.5 steps) x 4 plate layers = 704 checks, 0 overlap. Wire groove under the E post (void lifted 0, 0.3, 2.5, 4.9 mm into the tunnel): 0 overlap (0.0002 mm3 tangent sliver at the tunnel end) | |
| Laser guide plates | 219.6 square, same as the printed plates. Each plate is 2 identical layers of 1/8 in ply glued with PVA (laminate T = 2 `ply_t`, 5.8 to 6.4). Lower plate (sheet 4, layers L1 and L2): 16 **double-D** holes (round D 12 + 2 fit, flats at 5 + fit from the centre, facing E and W as on the printed P09). Upper plate (sheet 5, layers U1 and U2): 16 **round** holes. Both: 4 column holes D3.2 at r 101.6 mid-edge. The second layer is turned 90 deg on the board, so the grains cross. Engraved: plate and layer name, the fit, and N | `ply_t` 3.175, `fit_stem_ply` 0.25 (0.15 / 0.25 / 0.35 from the test strip), `dflat_depth` 1, `col_hole` 3.2 |
| Stem test strip | Sheet 6, cut first on the sheet-4 board: round and double-D holes at 0.15, 0.25 and 0.35 per side, plus column holes D3.2 and D3.4. The human picks the hole a pin slides through freely without rattling, then cuts sheets 4 and 5 with that number | |
| z stack | The lower plate's underside stays at z 55. Laminate T: lower plate 55 to 55 + T, lower columns on it, upper plate, upper columns, lid underside at **112 + 2T** (124.7 at nominal ply, was 124). The shell top (123.6) stays below the lid for any T from 5.8. The cap skirt chain is unchanged (the caps move up with the plates) | |
| Walls | `Box_Walls` hidden in Fusion, not deleted; P07, P08, P13, P14 retired. The ply shell now stands on the table around the base (inside 229.6, base 228.6) | |
| Printed guide plates | `Guide_Plate_Lower`, `Guide_Plate_Upper` hidden; P09, P10 retired (kept as a fallback) | |
| Motor mount | Its snap tabs broke. It sits on its old slots and is glued (CA or 5-minute epoxy) after the mesh gauge has set the centre distance. The ±1.5 motor slots take up any placement error | |

Files: posts `cad/print/2_box/base_post_x3.stl` and `base_post_E_x1.stl`, plate `cad/print/3_plates/P19_base_posts.3mf`. Laser sheets 4, 5 and 6 in `cad/laser/` (and `kerf_0.10/`, `kerf_0.20/`). Drawing: `cad/renders/base_post_section.png`. Fusion screenshot: `cad/renders/guide_posts_fusion.png`.

## Laser-cut ply lid and shell (Nov 28, 2026; DECISIONS 011)

The top plate becomes a **lid** and the shell a **4-wall ply box**. Both are cut from **1/8 in (3.175 mm nominal) plywood** on Dec 2. Everything else (pins, frame, snaps, mechanism) is unchanged PLA.

Fusion components, both appearance **WAVE_ply** (light wood):
- `Laser_Lid`: bodies `Lid_L1_bottom`, `Lid_L2_top`, `Lid_dowel_1..4`.
- `Laser_Shell`: bodies `Shell_N`, `Shell_S`, `Shell_E_port`, `Shell_W`.

Each has a vertical as-built slider from its seated position (`Laser_Lid_lift`, `Laser_Shell_lift`, 0 to 300 mm, positive = up), so you can drag the lid up first, then the shell. The printed `Top_Plate` and `Shell` are hidden, not deleted, and stay as an optional fallback.

Cut files are in `cad/laser/` (made by `cad/tools/laser_gen.py`). Fabrication and gluing: `cad/laser/LASER_NOTES.md` and `LASER_ASSEMBLY.md`. Pictures:
- `cad/renders/lid_shell_closed.png`
- `lid_shell_corner_closeup.png` (fingers, and tabs through the lid)
- `lid_shell_exploded.png`
- `lid_shell_section.png`
- `lid_shell_section_detail.png`

| Item | Design | Parameters |
|---|---|---|
| Ply thickness | One parameter for the sheet. Real 1/8 in ply is about 2.9 to 3.2: **measure with calipers** and pass the real value to `laser_gen.py --t` | `ply_t` 3.175 |
| Shell | A 4-wall sleeve, finger-jointed and glued with CA (self-locating), **modelled with the real fingers**: each Fusion body is extruded from the same outline as its laser file, minus kerf. It stands on the table and slides down over the printed walls with 0.5 clear per side, so the inside is box + 1.0 whatever the real thickness. The wall height is 227.6 (table to 0.4 under the lid). 9 finger segments of 25.3 per corner: N/S walls carry fingers on the even segments, E/W on the odd. **2 top tabs per wall** (20 wide, centred ±80, 6.75 tall) rise through the lid and end flush with its top, like a classic finger-jointed box. No clips. The cut edges have the dark appearance WAVE_ply_edge, so the fingers read light and dark as on real laser-cut ply | `ply_gap` 0.5, `ply_lid_gap` 0.4, `ply_tab_w` 20, `ply_tab_u` 80, outer `box_outer + 2 ply_gap + 2 ply_t` (235.95) |
| Port | The E wall of the shell has an **open-bottom slot**, v 31 to 81, 35 high. It covers the wall port (v 32 to 80, z -90 to -70) and the jack, and slides past plugged-in cables. Engraved "USB-C BOARD" (left) and "12V MOTOR" (right) | `ply_port_v1` 31, `ply_port_v2` 81, `ply_port_h` 35 |
| Lid | Two ply layers glued into one 6.35 laminate, **249.95 square**: it overhangs the shell by 7.0 all round. It sits on top like a case lid. Its underside rests on the printed wall tops and the upper column tops (z 124, the old top-plate datum). The shell's top edge is 0.4 lower, so the lid never sits on the shell. Both layers are identical: 16 windows 47 (webs 3.0), 4 column-peg holes Ø3.2 at 101.6, 4 dowel holes Ø3.0 at (±106, ±106), 4 closed clearance slots 9.6 x 3.2 for the wall hooks, and **8 tab slots 22 x 5.175** (1.0 clear per side around each tab). Every slot keeps at least 6.0 of ply to the lid edge (the `ply_lid_band`), at least 14 to a hook slot and 15 to a window. **No snaps** | `ply_dowel_d` 3, `ply_dowel_r` 106, `ply_tab_clear` 1, `ply_lid_band` 6 |
| Lid location (chain 4) | The lid is located **from the frame**, by the 4 upper-column pegs (Ø3, 3 tall) in its Ø3.2 holes. That's the same datum and the same `fit_col_peg` 0.1 as the printed top plate, so chain 4 (2.2 cap skirt) is unchanged: registration 0.65, margin 0.12. Laser hole positions (±0.1) are better than print (±0.15). Locating from the shell would add the shell-to-wall gap (0.5) and the finger-joint stack, so it was rejected. The shell's top tabs are deliberately loose in their slots (1.0 per side, more than the 0.5 shell float plus the finger-stack error), so they never fight the pegs | `col_peg_l` 3, `fit_col_peg` 0.1 |
| What the lid no longer does | It doesn't clamp anything. The upper guide plate stays down by its own weight (1.3 N against about 0.05 N of stem friction). The upper columns are pegged at both ends, and the lid's weight (about 0.8 N, 83 g) sits on them and the walls. The walls are held by the base rabbet, the tongues and the shell around them | |
| Wall hooks | Left on the walls (no reprint), unused. They pass through the lid's slots with 0.5 to 0.8 clearance; the beam tops (129.6) stay below the lid top (130.35) | unchanged |
| Laminate | Two layers because the 3 mm webs between the 47 windows are fixed by the pin pitch. A single 1/8 in layer gives 3 x 3.2 webs that snap across the grain, and a 236 mm frame that warps. Two layers with crossed grain (L2 is turned 90 deg on the sheet) give each web one long-grain layer, 6.35 of depth, and a flat lid. The 4 printed dowels 2.85 x 5 (`ply_dowel_x6.stl`, on P02) align the layers before gluing; they are shorter than any laminate (5.8 to 6.4), so they never stand proud | |
| Engraving | S (front): "iNaturalist observations per minute" / "slow < 100    okay 100 to 120    FAST > 120". N (back): "Wave Box" / "Cassius Palacio, TDF PhysComp, Dec 2026". E: the port labels. Lid top (L2): small k0..k6 and N. L1 glue face (hidden): "L1 BOTTOM LAYER", "glue face up, N edge at top", N. Optional inside labels on the shell (N BACK, S FRONT, E PORT SIDE, W LEFT, INSIDE, this side up + arrow) are in the `_BACK_engrave_optional` files. Engraving is in the cut files only, not modelled in Fusion | |
| Kerf | Every cut is offset by kerf/2 (outlines out, holes in). The default is `ply_kerf` 0.15; files for 0.10 and 0.20 are in `cad/laser/kerf_0.10/` and `kerf_0.20/`. Pick one from the test strip | `ply_kerf` 0.15 |

**Checks (Nov 28, with the fingers and tabs modelled):**
- Static check: 75 bodies, 0 interference. The tabs sit inside the lid slots without touching.
- Lid lowered from 40 mm onto the column pegs: clear at every height. The tabs and hooks pass through their slots.
- Shell lifted 0 to 240 mm after the lid is off: clear at every height, including the jack passing through the slot.
- Full sweep 0 to 345 deg with the lid and shell: 0 interference, cam heights exact.
- Fusion bodies equal the cut files (outline area x `ply_t`, kerf excluded):

| Part | Fusion (mm3) | Cut file (mm3) | Faces |
|---|---|---|---|
| Shell_N, Shell_S | 169322.4 each | 169322.4 | 46: 44 edges + 2 faces |
| Shell_E_port | 163256.3 | 163256.3 | 50 |
| Shell_W | 168812.5 | 168812.5 | 46 |
| Lid layer | 82667.1 each | 82667.1 | 126 |

- Data: `cad/sim/ply_check.json`, `sweep_lid.csv`.

## Printed-joinery redesign (Nov 28, 2026; DECISIONS 009): read this first

This section supersedes anything below about heat-set inserts, set screws, shaft collars, screws through the base, corner posts, the phasing card and shell magnets. Those notes stay below only as history. Fusion document: "Wave Box", component `Wave_Box`.

**Hardware (everything bought):**
- 1 round 8 mm rod cut to **255 mm** (`box_shaft_l`; its ends sit inside the end caps)
- 2 x 608 bearings
- 4 x M3 x 8 for the NEMA-17
- grease or PTFE

Nothing else.

| Joint | Design | Key parameters (defaults before coupon tuning) |
|---|---|---|
| Cam stack on the rod | Cams 0 to 6, the 60T gear and 2 end spacers slip on the round rod. Each cam's hub (25.36 long; cam 3's reaches the gear, the gear's reaches cam 4, cam 6 has none) ends in 3 tapered dog teeth that fit sockets in the next part's face. The teeth sit at 0, 110 and 235 deg, so a pair meshes only one way. Cam k's number is engraved on its face | `fit_bore` 0.15, `dog_h` 3, `dog_r_in`/`dog_r_out` 5/10.5, `dog_w` 30 deg, `dog_backlash` 0.15, `dog_taper` 8 deg, `dog_depth_extra` 0.4, `hub_long` = cam_spacing - cam_t |
| Axial stack | The stack runs from one 608 inner race to the other: end spacer, cams and gear, end spacer. Total end play is **0.8** (spacers 7.53 each). Each bearing sits against the block lip, held by a printed end cap pressed into the seat mouth (the seat is 2 deeper for it). The closed cap also captures the rod end | `end_play` 0.8, `spacer_od` 12, `seat_extra` 2, `cap_flange_d` 26, `fit_bearing` 0.10 |
| Pin to bar | A Ø6 x 7.5 peg on each stem drops into its bar: 6 straight, then a 1.5 x 45° **cone** to a Ø3 tip, so the pin's weight pushes the bar into line blind. Every bar hole has a 1 x 45° entry chamfer and is 8 deep (peg bottoms with 0.5 to spare; the bar is 12). The stem end has a 0.8 lead-in chamfer for the double-D hole. One snug hole per bar (at the stem nearest the bar centre); the others are slots ±0.6 along and ±0.35 across. The cone and stem chamfer are at the top when the pin prints cap-down, so they need no support | `peg_d` 6, `peg_l` 7.5, `peg_cone` 1.5, `hole_chamfer` 1, `stem_chamfer` 0.8, `fit_peg` 0.15, `peg_float` 0.6, `peg_float_x` 0.35 |
| Pin anti-rotation | **Double-D**: two opposite flats on each stem (1 deep, 40 long) in double-D holes in the lower guide plate only. The stem can't sit off a flat any more, so the turn is limited to ±2.7 deg | `dflat_depth` 1, `fit_dflat` 0.15 |
| Stems in plates | Round holes in both guide plates | `fit_pin` 0.4 |
| Plate registration | 4 lower and 4 upper spacer columns (8 x 4.6, at the middle of each edge) with Ø3 pegs into both plates. Lower plate, columns, upper plate, columns and top plate form one datum chain. Plate edges are 0.5 clear of the walls | `col_*`, `fit_col_peg` 0.1, `fit_post` 0.5 (now the plate-to-wall gap) |
| Caps in windows | Cosmetic, a closed box: the cavity is a cut around the stem, so every side wall is solid; it prints cap-down with the open end up, so there's no internal ceiling. Windows stay 47 (`pin_w` + 2 `fit_skirt`, webs exactly 3.0) and the cap is `pin_cap_w` **42.6**, so the effective skirt is 2.2 per side | `pin_cap_w` 42.6, `fit_skirt` 1.5 (window), `fit_dflat` 0.15 |
| Bearing blocks and motor mount to base | (Dec 5: the mount's tabs broke; it is now glued, DECISIONS 012.) Two cantilever snap tabs each, down through slots in the base. The barbs catch at `tab_catch` 2.5 above the base bottom; the underside recesses are `base_recess` **2.8** deep, so there's 0.3 of latch allowance (base web 3.2). Release from below. Both blocks register to the base slots. The mount tab stays 3.0 wide (the mount plate is only 5 thick) | `tab_t` 2.4 (mount 2.0), `tab_root` 12, `snap_undercut` 0.6, `fit_slot` 0.15, `tab_catch` 2.5, `base_recess` 2.8 |
| Walls | (Replaced by 4 base posts, DECISIONS 012; hidden in Fusion.) Sit 2 deep in a base rabbet (0.3 clear). **Only the lower ledges remain** (the upper ledges were removed so both plates drop in from the top; the upper plate rests on the lower columns only). The E/W walls end 0.3 short of the N/S walls, with full-height tongues (2 x 2) in N/S grooves (0.3 clear) | `rabbet_d` 2, `tongue_t` 2, `tongue_l` 2, `fit_frame` 0.3 |
| Top plate | (Now the laser-cut ply lid, located by the column pegs; see the section above. The hooks stay on the walls, unused.) The printed fallback snaps onto 4 hooks rising from the N/S walls. The beam is 1.6 x 8 and **flush with the wall's outer face**, so it prints on the bed with no supports. The barb is on its inner face, catch 14 from the root. The top plate has an open notch at its edge for each hook (beam + 0.15 inside, open outside, so the beam can flex outward), and the barb recess floor is 0.3 below the catch (latch allowance). It all sits under the shell lip. Release: push each barb outward from above | `hook_t` 1.6, `hook_w` 8, `hook_root_z` 114, `hook_u` 50, `snap_undercut` 0.6, `latch_allow` 0.3 |
| Shell panels | (Optional printed fallback; the ply shell replaces it.) Each panel hangs on its top lip over the top plate edge. 2 snap tongues per panel (12 x 22, U-slot in the panel) have barbs that click into 1 mm pockets in the wall's outer face. A finger notch at each tongue tip pulls it out to lift the panel off | `tongue_w` 12, `tongue_len` 22, `shell_snap_off` 60, `snap_undercut` 0.6 |
| Motor | 4 x M3 x 8 into the motor, through slots 3.4 x 6.4 in the mount plate (pilot hole 23 x 26), ±1.5 along the centre distance. The height is set **before the pinion goes on** (the pinion covers the screw heads), using the printed **mesh gauge** (`Mesh_Gauge`, 5 thick). The gauge is pinched between the underside of the 60T hub and the top of the bare motor shaft, and sets the centre distance to 67.8 (nominal 67.5 + 0.3 bias) | `motor_adj` 1.5, `gauge_bias` 0.4 (saddle centres; 0.3 net), `gear_backlash` **0.25**, pinion D-bore `fit_pinion` 0.05, `motor_shaft_flat` 4.5 |
| Electronics bay | Under the parent `Electronics`, in the NE corner on the base (see below) | |

**Snap strain** (PLA limit about 3 to 4%), using strain = 1.5 t y / L^2:

| Snap | Strain |
|---|---|
| Block tabs (t 2.4, y 0.6, L 15.5) | 0.9% |
| Mount tabs (t 2.0, L 15.5) | 0.75% |
| Top-plate hooks (t 1.6, L 14) | 0.73% |
| Shell tongues (t 3, L 22) | 0.56% |

Every beam lies in its part's print plane, so layers run along the beam.

**Tolerance table** (print ±0.15 on positions, ±0.1 on holes):

| Chain | Worst case | Allowance | Margin |
|---|---|---|---|
| 1 Gear centre distance (mesh gauge, +0.3 bias) | Closer: gauge print 0.1 + stack lifted in its bore 0.3 + pinion bore 0.05 + runout 0.1 = 0.55, minus 0.3 bias = 0.25. Farther: 0.55 | Jam at 0.25 / (2 tan 20°) = 0.34 closer; farther only adds backlash | 0.09. Checked in CAD: at −0.3 there's no interference (gap 0.016); at +0.55, gap 0.31 |
| 2 Bar to stems | 0.6 along, 0.45 across | Float ±0.6 along, 0.5 across | 0, 0.05 |
| 4 Cap corner in its window | Double D turns ±2.7° on a 21.3 half-width cap, adding 0.98; stem float 0.45; registration 0.65; total 2.08 | Effective skirt 2.2 | 0.12 |
| 5 Plate to plate (stems in 2 plates) | 0.65 | 2 x (0.4 − 0.05) = 0.7 | 0.05 |
| 5 Frame | Wall ends, tongues and rabbet 0.3; plates 0.5 from the walls on all four sides, centred | ≥ 0.3 | OK |
| 6 Shaft and bearings | Blocks register to the base slots, ±0.6 between them (0.14°); end play 0.8 | 608 allows about 0.17° | OK, but roll the rod to check it's straight |
| Snaps | Latch allowance 0.3 at every catch (top plate, blocks, mount); the shell tongues have 0.4 of pocket clearance | | OK |

**Electronics bay** (box frame, NE corner, behind the E wall):
- **Tray:** a breadboard tray (`Breadboard_Tray`, printed) drops onto 4 pegs in the base, so it lifts out for rewiring.
- **Placeholders:**
  (real purchased parts, Nov 28; the tray pocket is 83.6 x 56, 0.5 per side, and the board drops in)
  - half-size breadboard (Adafruit 64) 82.6 x 55 x 9.3; brands vary by about 0.5. Its top is at z -85.7
  - Feather ESP32 V2 52.3 x 22.8, on headers in the breadboard, PCB top 10 above the breadboard top. Its **USB-C faces the service port** (receptacle face at u 105.6, v 54, centre z -74.1)
  - A4988 (Pololu 1182) 15.2 x 20.3 on soldered headers, about 14 tall above the breadboard including the trim pot
  - 100 uF 25 V capacitor up to Ø8 x 12.5
  - jumpers arch about 15 above the breadboard
  - 12 V inline jack, assumed Ø12 x 45 (2 wires out): it sits in the port slot, mostly outside the box
- **Service port:** 48 x 20 through the E wall (v 32 to 80, z -90 to -70, centre v 56). The ply shell has an open-bottom slot over it, v 31 to 81, from the table to z -69 (50 wide, 35 high). A straight USB-C plug (overmold 12 x 7, 20 to 30 long) reaches the Feather through both. Engraved beside it: **"USB-C BOARD"** (left) and **"12V MOTOR"** (right).
- **Power:** the Feather is powered over USB-C from outside (USB charger or the kit's 5 V battery). The kit's 5 V 2 A brick stays outside the box. **Never plug a 12 V barrel into anything on the board side.**
- **Wiring:** motor wires run in a 4.5 x 2.5 groove in the base from behind the motor to the tray's wire notch, clear of the stack, gears and pinion. The 4 AWG24 leads (OD about 1.4) lie as a 2 x 2 bundle, 2.8 square, so they stand 0.3 proud of the 2.5 groove; nothing rests on the groove, so that's fine (checked in CAD). 4 in one row (5.6) would not fit the 4.5 width.
- **Checks with the real parts (Nov 28):**
  - Vertical clearance above the breadboard top (z -85.7), over the whole tray footprint at every cam angle: at least 74.9 (cam 3 at 90 deg), then 98 to the bars and 103 to the pins. The 20 needed for jumpers (15), the A4988 with its pot (14) and the cap (12.5) is easily met.
  - USB-C: the receptacle face is at u 105.6. A straight plug runs 12.4 from there to the shell's outside face (u 117.98), through the wall port and the shell slot. A 12 x 7 overmold centred on the receptacle (z -77.6 to -70.6) clears the wall port top by 0.6 and the shell slot top by 1.6, so it goes in straight but with little to spare vertically. If the Feather sits higher than 10 on its headers, use a slim or right-angle USB-C plug.
  - Static check with the new placeholders: 0 interference. The shell still lifts off past the jack.
- **Vents:** 5 vent slots above the port.

**Verification (Nov 28):**
- **Full sweep:** camshaft 0 to 345 in 15 deg steps, driven through the joints (motor at twice the angle through the gear link), with every part including the shell, electronics, columns, end caps and spacers. No interference. Measured cam heights equal expected to 0.000 mm. The wave table is identical to the pre-redesign one, so the dog teeth reproduce the phasing.
- **Gear mesh:** 36 positions, no interference, minimum tooth gap 0.117 per side (backlash 0.25).
- **Dog keys:** a cam turned 1 deg off touches its neighbour, 2 deg off overlaps 1 mm³, and every other angle (including 110, 125 and 235 deg) collides. See `cad/sim/sweep_joinery.csv`, `gear_mesh_joinery.csv` and `dog_key_test.csv`.

**Bambu X2D:** all parts are under 250 x 250 x 255. Keep X-Y hole and contour compensation at 0 (coupon 1 tunes the fits); elephant foot compensation 0.15. Settings are in `cad/print/PRINT_NOTES.md`.

## How it works

In a diagonal wave, pins on the same anti-diagonal (row + col = k) move together. A 4 x 4 grid has 7 of them, holding 1, 2, 3, 4, 3, 2, 1 pins, and every anti-diagonal's midpoint lies on the main diagonal. So:

```
 top view                               section along the shaft
 ┌──────────────────┐
 │ ▢    ▢    ▢    ▢╱│                    pins   ▮  ▮  ▮  ▮  ▮  ▮  ▮      (slide in 2 guide plates)
 │ ▢    ▢    ▢   ╱▢ │                    bars   ═  ═  ═  ═  ═  ═  ═      (k = 0..6, rest on cams by gravity)
 │ ▢    ▢   ╱▢    ▢ │                    cams   ◯  ◯  ◯  ◯  ◯  ◯  ◯      (round discs, off-centre by e)
 │ ▢   ╱▢    ▢    ▢ │                    shaft ━━━━━━━━━━━━━━━━━━━━━━━   (8 mm, two 608 bearings)
 │ ╱ ▢    ▢    ▢    ▢ │                      ▲
 └──────────────────┘                    2:1 gear pair  ←  NEMA-17 stepper
   ╱ = shaft, corner to corner
```

- **Shaft** runs along the main diagonal, under the pin field.
- **7 cams** are round discs bored off-centre by `cam_ecc`. A round eccentric under a flat follower gives pure sine motion: height = e x cos(angle + k x phase). No cam profile to get wrong.
- **7 bars** (k = 0..6) lie along the anti-diagonals, perpendicular to the shaft, each resting at its centre on cam k. Each bar carries every pin on its anti-diagonal. Bars k = 0 and 6 are a single pin each (the pin's foot sits on the cam).
- **Pins** are a hollow 44 mm square cap (the visible box) with a **round stem (Ø12) inside**. The stem slides through two guide plates with round holes and is screwed to its bar. The square cap passes through the top plate with a loose cosmetic clearance and never guides, so it cannot rack or bind (DECISIONS 008). The stems keep each bar level; gravity returns everything. No springs, no rods, no linkages.
- **Phase:** cam k is rotated k x `phase_step`. With `phase_step` = 360/7 the diagonal shows exactly one full wavelength.

## Why this will not jam like the turntable dragon (LESSONS)

| Dragon failure | Rule here |
|---|---|
| Six cams + rods + guides, tolerances stacked | One shaft. Round eccentrics (print true). Bars rest on cams by gravity, so nothing is over-constrained. The only precision fit is the round stem in its guide holes, set by coupon 1. Square caps never touch the top plate. |
| Problems found the night before critique | Build order below: coupon, then one wave line by hand, then the full box, all on Dec 2 before the Dec 3 demo; clearance lives in the plates so a bad fit means reprinting two plates, not every part. |
| Weak power (USB gave about 3 V) | NEMA-17 on its own 12 V supply through an A4988, common ground with the Feather. Torque margin about 25x (below). |
| Sliding parts rubbing | Shaft in two 608 bearings. Cam rim is the only sliding contact: grease it, and if it drags, wrap the cam in a bearing (see Open questions). |

## User parameters (create these in Fusion: Modify > Change Parameters)

All lengths in mm unless noted. **Fit values are grouped first**: change them after the coupons, and every part updates.

| Name | Value | Meaning |
|---|---|---|
| `fit_pin` | 0.30 | Clearance per side, round stem in its guide holes (coupon 1 picks 0.2 / 0.3 / 0.4) |
| `fit_skirt` | 1.0 | Cosmetic clearance per side, square cap in the top plate window (never guides) |
| `fit_bore` | 0.15 | Cam bore on the 8 mm shaft (snug, then pin or grub screw) |
| `fit_bearing` | 0.10 | 608 bearing press fit in its block (coupon 1) |
| `insert_d` | 4.0 | Hole for standard M3 x 5.7 mm brass heat-set inserts (coupon 1 tests 3.9 / 4.0 / 4.1) |
| `insert_depth` | 6 | Insert hole depth |
| `box_outer` | 228.6 | 9 in square footprint |
| `wall` | 4 | Box wall thickness |
| `grid_n` | 4 | Pins per side |
| `pin_pitch` | 50 | Pin centre-to-centre spacing |
| `pin_w` | 44 | Pin square width (gap = pitch - width = 6) |
| `pin_cap_h` | 35 | Height of the visible square cap (skirt) |
| `pin_wall` | 1.6 | Cap wall and top thickness |
| `pin_proud` | 5 | Lowest the cap top ever sits above the top plate |
| `stem_d` | 12 | Round guide stem inside each pin |
| `stroke` | 25 | Pin travel, top to bottom (about 1 in) |
| `cam_ecc` | stroke / 2 | Eccentric offset e = 12.5 |
| `shaft_d` | 8 | Shaft diameter (608 bearing bore) |
| `cam_r` | 25 | Cam disc radius (must be at least cam_ecc + shaft_d/2 + 6) |
| `cam_t` | 10 | Cam disc thickness |
| `cam_spacing` | pin_pitch / sqrt(2) | Cam spacing along the shaft = 35.36 |
| `phase_step` | 360 / 7 deg | Rotation between neighbouring cams |
| `bar_w` | 12 | Bar width (bars are 35.36 apart, so gap is about 23) |
| `bar_t` | 12 | Bar thickness |
| `plate_t` | 6 | Guide plate thickness (top plate: `top_plate_t`) |
| `z_guide_lo` | 55 | Bottom of the lower guide plate, above the shaft axis |
| `z_guide_hi` | 90 | Bottom of the upper guide plate |
| `z_top` | 130 | Top surface of the top plate |
| `gear_ratio` | 2 | Stepper to shaft reduction (one gear pair) |
| `motor_shaft_d` | 5 | NEMA-17 shaft (pinion bore) |
| `motor_hole_pitch` | 31 | NEMA-17 M3 mounting hole square (verify on arrival) |

Added in Fusion while modelling coupon 1 and the one-line rig (Nov 27). Fit and hardware values:

| Name | Value | Meaning |
|---|---|---|
| `fit_post` | 0.20 | Rig post clearance per side in the guide plate holes |
| `m3_clear` | 3.4 | M3 clearance hole |
| `top_plate_t` | 6 | Top plate thickness (raised from 4 on Nov 27: the full-box windows leave 4 mm webs) |

Derived:

| Name | Value | Meaning |
|---|---|---|
| `line_pitch` | pin_pitch x sqrt(2) = 70.71 | Pin spacing along one line (stems at ±35.36 and ±106.07 on line 3) |
| `pin_len` | z_top + pin_proud - (cam_r - cam_ecc + bar_t) = 110.5 | Pin top to stem end |
| `rig_k` | 3 | Line modelled in the rig |
| `bar_z0` | cam_r + cam_ecc x cos(rig_k x phase_step) = 13.74 | Bar bottom at the modelled cam angle |

Full box, gears and fixes (added Nov 27, all in Fusion):

| Name | Value | Meaning |
|---|---|---|
| `dflat_depth` | 1 | Anti-rotation D-flat on every stem (1 mm deep, `dflat_l` 40 from the stem end); matching D-holes in `Guide_Plate_Lower` only |
| `bar_chamfer` | 1 | Bar underside edge chamfer (elephant's foot clearance at the cam hub) |
| `collar_d`, `collar_w`, `collar_face_d`, `collar_face_t` | 20, 8, 11, 1 | Shaft collars |
| `gear_module` | 1.5 | Spur gear module |
| `gear_teeth_pinion` | 30 | Pinion teeth |
| `gear_teeth_shaft` | gear_teeth_pinion x gear_ratio = 60 | Shaft gear teeth |
| `gear_pa` | 20 deg | Pressure angle |
| `gear_backlash` | 0.12 | Total backlash at the pitch circle (tooth thinned by half each) |
| `gear_face_w` | 8 | Face width |
| `gear_cd` | gear_module x (30 + 60) / 2 = 67.5 | Centre distance (motor axis directly below the camshaft) |
| `gear_x`, `gear_hub_l`, `gear_hub_d`, `pinion_hub_d` | 15, 6, 22, 18 | Gear position along the shaft (between cam 3 and cam 4) and hubs |
| `motor_w`, `motor_len`, `motor_pilot_d`, `motor_shaft_l` | 42.3, 34, 22, 24 | NEMA-17 (Adafruit 324 datasheet: body 34 long, face 42.3, pilot 22, shaft Ø5 x 24 with a flat, holes 31 square, M3 4.5 deep, bare AWG24 leads about 20 to 30 cm) |
| `mount_x0`, `motor_mount_t`, `mount_flange_t`, `mount_flange_l`, `mount_w` | 30.5, 5, 6, 30, 50 | Motor mount |
| `z_box_base`, `box_base_t` | -98, 6 | Box base (deep enough for the motor below the shaft) |
| `box_block_x`, `box_block_t`, `box_block_w`, `box_foot_x`, `box_foot_top` | 122, 12, 30, 100, -45 | Full-box bearing blocks (L-shaped: the foot reaches in under the end cams, below their envelope) |
| `box_shaft_l` | 278 | Box camshaft |
| `box_post_w` | 10 | Corner posts |
| `rib_d`, `rib_t` | 6, 4 | Wall ledges that carry the guide plates |

Lines 0 and 6 have a 32 mm stub bar (`Bar_0`, `Bar_6`) so the cam contact point (which moves ±12.5 sideways) always lands on a flat. (History: the bars once had countersunk M3 x 16 screws; since DECISIONS 009 the pins peg into the bars with cone-tipped pegs and there are no screws except the 4 x M3 x 8 at the motor.) Cam 6's hub faces inboard so it clears the bearing block. The full-box frame is also the Dec 2 line-3 test frame; the separate rig frame is not printed.

Removable shell (added Nov 27):

| Name | Value | Meaning |
|---|---|---|
| `shell_t` | 3 | Shell panel thickness |
| `shell_clear` | 0.5 | Gap between the shell and the box walls |
| `shell_lip`, `shell_lip_t` | 5.5, 2 | Top lip that hangs each panel on the top plate edge (stops short of the M3 heads) |
| `shell_floor_gap` | 1 | Panel bottom edge above the table |
| `magnet_d`, `magnet_depth_wall`, `magnet_depth_shell`, `magnet_z`, `magnet_off` | 6.2, 3.2, 2.5, -85, 70 | 6 x 3 mm magnet pockets: 2 per wall (outer face) and 2 per panel (inner face), facing each other |
| `port_w`, `port_h`, `port_v`, `port_z` | 48, 20, 56, -90 | Service port through the E wall: v 32 to 80, z -90 to -70 (USB-C cable to the Feather, 12 V inline jack). The ply shell's slot over it is `ply_port_v1`/`ply_port_v2`/`ply_port_h` 31/81/35 |
| `vent_w`, `vent_h`, `vent_z`, `vent_pitch` | 3, 25, -65, 8 | 5 vent slots above the port, for the A4988 |

The shell is four flat panels (`Shell_N`, `Shell_S`, `Shell_E`, `Shell_W`) under one parent component `Shell` in `Wave_Box`, colour `WAVE_shell` (warm white). Each panel **hangs from the top plate edge by its top lip** and is held against the wall at the bottom by 2 magnets, so it **lifts straight up and off without tools**, one panel at a time. N/S panels cover the corners; E/W panels fit between them. The top plate and pins stay visible; the lip frames the top plate. The panels are separate (no joinery needed); each fits a 256 bed. With the shell on, the full 0 to 360 deg sweep has no interference (`cad/sim/sweep_shell.csv`), and the lip is 11.8 mm clear of the nearest cap. Electronics bay: on the base in the NE corner, behind the E-wall port.

**Toggle in Fusion:** expand `Wave_Box` in the browser and click the eye icon on `Shell` (one click hides or shows all four panels). No named views or configurations were made: named views only store the camera, not visibility.

Rig and part details: `bar_end` 10 (bar beyond outer stems), `cam_hub_d` 22 and `cam_hub_l` 8 (set-screw hub on the cam), `shaft_l` 140, `block_x` 45, `block_t` 14, `block_w` 44, `block_top` 20, `z_base` -45, `base_t` 8, `base_l` 280, `base_w` 110, `base_chamfer` 20, `rig_plate_l` 290, `rig_plate_w` 76, `rig_chamfer` 12, `rig_post_x` 25, `rig_post_y` 130, `post_w1` / `post_w2` / `post_w3` 18 / 14 / 10 (stepped posts: the lower guide plate rests on the 18 shoulder, the upper on the 14 shoulder, the top plate on the 10 top).

Derived z-stack (shaft axis z = 0): the cam top moves 12.5 to 37.5, so the bar bottom moves 12.5 to 37.5 and the bar top 24.5 to 49.5. Pin tops move from z_top + 5 = 135 to 160; the stem runs about 110.5 below the pin top to the bar. At full height the cap skirt bottom is at 125, still inside the top plate, so the stem never shows. Pins on one line are `pin_pitch` x sqrt(2) = 70.71 apart and stay rotated 45° to the shaft.

Derived checks: pin field spans 3 x 50 + 44 = 194 inside about 220 of interior. Shaft span between end pins along the diagonal is 3 x 50 x sqrt(2) = 212; with bearing blocks the shaft is about 260, inside a 311 interior diagonal.

## Components (Fusion browser names) and assembly colour code

Assign these appearances in Fusion so the model reads like the build instructions: **cam k, bar k and the pins on line k share one colour**, so assembly is "red cam under red bar".

| k | Pins on line | Colour (appearance) | Components |
|---|---|---|---|
| 0 | 1 | Red | `Cam_0`, `Pin_0_0` |
| 1 | 2 | Orange | `Cam_1`, `Bar_1`, `Pin_0_1`, `Pin_1_0` |
| 2 | 3 | Yellow | `Cam_2`, `Bar_2`, 3 pins |
| 3 | 4 | Green | `Cam_3`, `Bar_3`, 4 pins |
| 4 | 3 | Blue | `Cam_4`, `Bar_4`, 3 pins |
| 5 | 2 | Indigo | `Cam_5`, `Bar_5`, 2 pins |
| 6 | 1 | Violet | `Cam_6`, `Pin_3_3` |

Drive train and structure: `Gear_Stepper` (pinion) **white**, `Gear_Shaft` **black**, `Shaft` and `Bearing_*` **steel grey**, `Box`, `Top_Plate`, `Guide_Plate_Lower`, `Guide_Plate_Upper`, `Bearing_Block_*`, `Coupon_1`, `Rig_*` **neutral light grey**, `Laser_Lid` and `Laser_Shell` **WAVE_ply light wood** (the real ply), `Stepper_NEMA17` and `Feather` as imported or simple placeholder bodies.

These are assembly colours in CAD only. The pins' finished look (a colour gradient wrap showing height) is a separate design layer, decided later.

## Joints to model (for your motion study)

- `Shaft` to box: **revolute** about the shaft axis, driven (this is the input).
- `Cam_k` to `Shaft`: **rigid**, rotated k x `phase_step`.
- `Gear_Stepper` to `Gear_Shaft`: **motion link** at `gear_ratio`.
- Each `Pin` and `Bar`: **slider** (vertical). Bar height follows its cam. Fusion's contact sets are fiddly for cam followers, so the simplest simulation is to drive each bar slider from the shaft angle (a motion link or a parameter expression: z = cam_ecc x cos(angle + k x phase_step)). Verify which method this Fusion version supports before relying on it.

## Build order (each step must pass before the next)

The human is off campus until **Wed Dec 2** but can send prints remotely, so everything prints before Dec 2 and gets checked on Dec 2. **Fit clearance lives only in the plate holes** (pins, cams and bars are printed at nominal size), so if coupon 1 shows the fit is wrong, only `Guide_Plate_Lower` and `Guide_Plate_Upper` are reprinted, not 16 pins.

1. **Now (remote):** model everything in Fusion: coupon 1, the module test rig, the full mechanism. Export print plates.
2. **Now (remote print):** coupon 1, plus all pins, cams, bars, gears and frame parts at nominal size, plus the plates at the middle clearance (`fit_pin` 0.3).
3. **Wed Dec 2, campus:** collect the prints and the Jacobs order. Measure coupon 1. If 0.3 is wrong, change `fit_pin` and reprint only the two guide plates (fast). Press the 608s into the full-box bearing blocks, slide the shaft through, and fit a **collar outboard of each bearing** (raised face against the inner race, set screw on the rod). Assemble **one line first, in the full box's own frame** (cam 3, bar 3, 4 pins; no separate rig frame) and turn it by hand: smooth for 10 minutes, no binding at any angle. Then all 7 lines, by hand, then on the NEMA-17. Wire the A4988 with its capacitor.
4. **Thu Dec 3: prototype demo** (it does not have to be finished). Fallback: one wave line on the motor at all three speeds.
5. Dec 4 to 7: enclosure and finish (3D-printed body, laser-cut faces, heat-set inserts [C24]), pin colour wrap, final data source, 1-hour run at FAST. **Showcase Tue Dec 8**, arrive 11:00.

## Motor, speeds and torque

Bought Nov 27 from the Jacobs store (DECISIONS 007): NEMA-17 stepper, A4988 driver, 12 V 1 A adapter, inline 5.5 x 2.1 mm jack.

- **Motor:** NEMA-17, 200 steps/rev, 12 V 350 mA, 4-wire bipolar, 5 mm shaft, 42 mm square body, M3 mounting holes on a 31 mm square (check the datasheet on arrival).
- **Driver:** A4988 carrier. VMOT from the 12 V adapter, with a **100 uF 25 V+ electrolytic capacitor across VMOT and GND right at the driver** (stripe to GND; do not power it without one). Logic VDD from the Feather's 3V pin, common ground with the Feather. STEP and DIR to two Feather GPIOs (the firmware-builder picks them; avoid strapping pin 12). Set the current limit to about 0.35 A with the trim pot before running the motor. Microstepping 1/8 or 1/16 (MS pins) for quiet, smooth motion.
- **Gear pair:** `gear_ratio` 2:1, printed involute spur gears, module 1.5, 20 deg pressure angle, 30 and 60 teeth (pitch diameters 45 and 90, centre distance 67.5), 0.12 mm backlash, 8 mm face. The shaft gear sits **inboard, between cam 3 and cam 4** (x = 15 to 23 mm along the shaft), and the NEMA-17 hangs **directly below the shaft** at the centre distance, its body under cams 4 and 5 and clear of their swept envelope (radius 37.5) by 8.9 mm. Why: the box corners are only about ±16 mm wide beyond the end cams, so neither a gear nor a motor fits outboard of the bearings; the gap between a cam hub and the next bar is 16 mm, enough for an 8 mm gear face plus its 6 mm hub. Pinion bore 5.3 with an M3 set screw in a heat-set insert; the shaft gear hub the same way on the 8 mm rod.
- **Cams lock to the shaft** with an M3 heat-set insert in each cam hub and an M3 x 6 set screw onto the rod. The shaft is located axially by **two printed collars** (`collar_d` 20 x `collar_w` 8, bore 8 + 2 x `fit_bore`, radial M3 insert and set screw, Ø11 x 1 raised face that presses only the bearing's inner race), one outboard of each 608. The seats open outboard and the Ø14 lip is inboard, so each collar pushes its bearing onto the lip. Cam phase is set by eye at assembly (k x `phase_step`); print a phasing jig if that proves fiddly. Use the insert size from coupon 1.
- **Torque check (from the CAD volumes, Nov 27):** pin 24.6 cm3, bars 4.5 / 14.4 / 24.4 / 34.4 cm3 (lines 0 and 6 / 1 and 5 / 2 and 4 / 3). At PLA 1.24 g/cm3 and about 30% effective fill, the lines weigh 10.8, 23.7, 36.6, 49.4, 36.6, 23.7, 10.8 g. The worst net gravity torque is 0.80 N cm at the shaft (camshaft at 116 deg), so 0.40 N cm at the motor. Even printed solid (1.24 g/cm3) it is 2.66 N cm at the shaft, 1.33 N cm at the motor, against about 20 N cm holding torque: 15x to 50x margin before friction. The 7 equal cams cancel exactly. Friction and binding, not motor torque, are the real risk.
- **Speed tiers at the shaft** (one revolution = one full wave pass). Start here and tune by eye on the module rig; the motor can go much faster:
  - slow: 2 rpm (a wave every 30 s). UNUSED since Dec 7: it jittered on the assembled box (DECISIONS 013)
  - okay: 12 rpm (every 5 s). Changed Dec 4 on the bench: 6 and 8 rpm sat on the motor's resonance and it twitched back and forth.
  - FAST: 20 rpm (every 3 s)
- **Power:** the 12 V adapter feeds only the A4988; the Feather stays on USB-C. Ground shared.

## Open questions (decide on the module rig, not now)

- **Cam friction:** if the PLA rim on the PLA bar drags or squeaks, grease it first. A 6806 bearing on the cam cannot fit (the shaft reaches 16.5 mm from the cam centre). The contingency is a **608 roller follower** under each bar (a 608 on an M8 or 8 mm pin in a small yoke on the bar underside) riding on the cam rim; that changes `bar_t` and the z-stack.
- **Stepper noise:** A4988 steppers whine at some speeds. If a tier sounds bad, shift its rpm slightly or use 1/16 microstepping; a TMC2209 driver is the quiet drop-in upgrade.
- **Stem fit:** if the stems bind at 0.3, try 0.4 (reprint only the two guide plates). Grease or a dry PTFE spray helps PLA on PLA.
- **Noise:** rubber grommets under the motor mount, and check it in a quiet room.
- **Data source** for the three tiers: not chosen yet (it does not change the mechanism).
