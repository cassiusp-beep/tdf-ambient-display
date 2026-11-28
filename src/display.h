// Onboard NeoPixel output for the Ambient Display: a colour preview of the wave tiers, so the
// behaviour can be watched with the Feather alone (no motor), and a status light with the motor.
// Builds on Roopa Ramanujam's tutorial idea (colour from the data, rhythm from the data),
// reworked to be calm: smooth colour easing and a gentle breathing pulse.
//   waiting (no data yet): dim warm white, slow breath
//   fresh data:            tier colour (slow blue-teal, okay leaf green, FAST amber-orange),
//                          nudged slightly by the rate within the tier; the breath quickens with
//                          the tier, mirroring the wave speed
//   stale data:            same colour, washed out and dimmer, slow breath
// Each change between these looks, and between tiers, eases over about 2 s instead of snapping.
// All timing is on millis(); nothing here blocks.
#pragma once
#include <Arduino.h>
#include "tier.h"

void displayBegin();

// Call every loop. tier and rate01 (0..1, from dataRate01()) are ignored until hasValue is true.
void displayUpdate(uint32_t nowMs, bool hasValue, SpeedTier tier, float rate01, bool stale);
