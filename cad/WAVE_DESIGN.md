# Wave box: mechanism design (source of truth for CAD)

A 9 x 9 in box with a 4 x 4 grid of square pins that rise and fall in a **diagonal sine wave**. One stepper motor turns **one camshaft**; the data sets only the **speed** (three tiers: slow, okay, FAST). Approved Nov 27, 2026 (DECISIONS 003 to 005).

Anyone modelling this in Fusion (the human by hand, or Claude through the Fusion MCP) builds from this file. If a value changes in Fusion, change it here too.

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
| `motor_w`, `motor_len`, `motor_pilot_d`, `motor_shaft_l` | 42.3, 40, 22, 24 | NEMA-17 placeholder (measure the real one) |
| `mount_x0`, `motor_mount_t`, `mount_flange_t`, `mount_flange_l`, `mount_w` | 30.5, 5, 6, 30, 50 | Motor mount |
| `z_box_base`, `box_base_t` | -98, 6 | Box base (deep enough for the motor below the shaft) |
| `box_block_x`, `box_block_t`, `box_block_w`, `box_foot_x`, `box_foot_top` | 122, 12, 30, 100, -45 | Full-box bearing blocks (L-shaped: the foot reaches in under the end cams, below their envelope) |
| `box_shaft_l` | 278 | Box camshaft |
| `box_post_w` | 10 | Corner posts |
| `rib_d`, `rib_t` | 6, 4 | Wall ledges that carry the guide plates |

Lines 0 and 6 have a 32 mm stub bar (`Bar_0`, `Bar_6`) so the cam contact point (which moves ±12.5 sideways) always lands on a flat. All bar screw holes are countersunk from below so the cam rides a flush surface (M3 x 16 countersunk screws). Cam 6's hub faces inboard so it clears the bearing block. The full-box frame is also the Dec 2 line-3 test frame; the separate rig frame is not printed.

Removable shell (added Nov 27):

| Name | Value | Meaning |
|---|---|---|
| `shell_t` | 3 | Shell panel thickness |
| `shell_clear` | 0.5 | Gap between the shell and the box walls |
| `shell_lip`, `shell_lip_t` | 5.5, 2 | Top lip that hangs each panel on the top plate edge (stops short of the M3 heads) |
| `shell_floor_gap` | 1 | Panel bottom edge above the table |
| `magnet_d`, `magnet_depth_wall`, `magnet_depth_shell`, `magnet_z`, `magnet_off` | 6.2, 3.2, 2.5, -85, 70 | 6 x 3 mm magnet pockets: 2 per wall (outer face) and 2 per panel (inner face), facing each other |
| `port_w`, `port_h`, `port_v`, `port_z` | 40, 16, 60, -90 | Service port through the E wall and E panel (USB-C cable to the Feather, 12 V inline jack) |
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

Drive train and structure: `Gear_Stepper` (pinion) **white**, `Gear_Shaft` **black**, `Shaft` and `Bearing_*` **steel grey**, `Box`, `Top_Plate`, `Guide_Plate_Lower`, `Guide_Plate_Upper`, `Bearing_Block_*`, `Coupon_1`, `Rig_*` **neutral light grey**, `Stepper_NEMA17` and `Feather` as imported or simple placeholder bodies.

These are assembly colours in CAD only. The pins' finished look (a colour gradient wrap showing height) is a separate design layer, decided later.

## Joints to model (for your motion study)

- `Shaft` to box: **revolute** about the shaft axis, driven (this is the input).
- `Cam_k` to `Shaft`: **rigid**, rotated k x `phase_step`.
- `Gear_Stepper` to `Gear_Shaft`: **motion link** at `gear_ratio`.
- Each `Pin` and `Bar`: **slider** (vertical). Bar height follows its cam. Fusion's contact sets are fiddly for cam followers, so the simplest simulation is to drive each bar slider from the shaft angle (a motion link or a parameter expression: z = cam_ecc x cos(angle + k x phase_step)). Verify which method this Fusion version supports before relying on it.

## Build order (each step must pass before the next)

The human is off campus until **Tue Dec 2** but can send prints remotely, so everything prints before Dec 2 and gets checked on Dec 2. **Fit clearance lives only in the plate holes** (pins, cams and bars are printed at nominal size), so if coupon 1 shows the fit is wrong, only `Guide_Plate_Lower` and `Guide_Plate_Upper` are reprinted, not 16 pins.

1. **Now (remote):** model everything in Fusion: coupon 1, the module test rig, the full mechanism. Export print plates.
2. **Now (remote print):** coupon 1, plus all pins, cams, bars, gears and frame parts at nominal size, plus the plates at the middle clearance (`fit_pin` 0.3).
3. **Tue Dec 2, campus:** collect the prints and the Jacobs order. Measure coupon 1. If 0.3 is wrong, change `fit_pin` and reprint only the two guide plates (fast). Press the 608s into the full-box bearing blocks, slide the shaft through, and fit a **collar outboard of each bearing** (raised face against the inner race, set screw on the rod). Assemble **one line first, in the full box's own frame** (cam 3, bar 3, 4 pins; no separate rig frame) and turn it by hand: smooth for 10 minutes, no binding at any angle. Then all 7 lines, by hand, then on the NEMA-17. Wire the A4988 with its capacitor.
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
  - slow: 2 rpm (a wave every 30 s)
  - okay: 6 rpm (every 10 s)
  - FAST: 20 rpm (every 3 s)
- **Power:** the 12 V adapter feeds only the A4988; the Feather stays on USB-C. Ground shared.

## Open questions (decide on the module rig, not now)

- **Cam friction:** if the PLA rim on the PLA bar drags or squeaks, grease it first. A 6806 bearing on the cam cannot fit (the shaft reaches 16.5 mm from the cam centre). The contingency is a **608 roller follower** under each bar (a 608 on an M8 or 8 mm pin in a small yoke on the bar underside) riding on the cam rim; that changes `bar_t` and the z-stack.
- **Stepper noise:** A4988 steppers whine at some speeds. If a tier sounds bad, shift its rpm slightly or use 1/16 microstepping; a TMC2209 driver is the quiet drop-in upgrade.
- **Stem fit:** if the stems bind at 0.3, try 0.4 (reprint only the two guide plates). Grease or a dry PTFE spray helps PLA on PLA.
- **Noise:** rubber grommets under the motor mount, and check it in a quiet room.
- **Data source** for the three tiers: not chosen yet (it does not change the mechanism).
