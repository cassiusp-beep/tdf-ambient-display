// Growth data for the Ambient Display (DECISIONS 010): parse the iNaturalist count reply, keep
// the last good rate (observations uploaded worldwide per minute), and map it to 0..1 and to a
// wave speed tier.
// Keeping the last good value and parsing only the fields in use follows Roopa Ramanujam's
// ESP32 web API tutorial: github.com/roopa-ramanujam/ESP32-web-api-example
#pragma once
#include <Arduino.h>
#include "tier.h"

// Count window, in minutes: net.cpp asks for this window and the rate divides by it.
// 30 min, because 15 min windows jump by plus or minus 15 to 20 per minute (DECISIONS 010).
const float kRateWindowMin = 30.0f;

// Parse a 200 reply ({"total_results":7457,...}). On success, stores total_results / 30 as the
// last good rate and returns true. A missing, negative or non-integer field is a failed fetch.
bool dataParse(const String& body, uint32_t nowMs);

// Log a failed fetch (network error, non-200, or bad JSON). The last good value is kept, and the
// failure alone does not make the data stale.
void dataMarkFailed();

bool dataHasValue();       // false until the first good fetch
float dataRatePerMin();    // last good rate, observations per minute
uint32_t dataTotal();      // last good total_results (observations in the window)
float dataRate01();        // rate mapped to 0..1 over the display range (clamped)

// True when the last good value is older than 3 minutes (180 s), whatever the latest fetch did.
bool dataIsStale(uint32_t nowMs);

// Map a rate (observations per minute) to a wave speed tier, with hysteresis so a rate sitting on
// a boundary does not flicker between tiers: a tier is only left once the rate is
// kTierHysteresisPerMin past the boundary. Keeps its own state (the current tier), so call it
// with one data stream only.
SpeedTier dataTierFor(float ratePerMin);
