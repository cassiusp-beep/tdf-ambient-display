// LiPo battery monitor for the Ambient Display. The Feather V2 runs the board (LED and data, not
// the motor, which stays on 12 V) from a 3.7 V 2000 mAh LiPo in its BAT socket. The BAT voltage
// reaches GPIO 35 (BATT_MONITOR, A13) through a divide-by-2 divider, read with
// analogReadMilliVolts().
//
// One reading every 2 s (a short burst of ADC reads, averaged), smoothed with an exponential
// moving average. Nothing here blocks.
//
// "No battery" instead of a false "low":
//   - a reading below 2.5 V or above 4.4 V is not a LiPo (no battery, or the charger's output with
//     nothing to charge), so it reports no battery;
//   - with no battery on USB the charger output can hunt up and down; a burst that spreads more
//     than 0.5 V, or a jump of more than 0.5 V since the last reading, also counts as no battery,
//     and the battery only counts as present again after 3 steady readings in a row. While low,
//     a lone unsteady reading (after 3 steady ones) is ignored, so a single glitch does not end
//     low; 2 unsteady readings in a row, or one every other reading, still do;
//   - while charging the pin reads higher than the resting voltage, so charging does not raise a
//     new low. But a low battery that has just started charging reads only about 3.6 to 3.8 V,
//     so a warning already on can stay on for a few minutes, until the reading passes 3.70 V;
//   - with no battery the charger output may also sit steady near 4.2 V: that reads as a full
//     battery (about 100%), which is harmless, since it can never raise "low".
// Low has hysteresis: it starts once the smoothed voltage has been below 3.55 V for 3 readings
// in a row and clears only above 3.70 V. Low is never reported while the battery is absent.
#pragma once
#include <Arduino.h>

// Call once in setup(). (Currently nothing to set up: the ADC defaults are right.)
void batteryBegin();

// Call every loop. Takes a reading every 2 s and logs each change into or out of low:
// "[AD] battery: low (3.54 V)" / "[AD] battery: ok (3.71 V)", or
// "[AD] battery: none, low cleared" if the battery goes away while low.
void batteryUpdate(uint32_t nowMs);

bool batteryPresent();  // a steady, plausible LiPo voltage is being read
bool batteryLow();      // present and low (with hysteresis); false whenever not present
float batteryVolts();   // smoothed battery voltage, V (0 before the first plausible reading)
int batteryPercent();   // rough charge 0..100 from a simple LiPo curve, -1 when not present

// Short text for the per-fetch log line: "batt 3.92 V 71%" or "batt none".
void batteryDescribe(char* out, size_t len);
