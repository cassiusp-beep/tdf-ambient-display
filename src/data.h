// Weather data for the Ambient Display: parse the Open-Meteo reply, keep the last good
// values, and map them to 0..1 for the display.
// Reading temperature and wind from current_weather is the idea in Roopa Ramanujam's
// ESP32 web API tutorial: github.com/roopa-ramanujam/ESP32-web-api-example
#pragma once
#include <Arduino.h>
#include "tier.h"

// Parse a 200 reply. On success, stores temp and wind as the last good values and returns true.
bool dataParse(const String& body, uint32_t nowMs);

// Log a failed fetch (network error, non-200, or bad JSON). Last good values are kept, and the
// failure alone does not make the data stale.
void dataMarkFailed();

bool dataHasValue();     // false until the first good fetch
float dataTemp01();      // 0 = cold end, 1 = warm end (clamped)
float dataWind01();      // 0 = calm, 1 = windy (clamped)

// True when the last good value is older than 3 minutes (180 s), whatever the latest fetch did.
bool dataIsStale(uint32_t nowMs);

// Map a 0..1 value to a wave speed tier, with hysteresis so a value sitting on a boundary does not
// flicker between tiers: a tier is only left once the value is kTierHysteresis past the boundary.
// Keeps its own state (the current tier), so call it with one data stream only.
// For now main feeds it dataTemp01(), a stand-in until the real data source is picked.
SpeedTier dataTierFor(float v01);
