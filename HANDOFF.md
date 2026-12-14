# Handoff: wave box (Sun Dec 13, 2026)

## Current state (read this first; the Nov 28 notes below are history)

- **The showcase is done.** The wave box ran all day at the Jacobs Design Showcase (Tue Dec 8) on live iNaturalist data, with no issues.
- **Final build:** printed P19 base posts, laser-cut 2-layer ply guide plates (CUT_1 lower, CUT_2 upper, fit 0.25), the laser-cut shell and lid. The laser cross posts (CUT_3) were cut as a backup and not used. Assembly sheets: `cad/renders/assembly_steps_printed.png` (as built) and `assembly_steps.png` (laser posts).
- **Firmware:** two speed tiers since Dec 7, okay (green, 12 rpm) below 120 obs/min and FAST (orange, 20 rpm) from 120 (DECISIONS 013). The slow tier is off; its jitter was most likely a loose 3V wire on the breadboard rail, since fixed. Envs: `feather_v2` (main), `motortest` (okay and FAST, 10 s each), `sleep` (driver off, deep sleep; flash main to wake). No LiPo is connected (`batt none`).
- **Still to do:**
  - Documentation due **Tue Dec 15** on bCourses: the W8 E1 and E2 journal entries (drafts in progress, waiting on showcase media in `../showcase_media/`), then export `project-2`. Also the demo video with API proof, portfolio PDF, project files and diagrammatic analysis (`TODO.md`).
  - Remove the extra Wi-Fi networks from `include/secrets.h` if the box runs again.
- **Lessons from this week:** `LESSONS.md`, last section.

## Photoreal studio renders (Sun Dec 13, evening; v07 approved as final)

- **Goal (Cassius):** photoreal exterior renders in the style of his Turntable Dragon set (`../../Expressive Mechanics Submission/Nov 9/renders/`): **white studio background** (decided Dec 13), real wood and **PLA plastic texture**, box off (frozen) and on at different times. Rhino only.
- **v07 is the current set (rendered Dec 13, 21:03):** `cad/renders/studio/v07_{hero,closeup,side,high_3q,elevation_wave_trail,on_four_moments}.png` (all six checked with `ls`). Cassius looked at the raw hero and closeup and said "looks good to me". Built by `cad/tools/rhino_bridge/final5.sh` (needs Rhino open with rhinomcp listening on port 1999), which renders and then runs `compose_studio.py v07`. Raw renders, frames and textures are gitignored and rebuilt by the scripts.
- **Approved (Dec 13):** Cassius approved v07 as the final set ("looks good!") and said the reviewers are not needed for it. The reviews were skipped by his call, for this set only. The open gaps below are optional polish.
- **Optional polish (seen at 100%, not fixed):** pin tops are mostly flat green, with only the front pin showing print texture; the tab end grain in the lid slots is a flat colour; there is no extra scorch at the finger joints.
- **Pipeline:** `render_textures.py` (VER `_v13`: maple veneer scan colour, no wood bump, PLA print lines, 4 top tints, edge char) → `rhino_exterior.py` (scene; placeholders `__TEX__`, `__THETA__`, `__MODE__` all/pins) → `rhino_studio_env.py` (studio HDRI for skylight and reflections) → `rhino_studio_shots.py` via `rhino_bridge/shot.sh SHOT OUT SIZE SAMPLES TRANSP SETTLE KEY FILL RIM` (lights 0.6 0.15 0.5, `SKY=True`) → `photo_finish.py` (grain, vignette, slight fringing) → `compose_studio.py`.
- **Band edges** are a deliberate soft gradient (Cassius: "colorful gradient pins").
- **Also done this session:** photo cut-outs from IMG_4873 (`../Ambient Display Submission/indesign_pack/images/cutouts/`), the 40 s demo video (`../Ambient Display Submission/demo_video/`), and a LinkedIn post draft (in chat only).
- **Mistakes logged:** `docs/MISTAKES.md` (HDR frame colours; "photoreal" renders still CG; lighting with no bounce).


For a fresh Claude Code session picking up this project. The next session is most likely the **hardware build on Wed Dec 2** (a walkthrough chat), or a follow-up on CAD or firmware. Read this, then `CLAUDE.md`, `TODO.md` and `cad/WAVE_DESIGN.md`.

## Paste this to start the next session

> Read HANDOFF.md, CLAUDE.md, TODO.md, docs/ASSEMBLY.md, docs/WIRING.md and cad/laser/LASER_ASSEMBLY.md. Walk me through building the wave box step by step.

For CAD changes, use this instead:

> Read HANDOFF.md, CLAUDE.md, TODO.md and cad/WAVE_DESIGN.md. Fusion is open with "Wave Box" and the MCP server on. I want to change: [list your changes]. Run CAD work through the fabricator role and check it with the reviewer, as CLAUDE.md says.

## Where things stand

| Area | State |
|---|---|
| Concept | Mechanical diagonal wave: 4 x 4 pins, one camshaft with 7 round eccentric cams, a NEMA-17 through 2:1 gears. The data sets the speed: slow (30 s per wave), okay (10 s), FAST (3 s). DECISIONS 003 to 008 |
| Data source | **iNaturalist observations per minute, worldwide** (DECISIONS 010). One keyless https request a minute counts observations over a 30 min window that ends 2 min ago. Time comes from NTP, with the HTTP Date header as fallback. Tiers: slow < 100, okay 100 to 120, FAST > 120 per minute. On home Wi-Fi it fetched HTTP 200 and read 158 obs/min, so FAST |
| Firmware | Done. Flashed Nov 28, reviewed PASS. LED preview: slow blue-teal, okay green, FAST orange (255, 45, 0), breathing with periods of 6 s, 3 s and 1 s. Motor tiers (FastAccelStepper, A4988) are non-blocking. 3-hour soak test **PASSED (Nov 28, 6 pm to 9 pm, home Wi-Fi): 180 of 180 fetches HTTP 200, no Wi-Fi drops, restarts or parse failures; free heap steady about 191 KB, low-water settled at about 127 KB after the first hour; stack left 8.2 KB; fetch median 1.2 s (2 slow at about 10 s, still OK); 142 to 183 obs/min, FAST**. Not yet checked on Berkeley-IoT: https and NTP. Optional power: an Adafruit 3.7 V 2000 mAh LiPo on the Feather's BAT socket runs the board and LED without a wall plug (decided Dec 4: LED only; the motor still needs the 12 V adapter) |
| Fusion model | "Wave Box" in Fusion's Default Project (saved), plus `cad/wave_box.f3d` (may be older than the cloud copy; re-export after changes). Browser: `Wave_Box`, with hidden `Coupon_1` and `_Archive_Rig`. A "Wave Box upright" named view exists. The printed `Top_Plate` and `Shell` are hidden, not deleted. 115 user parameters, fit values first |
| Simulation | **Passed.** Gears: 36 positions, 0 collisions, real backlash. Full turn: 24 positions, all parts, 0 collisions, with the shell on too; measured = expected to 0.000 mm; torque margin 50x. Ply case: 0 interference, cam heights exact. Data in `cad/sim/` |
| Printed joinery | Passed independent review (DECISIONS 009) after several fix rounds: dog-tooth cams that phase themselves, snap latches, closed pin caps, double-D stems, no upper wall ledges, printed mesh gauge, cone-tipped pegs. No heat-set inserts, nuts, set screws, collars or magnets |
| Laser-cut case | Passed review (DECISIONS 011). **1/8 in plywood**, 3 sheets of 12 x 24 in. **Shell:** a 4-wall finger-jointed box, CA glued, that slides down over the printed walls and lifts off. **Lid:** two laminated ply layers (PVA recommended for the laminate), sitting on the 4 upper-column pegs, with the shell's top tabs through its slots. Engraved: the iNaturalist legend, title and credit, port labels, k0 to k6. Files in `cad/laser/` (SVG, PDF and .ai, plus kerf sets 0.10 and 0.20; default 0.15). Build guide: `cad/laser/LASER_ASSEMBLY.md` |
| Print plan | 11 plates, about 47 h on one printer (`cad/print/3_plates/PLATES.md`). P01 coupon was printing on Nov 28. P02 (16 pins, blocks, mount, gauge, dowels) is the longest job at about 17 h. The printed top plate and shell (P11, P15 to P18) are optional fallbacks only. Regenerate with `cad/tools/make_plates.py` if parts change |
| Hardware | Jacobs order checked out (NEMA-17, A4988, 12 V 1 A adapter, 5.5 x 2.1 mm jack), to pick up Wed Dec 2. Ordered on Amazon: capacitor kit (use the 100 uF 25 V slot), 8 x 300 mm rod (the shop cuts it to 255 mm on Dec 2), 2 x 608 bearings, M3 socket screw kit. Plywood bought. Lube: check Jacobs |
| Firmware docs | `docs/ASSEMBLY.md` (mechanical build, matches the printed-joinery design), `docs/WIRING.md` (A4988 wiring and first power), `cad/laser/LASER_ASSEMBLY.md` (laser parts and gluing), `cad/laser/LASER_NOTES.md` (cut settings, kerf, test strip), `cad/WAVE_DESIGN.md` (source of truth for CAD), `PROJECT_BRIEF.md` (full brief) |
| Git | Private repo **github.com/cassiusp-beep/tdf-ambient-display**. Push big changes with `git -c http.version=HTTP/1.1 push`; split very large commits (single pushes above about 20 MB have failed) |
| Journal | W5 E1, W5 E2 and W6 E1 are merged and ready in `../tdf-physcomp-journal` (check the TODO list: its items for those entries are still unticked). Next: W7 E1 (draft, class night Tue Dec 1) and W7 E2 (Thu Dec 3), both from `docs/PROCESS_LOG.md` |

## In progress

- **Wed Dec 2, the one build day on campus.** Follow the Dec 2 checklist in `TODO.md`. The walkthrough chat uses `docs/ASSEMBLY.md`, `docs/WIRING.md` and `cad/laser/LASER_ASSEMBLY.md`.
- **Printing:** the 11 plates on one printer, about 47 h. Coupon P01 first; it decides whether the other fits need changing.

## Open decisions (the human's)

1. Solo, or a group of two (the brief allows two). Not answered yet.

## Dates

- **Tue Dec 1:** class night. Journal W7 E1 draft.
- **Wed Dec 2:** the one build day on campus. Pick up the Jacobs order, cut the laser test strip first, then the shell and lid. Measure the ply with calipers, measure coupon 1, flash the firmware and check https and NTP on Berkeley-IoT, assemble one line, then all 7, then wire the motor.
- **Thu Dec 3:** working prototype demo.
- **Tue Dec 8:** critique and Jacobs Design Showcase, Jacobs 310, 12:00 to 3:30 pm, **arrive 11:00**. Remove `WIFI_SSID_2` and `WIFI_PASS_2` from `include/secrets.h` and reflash before this.
- **Tue Dec 15:** documentation due: demo video with API proof, portfolio pages PDF, project files, journal export, and a diagrammatic analysis (not Fritzing).

## CAD notes

- **Fusion crash (Nov 28):** Fusion crashed once while a script was moving many jointed parts between components. **Do not bulk-move occurrences inside `Wave_Box`.** Move one part at a time, and check the timeline after each change.
- Before any change, read the current design (the human models by hand too).
- Ideas still open: measure the real NEMA-17 body length (the motor mount slots allow ±1.5 mm along the centre distance); a TMC2209 driver if the A4988 is noisy; 608 roller followers on the cams if friction is high; colour-gradient pin wraps (a separate design layer).

## Rules that matter (from CLAUDE.md; follow them)

- The **main session delegates**: fabricator (CAD, opus) then reviewer (opus); firmware-builder, healer and reviewer for code; journal-keeper (sonnet) for the journal; documenter (haiku) for docs. Run each through a general-purpose agent told to read `.claude/agents/<role>.md`, passing its model.
- **Fusion MCP:** read the design before changing it; never delete the human's work; keep `cad/WAVE_DESIGN.md` in sync with the Fusion parameters; apply the colour code (line k: red, orange, yellow, green, blue, indigo, violet; gears white and black; frame light grey; shell `WAVE_shell`). **Save only when the human approves** (they approved saving "Wave Box").
- When simulating, **verify the parts actually moved** (measured vs expected). The first sweep on Nov 27 silently didn't rotate because Fusion grounded the shaft.
- No em dashes anywhere. Never print or commit `include/secrets.h`. Never invent results or photos for the journal.
