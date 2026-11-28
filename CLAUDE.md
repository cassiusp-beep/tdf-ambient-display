# Ambient Display (TDF Physical Computing, Project 2)

**Starting a new session? Read `TODO.md` first** (what is due and what is next), then `PROJECT_BRIEF.md` (the assignment), `DECISIONS.md` (settled choices) and `LESSONS.md` (what went wrong on earlier projects).

An ambient display for DESINV 202 Technology Design Foundations, UC Berkeley MDes (Cassius Palacio). An Adafruit ESP32 Feather V2 pulls live data from a web API and shows it through light, water or movement, at museum quality. Shown at the Jacobs Design Showcase, Tue Dec 8, 2026. Instructors: Chris Myers, Sudhu Tewari; GSI: Alistair Vizuet.

## Phases

- **Phase 0, ESP32 and web API homework (due Tue Nov 24) [C23, slides 17 and 19].** Port Roopa's ESP32 + weather API tutorial (github.com/roopa-ramanujam/ESP32-web-api-example) into this repo, then show live API data on the onboard NeoPixel. Build it with the same `net` / `data` / `display` split the display will use, so phase 0 code becomes phase 1's foundation. Documented in journal W5 E1.
- **Phase 1, Ambient Display (Nov 24 to Dec 8).** Concept chosen Nov 27: a mechanical diagonal wave box (4 x 4 pins, one camshaft, stepper), where the data sets the wave's speed in three tiers. Mechanism spec: `cad/WAVE_DESIGN.md` (read it before any CAD or motor work). Working prototype demo Thu Dec 3; showcase Tue Dec 8; documentation due Tue Dec 15.

## Build (PlatformIO in VS Code)

```bash
pio run                      # build
pio run -t upload            # flash the Feather (USB-C data cable, WCH CH34x driver installed)
pio device monitor           # serial at 115200
pio platform update espressif32   # if the board ID is unknown
```

The upload port shows up as `/dev/cu.usbserial-*` with macOS's built-in driver (on this Mac, Nov 2026). If no port appears, try another USB-C data cable, then the WCH CH34x driver (System Settings, General, Login Items and Extensions, Driver Extensions). `pio` may not be on PATH: use `~/.platformio/penv/bin/pio`. Diagnostic envs: `pio run -e pintest` (solder joints), `pio run -e wifiscan` (second Wi-Fi network).

## Hardware rules

- The Feather V2 is **3.3 V logic and not 5 V tolerant.** Anything that outputs 5 V (sensors, level-shifted strips) needs a level shifter or a divider.
- The onboard NeoPixel is `PIN_NEOPIXEL` and needs `NEOPIXEL_I2C_POWER` set HIGH first. Use the variant's pin names, not raw numbers.
- External NeoPixel strips, pumps and motors get their own 5 V supply with a **common ground**. Never power them from the Feather's 3V pin. Budget about 60 mA per NeoPixel at full white.
- Motors and pumps go through a driver (MOSFET or H-bridge) with a flyback diode, never straight off a GPIO.

## Code rules

- Wi-Fi credentials and API keys live in `include/secrets.h` (gitignored; template in `include/secrets.example.h`). Never commit them or paste them into docs.
- Berkeley networks: the board must be registered at getonline.berkeley.edu (Berkeley IoT) before it can join.
- Poll APIs politely: respect the API's rate limit, cache the last good value, and **never block the display on the network.** If a request fails, keep showing the last value and fade or pulse to signal staleness, never freeze or go dark.
- Keep files small and single-purpose: `src/main.cpp` (setup and loop), `src/net.*` (Wi-Fi and HTTP), `src/data.*` (parse and map data to a 0..1 value), `src/display.*` (light, water or motion output). New concerns get new files.
- Animation runs on `millis()`, never `delay()`, so the display stays smooth while the network works.
- No em dashes in any text, docs, comments or journal entries.

## Fabrication rules (from the turntable dragon)

- CAD is in **Autodesk Fusion**, parametric through **User Parameters**, with the fit values grouped first so one clearance change updates every part. `cad/WAVE_DESIGN.md` is the source of truth for names, values and the assembly colour code; keep it and the Fusion parameters in sync. Exports (STL, 3MF, DXF) and a saved `.f3d` live in `cad/`.
- **Fusion MCP:** Claude edits the design open in desktop Fusion through Autodesk's local Fusion MCP Server. The human also models by hand, so read the current design before changing it, never delete or overwrite the human's bodies or sketches, and say which components you changed. Apply the colour code from `cad/WAVE_DESIGN.md` to every part you create.
- Print a **fit-test coupon** before any full print, and design every moving or press-fit joint with stated clearance.
- Prefer one simple mechanism repeated over many coupled ones. Tolerances stack.
- Hide the electronics. The object should read as an object, not a circuit, but keep USB-C reachable for reflashing.

## Documentation

The process journal lives in a separate repo, `../tdf-physcomp-journal` (github.com/cassiusp-beep/tdf-physcomp-journal). Entries are created automatically on Tuesday and Thursday nights and must pass `python3 scripts/journal.py check` there (video, images, code, circuit, write-up of 40+ words; fabrication entries need images and a write-up). Cite lecture slides by key from its `sources/lecture-slides.md` (C23 is the ESP32 and web APIs class; B-AD is this brief). Never invent photos, measurements or results: leave a clear TODO for the human instead.

## Agents

Roster adapted from SVSD-Winners and proxy-ar, in `.claude/agents/`. **The main session orchestrates and delegates every step to these roles, passing all context (file paths, prior outputs, serial logs, the user's photos).** It does not do a role's job itself.

- New phase or open design question: **explorer** (3 divergent paths, pre-mortem, never edits) → human approval.
- Firmware slice: **firmware-builder** → **healer** → **reviewer** → **documenter**.
- Physical slice: **fabricator** (CAD, fit coupon, print and cut files) → **reviewer** → **documenter**.
- Twice a week, or after anything worth showing: **journal-keeper** drafts the entry in `../tdf-physcomp-journal` from real photos, code and serial logs.

Agents created mid-session are not registered until the next session; until then, run a role through a general-purpose agent told to read and follow `.claude/agents/<role>.md`, and **always pass that role's `model:` from its frontmatter** (opus for firmware-builder, fabricator, reviewer; sonnet for explorer, healer, journal-keeper; haiku for documenter).
