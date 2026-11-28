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
- [ ] Turn on the Fusion MCP: open Fusion, Preferences > General > API > Fusion MCP Server, then give Claude the address it shows
- [x] Checked out the Jacobs store cart (Nov 27) ($29.45: NEMA-17, A4988, 12 V 1 A adapter, inline 5.5 x 2.1 mm jack); pick up Tue Dec 2 (off campus until then)
- [ ] Order on Amazon (delivered where you'll be before Dec 2): 2 x 608 bearings, 8 mm rod 300 mm+, M3 x 5.7 inserts (50 to 100), M3 x 16 countersunk x16, M3 x 8 socket x14, M3 x 10 x4, M3 x 6 set screws x15, PTFE dry lube or white lithium grease
- [x] Capacitor kit ordered Nov 27 (ALLECIN). Use the **100 uF 25 V** slot (bottom row, first), NOT the 100 uF 16 V one. Do not power the A4988 without it
- [x] Modelled everything in Fusion (Nov 27): coupon, full 4x4 box, gears; simulation PASSED (no collisions over a full turn, gears mesh with backlash, 50x torque margin). Fusion "Wave Box" + `cad/wave_box.f3d`
- [ ] **Send prints now** (about 56 h + 1.5 h coupon): `cad/print/1_coupon/` first, then `cad/print/2_box/` per `cad/print/PRINT_NOTES.md`; split across printers if possible
- [ ] **Tue Dec 2**: measure coupon 1 (reprint only the two plates if the fit is off), assemble one wave line by hand, then all 7, then on the motor
- [ ] Firmware: A4988 STEP/DIR speed tiers (start: slow 2 rpm, okay 6 rpm, FAST 20 rpm at the shaft), non-blocking; set the A4988 current limit to about 0.35 A first
- [ ] Pick the data source for the three tiers (explorer can pitch options; growth or popularity flavoured)
- [ ] Firmware showcase fixes from the Nov 27 review: hung-fetch watchdog, softer stale transition, pin dependency versions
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
