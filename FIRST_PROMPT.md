Paste this into Claude Code as your first message, with this folder open in VS Code.

---

Read CLAUDE.md, TODO.md, PROJECT_BRIEF.md, DECISIONS.md and LESSONS.md, then work on phase 0: the ESP32 and web API homework, due tonight.

Context: this repo is both my ESP32 homework and the start of my Ambient Display project, so build the homework as the display's foundation (the net / data / display split in CLAUDE.md), not as throwaway tutorial code. My board is an Adafruit ESP32 Feather V2. I'm on a Mac, using PlatformIO in VS Code.

Orchestrate with the agents in .claude/agents (run each through a general-purpose agent with its model, since they are new this session). Steps:

1. Toolchain check: confirm `pio run` builds the smoke test in src/main.cpp. Tell me when to plug in the board, then flash it and read the serial monitor. If the upload port is missing, walk me through the CH34x driver and Driver Extensions setting.
2. Wi-Fi: help me create include/secrets.h from the example. Remind me the board must be registered at getonline.berkeley.edu first, and print the board's MAC address over Serial so I can register it.
3. Port Roopa's tutorial (github.com/roopa-ramanujam/ESP32-web-api-example) into src/ with the firmware-builder: fetch the weather API, parse the JSON, print the values. Then map one value to the onboard NeoPixel (for example temperature to a cool-to-warm color), non-blocking, with a calm stale-data cue if a fetch fails. Healer, then reviewer, after.
4. Suggest 3 other free, keyless APIs from github.com/public-apis/public-apis that would make good ambient data for my final project, with one line each on how they could map to light, water or movement. Don't build them yet.
5. Journal: have the journal-keeper draft W5 E1 in ../tdf-physcomp-journal (clone github.com/cassiusp-beep/tdf-physcomp-journal next to this folder if it's not there). Use my code and serial output, cite [C23, slides 17 and 19], and leave TODO lines for the photos and video I still need to shoot. Keep it as draft.
6. Update TODO.md as items finish.

Ask me before anything that needs my hands on the board (plugging in, pressing BOOT, soldering). No em dashes in anything you write.
