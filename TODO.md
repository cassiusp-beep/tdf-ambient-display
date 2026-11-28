# To-do

Synced with the TDF PhysComp To-Do page on Nov 27, 2026 (both list the same items). Dates from the class 24 and 25 decks [C24, C25]. Tick items here with `[x]`.

## ESP32 and web API homework (was due Tue Nov 24, finished late Nov 27)

From class 23 [C23, slides 17 and 19].

- [x] Solder header pins on the ESP32 Feather V2 (Nov 20; all 21 signal pins pass `pio run -e pintest`)
- [x] Install the WCH CH34x USB driver and enable it in Driver Extensions (not needed: macOS's built-in driver works, port is `/dev/cu.usbserial-*`)
- [x] Flash the smoke test (`pio run -t upload`, NeoPixel cycled red, green, blue)
- [x] Register the board with Berkeley IoT at getonline.berkeley.edu (joins Berkeley-IoT, Nov 24)
- [x] Complete Roopa's ESP32 + weather API tutorial (ported to `src/` net/data/display; builder, healer, reviewer passed)
- [x] Find web APIs and show data on the onboard NeoPixel (weather on the NeoPixel; 3 more APIs scouted: NOAA tides, USGS quakes, Open-Meteo air quality)
- [ ] Solder the NeoPixel strip
- [ ] Journal W5 E1 (electronics): review the draft, then set it to ready
- [ ] Journal W5 E2 (Thu Nov 19, fabrication, heat-set inserts): review the draft, answer its TODOs, set to ready

## Project 1: Expressive Mechanics (submitted late, was due Thu Nov 19)

- [x] Finish the portfolio PDF in InDesign (real photo, video link, both repo links, Cited AI Usage page)
- [x] Demo video, 30 to 90 s, neutral background
- [x] Submit on bCourses: video, portfolio PDF, journal PDF from Releases, journal link, turntable-dragon link
- [x] Submission comment: late date, plus Python instead of p5.js, about 4 V instead of 5 V, printed base instead of laser-cut, gears instead of rod linkages

## Project 2: Ambient Display

ESP32 + web API, displayed through light, water or movement, museum quality. Work sessions Tue Dec 1 and Thu Dec 3 [C25].

- [x] Full brief pasted into `PROJECT_BRIEF.md` (Nov 27)
- [x] Pick the display concept: mechanical diagonal wave box, speed is the data (Nov 27; spec in `cad/WAVE_DESIGN.md`, DECISIONS 003 to 006)
- [x] Turn on the Fusion MCP: open Fusion, Preferences > General > API > Fusion MCP Server, then give Claude the address it shows
- [x] Checked out the Jacobs store cart (Nov 27) ($29.45: NEMA-17, A4988, 12 V 1 A adapter, inline 5.5 x 2.1 mm jack); pick up Tue Dec 2 (off campus until then)
- [x] Ordered Nov 27: **8 mm x 300 mm round linear rod** (2-pack, 1 spare) and 2 x 608 bearings. Cams, spacers and gear lock together with printed teeth (no D-shaft, no filing); the shell uses printed snap tabs (no magnets); no inserts, nuts or set screws
- [ ] Lube: PTFE dry lube or white lithium grease. Check Jacobs on Dec 2 (any hardware store or bike shop also has it). Light coat on cam rims, bar undersides and pin stems
- [x] M3 socket screw kit ordered Nov 27 (M3x6 to 30, hex key, washers). Motor uses 4 x M3x8 + flat washers; screw length = plate thickness + 3 to 4 mm, never deeper (NEMA-17 holes are about 4.5 mm)
- [x] Capacitor kit ordered Nov 27 (ALLECIN). Use the **100 uF 25 V** slot (bottom row, first), NOT the 100 uF 16 V one. Do not power the A4988 without it
- [x] Modelled everything in Fusion (Nov 27): coupon, full 4x4 box, gears; simulation PASSED (no collisions over a full turn, gears mesh with backlash, 50x torque margin). Fusion "Wave Box" + `cad/wave_box.f3d`
- [ ] **HOLD ALL PRINTING (Nov 27 evening):** redesigning to fully printed joinery (no inserts, nuts, set screws or magnets; a cam stack locked by printed teeth on a round rod). Print only from the regenerated `cad/print/` once the redesign passes review
- [ ] **Tue Dec 2**: measure coupon 1 (reprint only the two plates if the fit is off), assemble one wave line by hand, then all 7, then on the motor
- [x] Firmware (done Nov 27, reviewed PASS): A4988 STEP/DIR speed tiers (start: slow 2 rpm, okay 6 rpm, FAST 20 rpm at the shaft), non-blocking; set the A4988 current limit to about 0.35 A first
- [x] Data source picked Nov 27: **iNaturalist observations per minute, worldwide** (DECISIONS 010)
  - [x] Firmware written Nov 27 (builds clean, not yet on the board): NTP time, https count over the last 30 min, tiers slow < 100, okay 100 to 120, FAST > 120 per minute (hysteresis 2), NeoPixel previews the tiers in colour (blue-teal, green, amber; breath 6 s, 3 s, 1 s)
  - [ ] **Tue Dec 2:** flash and watch Serial on Berkeley-IoT: `[AD] clock: synced`, then `[AD] fetch: HTTP 200` and `[AD] iNat: ... obs/min ... -> tier` every minute. If https fails there (HTTP -1 or connection refused), report it before the demo. Note the heap and "stack left" numbers
- [x] Firmware showcase fixes from the Nov 27 review: hung-fetch watchdog, softer stale transition, pin dependency versions
- [ ] Fabrication: fit coupon, enclosure (3D-printed body, laser-cut faces, heat-set inserts [C24]), museum-quality finish
- [ ] Journal W6 E1 (Tue Nov 24, Othermill PCB milling demo [C25]): say what you did that session, add media
- [ ] Weekly journal entries, week 7 (created Tue and Thu nights)
- [ ] Diagrammatic analysis (system diagram or schematic, NOT Fritzing) [B-AD; C17, slide 7]
- [ ] Demo video 30 to 90 s, neutral background, **with proof the API calls work** (e.g. serial monitor or the API value on screen as the speed changes) [B-AD]
- [ ] Portfolio pages PDF: concept and context, process and iteration, final prototype and reflections, hero shot on a neutral background [B-AD]
- [ ] Project files for bCourses: code (`src/`) and CAD and print files (`cad/`) [B-AD]
- [ ] **Thu Dec 3: working prototype demo** (deadline for a working prototype; it does not have to be perfect) [C24]
- [ ] Before the showcase: remove `WIFI_SSID_2` / `WIFI_PASS_2` from `include/secrets.h` and reflash (one network recovers faster)
- [ ] **Tue Dec 8: critique and Jacobs Design Showcase**, Jacobs 310, 12:00 to 3:30 pm, **arrive 11:00 to set up**, bring everything. Ambient Display mandatory, Expressive Mechanics optional [C25]
- [ ] **Tue Dec 15: Ambient Display documentation due on bCourses** (export `project-2` from the journal repo) [C24, C25]
- [ ] **Power plan (Dec 2, in the hardware chat):** Feather on USB-C (USB wall charger or the kit's 5 V battery bank) and the 12 V adapter only to the A4988. The kit's 5 V 2 A AC/DC adapter [C15, slide 19] is an option for the Feather, but **never let a 12 V plug reach the Feather**: both bricks may use 5.5 x 2.1 mm plugs, so label them
