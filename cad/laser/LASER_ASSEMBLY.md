# Ply shell and lid: cut, glue, fit (first-timer guide)

One action per step. Pictures are in `img/`. Part names match what is engraved on the parts. Laser settings, files and kerf choices: [LASER_NOTES.md](LASER_NOTES.md). The rest of the box: [docs/ASSEMBLY.md](../../docs/ASSEMBLY.md) (its step 11 points back here, to steps 22 to 24).

How it fits together: the **shell** (4 ply walls) slides down over the mechanism and stands on the table around the printed base (since Dec 5 there are no printed walls: 4 posts carry the plates). The **lid** (the top plate with the 16 windows, two ply layers) sits on top, dropped onto the 4 printed column pegs. To open the box, lift the lid, then the shell. See `../renders/lid_shell_exploded.png` and `../renders/lid_shell_section_detail.png`.

![lift-off order](../renders/lid_shell_exploded.png)

Time: about 40 min at the laser, 30 min gluing, 10 min waiting. The guide plates (section "Guide plates", added Dec 5) add about 20 min at the laser and 30 min of gluing.

## Parts checklist

| Part | How to recognise it | From |
|---|---|---|
| **L1 BOTTOM LAYER** (lid) | square frame with 16 windows; engraved "L1 BOTTOM LAYER" | sheet 3 |
| **L2** (lid top layer) | the same frame with small k0 to k6 and N engraved | sheet 3 |
| **N  BACK** shell wall | "Wave Box" and the credit engraved near the bottom | sheet 1 |
| **S  FRONT** shell wall | the "iNaturalist observations per minute" legend | sheet 1 |
| **E  PORT SIDE** shell wall | open slot at the bottom, "USB-C BOARD" and "12V MOTOR" | sheet 2 |
| **W  LEFT** shell wall | plain | sheet 2 |
| Ply dowels | 6 small printed pins 2.85 x 5 (4 needed) | print plate P02 |
| Test strip pieces | small pieces labelled k 0.10 / 0.15 / 0.20 and T 2.9 to 3.2 | test strip file |

N and S have tabs at the top and bottom corners; E and W have slots there. That is how the corners interlock.

## Tools

- PVA wood glue (for the lid laminate) and a scrap card to spread it
- Medium or gel CA glue, not thin (for the shell corners)
- Optional: CA accelerator spray
- Masking tape (a roll)
- A square (or any factory-cut box corner)
- Sandpaper, 150 and 220 grit
- Calipers
- Toothpicks and paper towel
- A flat board or a big book, plus a weight (more books)
- Acetone or CA debonder, for mistakes
- Nitrile gloves (CA bonds skin in seconds)

---

## At the laser

**1. Measure the ply.** Calipers on 3 spots of each sheet; write down the average (expect 2.9 to 3.2).
![sheet layout](img/preview_sheet3_lid_L1_L2.png)

**2. Cut the test strip.** Put the sheet-1 board in the laser, top-left corner at home, and run `sheet0_TEST_STRIP_cut_first`.
![test strip](img/preview_sheet0_TEST_STRIP_cut_first.png)

**3. Pick the kerf.** Push each finger pair together at 90 deg. Choose the pair that needs firm thumb pressure and shows no gap: 0.15 means use the files in `cad/laser/`, 0.10 means `kerf_0.10/`, 0.20 means `kerf_0.20/`.
![finger joint](img/detail_finger_joint.png)

**4. Check the holes.** A printed column peg (on an upper column) should drop into D3.2 with no force; a printed dowel should slide into D3.0 with slight play (the glue holds it). If both are fine, keep the kerf from step 3.
![test strip](img/preview_sheet0_TEST_STRIP_cut_first.png)

**5. Cut sheet 1** (shell N and S) on the same board, without moving it.
![sheet 1](img/preview_sheet1_hood_N_S.png)

**6. Cut sheet 2** (shell E and W) on a new board.
![sheet 2](img/preview_sheet2_hood_E_W.png)

**7. Cut sheet 3** (lid L1 and L2) on a new board.
![sheet 3](img/preview_sheet3_lid_L1_L2.png)
Optional inside labels: before step 5 or 6, flip that board left to right, run its `_BACK_engrave_optional` file (engrave only), flip it back, then run the front file. See LASER_NOTES.md.

**8. Check off the parts list.** Wipe the smoke off with a barely damp cloth and let it dry.
![port labels](img/detail_port_slot_labels.png)

## Lid laminate

**9. Push the 4 dowels into L1's corner holes**, engraved face up. They should stand up about 2 mm.
![L1 with dowels](img/laminate_L1_dowels.png)

**10. Dry fit L2 on top**, k numbers up. Turn L2 until **all its slots sit over L1's slots** (4 small hook slots, 8 long tab slots) and the N on L2 is over the N on L1. It must drop over the 4 dowels and lie flat. Don't glue yet.
![L2 on L1](img/laminate_L2_on.png)

**11. Dry fit the pair on the box** (posts, plates and upper columns in, no shell): the 4 column pegs drop into the edge holes. Every cap should sit centred in its window. Lift it off.
![onto the pegs](img/lid_onto_pegs.png)

**12. Lift L2 off and spread glue on L1.** Recommended: a thin, even film of PVA wood glue over the whole frame and webs, kept 2 mm back from every window, slot and hole. (CA option: gel or slow-set CA in the dots shown, one half of the frame at a time: 50-odd dots take longer than CA's open time.)
![glue dots on L1](img/glue_dots_L1.png)

**13. Lower L2 over the dowels**, slots over slots, and press it flat. Put the flat board and weights on it: 30 minutes for PVA (60 s per half for CA).
![L2 on L1](img/laminate_L2_on.png)

**14. Check for squeeze-out.** Look in every window, slot and edge hole (the edge holes must stay clear for the pegs). Wipe anything wet with a damp toothpick now. With CA, also wipe any white fog off the window walls of L2, since they show from above.
![laminate](img/laminate_L2_on.png)

## Shell

**15. Dry fit the 4 walls into a sleeve.** Engraved faces out, port slot at the bottom, the 2 top tabs of each wall at the top, E next to N and S (the corner fingers interlock: E's go between N's). Check: the S legend and N title read the right way up.
![all four panels](img/hood_step3_all.png)

**16. Tape each outside corner** with 2 or 3 strips of masking tape across the joint. The tape holds the dry fit and also masks the show faces.
![all four panels](img/hood_step3_all.png)

**17. Test the dry shell on the box**: lower it straight down over the mechanism (port slot on the E side) until it stands on the table around the base, and lift it off. It should slide without forcing. If it binds, sand the inside of the tightest spot before any glue.
![hood lift](img/hood_lift_off.png)

**18. Glue the first corner (N and E) from the inside.** Shell standing on the table, tape outside. Run 3 or 4 small dots of gel CA down the inside of the corner, into the joint line. Press the corner closed, check it with the square, and hold 60 s.
![glue inside the corner](img/glue_dots_corner.png)
![N and E](img/hood_step1_N_E.png)

**19. Glue the second corner (E and S)** the same way: dots inside, square, hold 60 s.
![N, E and S](img/hood_step2_N_E_S.png)

**20. Glue the last two corners (S and W, then W and N)**: dots inside, square, hold 60 s each.
![all four](img/hood_step3_all.png)

**21. Wait 10 minutes, then peel the tape.** Peel it toward the corner so it doesn't lift the grain.
![finished shell](img/hood_step3_all.png)

## On the box

**22. Shell on** (ASSEMBLY.md step 11): port slot on the E side, lower it straight down until it stands on the table around the base.
![shell on, port side](img/hood_on_port_side.png)

**23. Lid on:** k numbers up, the N toward the N wall. Lower it flat: the shell's 8 top tabs come up through the 8 long slots and end flush with the lid top, or since Dec 5 about 0.7 mm below it, because the lid now sits on the thicker ply guide plates (on thin ply they may stand up to about 0.5 mm proud: sand flush, see LASER_NOTES), and the 4 column pegs drop into the small edge holes. (The 4 small hook slots are left over from the old walls; nothing goes through them now.) The slots are 1 mm loose around the tabs on purpose: the pegs locate the lid, the tabs are only for looks. Nothing clicks; there is a thin shadow line between the shell's top edge and the lid.
![corner close-up](../renders/lid_shell_corner_closeup.png)
![lid onto the pegs](img/lid_onto_pegs.png)
![closed](../renders/lid_shell_closed.png)

**24. Open the box:** lift the lid straight up (7 mm clears the tabs), then lift the shell straight up with both hands. Cables can stay plugged in (the slot is open at the bottom). Carry the box by the base, never by the shell.
![shell lift](img/hood_lift_off.png)

---

## Guide plates (new Dec 5, DECISIONS 012)

The two guide plates are the flat squares with 16 round holes that the pin stems slide through. They are now ply, 2 layers glued into one plate. The **lower** plate has double-D holes (two flat sides) and its layers are **L1** and **L2**. The **upper** plate has round holes and its layers are **U1** and **U2**. Files and the fit choice: [LASER_NOTES.md](LASER_NOTES.md), "New Dec 5".

You need: 2 boards of 1/8 in ply (12 x 24 in), PVA wood glue, a scrap card to spread it, 4 printed pins, a flat surface, weights (books), paper towel and a damp cloth.

**G1. Cut the stem test strip.** Put a new board in the laser, top-left corner at home, and run `sheet6_STEM_TEST_cut_first` (from the same kerf folder as your other files).
![stem test strip](img/preview_sheet6_STEM_TEST_cut_first.png)

**G2. Try the round holes.** Push one printed pin's stem into R 0.15, R 0.25 and R 0.35. Pick the smallest one the stem slides through under its own weight, without rattling. Write the number down.

**G3. Try the double-D holes.** Turn the stem so its two flats line up with the hole's flats. Try D 0.15, D 0.25 and D 0.35 the same way. Write that number down too.

**G4. Try the column holes.** Drop a printed column peg and a base post's diamond peg into `col 3.2`. Both should go in with no force. (If only `col 3.4` works, you will drill the plate holes out with a 3.4 mm bit later.)

**G5. Cut sheet 4 on the same board**, without moving it: the `sheet4_guide_lower_L1_L2_D...` file with the D number from G3. This gives L1 and L2.
![sheet 4](img/preview_sheet4_guide_lower_L1_L2_D0.25.png)

**G6. Cut sheet 5 on a new board:** the `sheet5_guide_upper_U1_U2_R...` file with the R number from G2. This gives U1 and U2.
![sheet 5](img/preview_sheet5_guide_upper_U1_U2_R0.25.png)

**G7. Wipe the smoke off** all 4 layers with a barely damp cloth and let them dry for 5 minutes.

**G8. Dry fit the lower plate.** Lay L1 flat, engraving up. Lay L2 on top, engraving up, with both N marks on the same edge. All the holes must line up.

**G9. Push 4 pins down through the corner stem holes** of both layers, flats matching the double-D holes. The pins hold the layers in line. Check that it lies flat.

**G10. Pull the pins out and lift L2 off.**

**G11. Spread a thin film of PVA on L1's top face.** Keep the glue 2 mm back from every hole, so it can't squeeze into a hole.

**G12. Lay L2 back on**, N over N.

**G13. Push the 4 corner pins back through both layers.** Turn each pin a little to check it still slides.

**G14. Put weights on the plate**, around the pins, for 30 minutes.

**G15. Pull the pins out after 10 minutes and wipe them.** Push each one back in and out once, so no glue sets in the holes. Then leave the weights on for the rest of the 30 minutes.

**G16. Check every hole.** Look through each one. Wipe any glue out with a damp toothpick. The 4 small column holes (middle of each edge) must be clear.

**G17. Do the same for the upper plate** (U1 and U2, steps G8 to G16). Its holes are round, so the pins can sit at any angle.

**G18. Let both plates dry for 1 hour before you build** (overnight is better). Then continue with [docs/ASSEMBLY.md](../../docs/ASSEMBLY.md) step 6 (posts and plates).

---

## Hold times

| Joint | Hand pressure | Gentle handling | Full strength |
|---|---|---|---|
| Laminate (PVA film, recommended) | 30 min under weights | 1 h | overnight |
| Guide plate laminate (PVA film, pins as alignment) | 30 min under weights | 1 h | overnight |
| Laminate (gel or slow CA, one half at a time) | 60 s per half under a weight | 10 min | a few hours |
| Shell corner (gel CA) | 60 s | 10 min | a few hours |
| With accelerator | 10 s | 2 min | a few hours |

## How to fix a mistake

- **Glued out of square, still wet (under 30 s):** twist it square and hold again.
- **Glued wrong and already set:** brush acetone or CA debonder into the joint, wait 1 to 2 minutes, and work it apart gently. Sand off the old glue before regluing.
- **L2 glued turned 90 deg** (slots don't line up): the shell tabs won't pass through. Separate the layers with debonder (above), or cut a new L2 (sheet 3 again, about 15 min).
- **White haze (CA fog) on a face:** sand lightly with 220, or wipe with a little acetone on a cloth (test on a scrap first).
- **A finger stands proud, or the corner shows a step:** sand flush with 150 grit on a block, then 220.
- **Shell too tight on the box:** sand the inside face where it rubs (usually a glue bead in a corner).
- **Parts don't drop out:** don't snap them. Run the cut again with the board in place (it's still registered), or ask the staff for a second pass.
- **A panel is ruined:** recut that one panel. Delete the other panel from the sheet file and run it on the spare board.
