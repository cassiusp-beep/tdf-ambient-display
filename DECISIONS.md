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
