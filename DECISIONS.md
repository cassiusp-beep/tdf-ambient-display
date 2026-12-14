# Decisions

Settled choices. Do not reopen one without new evidence. Each entry: what, alternatives, why, and whether it was familiar or new for this project.

## 001 PlatformIO in VS Code, not the Arduino IDE (Nov 24, 2026)

- **Decided:** PlatformIO IDE extension in VS Code, board `adafruit_feather_esp32_v2`, Arduino framework.
- **Alternatives:** Arduino IDE 2 (what the class guide uses); ESP-IDF.
- **Why:** one editor for code, agents and docs; dependencies pinned in `platformio.ini`; builds runnable from the terminal by agents.
- **Cost:** tutorials written for the Arduino IDE need adapting: `.ino` code goes in `src/main.cpp` with `#include <Arduino.h>`, libraries go in `lib_deps`.
- **Familiar or new:** new (earlier projects used the Arduino IDE).

## 002 Secrets stay out of git (Nov 24, 2026)

- **Decided:** Wi-Fi and API keys only in `include/secrets.h`, which is gitignored.
- **Why:** the repo may be public, like the journal and turntable-dragon repos.
- **Familiar or new:** familiar (same rule as linger).

## 003 Concept: mechanical diagonal wave box, speed is the data (Nov 27, 2026)

- **Decided:** a 9 x 9 in box with a 4 x 4 grid of pins moving in a diagonal sine wave. The wave shape is fixed; the data sets only its speed, in three tiers (slow, okay, FAST). Data source not chosen yet. Design in `cad/WAVE_DESIGN.md`.
- **Alternatives:** 3 x 3 grid; one-direction wave; a ripple from the centre; light-only display.
- **Why:** the human's idea (a stadium wave from one motor, gears instead of actuators). Speed reads at a glance across a room, and tiers are easier to notice than small changes.
- **Familiar or new:** new mechanism, but it builds on the turntable dragon's cams and gears.

## 004 One camshaft along the diagonal, round eccentric cams, gravity followers (Nov 27, 2026)

- **Decided:** one shaft corner to corner with 7 round eccentric discs; each lifts one bar on an anti-diagonal, which carries that line's pins. No geared shafts between rows, no springs, no rods.
- **Alternatives:** four row camshafts geared together (a true diagonal, but many coupled tolerances); a swashplate (rotating tilt, not a diagonal wave).
- **Why:** the turntable dragon jammed from stacked tolerances across six cams and rods (LESSONS). One shaft and round eccentrics remove most of the coupled fits, and a round eccentric gives exact sine motion.
- **Familiar or new:** new arrangement; the human was wary of camshafts, so the build order requires a fit coupon and a one-module test rig before the full box.

## 005 Fusion for CAD, through the local Autodesk Fusion MCP (Nov 27, 2026)

- **Decided:** Autodesk Fusion with User Parameters (one fit block) replaces Rhino Python for this project. Claude works through Autodesk's local Fusion MCP Server (Preferences, General, API), which acts on the design open in desktop Fusion. The human also models and runs motion studies by hand.
- **Alternatives:** Rhino (already connected, used on the turntable dragon); the cloud Fusion Compute MCP (separate cloud sessions, cannot see the open desktop file); community Fusion add-ins (unofficial).
- **Why:** the human wants to model and simulate the gear and joint connections in Fusion, with colour-coded parts for assembly.
- **Familiar or new:** new for Claude-driven CAD; familiar to the human.

## 006 28BYJ-48 stepper with 2:1 gear pair (Nov 27, 2026)

- **Decided:** a 5 V 28BYJ-48 stepper on a ULN2003 board, own 5 V 2 A supply with common ground, driving the camshaft through one 2:1 gear pair.
- **Alternatives:** a 5 V DC gear motor (speed drifts with load and stalls when slow); a NEMA 17 with TMC2209 on 12 V (the upgrade if FAST needs more speed).
- **Why:** exact, repeatable speed tiers with no feedback, and enough torque by estimate (about 4x margin before friction; verify on the module rig).
- **Familiar or new:** new (the dragon used a DC motor through an L298N).

## 007 NEMA-17 + A4988 on 12 V instead of the 28BYJ-48 (Nov 27, 2026; replaces 006)

- **Decided:** NEMA-17 stepper (200 steps/rev, 12 V 350 mA) with an A4988 driver on a 12 V 1 A adapter, 100 uF capacitor at the driver, through the same 2:1 gear pair. Bought from the Jacobs store, $29.45 with the adapter and jack.
- **Alternatives:** the 28BYJ-48 + ULN2003 from 006 (the Jacobs store does not carry it; Adafruit's version is the 1/16-geared one with about a quarter of the torque); the kit DC motor through the L298 (weak, speed drifts).
- **Why:** available locally today, roughly 25x torque margin, and fast enough that FAST can be a wave every few seconds. Cost: a 12 V supply and a capacitor.
- **Familiar or new:** new (first stepper in the course for the human).

## 008 Pins guided on round stems; the square cap is cosmetic (Nov 27, 2026)

- **Decided:** each pin is a hollow 44 mm square cap with a Ø12 round stem inside. The stem slides in round holes in two guide plates (the only precision fit, `fit_pin`) and screws to its bar with an M3 insert. The cap passes through the top plate window with 1 mm cosmetic clearance per side and never guides.
- **Alternatives:** 44 mm square pins sliding in square holes (the original spec).
- **Why:** a geometry check before modelling found that square pins in square holes rack and bind, and that a 44 mm pin's corner overhangs the neighbouring line's bar by about 2 mm in plan, so it could strike it when the lines are at opposite heights. Round stems fit precisely, sit 23 mm clear of neighbouring bars, and keep the "reprint only the plates" rule. The look is unchanged: the stem stays hidden inside the cap at full height.
- **Familiar or new:** new.

## 009 Fully printed joinery; the cam stack phases itself with dog teeth (Nov 28, 2026)

- **Decided:** no heat-set inserts, nuts, set screws, collars or magnets. The only screws left are the 4 x M3 x 8 into the NEMA-17's own threads.
  - **Cam stack:** cams 0 to 6, the 60T gear and two end spacers ride a plain **round 8 mm rod** as one stack. Each cam's long hub reaches the next part and ends in 3 asymmetric, tapered **dog teeth**, which mesh only at that cam's k x 51.43 deg phase. So the phase is automatic and the 7 cams are distinct, numbered parts.
  - **Shaft location:** the gear drives the stack through its teeth, and the rod is only an axle. The stack is clamped between the two 608 inner races (0.3 mm total end play). Printed end caps press into the seats and also capture the rod ends.
  - **Pins to bars:** each stem ends in a peg that drops into its bar. One snug locating hole per bar; the others float ±0.6 along the bar and ±0.35 across, so the guide plates alone locate the stems.
  - **Frame:**
    - Bearing blocks and the motor mount click into the base on cantilever snap tabs.
    - The walls sit in a base rabbet and interlock at the corners.
    - The top plate snaps onto 4 hooks on the N/S walls.
    - The two guide plates and the top plate register to each other through 4 pegged spacer columns (one datum chain). The corner posts are gone.
  - **Shell:** the panels hang on a top lip and click onto the walls with 2 snap tongues each.
  - **Motor:** slotted ±1.5 mm along the centre distance to set the gear mesh.
- **Alternatives:**
  - Heat-set inserts and screws (the previous design: 41 inserts and 45 screws to buy and fit).
  - A D-shaft with D-bored cams (still needs a D-shaft bought or filed).
  - A printed phasing jig or paper card with set screws.
- **Why:**
  - Nothing to buy beyond a round rod, two 608s and the motor screws.
  - Phasing can't be assembled wrong, because a wrong cam or wrong angle doesn't seat.
  - Every fit is a printed fit that coupon 1 can tune.
  - The tolerance review showed that screwed, line-to-line joints over-constrain gravity-return pins. The new joints each have one locating feature and clearance everywhere else.
- **Cost:**
  - 7 distinct cam parts.
  - Snaps and press fits in PLA have to be tuned on the coupon.
  - Dog-tooth play (about ±1.1 deg per joint) adds up to at most about ±4 deg at the ends of the stack, which is about ±0.9 mm of pin height on a 25 mm stroke.
  - The pin caps shrink from 44 to 42.6 mm (`pin_cap_w`), and the stems get a second, opposite D-flat (double D, ±2.7 deg). The windows stay 47 (3.0 mm webs), so a turned and offset cap stays clear in the worst case (2.08 against 2.2).
  - CAD review fixes (Nov 28):
    - dog teeth joined into their parts
    - top-plate hooks moved flush with the wall's outer face (support-free), with open notches in the plate and 0.3 latch allowance
    - base recesses 2.8 for 0.3 latch allowance
    - closed pin caps
    - end play 0.8
    - `fit_pinion` 0.05
    - plates centred 0.5 from the walls
    - the base prints right side up
  - Second review (Nov 28):
    - upper wall ledges removed, so both guide plates drop in from the top (insertion checked clear at 10 heights)
    - the motor height is set before the pinion goes on, with a printed mesh gauge (centre distance +0.3 bias); the paper-strip method didn't work because the pinion covers the motor screws
  - Final review (Nov 28): cone-tipped pegs (1.5 x 45°, Ø3 tip, 6 straight), 1 mm chamfers on the bar holes and a 0.8 lead-in on the stem ends, so the pins self-align blind once the lower plate is in
- **Familiar or new:** new.

## 010 Data source: iNaturalist observations per minute, worldwide (Nov 27, 2026)

- **Decided:** the wave speed follows how many nature observations people upload to iNaturalist per minute, worldwide. One keyless https request a minute: `https://api.inaturalist.org/v1/observations?created_d1=<now minus window, UTC>&per_page=0` returns only `total_results` (about 60 bytes). Needs NTP time on the ESP32 and a User-Agent header.
- **Tiers (starting values, tune in firmware):** slow below about 100 per minute, okay 100 to 120, FAST above about 120, with hysteresis. Use a 30 min window: 15 min windows jump by plus or minus 15 to 20 per minute.
- **Evidence:** historical counts in 15 min windows, noon to 3:30 pm Pacific. Tue Nov 24: about 70 to 100 at noon rising to 120 to 130 by 3 pm. Tue Nov 17: 90 rising to 130 to 137. Wed Nov 25: 80 to 110 rising to 120 to 142. All three afternoons rise through the showcase hours, so a showcase visitor would likely see slow or okay early and FAST by about 3 pm.
- **Alternatives:** Hacker News posts per minute, Wikipedia edits, crypto momentum (common in class; the human ruled them out); Berkeley sunlight as a "plant growth" proxy (kept as the backup); bay tide (falls the whole showcase on Dec 8); a visitor "+1" page (ruled out by the human).
- **Why:** a true growth number (living things being noticed), unlike classmates' sources, pairs with a natural wave form, tiny response, and it rises through a weekday afternoon.
- **Familiar or new:** new.

## 011 Laser-cut ply shell and lid, 1/8 in plywood (Nov 28, 2026)

- **Decided:** the shell and the top plate are laser-cut from 1/8 in (3.175 mm nominal) plywood at Jacobs on Dec 2 and used in the first build.
  - **Shell:** a 4-wall finger-jointed box, glued with CA (self-locating), that slides down over the printed walls and stands on the table. The E wall has an open-bottom port slot. 2 top tabs per wall pass up through loose slots in the lid and end flush with its top (the classic laser-cut box look).
  - **Lid:** the top plate with the 16 windows. Two ply layers laminated with CA (grain crossed, registered by 4 printed dowels), sitting on top like a case lid, 7 mm larger than the shell all round. It is **located from the frame by the 4 upper-column pegs**, the same datum as the printed top plate, so the cap-skirt chain is unchanged. No snaps: the wall hooks stay on the walls, unused, and pass through slots in the lid.
  - **Removal:** lift the lid off, then lift the shell off, and everything is open.
  - **Engraved:** port labels, the data legend (front), title and credit (back), k numbers on the lid, assembly labels on hidden faces.
  - **Unchanged:** the pins, frame, snaps and mechanism stay printed. Files in `cad/laser/`, design in `cad/WAVE_DESIGN.md`.
- **Alternatives:**
  - The printed shell panels and top plate (P11, P15 to P18, about 12.5 h of printing).
  - A ply top plate snapping onto the wall hooks (an earlier draft the same day: about 1 mm of play with real ply thickness, and harder to explain).
  - A lid located by a rim inside the shell (adds the 0.5 shell gap and the finger-joint stack to the cap-skirt chain).
  - A single-layer lid (3 mm webs snap across the grain, and a 236 mm frame warps).
  - Clips or magnets on the shell.
- **Why:**
  - About 12.5 h off a single printer before the Dec 3 demo.
  - Material that reads as an object, not a print, with crisp engraved labels.
  - A case anyone can open: lid up, shell up.
- **Cost:**
  - Gluing time on the one build day.
  - The ply thickness must be measured.
  - The lid no longer clamps the upper guide plate (it stays down by its own weight, 1.3 N against about 0.05 N of friction).
  - The shell only rests on the table, so carry the box by the base.
  - The printed P11 and P15 to P18 stay as an optional fallback (`cad/print/3_plates/optional_printed_alternative/`).
- **Familiar or new:** new for this project (ply shell and laminated lid; cut files generated from code with kerf compensation).

## 012 Wood guide plates and printed base posts replace the warped walls (Dec 5, 2026)

- **Decided** (approved by Cassius Dec 5; spec `docs/superpowers/specs/2026-12-05-wood-guide-plates-posts-design.md`):
  - **4 printed base posts** (`Base_Post_N/S/E/W`, 24 x 14, 153 tall) at the middle of each edge carry the lower guide plate. A small diamond peg on top goes into the plate's column hole from below; a lip at the foot drops into the old wall step, so the 4 posts centre the plate. The feet are glued to the base with CA. The E post has a tunnel over the motor-wire groove.
  - **Both guide plates are laser-cut** from 1/8 in ply, 2 identical layers glued with PVA. Lower: 16 double-D holes. Upper: 16 round holes. Both: 4 column holes D3.2. The stem fit is picked on the day from a test strip (0.15, 0.25 or 0.35 per side).
  - **The printed walls** (P07, P08, P13, P14) **and printed guide plates** (P09, P10) are retired; they stay hidden in Fusion and their files stay in `cad/print/`.
  - **The motor mount is glued** (CA or epoxy) on its old slots after the mesh gauge sets the gear centre distance; its snap tabs broke.
- **Alternatives:** reprint the walls (about 20 h, and they may warp again); printed guide plates again (large flat PLA plates warp too); wooden posts or dowels (would need drilling and jigs on the day).
- **Why:**
  - The walls had one structural job, carrying the lower plate. 4 small posts do it with about 4 h of printing.
  - Laser-cut holes are truer than printed ones, and ply stays flat.
  - The assembly jigs itself: posts pegged into the plate and lowered so the lips drop into the step.
- **Cost:**
  - Gluing time on the build day.
  - The lid now rests only on the 4 upper columns, at z 112 + 2T for a laminate of thickness T (124.7 at nominal ply), 0.7 higher than before. The shell top (123.6) stays below it, so the lid never sits on the shell; the shell's top tabs end about 0.7 below the lid top.
  - The `Plate_Columns` occurrence was not moved in Fusion, so the model shows the columns overlapping the thicker ply plates by 0.35 (lower) and 0.7 (upper); the real columns just rest on the plates.
- **Familiar or new:** new.

## 013 Laser cross posts as a backup to the printed posts; two speed tiers (Dec 6 to 7, 2026)

- **Decided:**
  - **Laser cross posts** (`cad/laser/sheet7_laser_posts`, URGENT `CUT_3_laser_posts`), cut Dec 6 into the spare ply of the CUT_2 board. Per side: fin A (radial) and fin B (tangential) slot into a "+", standing in a glued foot pad. They locate the lower plate by its edge (a fence on fin A, 0.3 clear of the plate), not by the column hole, because CUT_1 was already cut with no tab slots. They are a backup to the printed P19 posts; either set carries the plate. Renders: `cad/renders/laser_posts_axon.png`, `cad/renders/printed_posts_axon.png`.
  - **Two speed tiers only (Cassius, Dec 7):** slow (2 rpm, blue) jittered on the assembled box, while okay and FAST ran clean in the motor test and the step pulses were on target at all three speeds. Slow is dropped: below 120 per minute the wave runs okay (12 rpm, green), from 120 up FAST (20 rpm, orange). `data.cpp` never picks slow, the board boots at okay, and the NeoPixel never tints below green. The 2 rpm value stays in `tier.h`, marked unused.
- **Alternatives:** retune slow to 3 or 4 rpm (untested, and 6 and 8 rpm twitched on Dec 4); raise the driver current.
- **Cost:** the data shows one change of speed instead of two. The S face engraving still reads "slow < 100".
- **Familiar or new:** new.
- **Addendum (Dec 13):** the slow tier's Dec 7 jitter was most likely the loose 3V wire to the breadboard's + rail (found later that day), not the speed, so slow may run fine again; untested since. The showcase (Dec 8) ran on two tiers with the **printed P19 posts**; the laser cross posts were not used.
