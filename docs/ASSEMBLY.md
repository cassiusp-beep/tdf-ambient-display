# Wave box: mechanical assembly (printed-joinery design)

This guide is for the bench on Wed Dec 2. Work through it in order, and tell the Claude chat after each numbered section (and right away if anything binds or doesn't fit). Electronics are in [WIRING.md](WIRING.md); this guide only sends you there at step 10.

**Laser-cut ply (DECISIONS 011):** the lid (the top plate with the 16 windows) and the shell are now cut from 1/8 in plywood on Dec 2, not printed. Cutting and gluing them is in **[cad/laser/LASER_ASSEMBLY.md](../cad/laser/LASER_ASSEMBLY.md)** (its steps 1 to 21; this guide's step 11 is its steps 22 to 24). The lid just sits on top, located by the 4 column pegs; the shell slides down over the mechanism and stands around the base. Lift the lid off, then the shell, and everything is open. The printed top plate and shell (P11, P15 to P18) remain as an optional fallback.

**New Dec 5 (DECISIONS 012): no printed walls, wood guide plates.** The printed walls warped, so **4 printed base posts** (P19) now carry the lower guide plate, and **both guide plates are laser-cut ply** (2 layers each, glued in [LASER_ASSEMBLY.md](../cad/laser/LASER_ASSEMBLY.md) steps G1 to G18). The motor mount's snap tabs broke, so it is **glued** after the mesh gauge sets the gear distance (step 5). Step 6 is new. Drawing of a post: `cad/renders/base_post_section.png`.

**What's different now (DECISIONS 009):** no heat-set inserts, no set screws, no collars, no magnets, no screws in the frame. Parts click, slide or drop together. The cams phase themselves: each one only seats on its neighbour at the right angle. The only screws are the 4 x M3 x 8 that hold the motor.

Part names match the Fusion model "Wave Box"; plate names match `cad/print/3_plates/PLATES.md`. Reference views in `cad/renders/`:
- `box_iso.png` (shell off)
- `box_ply.png` (ply shell and lid on)
- `lid_shell_closed.png`, `lid_shell_exploded.png`, `lid_shell_section.png`, `lid_shell_section_detail.png` (how the lid and shell fit)
- `box_shell_on.png` (printed shell, optional fallback)
- `box_section_along_shaft.png` (the stack, bars and gears)
- `shaft_stack_exploded.png` (stack order)
- `gears_closeup.png`
- `electronics_bay.png`
- `box_shell_port_side.png` (the port, printed shell)
- `../cad/laser/img/hood_on_port_side.png` (the port with the ply shell)

## Orientation words used below

Look down on the box with the pin grid square to you:

```
            N wall (long)  = row 0 side
        +-----------------------------------+
        | P00  P01  P02  P03 |              |   P00 = Pin_0_0 (red, line 0)
   W    | P10  P11  P12  P13 |    E wall    |   P33 = Pin_3_3 (violet, line 6)
  wall  | P20  P21  P22  P23 |  (short, has |
 (short)| P30  P31  P32  P33 |   the port)  |   The rod runs corner to corner,
        +-----------------------------------+   NW (cam 0) to SE (cam 6).
            S wall (long)

   NW corner = cam 0, Bearing_Block_2      SE corner = cam 6, Bearing_Block_1 (the motor body points SE)
   Electronics bay = NE corner, behind the E-wall service port
```

Colours: cam k, bar k and the pins of line k (row + column = k) share a colour. Red 0, orange 1, yellow 2, green 3, blue 4, indigo 5, violet 6.

---

## 0. Before you start

### 0.1 Parts (plates in `cad/print/3_plates/PLATES.md`, ply from `cad/laser/`)

| Part | Qty | Plate |
|---|---|---|
| Pins (cap, stem with D-flat, peg) | 16 | P02 |
| Cams 0 to 6 (all different, number engraved on the face) | 7 | P03 |
| Gear 60T (black) and gear 30T pinion (white) | 1 + 1 | P03 |
| End spacers (short tubes) and end caps (flanged rings) | 2 + 2 | P03 |
| Bars: 3 (4 holes), 2 and 4 (3 holes), 1 and 5 (2 holes), 0 and 6 (32 mm stubs) | 1 + 2 + 2 + 2 | P04 |
| Plate columns: lower (35 long with pegs) and upper (34 long) | 4 + 4 | P04 |
| Breadboard tray | 1 | P04 |
| Bearing blocks (2 snap tabs underneath), motor mount (2 snap tabs) and the mesh gauge | 2 + 1 + 1 | P02 |
| Ply laminate dowels (2.85 x 5, 4 + 2 spare) | 6 | P02 |
| Box base | 1 | P06 |
| Base posts: 3 plain (N, S, W) and 1 with a notch at its foot (E, the wire tunnel) | 3 + 1 | P19 |
| Guide plate lower (double-D holes, layers L1 + L2) and upper (round holes, U1 + U2), ply laminates | 1 + 1 | laser sheets 4 and 5 (glued in LASER_ASSEMBLY.md G1 to G18) |
| (retired Dec 5) printed walls and printed guide plates | | P07, P08, P13, P14; P09, P10 |
| Laser lid: L1 (bottom) + L2 (top), glued into one 6.35 laminate | 1 | laser sheet 3 |
| Laser shell: N, S, E (port slot, labels), W, glued into one sleeve | 1 | laser sheets 1 and 2 |
| (optional fallback) printed top plate; printed shell panels | 1; 4 | P11; P15 to P18 (`3_plates/optional_printed_alternative/`) |

### 0.2 Hardware (the complete list)
- 1 round 8 mm rod, cut to **255 mm**
- 2 x 608 bearings
- 4 x M3 x 8 (motor only)
- grease (white lithium or silicone) or dry PTFE spray
- Electronics per WIRING.md

### 0.3 Tools
- Rod cutting: ask the Jacobs shop to cut it to 255 mm (hardened steel; an abrasive cut-off wheel, then deburr). A hacksaw struggles.
- Calipers
- 2.5 mm hex key (motor screws)
- Bench vise or a big C-clamp with a socket about 21 mm across (presses on a bearing's outer race)
- Multimeter (for WIRING.md)
- A fingernail or a thin plastic spudger (releases snaps)
- Soldering iron: electronics only
- Lube: PTFE dry lube or white lithium grease (cam rims, bar undersides, stems)
- Laser-cut case: see the tools list in cad/laser/LASER_ASSEMBLY.md (CA, PVA wood glue, masking tape, square, 150 and 220 sandpaper, weights)

### 0.4 Measure coupon 1 first (P01), and tell Claude the results before anything else

| Test on the coupon | How | Sets | If it changes, reprint |
|---|---|---|---|
| **608** seats +.05 / +.10 / +.20 and the **21.95** block | Push a 608 in by thumb. Pick the snuggest that seats fully without cracking (the end cap retains it) | `fit_bearing` | P02 blocks, end caps |
| **End cap** ring | Press the coupon's cap into the seat you picked: it should hold firmly and pry out | cap fit | end caps |
| **Stem** holes .3 / .4 / .5 | Slide the test stem through. Pick the smallest that slides freely under its own weight | `fit_pin` | P09 + P10 |
| **D**-holes D.15 / D.20 / D.25 | Test stem with its flat aligned: free slide, minimal turn | `fit_dflat` | P09 |
| **Bores** .10 / .15 / .20 | Slide the 8 mm rod through. Pick the snuggest that slides and spins freely | `fit_bore` | P03 |
| **Pegs** P.10 / P.15 / P.20 | Test peg drops in and lifts out without catching | `fit_peg` | P04 |
| **Dog teeth** B.10 / B.15 / B.20 | Rod through the male disc and a socket. Pick the tightest that drops fully home without forcing, with barely any rock | `dog_backlash` | P03 |
| **Snap** testers 0.4 / 0.6 / 0.8 | Push each tester into its slot in the strip. Pick the one that clicks positively, holds, and releases by pressing the barb from below without whitening | `snap_undercut` | P02 (blocks, mount), walls |

Also measure the real NEMA-17 body length (the model assumes 40). **Stop and tell Claude these numbers before step 1.**

---

## 1. The rod

1. Cut the rod to **255 mm** and file both ends to a small chamfer. **A sharp end shaves the bores.**
2. **Roll the rod on a flat table:** it must roll evenly with no wobble or light gap under it. A bent rod binds the stack; replace it.
3. Wipe a thin film of grease along it.

## 2. Bearings into the blocks

```
   bearing block, section (the L-shaped foot points to the box centre; snap tabs underneath)

   corner side        |<- end cap ->|<-- 608 (7) -->| lip Ø14 |   box centre side
   (outer face)       |   (2 deep)  |               |  stop   |
```

1. Press each 608 into its block **from the outer face** until it stops against the Ø14 lip. Press only on the **outer race**, with the socket over it. **Never push on the inner race, or the bearing is damaged.**
2. Spin each bearing: it must turn freely.
3. **Don't fit the end caps yet** (step 3.7).

## 3. The cam stack (on the bench)

The stack is: **end spacer, cam 0, cam 1, cam 2, cam 3, gear 60T, cam 4, cam 5, cam 6, end spacer**. It sits between the two bearings. Each cam's long hub ends in 3 teeth that fit into 3 pockets in the next part's face. The teeth are unevenly spaced, so a pair only goes together **one way**, at exactly the right angle. That angle is the wave phase.

```
 NW                                                                                          SE
 [Block_2|608] spacer | cam0 =hub=> cam1 =hub=> cam2 =hub=> cam3 =hub=> GEAR =hub=> cam4 =hub=> cam5 =hub=> cam6 | spacer [608|Block_1]
                       (teeth on each hub end go into the next part's face)
```

1. Slide **Bearing_Block_2** onto the rod (lip side toward the middle of the rod), then an **end spacer**.
2. Slide on **cam 0** (red, engraved 0), hub toward the SE.
3. Slide on **cam 1** (orange, 1). Push it toward cam 0 and **turn cam 1 until its pockets drop over cam 0's teeth**; the faces then sit flush. **Never force it**: if it won't drop, turn it a bit more. There is only one position.
4. Repeat for **cam 2**, **cam 3**, the **60T gear** (its pockets take cam 3's teeth), **cam 4** (its pockets take the gear's hub teeth), **cam 5** and **cam 6** (no hub; its pockets take cam 5's teeth).
5. Slide on the second **end spacer**, then **Bearing_Block_1**, lip side toward the middle.
6. **Check:**
   - The engraved numbers run 0 to 6 from NW to SE.
   - Every joint is flush.
   - The cams' high points spiral around the rod in even steps.
   - The whole stack turns as one when you turn the gear.
7. Push the blocks toward each other until everything is snug (the design leaves 0.8 mm of total end play). Press an **end cap** into each block's seat mouth (ring first, flange outside) until the flange sits on the block face. The closed cap also stops the rod from sliding out.

Photograph the stack laid out in order before step 3 (like `shaft_stack_exploded.png`), and the assembled stack.

## 4. Motor and mount (no pinion yet)

1. Bolt the NEMA-17 to the mount plate with the 4 x M3 x 8 through the **slots**, loosely, with the motor at the **bottom** of its slots. **Leave the pinion off** for now: once it's on, it covers the screw heads.
2. Set the mount on its slots SE of centre, motor body pointing SE. Its snap tabs broke, so it just sits there for now (if stubs of the tabs remain, let them drop into the slots). **Don't glue it yet**: step 5 glues it once the gears are set.

## 5. Stack onto the base, then set the gear centre distance with the mesh gauge

1. Lower the stack with both blocks onto the base: the blocks' snap tabs go over their 2 pairs of slots on the NW to SE diagonal. Press each block straight down until **both of its tabs click** under the base. **If a tab won't click, don't hammer it**: check that it's square to its slot.
2. **Set the motor height with the mesh gauge** (the small grey strip with a curved saddle at each end and a finger tab, from P02):
   - Slide the gauge sideways into the gap between the 60T gear and the motor mount, saddles up and down: the big saddle goes under the gear's hub, the small one over the bare motor shaft.
   - First turn the motor shaft by hand so its **D-flat faces down or sideways**, away from the gauge's small saddle. If the flat faces the saddle, the motor ends up 0.5 mm too high.
   - Let the stack hang on the rod under its own weight, and push the motor up by hand until the gauge is just pinched. **Don't lift the stack.**
   - Tighten the 4 motor screws with a 2.5 mm hex key: the heads are uncovered because the pinion isn't on yet.
   - Slide the gauge out. It sets the gears 0.3 mm further apart than nominal, so they can't jam even with every part at its worst.
3. Press the **30T pinion** onto the motor shaft: the D in its bore matches the shaft's flat, hub toward the motor. It's a light press fit with no set screw. Turn the stack until a pinion tooth slips into a gap, and push the pinion along the shaft until its teeth line up with the 60T teeth.
4. Turn through 2 full stack turns: smooth, with a little free play you can feel. If it binds anywhere, take the pinion off and repeat step 2.
5. **Glue the motor mount** (new Dec 5). Don't move the mount or the motor.
   - Put 4 or 5 dots of gel CA (or a thin line of 5-minute epoxy) along the bottom edge of the mount where it meets the base, on both long sides.
   - Hold the mount down with a finger for 60 s (CA) or 5 minutes (epoxy). Keep glue away from the pinion and the gear.
   - Wait 10 minutes, then turn the stack 2 more turns to check that the mesh is still smooth.
   - If the mesh changed: loosen the 4 motor screws, redo the gauge (step 2) and tighten them. The motor slots move ±1.5 mm, so the glued mount never needs to come off.
6. **To remove a block later:** squeeze its two barbs toward each other from under the base (through the recesses) and lift.

## 6. Base posts and the lower plate (new Dec 5: replaces the walls)

The 4 posts stand at the middle of each edge of the base and hold up the lower guide plate. The plate positions them: you peg the posts into the plate, and the plate shows you where to glue. You need the glued lower plate (L1 + L2), the 4 posts, gel CA, a pencil and gloves.

1. Lay the 4 motor wires flat in the groove in the base, from behind the motor to the NE corner. They must lie in the groove where it bends near the middle of the E edge.
2. Find the **E post**: it is the one with a notch cut into its foot.
3. Stand each post on the base at the middle of its edge, peg up, its foot lip outward. The lip drops into the step along the base edge (where the walls used to sit).
4. Put the E post at the middle of the E edge with its notch **over the wires**. Check that no wire is pinched under the foot.
5. Lower the lower guide plate (N mark toward N) onto the 4 posts so each post's small peg goes up into a small hole in the middle of a plate edge. Wiggle the posts until all 4 pegs are in and the plate lies flat.
6. Turn the gear by hand for one full stack turn. Nothing may touch the posts.
7. Draw a pencil line on the base around each post's foot.
8. Lift the plate off.
9. Tip the **N** post over, put 3 small dots of gel CA on the bottom of its foot, and stand it back on its pencil marks.
10. Put the plate straight back on all 4 pegs and press the N post down for 60 s. The plate holds it in line while the glue sets.
11. Repeat steps 8 to 10 for the **S**, **W** and **E** posts, one at a time. On the E post, keep the glue on the solid part of the foot, away from the notch and the wires.
12. Wait 10 minutes. Lift the plate off: the posts stay. Set the plate aside for step 8.

## 7. Electronics tray (before the plates)

1. Drop the breadboard tray onto its 4 pegs in the NE corner. Its wire notch faces the motor.
2. Check the 4 motor wires are still in the groove (step 6.1) and run from behind the motor, under the E post's notch, to the tray notch. **Keep them in the groove, clear of the gear and pinion.**
3. Plug the Feather in with its **USB-C facing the service port**. The 12 V inline jack lead passes through the port next to it.
   - Optional LiPo (about 60 x 36 x 7, Feather only): lay it flat on the base beside the tray, held with Velcro or tape, clear of the gears and cams, with its lead routed so nothing pinches it. Plug it into the Feather's BAT socket with USB-C unplugged.
4. **Safety:** the USB-C cable powers the board (the "USB-C BOARD" label). The barrel jack is **12 V for the motor driver only** ("12V MOTOR"). Never plug a 12 V brick into anything on the board side, and keep the kit's 5 V barrel adapter out of this box.
5. **Rewiring the breadboard later means lifting off the lid and the shell, then removing all 16 pins and both guide plates** (they cover the bay). **Tip: do all the wiring and test the firmware on the bench (step 12's motor test) before the plates go in.**

## 8. Line-3 test (cam 3, bar 3, the 4 green pins), posts glued

1. Grease the rim of cam 3 lightly. Wipe PTFE on the 4 green stems.
2. Turn the gear until cam 3's high point is up. Lay **Bar_3** across the stack on top of cam 3, peg holes up, along the green diagonal. Its one **round** hole (the snug one) goes under **Pin_1_2**; the others are slots.
3. Lower the **lower guide plate** (double-D holes, N mark toward N) onto the 4 posts, each post's peg into a small edge hole. It just rests there.
4. Set a **lower column** on each of the 4 peg holes in the lower plate (middle of each edge, right above the posts). Lower the **upper guide plate** (round holes, N mark toward N) onto the columns' top pegs, then set an **upper column** on each.
5. Feed **Pin_1_2** down through the upper plate, then the lower plate. **Turn the pin so its two stem flats match the double-D hole** in the lower plate (all 16 sit the same way). Lower it onto the bar and let go: the peg's cone tip lands in the hole's entry chamfer, and the pin's weight slides the bar into line until the peg drops in. Wiggle the pin gently if it hangs. Then drop the other three green pins; their pegs fall into the slots (±0.6 float). **Fallback:** if a peg won't find its hole, shine a light down an empty stem hole to see the bar, and nudge the bar with a 2.5 mm hex key through that hole.
6. Turn the gear by hand:
   - **Pass:** smooth for **10 minutes**, all 4 pins rising and falling together over 25 mm, and **no hesitation on the down stroke** (gravity returns them).
   - **Fail:** a pin hangs or lags, or the motion feels lumpy (see section 13).

Film this: one slow turn from the side.

## 9. The other 6 lines

1. Lift out the green pins, then the upper columns, upper plate, lower columns and lower plate.
2. Lay every bar on its cam, peg holes up, the round hole under the pin nearest the bar centre:

| Bar | Cam | Round hole under |
|---|---|---|
| Bar_0 (red stub) | cam 0 | Pin_0_0 |
| Bar_1 (orange) | cam 1 | Pin_0_1 |
| Bar_2 (yellow) | cam 2 | Pin_1_1 |
| Bar_3 (green) | cam 3 | Pin_1_2 |
| Bar_4 (blue) | cam 4 | Pin_2_2 |
| Bar_5 (indigo) | cam 5 | Pin_2_3 |
| Bar_6 (violet stub) | cam 6 | Pin_3_3 |

3. Refit the lower plate, the lower columns, the upper plate and the upper columns.
4. Drop in all 16 pins through both plates, flats to the double-D holes, colour over colour, snug-hole pin of each bar first. The cone tip self-centres the bar under the pin's weight; wiggle if needed. Fallback: light down an empty hole and nudge the bar with a 2.5 mm hex key.
5. Grease every cam rim and turn by hand for 10 minutes. The crest should roll smoothly corner to corner. **A line peaking at the wrong time means a cam joint isn't seated** (step 3.3).

## 10. Electronics

1. Wire per **[WIRING.md](WIRING.md)**. Set the A4988 current limit before connecting the motor, and fit the 100 uF capacitor at the driver.

## 11. Shell, then lid (LASER_ASSEMBLY.md steps 22 to 24 have pictures)

1. **Shell on:** hold the glued shell by two opposite sides, port slot (USB-C BOARD / 12V MOTOR) on the E side. Lower it straight down over the mechanism until it stands on the table around the base. Go slowly: with no walls, the shell is guided only by the base at the bottom, so keep it clear of the pins and plates.
2. **Lid on:** k numbers up, the small engraved N toward the N side. Lower it flat so the 4 column pegs drop into its 4 small edge holes. It rests on the 4 upper columns; nothing clicks. (The 4 small hook slots in the lid are left over from the old walls and stay empty.) Its edge lines up with the shell's outside, with a thin shadow line between them (about 1 mm since the plates became ply, so the lid sits on the columns, not on the shell). Each cap should sit centred in its window.
3. **To open the box:** lift the lid straight up, then lift the shell straight up with both hands. The open-bottom slot slides past plugged-in cables. (The shell can't come off with the lid on: the lid covers its top edge.)
4. Carry the box with both hands under the base: the shell only rests on the table.
5. You don't need to open the box to reflash: USB-C reaches the Feather through the slot.
6. Fallback only (needs the old printed walls): the printed top plate (P11) snaps onto the wall hooks, and the printed shell panels (P15 to P18) snap into the wall pockets.

## 12. First run

1. Flash the motor test: `~/.platformio/penv/bin/pio run -e motortest -t upload`. It cycles slow, okay and FAST, 10 s each.
2. Watch and listen: smooth at slow; clean drops at okay; at FAST, listen for **clacking** (pins lifting off their cams) and watch for lag. The gear should hum, not tick.
3. Run FAST for 10 minutes. The motor gets warm but not too hot to hold.
4. The wave direction depends on the motor direction (swap a coil pair or flip DIR to reverse it).

## 13. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| A pin hangs on the down stroke | Tight stem hole, D-flat rubbing, peg catching in its bar | PTFE; check that the peg sits in the right (slotted) hole; tell Claude (`fit_pin` / `fit_dflat`) |
| A pin twists and its cap rubs the window | D-flat not in the D-hole | Re-seat the pin |
| A line peaks at the wrong time | A cam joint not fully seated (teeth on top of teeth) | Take the stack out (step 5.4) and re-seat it |
| The stack clicks once per turn | A dog joint not flush, or an end cap rubbing | Re-seat it; check the end play |
| Gear clicks or grinds | Mesh too tight | Pinion off, redo the gauge (step 5.2) |
| Gear skips | Mesh too loose | Same; push the motor up until the gauge is pinched |
| Posts or plates wobble | A post peg out of its hole, or a post foot not glued | Re-seat the pegs; reglue the foot with the plate on (step 6.9) |
| A block tab won't click | Elephant's foot on the tab, or the wrong undercut | Trim the barb edge lightly; check `snap_undercut` on the coupon |
| Lid rocks or sits high at a corner | A column peg not in its hole, or a post peg not in its hole under the lower plate | Lift it and lower it again, flat; check the N mark faces N |
| A cap rubs its window | Lid on the wrong way round (k numbers not over their lines), or a pin issue | Turn the lid so the N mark faces N; then see the first row |
| Shell scrapes going on | Glue squeeze-out or a proud finger inside | Sand it flush (LASER_ASSEMBLY.md, fixing mistakes) |
| Motor buzzes but doesn't turn | Wiring or current limit | WIRING.md Steps 1 and 4 |

## 14. What to film and photograph (journal W7 and the demo video)

| Stage | Photo | Video |
|---|---|---|
| 0 | Coupon with calipers; your chosen fits on paper | |
| 3 | Stack parts laid out in order; dog teeth close up; assembled stack | 5 s: a cam dropping onto its neighbour |
| 4 to 5 | Mount and blocks clicked in; the mesh gauge in place | 5 s: snap tab click |
| 8 | Line 3 assembled | **One slow turn, from the side** |
| 9 | All 16 pins from above at 3 or 4 angles | **Full wave by hand, iso angle** |
| 10 to 11 | Lid and shell on; lid and shell off side by side; the engraved legend | 5 s: lifting the lid, then the shell, off |
| 12 | | **The three speeds, 10 s each, same camera position, sound on** |

Save photos to `docs/photos/` so the journal-keeper can use them. Never stage results; failures are good process material.
