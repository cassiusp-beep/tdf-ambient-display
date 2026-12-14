# To-do

Updated Nov 28, 2026 (evening). Dates from the class 24 and 25 decks [C24, C25]. Tick items here with `[x]`. Finished items stay in the list (ticked) as history.

## ESP32 and web API homework (was due Tue Nov 24, finished late Nov 27)

From class 23 [C23, slides 17 and 19].

- [x] Solder header pins on the ESP32 Feather V2 (Nov 20; all 21 signal pins pass `pio run -e pintest`)
- [x] Install the WCH CH34x USB driver and enable it in Driver Extensions (not needed: macOS's built-in driver works, port is `/dev/cu.usbserial-*`)
- [x] Flash the smoke test (`pio run -t upload`, NeoPixel cycled red, green, blue)
- [x] Register the board with Berkeley IoT at getonline.berkeley.edu (joins Berkeley-IoT, Nov 24)
- [x] Complete Roopa's ESP32 + weather API tutorial (ported to `src/` net/data/display; builder, healer, reviewer passed)
- [x] Find web APIs and show data on the onboard NeoPixel (weather on the NeoPixel; 3 more APIs scouted: NOAA tides, USGS quakes, Open-Meteo air quality)
- [ ] Solder the NeoPixel strip (**optional**: the wave box needs no external strip; the onboard NeoPixel shows the tier preview)
- [x] Journal W5 E1 (electronics): review the draft, then set it to ready (merged, PR #1)
- [x] Journal W5 E2 (Thu Nov 19, fabrication, heat-set inserts): review the draft, answer its TODOs, set to ready (merged, PR #1)

## Project 1: Expressive Mechanics (submitted late, was due Thu Nov 19)

- [x] Finish the portfolio PDF in InDesign (real photo, video link, both repo links, Cited AI Usage page)
- [x] Demo video, 30 to 90 s, neutral background
- [x] Submit on bCourses: video, portfolio PDF, journal PDF from Releases, journal link, turntable-dragon link
- [x] Submission comment: late date, plus Python instead of p5.js, about 4 V instead of 5 V, printed base instead of laser-cut, gears instead of rod linkages

## Project 2: Ambient Display

ESP32 + web API, displayed through light, water or movement, museum quality. Work sessions Tue Dec 1 and Thu Dec 3 [C25].

### Showcase build: wood guide plates and base posts (DECISIONS 012, 013). Done, the box ran all day at the Dec 8 showcase

- [x] Print P19_base_posts (the printed posts are the ones in the final box)
- [x] Laser (Sun Dec 6): CUT_1 lower plate (D0.25) and CUT_2 upper plate (R0.25), no test strip; then CUT_3 laser cross posts in the spare ply as a backup (not used)
- [x] Glue the two laminates, then build per `docs/ASSEMBLY.md` steps 4 to 9
- [x] Glue the motor mount after the mesh gauge sets the centre distance
- [x] Fusion: `Base_Post_*` and `Laser_Guide_Plate_Lower/Upper` modelled, walls and printed plates hidden, interference sweep 0 overlap, screenshot `cad/renders/guide_posts_fusion.png`, saved (Dec 5 evening)

### Decided and done

- [x] Full brief pasted into `PROJECT_BRIEF.md` (Nov 27)
- [x] Pick the display concept: mechanical diagonal wave box, speed is the data (Nov 27; spec in `cad/WAVE_DESIGN.md`, DECISIONS 003 to 006)
- [x] Turn on the Fusion MCP: open Fusion, Preferences > General > API > Fusion MCP Server, then give Claude the address it shows
- [x] Checked out the Jacobs store cart (Nov 27) ($29.45: NEMA-17, A4988, 12 V 1 A adapter, inline 5.5 x 2.1 mm jack); pick up Wed Dec 2 (see the checklist below)
- [x] Ordered Nov 27 on Amazon: **8 mm x 300 mm round linear rod** (2-pack, 1 spare; the shop cuts it to 255 mm on Dec 2) and 2 x 608 bearings. Cams, spacers and gear lock together with printed teeth (no D-shaft, no filing); the printed joints use snaps and press fits (no magnets); no inserts, nuts or set screws
- [x] M3 socket screw kit ordered Nov 27 (M3x6 to 30, hex key, washers). Motor uses 4 x M3x8 + flat washers; screw length = plate thickness + 3 to 4 mm, never deeper (NEMA-17 holes are about 4.5 mm)
- [x] Capacitor kit ordered Nov 27 (ALLECIN). Use the **100 uF 25 V** slot (bottom row, first), NOT the 100 uF 16 V one. Do not power the A4988 without it
- [x] Plywood bought (1/8 in, for the laser-cut shell and lid; 3 sheets of 12 x 24 in)
- [x] Modelled everything in Fusion (Nov 27): coupon, full 4x4 box, gears; simulation PASSED (no collisions over a full turn, gears mesh with backlash, 50x torque margin). Fusion "Wave Box" + `cad/wave_box.f3d`
- [x] Printed-joinery redesign passed independent review (Nov 28; DECISIONS 009). Fits are tuned by coupon 1 on Dec 2; the fit table in `cad/print/3_plates/PLATES.md` says which plates to reprint if one is off
- [x] Laser-cut ply shell and lid passed review (Nov 28; DECISIONS 011). Cut files in `cad/laser/`, build guide `cad/laser/LASER_ASSEMBLY.md`
- [x] Print plan set to 11 plates, about 47 h on one printer (`cad/print/3_plates/PLATES.md`; the printed top plate and shell are optional fallbacks only)
- [x] Data source picked Nov 27: **iNaturalist observations per minute, worldwide** (DECISIONS 010)
  - [x] Firmware done (Nov 27, reviewed PASS), flashed Nov 28: NTP time, https count over the last 30 min ending 2 min ago, tiers slow < 100, okay 100 to 120, FAST > 120 per minute (hysteresis 2). NeoPixel previews the tiers: slow blue-teal, okay green, FAST orange (255, 45, 0); breath periods 6 s, 3 s, 1 s
  - [x] Home Wi-Fi test (Nov 28): fetched HTTP 200 and read 158 obs/min, so FAST
  - [x] Firmware showcase fixes from the Nov 27 review: hung-fetch watchdog, softer stale transition, pin dependency versions
- [x] Motor firmware (Nov 27, reviewed PASS): A4988 STEP/DIR speed tiers (slow 2 rpm, okay 12 rpm since Dec 4, FAST 20 rpm at the shaft), non-blocking; current limit to about 0.35 A first

### Open

- [x] **Soak test PASSED (Nov 28, 6 pm to 9 pm, home Wi-Fi): 180 of 180 fetches HTTP 200, no Wi-Fi drops, restarts or parse failures; free heap steady about 191 KB, low-water settled at about 127 KB after the first hour; stack left 8.2 KB; fetch median 1.2 s (2 slow at about 10 s, still OK); 142 to 183 obs/min, FAST**
- [ ] Berkeley-IoT check (Wed Dec 2): https and NTP are not yet confirmed there (see the Dec 2 checklist)
- [x] Print the 11 plates (about 47 h, one printer). Coupon P01 first (was printing Nov 28); then P02, which is 17 h, so start it overnight
- [x] Fabrication: fit coupon 1, assemble the wave box, laser-cut ply shell and lid (DECISIONS 011), museum-quality finish. No heat-set inserts (DECISIONS 009)
- [ ] Lube: PTFE dry lube or white lithium grease. Check Jacobs on Dec 2 (any hardware store or bike shop also has it). Light coat on cam rims, bar undersides and pin stems
- [x] Journal W6 E1 (Tue Nov 24, Othermill PCB milling demo [C25]): say what you did that session, add media (merged, PR #1)
- [x] Journal W7 E1 and W7 E2 (merged, PR #2, Dec 6)
- [ ] Journal W8 E1 (Tue Dec 8, electronics) and W8 E2 (Thu Dec 10, fabrication): drafts in progress Dec 13, waiting on showcase photos and video in `../showcase_media/`
- [ ] Diagrammatic analysis (system diagram or schematic, NOT Fritzing) [B-AD; C17, slide 7]
- [ ] Demo video 30 to 90 s, neutral background, **with proof the API calls work** (e.g. serial monitor or the API value on screen as the speed changes) [B-AD]
- [ ] Portfolio pages PDF: concept and context, process and iteration, final prototype and reflections, hero shot on a neutral background [B-AD]
- [ ] Project files for bCourses: code (`src/`) and CAD and print files (`cad/`) [B-AD]
- [ ] Solo or a group of two (the brief allows two). Not answered yet
- [x] **Thu Dec 3: working prototype demo** (deadline for a working prototype; it does not have to be perfect) [C24]
- [ ] Remove the extra Wi-Fi networks (`WIFI_SSID_2`, `WIFI_SSID_3` and their passwords) from `include/secrets.h` and reflash, if the box runs again. Not done before the showcase
- [ ] Optional: bring the slow tier back (2 rpm, or 3 to 4 rpm). Its Dec 7 jitter was most likely the loose 3V wire, not the speed (DECISIONS 013); check it with the motor test first
- [x] **Tue Dec 8: critique and Jacobs Design Showcase** (ran all day on live data, no issues), Jacobs 310, 12:00 to 3:30 pm, **arrive 11:00 to set up**, bring everything. Ambient Display mandatory, Expressive Mechanics optional [C25]
- [ ] **Tue Dec 15: Ambient Display documentation due on bCourses** (export `project-2` from the journal repo) [C24, C25]

## Wed Dec 2: build day checklist

Dec 2 is the one build day on campus (until then, remote printing only). Thu Dec 3 is the demo.

- [ ] Pick up the Jacobs order: NEMA-17, A4988, 12 V 1 A adapter, 5.5 x 2.1 mm jack
- [ ] Pick up the rod from the shop: it cuts the 8 mm x 300 mm rod to **255 mm** (`box_shaft_l`)
- [ ] Buy lube at Jacobs if you don't have it (PTFE dry lube or white lithium grease)
- [ ] Laser at Jacobs, in this order (`cad/laser/LASER_NOTES.md`):
  - [ ] Measure the ply thickness with calipers at 3 or 4 spots per sheet; write the average down
  - [ ] Cut the test strip first (`sheet0_TEST_STRIP_cut_first`), measure it, and choose the kerf set (0.10, 0.15 or 0.20)
  - [ ] Sheet 1 (shell N and S), sheet 2 (shell E and W), sheet 3 (lid); the optional inside labels only if wanted
- [ ] Glue (`cad/laser/LASER_ASSEMBLY.md`): the lid laminate (PVA recommended) first, then the shell corners (CA, dots); dry-fit before any glue
- [ ] Measure coupon 1. If a fit is off, reprint only the plates the fit table in `PLATES.md` names
- [ ] Assemble one wave line by hand (`docs/ASSEMBLY.md`), then all 7
- [ ] Wire the motor (`docs/WIRING.md`). Set the A4988 current limit to about 0.35 A first
- [ ] Firmware on Berkeley-IoT: flash, then watch Serial for `[AD] clock: synced`, `[AD] fetch: HTTP 200` and `[AD] iNat: ... obs/min ... -> tier` each minute. Confirm https and NTP. If https fails (HTTP -1 or connection refused), report it before the demo. Note the heap and "stack left" numbers
- [x] Log the Nov 28 soak test result (see Project 2 above)
- [ ] **Power plan:** Feather on USB-C (USB wall charger or the kit's 5 V battery bank) and the 12 V adapter only to the A4988. The kit's 5 V 2 A AC/DC adapter [C15, slide 19] is an option for the Feather, but **never let a 12 V plug reach the Feather**: both bricks may use 5.5 x 2.1 mm plugs, so label them
