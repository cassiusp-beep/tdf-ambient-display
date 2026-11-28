# Ambient Display

TDF Physical Computing, Project 2 (UC Berkeley MDes, fall 2026). An Adafruit ESP32 Feather V2 that pulls live data from a web API and shows it as an ambient display. Shown at the Jacobs Design Showcase, Dec 8, 2026.

Status: phase 0 (ESP32 and web API homework). See `TODO.md`.

## Setup

1. Install the WCH CH34x USB driver and enable it in System Settings, Driver Extensions.
2. Open this folder in VS Code with the PlatformIO IDE extension.
3. `cp include/secrets.example.h include/secrets.h` and fill in Wi-Fi (register the board at getonline.berkeley.edu first).
4. `pio run -t upload`, then `pio device monitor`.

Process journal: github.com/cassiusp-beep/tdf-physcomp-journal
