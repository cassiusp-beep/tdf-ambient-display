# Project 2 process log

A running, dated log of the Ambient Display concept, CAD and electronics work. The journal only creates entries on class nights, and there was no class Thu Nov 26, so this file holds the work until W7 E1 (Tue Dec 1, electronics) and W7 E2 (Thu Dec 3, fabrication and prototype demo) exist. Write it as it happens, then turn it into those entries.

**Which section feeds which entry**

- **W7 E2 (fabrication, Thu Dec 3):** Concept, Mechanism decision, Design correction, Fusion setup, Coupon 1 and the one-line rig, Full 4x4 box (including the Animations GIFs), Shopping list.
- **W7 E1 (electronics, Tue Dec 1):** Motor and electronics, and Firmware and wiring (speed tiers, A4988 STEP/DIR). Add real wiring photos and serial or motor results on the day.
- Never add a photo, measurement or result that does not exist yet. TODO lines below say what is missing.

Key dates: off campus until Wed Dec 2 (remote printing only), prototype demo Thu Dec 3 [C24], showcase Tue Dec 8 [C25], documentation due Tue Dec 15.

---

## Fri Nov 27, 2026

### Concept (W7 E2)

I want to make a mechanical "stadium wave". It comes from a YouTube Short of a stadium wave made from one motor and gears instead of actuators.

- A 4x4 grid of square pins ("extruded boxes that bobble up or down") moves in a fixed sine wave, in a 9 x 9 in box.
- The wave's **speed** is the ambient data, in three tiers: slow, okay, FAST, like a turbine.
- The pins will get a colour-gradient wrap that shows their height.
- Data source: not chosen yet. It will be growth or popularity flavoured, and campus density or traffic is the first idea.

Choices I made:

- Three speed tiers, not continuous speed.
- A 4x4 diagonal wave.
- Fusion for CAD, so I can model and simulate the gears myself, with gears colour-coded for assembly.
- I am genuinely scared of camshafts, since they failed on me last time. The turntable dragon jammed from stacked tolerances (LESSONS.md). That fear shaped everything below.

### Mechanism decision (W7 E2, DECISIONS 004)

A diagonal wave would normally need 4 geared row camshafts. Instead, the pins on each anti-diagonal move together, and every anti-diagonal's centre lies on the main diagonal. So one camshaft corner to corner works.

- One shaft, **7 round eccentric cams**.
- Each cam lifts one bar carrying that line's pins: 1, 2, 3, 4, 3, 2, 1 pins.
- A round eccentric gives exact sine motion, and gravity returns the pins, so no springs.
- Details and parameters: `cad/WAVE_DESIGN.md`.

### Design correction before modelling (W7 E2, DECISIONS 008)

A geometry check found that 44 mm square pins in square holes would rack, and their corners would overhang the neighbouring line's bar by about 2 mm.

- Each pin is now a hollow square cap (the look is unchanged) with a **Ø12 round stem** guided by two plates.
- The cap passes through the top plate with 1 mm cosmetic clearance.
- All fit clearance lives in the plates, so a bad fit means reprinting two plates, not 16 pins.

### Motor and electronics (W7 E1, DECISIONS 006 and 007)

- First plan: a 28BYJ-48. The Jacobs store did not carry it, and Adafruit's version is the 1/16-geared one with about a quarter of the torque.
- So I bought a **NEMA-17 (12 V 350 mA), an A4988 driver, a 12 V 1 A adapter and an inline barrel jack** from the Jacobs store ($29.45).
- A 100 uF 25 V capacitor kit came from Amazon. The 100 uF 16 V slot is a trap and must not be used at 12 V.
- The class kit (C15, slide 19) already had a 5 V 2 A adapter, a DC motor, an L298 and a servo. I rejected the kit DC motor because it was weak on the dragon.
- Firmware and wiring: see the next section.
- TODO (Cassius): on Dec 1 or 2, photograph the wiring (A4988, capacitor, 12 V jack, Feather) and record real results.

### Firmware and wiring (W7 E1)

Written Nov 27. **Nothing has run on hardware yet.** The builds compile (3 configurations, 0 warnings), and that is all I can claim.

- **Driver code:** NEMA-17 through the A4988 with FastAccelStepper 0.33.14. It makes the step pulses with the ESP32's RMT hardware, so Wi-Fi cannot stall them.
- **Three tiers:** camshaft 2, 6 and 20 rpm, which is 213, 640 and 2133 steps/s at 1/16 microstepping through the 2:1 gears, ramped at 800 steps/s2. (Dec 4: okay moved to 12 rpm, 1280 steps/s, after it twitched on the bench at 6 and 8.)
- **Hysteresis:** the tier thresholds are 0.33 and 0.67, plus or minus 0.03, so the wave does not flicker between tiers.
- **Boot:** I chose for it to run slow from boot until the first data arrives.
- **Stand-in data:** weather temperature drove the tiers at first; replaced the same day by iNaturalist (next section).
- **Test env:** `pio run -e motortest` for the motor alone.
- **Review:** reviewer verdict PASS WITH FIXES, and all fixes are in the wiring guide `WIRING.md`:
  - a required 10k pull-up from EN to 3V
  - a recommended 10k pull-down on STEP
  - both A4988 GNDs connected
  - set the current limit before the motor is connected (Vref 0.19 V for an R068 board, 0.28 V for R100)
  - check the coil pairs read about 34 ohm
  - follow the power-on order
- **Battery monitor (Fri Dec 4):** new `src/battery.*` reads the LiPo on BATT_MONITOR (GPIO 35, divide by 2) every 2 s, smoothed. Below about 3.55 V the NeoPixel adds a red double blink every 5 s; it clears above 3.70 V. No battery, or a jumpy or out-of-range reading, never shows low. The per-fetch serial line now ends in `, batt 3.92 V 71%` or `, batt none`. Builds clean and the logic passes a laptop test; not yet run on the board.
- TODO (Wed Dec 2, Cassius): wire it, set Vref, run `motortest`, then record real step rates, whether the motor stalls at FAST, and what the serial log says. Add a wiring photo and a clip.

### Data source (W7 E1, DECISIONS 010)

Written Nov 27. The weather stand-in is gone. The wave now follows how many nature observations people upload to iNaturalist per minute, worldwide.

- **Request:** once a minute, `https://api.inaturalist.org/v1/observations?per_page=0&created_d1=<UTC now minus 32 min>&created_d2=<UTC now minus 2 min>`. The 2 min offset skips iNaturalist's indexing lag (reviewer spot check, Nov 28). It needs no key, and the reply is only the count (about 60 bytes): `{"total_results":3563,...}`. The rate is that count divided by 30.
- **Clock:** the board needs UTC time to build the window. It uses NTP; if NTP is blocked (possible on campus networks), it sets the clock from the `Date` header of an iNaturalist reply after 30 s (added Nov 28 after review).
- **Why https:** plain http answers 301 and redirects to https. The board uses an encrypted connection without checking the certificate. That is fine here because it sends nothing secret.
- **Clock:** the URL needs the current UTC time, so the board gets the time from NTP after Wi-Fi joins. Until the clock is set and the first count arrives, the wave runs slow, as before.
- **Tiers:** slow below 100 per minute, okay 100 to 120, FAST above 120, with a 2 per minute margin so the wave does not flicker at a boundary.
- **NeoPixel preview:** the onboard light shows the same tiers in colour before the motor arrives. Slow is blue-teal, okay is leaf green and FAST is amber-orange. The breath quickens with the tier: 6 s, 3 s and 1 s.
- **Serial proof for the demo video:** every good fetch prints one line, for example `[AD] iNat: 118.8 obs/min (3563 in 30 min) -> okay, heap ...`.

Evidence for the thresholds: historical counts in 15 min windows, noon to 3:30 pm Pacific (from DECISIONS 010).

| Day | Around noon (per min) | By about 3 pm (per min) |
| --- | --- | --- |
| Tue Nov 17 | about 90 | 130 to 137 |
| Tue Nov 24 | about 70 to 100 | 120 to 130 |
| Wed Nov 25 | about 80 to 110 | 120 to 142 |

All three afternoons rise through the showcase hours (12:00 to 3:30 pm). A visitor would likely see slow or okay early and FAST by about 3 pm.

One live check from my laptop (Fri Nov 27, 9:28 pm Pacific): 3563 observations in the last 30 min, which is 118.8 per minute (okay). Nothing has run on the board yet. TODO (Wed Dec 2, Cassius): flash it on Berkeley-IoT, confirm the https fetch works there, and save a serial log.

### Fusion setup (W7 E2, DECISIONS 005)

Autodesk's local Fusion MCP server is connected to Claude Code (Preferences > General > API), so Claude can model in my open Fusion design. I still model and run simulations by hand.

### Coupon 1 and the one-line test rig (W7 E2)

Built in Fusion by the fabricator (Claude), with me reviewing.

- **Parameters:** 59 user parameters, fit values first, colour code on all parts.
- **Coupon 1:** labelled test holes for the stem (0.2 / 0.3 / 0.4), the 608 seat (+0.05 / +0.10 / +0.20), the 8 mm bore (.10 / .15 / .25), the M3 insert (3.9 / 4.0 / 4.1) and a skirt window, plus a test ring and a test stem.
- **Rig:** the middle line only: shaft, cam 3, bar 3 and its 4 pins (green), bearing blocks, guide plates, top plate, base and posts.
- **Checks:** 233 healthy timeline items. An interference sweep from 0 to 330 deg found **no collisions**. Cam to bar is tangent, stem clearance is 0.30, cap to window is 1.00, and the pin tops travel 135.03 to 159.97 mm (a 25 mm stroke). Changing `fit_pin` changed only the guide plates.
- **Print estimate:** about 19 h.
- **Risk found:** the shaft could slide about 25 mm along its axis, so I am adding printed clamp collars.

Renders (what is visible in each):

![Isometric render of the one-line rig: four green square caps in a row on a grey top plate, two more grey guide plates below, green stems, a green bar over a green cam, and a grey block with a steel shaft on the base](../cad/renders/rig_iso.png)

![Front view along the shaft: four green caps above the grey plates, green stems running down to a green bar, a bearing block with the shaft in front of a green cam, base at the bottom](../cad/renders/rig_front_along_shaft.png)

![Top view of the rig: four green squares turned 45 degrees in a line on the grey top plate, shaft ends sticking out left and right](../cad/renders/rig_top.png)

![Top view of coupon 1: a grey plate with labelled holes (608 seat +.05, +.10, +.20; STEM 0.2, 0.3, 0.4; BORE .10, .15, .25; M3 3.9, 4.0, 4.1; a large SKIRT window), plus a loose round test stem and a hollow square test ring](../cad/renders/coupon_1_top.png)

These are CAD renders, not photos of printed parts.

### Full 4x4 box (W7 E2)

Built in Fusion as "Wave Box" (saved, plus `cad/wave_box.f3d`). The fabricator (Claude) modelled it and ran the checks.

- **Parts:** 16 pins coloured by diagonal line (red to violet). One Ø8 x 278 shaft in two 608 blocks with printed clamp collars. 7 identical cams. Bars 1 to 5, plus 32 mm stub bars for the corner lines 0 and 6. D-flat stems for anti-rotation. A NEMA-17 directly under the shaft.
- **Gears:** real involute gears, 60T on the shaft and 30T on the motor (module 1.5, 0.12 mm backlash), placed inboard between cams 3 and 4.
- **Size:** the box is 228.6 mm square and 234 mm tall.

**A bug the first sweep hid.** The first sweep's shaft did not turn, because Fusion had grounded the shaft. Those rows were thrown out and the sweep was rerun. I would not have trusted the first table.

**Gear mesh.** 36 positions through the joints, 0 interference, minimum tooth gap 0.056 mm. The backlash is real: +/-0.15 deg of free play, which is 0.118 mm at the pitch circle against 0.12 designed.

**Full sweep.** Camshaft 0 to 360 deg in 15 deg steps with the motor at 2x, all 47 parts. No interference, and measured equals expected to 0.000 mm.

Pin rise in mm (0 is the lowest a pin sits, 25 the top of the stroke):

| cam deg | L0 | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|
| 0 | 25.0 | 20.3 | 9.7 | 1.2 | 1.2 | 9.7 | 20.3 |
| 90 | 12.5 | 2.7 | 0.3 | 7.1 | 17.9 | 24.7 | 22.3 |
| 180 | 0.0 | 4.7 | 15.3 | 23.8 | 23.8 | 15.3 | 4.7 |
| 270 | 12.5 | 22.3 | 24.7 | 17.9 | 7.1 | 0.3 | 2.7 |

**Torque.** Moving mass is 192 g at 30% fill. The worst case is 0.40 N cm at the motor, a 50x margin (15x even if printed solid). Friction, not torque, is the risk.

**Motion Study note.** A Motion Study made by hand turns the gears and cams but not the bars, because motion links are linear, not sine. So the 8 frames below (45 deg steps) are the visual proof of the wave, not a Motion Study video.

**Prints.** Coupon first (1.5 h), then the full box at about 56 h. Files are in `cad/print/`, with `PRINT_NOTES.md`.

Renders (CAD, not photos):

![Isometric render of the full box: a 4 x 4 grid of square caps on the grey top plate coloured red, orange, yellow, green, blue, indigo and violet by diagonal line, with the cams, shaft, bearing blocks, a large black gear and a small light gear on a black motor visible below](../cad/renders/box_iso.png)

![Close-up of the gears: a large black gear on the shaft between the green and blue cams, a small light gear on the black motor body with a grey bracket](../cad/renders/gears_closeup.png)

![Top view of the full box](../cad/renders/box_top.png)

![Section along the shaft](../cad/renders/box_section_along_shaft.png)

Wave frames, `../cad/renders/box_wave_00.png` to `box_wave_07.png` (45 deg steps):

![Wave frame 0](../cad/renders/box_wave_00.png) ![Wave frame 2](../cad/renders/box_wave_02.png) ![Wave frame 4](../cad/renders/box_wave_04.png) ![Wave frame 6](../cad/renders/box_wave_06.png)

#### Animations

These GIFs are renders of simulated positions, not video of the real object. Each wave frame is driven through the Fusion joints: the camshaft joint, the motor following at 2x through the gear link, and each bar slider set from its cam. The full joint-driven sweep of the final design has no collisions (`cad/sim/sweep_lid.csv`).

**Final design (Nov 28: printed mechanism, laser-cut ply shell and lid)**, 800 x 600, about 13 fps, looping:

![The finished box with the laser-cut ply shell and lid on, iso view, 36 frames for one camshaft turn. The coloured pins rise and fall in a diagonal wave through the lid's 16 windows. The dark laser-cut edges show the finger joints and the shell tabs coming up through the lid.](../cad/renders/wave_closed.gif)

![The same motion with the ply shell and lid hidden, so the printed frame, walls and electronics port show. Same iso view, 36 frames.](../cad/renders/wave_open.gif)

![A low 3/4 view with the shell, lid and the S wall hidden: the 7 coloured cams on the diagonal camshaft push their bars up and down, and the bars carry the pins through the two guide plates. 36 frames.](../cad/renders/wave_open_side.gif)

![Opening the box: the lid lifts about 80 mm off the column pegs, then the shell lifts about 200 mm off the printed walls, then both come back down. The mechanism is still. 37 frames.](../cad/renders/lid_shell_liftoff.gif)

![Close-up of the white 30T pinion on the NEMA-17 driving the black 60T gear on the camshaft, one full motor turn (half a camshaft turn), 36 frames. The shell, walls, plates and pins are hidden.](../cad/renders/gears_mesh.gif)

Frames: `cad/renders/gif_wave_closed/`, `gif_wave_open/`, `gif_wave_open_side/`, `gif_lid_shell_liftoff/`, `gif_gears_mesh/`.

**Superseded (pre-redesign, kept for the process record):** `wave_smooth.gif`, `wave_top.gif` and `box_wave.gif` show the earlier inserts-and-screws design with the printed shell (frames in `gif_wave/`, `gif_top/`, `gif_gears/`). The old gears close-up was replaced by the new `gears_mesh.gif` above.

![Superseded: the earlier 36-frame wave of the pre-redesign box](../cad/renders/wave_smooth.gif)

Data: `cad/sim/wave_sweep.csv`, `gear_mesh.csv`, `gear_backlash_probe.csv`, `torque.json`.

- TODO (Cassius): look at the top, section and wave-frame renders and replace the generic alt text with what you see.
- TODO (Cassius): a Fusion screen recording of the gears and cams turning (the Motion Study).

### Shopping list from the model

I order after reviewing the CAD:

- 2 x 608 bearings
- one 500 mm length of 8 mm smooth rod
- M3 x 5.7 heat-set inserts (pack of 50 to 100)
- an M3 screw assortment (6, 8, 10, 16 mm plus M3 x 6 set screws)

### Next

- Review the CAD, then place the order and send prints remotely before Wed Dec 2.
- Wed Dec 2 (the one build day): measure coupon 1, assemble one line by hand, then all 7, then on the motor.
- Thu Dec 3: prototype demo.

---

## Week 8: laser cut, the loose 3V wire, and the showcase (Dec 6 to 8)

Feeds W8 E1 (electronics, Tue Dec 8) and W8 E2 (fabrication, Thu Dec 10).

### Laser cut (Sun Dec 6, W8 E2)

- Cut CUT_1 (lower guide plate, 2 layers, double-D holes at fit 0.25) and CUT_2 (upper guide plate, 2 layers, round holes at fit 0.25) from 1/8 in ply, kerf 0.15. No test strip.
- While at the laser, added CUT_3 (`cad/laser/sheet7_laser_posts`): laser cross posts as a backup to the printed P19 posts, nested in the spare ply of the CUT_2 board and cut right after it without moving the board. Per side, fin A (radial, with a fence that hugs the plate edge and a lip for the old wall step) and fin B (tangential) slot into a "+" that stands in a glued foot pad. They locate the plate by its edge because CUT_1 was already cut with no tab slots (DECISIONS 013).
- Renders: `cad/renders/laser_posts_axon.png`, `printed_posts_axon.png`, `assembly_steps.png` (laser posts) and `assembly_steps_printed.png` (printed posts).
- **The final box used the printed P19 posts.** The laser posts were not needed.

### The motor that kept stopping (Dec 7, W8 E1)

1. After the box was moved, the motor went quiet. The serial log showed the firmware fine, in the slow tier (2 rpm at the camshaft) while Wi-Fi joined.
2. The slow tier then jittered. The motor test (`pio run -e motortest`) showed the step rate on target at all three speeds (213, 1280 and 2133 steps/s), and okay and FAST moved, so the slow tier was dropped: two tiers only, okay (green, 12 rpm) below 120 per minute and FAST (orange, 20 rpm) from 120 (DECISIONS 013).
3. Then green and orange stopped and jittered too. The step pulses were still on target, so the fault was after the board. Wiggling the wires one at a time found it: **the 3V wire into the breadboard's + rail**, which powers the A4988's logic. When it flickered, the driver reset and the motor stopped or rocked. A fresh connection fixed it.
4. Looking back, the slow tier's jitter was most likely the same loose wire, so it was dropped on a wrong diagnosis. It stays off for now (untested since).

### Sleep and wake (Dec 7 to 8, W8 E1)

- New `pio run -e sleep`: holds the A4988 EN pin HIGH (driver off) through deep sleep, turns the NeoPixel and its power rail off, then deep-sleeps with no wake source. Flashing the main firmware wakes it.
- Showcase morning: flashed the main firmware. It joined Wi-Fi, read 127.7 obs/min and went straight to FAST. The log showed `batt none`: no LiPo was connected, so the box ran on USB-C and 12 V.

### Showcase (Tue Dec 8)

- The wave box ran all day at the Jacobs Design Showcase on live iNaturalist data, with no issues (Cassius).
- TODO (Cassius): photos and video in `../showcase_media/`; any critique feedback worth recording.

---

## Media to capture (TODO for Cassius)

- [ ] Photo of the printed coupon 1 with calipers, showing the measured fit
- [ ] Video of the one-line rig turned by hand
- [ ] Real video of the box running at the three speeds (slow, okay, FAST)
- [ ] Fusion screen recording of the Motion Study
- [ ] Photo of the A4988 wiring with the capacitor (for W7 E1)
