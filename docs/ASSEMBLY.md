# Wave box: mechanical assembly (Dec 2)

This guide is for the bench on Tue Dec 2. Work through it in order, and tell the Claude chat after each numbered section (and right away if anything binds or doesn't fit). Electronics are in [WIRING.md](WIRING.md); this guide only sends you there at step 7.

Part names match the Fusion model "Wave Box". Plate names match `cad/print/3_plates/PLATES.md`. Reference views: `cad/renders/box_iso.png`, `box_section_along_shaft.png` (all cams, bars and gears in a row), `gears_closeup.png`, `box_top.png`.

## Orientation words used below

Look down on the box with the pin grid square to you:

```
            N wall (long, P06/P07)  = row 0 side
        +-----------------------------------+
        | P00  P01  P02  P03 |              |   P00 = Pin_0_0 (red, line 0)
   W    | P10  P11  P12  P13 |    E wall    |   P33 = Pin_3_3 (violet, line 6)
  wall  | P20  P21  P22  P23 |  (short,     |
 (short)| P30  P31  P32  P33 |   P13/P14)   |   The camshaft runs corner to corner,
        +-----------------------------------+   NW (cam 0) to SE (cam 6).
            S wall (long)

   NW corner = cam 0, Collar_2, Bearing_Block_2  ("cam 0 end")
   SE corner = cam 6, Collar_1, Bearing_Block_1  ("cam 6 end", the end the motor body points to)
```

- **Lines:** line k is the anti-diagonal of pins with row + column = k. Its bar sits across the shaft, right above cam k.
- **Colours:** cam k, bar k and the pins of line k share a colour. Red 0, orange 1, yellow 2, green 3, blue 4, indigo 5, violet 6.

---

## 0. Before you start

### 0.1 Parts checklist (all printed from plates P01 to P14)

| Part | Qty | Plate |
|---|---|---|
| Pin (cap + stem, D-flat) | 16 | P02, P11 |
| Cam (identical, phase set at assembly) | 7 | P04 |
| Bar 3 (4 holes) | 1 | P03 |
| Bars 2 and 4 (3 holes) | 2 | P03 |
| Bars 1 and 5 (2 holes) | 2 | P03 |
| Bars 0 and 6 (32 mm stubs, 1 hole) | 2 | P03 |
| Box post (10 x 10 x 222) | 4 | P03 |
| Collar (raised Ø11 face on one side) | 2 | P03 |
| Bearing block (L-shaped) | 2 | P04 |
| Motor mount (L bracket) | 1 | P04 |
| Box base | 1 | P05 |
| Long walls (N/S) | 2 | P06, P07 |
| Short walls: E (service port and vents) and W | 1 + 1 | P13, P14 |
| Guide plate lower (**D-shaped holes**) | 1 | P08 |
| Guide plate upper (round holes) | 1 | P09 |
| Top plate (16 square windows) | 1 | P10 |
| Gear 60T (shaft, black) and gear 30T (pinion, white) | 1 + 1 | P12 |
| Shell panels N/S, E (with port), W (optional, cosmetic) | 2 + 1 + 1 | P15 to P18 |

### 0.2 Hardware checklist

| Item | Qty | Goes in |
|---|---|---|
| 608 bearing | 2 | bearing blocks |
| 8 mm rod, cut to **278 mm** | 1 | camshaft |
| M3 x 5.7 heat-set insert | 41 (+3 for the coupon) | step 1 |
| M3 x 16 **countersunk** | 16 | bars to pin stems, from below |
| M3 x 8 socket head | 14 | 10 up through the base, 4 for the motor |
| M3 x 10 socket head | 4 | top plate into the posts |
| M3 x 6 set screw | 11 | 7 cams, 2 collars, 2 gears |
| 6 x 3 mm disc magnet | 16 | shell: 2 per box wall, 2 per shell panel (step 6.5) |
| NEMA-17, A4988 and so on | | see WIRING.md |

### 0.3 Tools
- Soldering iron with an M3 insert tip (or a flat old tip), about 220 deg C for PLA
- Digital calipers
- Hex keys: 1.5 mm (set screws), 2 mm (countersunk M3), 2.5 mm (M3 socket head)
- Multimeter (for WIRING.md)
- Grease (white lithium or silicone) or dry PTFE spray. **PTFE is better on the stems**, because grease collects dust.
- Fine file or deburring tool, a marker, masking tape
- A bench vise or a big C-clamp, plus a socket about 21 mm across (presses on a bearing's outer race)
- Printer paper, glue stick and thin card for the phasing card (step 3.4)

### 0.4 Measure coupon 1 FIRST (P01), and report the results before assembling

The fits live in a few parameters. If one is wrong, the fix is a quick reprint of the affected parts, so measure before you build anything.

| Test on the coupon | How to test | Result sets | If it changes, reprint |
|---|---|---|---|
| **STEM** holes 0.2 / 0.3 / 0.4 | Push the test stem through each hole. Pick the **smallest** that slides freely under its own weight with no wobble you can feel | `fit_pin` (now 0.3) | P08 + P09 (guide plates) |
| **608** seats +.05 / +.10 / +.20 and the separate **21.95** block | Push a 608 in by thumb. +.10 should slide in snugly; 21.95 needs the vise. Pick the snuggest that still goes in without cracking. The collars retain the bearing, so a slip fit is fine | `fit_bearing` (now +0.10) | P04 (blocks) |
| **BORE** .10 / .15 / .25 | Slide the 8 mm rod through. Pick the snuggest that still slides with no rock | `fit_bore` (now 0.15) | P04 (cams), P03 (collars), P12 (60T gear) |
| **M3** insert holes 3.9 / 4.0 / 4.1 | Melt an insert into each. Pick the one that goes in straight and holds | `insert_d` (now 4.0) | everything with inserts (ask Claude first) |
| **SKIRT** window | Drop the test ring through it | `fit_skirt` (now 1.0) | P10 (top plate) |

Also measure and report:
- the real NEMA-17 body length (the model assumes 40 mm)
- the rod diameter (should be 7.98 to 8.00)
- any visible elephant's foot on the bars and cams

**Stop and tell Claude these numbers before step 1.**

---

## 1. Heat-set inserts (41)

**Tool:** soldering iron with insert tip, M3 x 5.7 inserts, pliers, a flat surface.

| Part | Inserts each | Total | Where |
|---|---|---|---|
| Pin | 1 | 16 | the end of the stem (the end away from the cap) |
| Cam | 1 | 7 | radial hole in the hub (it points at the cam's high point) |
| Collar | 1 | 2 | radial hole in the side |
| Gear 60T | 1 | 1 | radial hole in the hub |
| Gear 30T | 1 | 1 | radial hole in the hub |
| Bearing block | 2 | 4 | bottom face |
| Box post | 2 | 8 | one in each end |
| Motor mount | 2 | 2 | bottom of the foot |

1. Set the part on a flat surface with the hole pointing **straight up**. Clamp or tape small parts so they can't tip.
2. Rest the insert on the hole, knurled end down, and lower the hot tip onto it. Let it sink under its own weight plus light pressure. **Don't force it.**
3. Stop when it sits flush or 0.2 mm below the surface. Lift the iron straight up.
4. While it's still soft, press it flush with something flat and cold (the side of the pliers) for a few seconds. **Let it cool fully before loading it.**
5. Radial holes (cams, collars, gears) sit on a curved surface. Rest the part in a vise jaw or on a folded towel so the hole points straight up. **A crooked insert in a cam or collar makes the set screw miss the rod.**
6. Pin stems: stand each pin cap-down, stem up. The stem is a long lever, so hold it vertical with your other hand. **Check that no melted plastic has entered the insert threads**: run an M3 screw in once by hand.
7. Posts: one insert at each end.

Photograph a few finished inserts, close up.

---

## 2. Bearings into the blocks, blocks and posts onto the base

**Parts:** 2 bearing blocks, 2 x 608, box base, 4 posts, 8 x M3 x 8.
**Tools:** vise and socket, 2.5 mm hex key.

```
   bearing block, section through the bearing (L-shape: the foot points to the box centre)

   corner side                         box centre side
   (outer face)                        (inboard)
        |<-- 608 seat (7 deep) -->|lip Ø14|
        |  push the bearing in    |  stop |   <- the bearing stops against the lip
        |  from THIS face  ====>  |       |
```

1. Press each 608 into its block **from the outer face** (the face with the Ø22 seat) until it stops against the Ø14 lip. Press only on the **outer race**, with the socket over it. **Never push on the inner race, or the bearing is damaged.**
2. Spin each bearing with a finger. It should still turn freely. If it feels gritty, the seat is too tight: tell Claude.
3. Turn the base so the counterbores face down and the flat side faces up. The base has 10 holes:
   - 4 at the corners (posts)
   - 2 pairs on the NW to SE diagonal (blocks)
   - 2 a little SE of centre (motor mount, used later)
4. Set each block on its pair of holes with the **seat facing its corner** and the **foot pointing to the centre**. Bearing_Block_2 goes NW (cam 0 end), Bearing_Block_1 goes SE. The blocks are identical.
5. Fit 2 x M3 x 8 up through the base into each block. **Snug only for now**, so the shaft can align the blocks in step 3.
6. Stand a post on each corner hole and fix it with M3 x 8 from below. Tighten these fully.

Photograph the base with blocks and posts from above.

---

## 3. Shaft, cams, gear and collars

### 3.1 Prepare the rod
1. Chamfer both rod ends with the file. **A sharp end shaves the cam bores and scratches the bearings.**
2. Mark the centre with the marker, at 139 mm from either end. Mark a short line along the rod there too; it helps when lining up the set screws.

### 3.2 Slide-on order (from the SE, cam 6 end)

```
 SE end (rod enters here)                                                      NW end
  Collar_1 | 608 in Block_1 | cam6 | cam5 | cam4 | GEAR60 | cam3 | cam2 | cam1 | cam0 | 608 in Block_2 | Collar_2
  (raised     (already in)    hub    hub    hub    hub      hub    hub    hub    hub     (already in)    (raised
   face to                    faces  faces  faces  faces    faces  faces  faces  faces                   face to
   bearing)                   NW     SE     SE     SE       SE     SE     SE     SE                      bearing)
```

1. Slide **Collar_1** onto the rod, **raised Ø11 face toward the bearing**, and leave it loose near the end.
2. Push the rod tip through the SE bearing (Bearing_Block_1) into the box.
3. Thread these onto the rod tip inside the box, in this order, sliding each along as the rod advances:
   - **Cam 6** (violet): **hub facing NW** (toward the box centre). Cam 6 is the only cam turned this way round, so it clears its bearing block.
   - **Cam 5** (indigo), **cam 4** (blue): hubs facing SE.
   - **Gear 60T** (black): hub facing SE (toward cam 4).
   - **Cam 3** (green), **cam 2** (yellow), **cam 1** (orange), **cam 0** (red): hubs facing SE.
4. Push the rod on through the NW bearing (Bearing_Block_2).
5. Slide **Collar_2** onto the NW end, raised face toward the bearing.
6. Centre the rod: it should stick out about 2 mm past each collar.
7. Now tighten the 4 block screws from step 2. **Spin the rod: it must turn freely with the blocks tight.** If it drags, loosen one block, let the rod centre it, and retighten.

### 3.3 Cam positions along the rod
Measure from the centre mark with the calipers. Negative is toward NW (cam 0), positive toward SE (cam 6). The disc is 10 wide and its hub 8 long.

| Part | Disc faces at | Hub |
|---|---|---|
| Cam 0 | -111.1 to -101.1 | to -93.1 |
| Cam 1 | -75.7 to -65.7 | to -57.7 |
| Cam 2 | -40.4 to -30.4 | to -22.4 |
| Cam 3 | **-5.0 to +5.0** (centred on the mark) | to +13.0 |
| Gear 60T | teeth +15.0 to +23.0 | to +29.0 |
| Cam 4 | +30.4 to +40.4 | to +48.4 |
| Cam 5 | +65.7 to +75.7 | to +83.7 |
| Cam 6 | +101.1 to +111.1 | hub on the NW side, +93.1 to +101.1 |

Disc centres are 35.36 apart. ±1 mm is fine: the bar is 12 wide on a 10 mm cam.

### 3.4 Cam phasing with the phasing card (sets cam k at k x 51.43 deg)

All 7 cams are the same part. The wave comes only from their rotation on the rod. Each cam's **set-screw hole points at its high point** (the thick side of the eccentric), which is the mark you line up.

**Reference:** shaft angle 0 = **cam 0's high point straight up**. Seen from the SE (cam 6) end, each next cam's high point is another **51.43 deg counter-clockwise**:

```
  seen from the SE end, high point of each cam (set-screw hole):

                 0 (up)
          1             6        cam 1:  51 deg CCW from up    cam 6:  51 deg CW from up
     2                       5   cam 2: 103 deg CCW            cam 5: 103 deg CW
           3           4         cam 3: 154 deg CCW            cam 4: 154 deg CW
                 (rod)
```

Do this **before** the motor, bars and plates go in: the card has to stand on the bare base.

1. Print `docs/cam_phasing_card.svg` **at 100%**. Check the 50 mm bar with the calipers. Glue it to thin card and cut it out along the outer border.
2. Cut the dashed slot from the top edge down to the circle (8.4 wide).
3. The card's bottom edge stands on the base top. The shaft axis is exactly 98 mm above the base, which is where the slot ends. Tape the card to any square block (a spare post, or the coupon) so it stands **vertical**.
4. Stand the card on the base with the slot over the rod, **on the NW side of the cam** you're setting, and look at it **from the SE end**:
   - cams 1 to 5: card flat against the cam disc's NW face
   - cam 6: card on the NW side of its hub (its hub faces NW)
   - cam 0: its outline is symmetric, so stand the card on its SE side (past the hub) where the block foot is out of the way
5. Turn the cam on the rod, keeping the rod still, until the cam's rim covers **outline k** on the card (same colour as the cam). Tighten its **M3 x 6 set screw** with the 1.5 mm key: firm, not cranked (PLA threads in a brass insert).
6. Order: cam 0 first (high point straight up), then cams 1 to 6. **Keep the rod from turning between cams**: a strip of masking tape from the rod to a bearing block works.
7. **Check:** the set-screw holes should spiral around the rod in 51 deg steps, CCW seen from the SE end. Under cams 3 and 4 they point down-left and down-right.

**Fallback check with calipers**, rod at shaft angle 0 (cam 0 high point up): measure the top of each cam rim above the **top of the rod**.

| Cam | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Rim top above the rod top (mm) | 33.5 | 28.8 | 18.2 | 9.7 | 9.7 | 18.2 | 28.8 |
| High point leans | up | left | left | left | right | right | right |

"Left" and "right" are as seen from the SE end. Pairs (1 and 6, 2 and 5, 3 and 4) share a height, so the lean side tells them apart.

### 3.5 Gear and collars
1. Slide the 60T gear to +15 / +23 (table above) and tighten its set screw.
2. **Collars: end play just eliminated, not tight.** Push Collar_1 against its bearing's inner race, raised face first, and tighten its set screw. Then push Collar_2 against the other bearing with light finger pressure and tighten it.
3. **Check:** the rod spins freely and doesn't slide when you push and pull it. If it drags, back one collar off by a hair.

### 3.6 Motor, mount and pinion (fit them now, while the base is still light)
The mount is screwed in from below the base, so fit it before the plates and pins make the box heavy. The phasing card needs the base clear under cams 4 and 5, so do this **after** 3.4.

1. Bolt the NEMA-17 to the mount plate with 4 x M3 x 8: the motor's pilot boss goes in the Ø23 hole and the shaft passes through. **Check that the screws don't bottom out in the motor** (they should pull up tight).
2. Push the 30T pinion onto the motor shaft, **hub toward the motor**. Its set screw goes onto the motor shaft's flat. Leave it loose for now.
3. Set the mount on its 2 holes SE of centre, with the motor body pointing SE, and lift the base to fit 2 x M3 x 8 from below. Tighten.
4. Slide the pinion along the motor shaft until its teeth line up with the 60T teeth (same faces, flush), then tighten the set screw.
5. Wiring comes later (step 7).

Photograph the shaft assembly from the side (the cam spiral) and the gears close up.

---

## 4. One-line test first (line 3: cam 3, bar 3, 4 green pins)

**Parts:** both long walls (N/S), lower and upper guide plates, Bar_3, Pin_0_3, Pin_1_2, Pin_2_1, Pin_3_0, 4 x M3 x 16 countersunk.
**Tools:** 2 mm hex key, PTFE or grease.

1. Stand the two **long N/S walls** on the base against the posts, ledges facing in. Leave the short E/W walls off: the open sides give you hand access.
2. Grease the **rim of cam 3** lightly.
3. Lay **Bar_3** across the shaft on top of cam 3, **countersinks facing down**, its 4 holes running along the green anti-diagonal (Pin_0_3 to Pin_3_0).
4. Drop the **lower guide plate** (D-holes) onto the lower ledges, then the **upper guide plate** onto the upper ledges. Their corner notches fit around the posts.
5. Wipe PTFE or a thin film of grease on each green stem.
6. Feed each green pin down through the upper plate, then the lower plate. **The flat on the stem must face the flat of the D-hole**: all 16 pins face the same way (toward the E wall). Turn the pin until it drops through. **Never force a stem.**
7. Reach under the lower plate from an open side. Lift Bar_3 up to the stem ends and drive an M3 x 16 countersunk up through each bar hole into the stem insert. **Snug only (the screws turn but don't clamp).**
8. **Alignment (reviewer's tip):** turn the rod slowly through **3 full turns** so the stems pull the bar into line through the full stroke. Then **tighten** the 4 screws, the inner two first. The heads must sit flush or just under the bar's underside, because the cam rides over the centre hole region.
9. **Turn the shaft by hand** (grip the 60T gear or Collar_1):
   - **Pass:** smooth for **10 minutes**, no hesitation on the **down stroke**. The pins drop back under their own weight, and all 4 pins move together, 25 mm top to bottom.
   - **Fail:** a pin hangs, the bar stalls, or the motion feels lumpy.

**If line 3 binds:**

| Symptom | Check | Fix |
|---|---|---|
| A pin hangs at the top, then drops | Stem tight in a plate hole | Turn the pin slightly (D-flat rubbing), add PTFE, or tell Claude (`fit_pin` up, reprint P08/P09) |
| All pins stiff, worse at one end | Bar not level, or screws clamped before aligning | Loosen all 4, repeat step 8 |
| Bar jumps or squeaks at the top of the cam | Dry rim, or elephant's foot on the bar edge | Grease; lightly sand the bar underside edges |
| Pin twists and rubs its window | D-flat not engaged | Check the stem flat goes through the D-hole |

Photograph and film the line-3 test: one full turn, slow, from the side. This is a key journal clip.

---

## 5. The other 6 lines (including the line 0 and 6 stubs)

1. Lift the green pins out. Undo their 4 screws from below, pull the pins up and out, then lift out both guide plates. Bar_3 stays on cam 3.
2. Grease the rims of the other 6 cams.
3. Lay each bar on its cam, countersinks down, along its anti-diagonal:
   - **Bar_0** (red stub, 32 mm, 1 hole) on cam 0, under Pin_0_0
   - **Bar_1** (orange, 2 holes) on cam 1, under Pin_0_1 and Pin_1_0
   - **Bar_2** (yellow, 3 holes) on cam 2, under Pin_0_2, Pin_1_1 and Pin_2_0
   - **Bar_4** (blue, 3 holes) on cam 4, under Pin_1_3, Pin_2_2 and Pin_3_1
   - **Bar_5** (indigo, 2 holes) on cam 5, under Pin_2_3 and Pin_3_2
   - **Bar_6** (violet stub, 1 hole) on cam 6, under Pin_3_3
4. Refit the lower plate, then the upper plate.
5. Drop all 16 pins in, D-flats aligned, colour to colour: the pin colour matches the bar below it.
6. Screw each pin snugly from below (M3 x 16 countersunk), then do the 3-turn alignment and tighten, as in step 4.8. Work line by line from the middle out: 3, 2, 4, 1, 5, 0, 6.
7. **Bars 2 and 4** have a screw right over the cam's centre. **Its head must be flush with the bar underside**, or the cam bumps over it.
8. Turn by hand for 10 minutes. Watch the wave: the crest should roll smoothly from one corner to the other. If one line is out of step, its cam phase is wrong (step 3.4).

Photograph from above at a few shaft angles, and film one full turn from the iso angle.

---

## 6. Walls, posts and top plate

1. Stand the two short E/W walls between the long walls, ledges facing in, so their ledges also carry the plate edges.
2. Set the **top plate** on the walls and posts with each cap in its window, and screw it into the 4 post tops with **M3 x 10**.
3. **Check:** every cap passes through its window with clearance all round at full height and at the lowest point, and none touches the plate edge.
4. Turn by hand again for a minute.

The walls are clamped between the base and the top plate. If one rattles, a strip of tape or a dot of glue on its bottom edge is fine.

**The E wall has the service port** (40 x 16, low down, toward the N end) and 5 vent slots above it. Put the electronics on the base in the NE corner behind it: the Feather with its USB-C facing the port, the A4988 under the vents. The USB-C cable and the 12 V inline jack lead pass out through the port, so you can reflash and power the box with the shell on.

### 6.5 Shell (optional, cosmetic; removable for debugging)

1. **Magnets:** press one 6 x 3 magnet into each of the 8 pockets on the outer faces of the walls (2 per wall, low down) and into each of the 8 pockets on the panels' inner faces. Before pressing in the panel magnets, **hold each one against its wall magnet to check it attracts**, then mark the outer face and press it in that way round. No glue: they are a press fit.
2. Hang **Shell_N** and **Shell_S** first (the long ones; they cover the corners): tilt the panel, hook its top lip over the top plate edge, and let the bottom swing in until the magnets click.
3. Then hang **Shell_E** (with the port and vents, on the E side) and **Shell_W** between them the same way.
4. **Check:** the lips sit flat on the top plate border, no panel touches a pin cap, and the port lines up with the wall port.

**To remove the shell for debugging:** pull the bottom of a panel out a few mm to break the magnets, then lift it up and off its lip. Take E/W off before N/S. Refit in the reverse order. No tools needed. You don't need to remove it to reflash: the USB-C cable reaches the Feather through the port.

---

## 7. Motor and pinion check, then wiring

1. **Mesh check:** hold the camshaft still and rock the pinion. You should feel a **tiny bit of free play** (about 0.3 deg at the pinion, a hair at the teeth). That's the designed backlash.
   - **No play, or tight spots** as you turn through a full rotation: check that the pinion and gear faces are flush, that the gear isn't tilted on the rod, and that there's no elephant's foot on the teeth (trim it). Tell Claude if it persists.
   - **Too much play** (clicks when reversing): check the mount screws and that the motor face sits flat on the mount.
2. Turn the camshaft by hand through 2 full turns: the motor should turn 4 times, smoothly, the opposite way.
3. Now go to **[WIRING.md](WIRING.md)** and follow it from Step 1. **Set the A4988 current limit before the motor is connected, and fit the 100 uF capacitor at the driver.**

---

## 8. First run

1. Flash the motor test: `~/.platformio/penv/bin/pio run -e motortest -t upload`. It cycles **slow**, **okay** and **FAST**, 10 s each (see WIRING.md, Step 7).
2. Watch and listen:
   - **slow:** smooth crawl, the crest rolls corner to corner about every 30 s. No stutter.
   - **okay:** about every 10 s. The pins drop back cleanly on the down stroke.
   - **FAST:** about every 3 s. The pins must still follow the cams: listen for **clacking** (pins lifting off the cams and landing), and watch that no pin lags.
   - **Sound:** the motor and gear should hum, not grind. A rhythmic tick once per shaft turn means one cam or screw head is catching. A tick twice per motor turn points at the gears.
3. Run FAST for 10 minutes and feel the motor: warm is normal; too hot to hold means the current limit is too high (WIRING.md, Step 4).
4. The wave's direction just depends on which way the motor turns. If you prefer the other way, swap one coil pair or flip DIR in firmware.

---

## 9. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| A stem binds or hesitates on the down stroke | Tight guide hole, D-flat rubbing, bar not level | PTFE; redo the 3-turn alignment; tell Claude (`fit_pin` up, reprint P08 + P09) |
| A pin twists in its window | D-flat not in the D-hole | Re-seat the pin |
| A bar skips or clacks on its cam | Cam slipped on the rod, a screw head standing proud, or speed too high | Check the set screw; sink the head flush; lower the FAST rpm |
| A cam hub rubs a neighbouring bar | Cam off position along the rod | Re-measure (step 3.3) |
| Gear clicking or grinding | Faces not flush, pinion set screw loose, elephant's foot on the teeth | Re-align the pinion; tighten; trim the teeth |
| **Wave out of order** (one line peaks at the wrong time) | That cam's phase is wrong or it slipped | Re-phase with the card (step 3.4); check its set screw |
| Whole wave stutters at one shaft angle | One line binding, or a collar too tight | Turn by hand to find it; back the collars off a hair |
| Motor buzzes but doesn't turn | Coil pair wrong, current too low, or binding | WIRING.md Steps 1 and 4; turn by hand to check for binding |
| Motor buzzes only at FAST | NEMA-17 mid-band resonance | Nudge the FAST rpm in `src/tier.h`; use 1/16 microstepping |
| Rod creeps sideways | A collar is loose | Re-set the collars (step 3.5) |

---

## 10. What to film and photograph (for journal W7 and the demo video)

Never stage results. If something fails, film that too: it's good process material.

| Stage | Photo | Video |
|---|---|---|
| 0 | Coupon 1 with the calipers on a hole; your chosen fits written on paper beside it | |
| 1 | Inserts going in (one close-up), a tray of finished parts | 5 s of an insert sinking |
| 2 | Base with blocks and posts, from above | |
| 3 | Shaft from the side showing the cam spiral; the phasing card against a cam; the gears | 5 s turning the bare shaft |
| 4 | Line 3 assembled (iso), the D-flat in its D-hole | **Line-3 test: one slow turn, from the side** |
| 5 | All 16 pins from above at 3 or 4 shaft angles | **Full wave by hand, one turn, iso angle** |
| 6 | Closed box, iso and top; shell on and shell off side by side | 5 s lifting a shell panel off |
| 7 | Gear mesh close-up, electronics on the bench | |
| 8 | | **The three speeds, 10 s each, same camera position** (the brief's demo shot); sound on |

Save photos to `docs/photos/` (or share them in the chat) so the journal-keeper can use them.
