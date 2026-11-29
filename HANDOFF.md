# Handoff: wave box (Nov 27, 2026, evening)

For a fresh Claude Code session picking up this project, especially more **CAD work in Fusion** to make the box easier to build. Read this, then `CLAUDE.md`, `TODO.md` and `cad/WAVE_DESIGN.md`.

## Paste this to start the next session

> Read HANDOFF.md, CLAUDE.md, TODO.md and cad/WAVE_DESIGN.md. Fusion is open with "Wave Box" and the MCP server on. I want to make the CAD easier to build. Here's what I want to change: [list your changes]. Run CAD work through the fabricator role and check it with the reviewer, as CLAUDE.md says.

## Where things stand

| Area | State |
|---|---|
| Concept | Mechanical diagonal wave: 4x4 pins, one camshaft with 7 round eccentric cams, a NEMA-17 through 2:1 gears. The data sets the speed: slow (30 s per wave), okay (10 s), FAST (3 s). DECISIONS 003 to 008 |
| Fusion model | "Wave Box" in Fusion's **Default Project** (saved), plus `cad/wave_box.f3d` (may be older than the cloud copy; re-export after changes). 115 user parameters, fit values first; about 884 healthy timeline items |
| Simulation | **Passed.** Gears: 36 positions, 0 collisions, real backlash (0.056 mm gap, ±0.15 deg). Full turn: 24 positions, all parts, 0 collisions, measured = expected to 0.000 mm. With the shell on: 24 positions, 0 collisions. Torque margin 50x. Data in `cad/sim/` |
| Removable shell | `Shell` component (Shell_N/S/E/W) hides the frame and mechanism. **Toggle it in Fusion with the eye icon on `Shell`.** The E "port" wall gives USB-C and 12 V access. The fabricator is finishing its docs and print files (see "In progress") |
| Print files | `cad/print/2_box/` (print-pose parts) and `cad/print/3_plates/` (256 mm build plates, as Bambu-ready .3mf, .stl and layout .svg). **The plates are being regenerated after the shell and wall change; check `PLATES.md` is current before printing** |
| Firmware | Done until hardware: net/data/display, A4988 speed tiers (FastAccelStepper 0.33.14), slow from boot, hung-fetch (120 s) and loop watchdogs, soft stale fade. Reviewed, PASS. `pio run -e motortest` tests the motor alone |
| Docs | `docs/ASSEMBLY.md` (mechanical build, 10 sections, with `docs/cam_phasing_card.svg`), `docs/WIRING.md` (A4988 wiring and first power), `docs/PROCESS_LOG.md` (feeds journal W7 E1 and E2), `PROJECT_BRIEF.md` (full brief and requirements map) |
| Git | Private repo **github.com/cassiusp-beep/tdf-ambient-display**. Push big changes with `git -c http.version=HTTP/1.1 push`; split very large commits (single pushes above about 20 MB have failed) |
| Journal | W5 E1, W5 E2 and W6 E1 are merged and ready (`../tdf-physcomp-journal`). The next entries are W7 E1 (Dec 1) and W7 E2 (Dec 3), from `docs/PROCESS_LOG.md` |

## In progress when this was written
- **Fabricator: finishing the shell.** Final shell sweep CSV, consistent `cad/print/2_box/`, the plate list in `PLATES.md`, shell sections in `WAVE_DESIGN.md`, `PRINT_NOTES.md` and `ASSEMBLY.md`. If the next session finds these unfinished, finish them first.
- **Plate regeneration:** the packer is in `cad/tools/make_plates.py` (pure Python, no installs; uses `cad/tools/stlio.py`). Edit the `PLATES` list at its top to match the current `cad/print/2_box/` files, then run `python3 cad/tools/make_plates.py "$PWD/cad/print"`. It writes one .3mf (separate objects), one .stl and one layout .svg per plate into `cad/print/3_plates/`, packing with 5 mm gaps and a 3 mm margin on a 256 x 256 bed. It stops if a part doesn't fit or parts overlap. After running it, check part volumes (as done Nov 27) and update `PLATES.md`.

## Decisions still open (the human's)
1. **Data source (a "true growth number").** Tested Nov 27:
   - Only **Hacker News new posts per minute** (`https://hacker-news.firebaseio.com/v0/maxitem.json`; rate = id delta over 10 to 20 min) moves within a showcase afternoon, and it *falls* (about 16 to 10 per minute, noon to 3:30 pm on Tue Nov 24).
   - Wikipedia reading growth, market growth, OSM and GitHub stayed in one tier, or weren't usable.
   - Options: HN with a tuned range; HN relative to its own last 2 hours ("growing faster than usual"); or BART busyness at Downtown Berkeley (not growth).
   - **All candidate APIs need https** (`WiFiClientSecure` + `setInsecure()`). Test on Berkeley-IoT on Dec 2.
2. Solo, or a group of two (the brief allows two).

## CAD ideas already raised (candidates for "easier to build")
- **Cam phasing:** set by hand with the printed phasing card. A **D-flat rod** or a **printed phasing jig** would make it repeatable (reviewer suggestion).
- The **guide plates rest on wall ledges** by gravity; optional printed sleeves or clips to clamp them.
- **Top plate webs are 4 mm**; handle with care, or widen them if the pin pitch allows.
- The **motor body length is assumed to be 40 mm**; measure the real NEMA-17 and update the mount.
- The **rig** (separate one-line frame) is superseded; its frame parts are "not for print".
- **Possible:** colour-gradient pin wraps (separate design layer), a 608 roller follower on the cams if friction is high, and a TMC2209 driver if the A4988 is noisy.

## Rules that matter (from CLAUDE.md; follow them)
- The **main session delegates**: fabricator (CAD, opus) then reviewer (opus); firmware-builder, healer and reviewer for code; journal-keeper (sonnet) for the journal; documenter (haiku) for docs. Run each through a general-purpose agent told to read `.claude/agents/<role>.md`, passing its model.
- **Fusion MCP:** read the design before changing it; never delete the human's work; keep `cad/WAVE_DESIGN.md` in sync with the Fusion parameters; apply the colour code (line k: red, orange, yellow, green, blue, indigo, violet; gears white and black; frame light grey; shell `WAVE_shell`). **Save only when the human approves** (they approved saving "Wave Box").
- When simulating, **verify the parts actually moved** (measured vs expected). The first sweep on Nov 27 silently didn't rotate because Fusion grounded the shaft.
- No em dashes anywhere. Never print or commit `include/secrets.h`. Never invent results or photos for the journal.

## Dates
- **Wed Dec 2:** the human is back on campus. Pick up prints and the Jacobs order (NEMA-17, A4988, 12 V adapter, jack), measure coupon 1, assemble one line, then all 7, then wire the motor. A separate chat walks through `docs/ASSEMBLY.md` and `docs/WIRING.md`.
- **Thu Dec 3:** working prototype demo.
- **Tue Dec 8:** critique and Jacobs Design Showcase, Jacobs 310, 12:00 to 3:30 pm, **arrive 11:00**. Remove the home Wi-Fi from `secrets.h` first.
- **Tue Dec 15:** documentation due: demo video with API proof, portfolio pages PDF, project files, journal export, and a diagrammatic analysis (not Fritzing).
