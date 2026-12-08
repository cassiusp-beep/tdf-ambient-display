// Growth data. See data.h. Parsed with ArduinoJson and a filter, so only total_results is kept.
#include "data.h"
#include <ArduinoJson.h>

namespace {

// Tier thresholds in observations per minute, worldwide (DECISIONS 010, starting values: tune
// them on the real feed). Evidence, 15 min windows, noon to 3:30 pm Pacific: Tue Nov 17 rose from
// about 90 at noon to 130 to 137; Tue Nov 24 from about 70 to 100 to 120 to 130 by 3 pm; Wed Nov 25
// from about 80 to 110 to 120 to 142. So a weekday afternoon reads slow or okay early and FAST by
// about 3 pm.
const float kOkayFromPerMin = 100.0f;      // below this is slow
const float kFastFromPerMin = 120.0f;      // from this up is FAST
const float kTierHysteresisPerMin = 2.0f;  // how far past a boundary the rate must go to change tier

// Display range for dataRate01(): 80..140 per minute puts the tier boundaries at 1/3 and 2/3.
const float kRateLowPerMin = 80.0f;
const float kRateHighPerMin = 140.0f;

const uint32_t kStaleAfterMs = 180000;  // about 3 missed refreshes; one failed fetch is not stale

SpeedTier currentTier = TIER_OKAY;  // slow (blue) dropped Dec 7: it jittered on the box, see tier.h
bool tierSet = false;  // the first value maps with plain thresholds, no hysteresis

bool hasValue = false;
uint32_t total = 0;
float ratePerMin = 0.0f;
uint32_t lastGoodMs = 0;

}  // namespace

bool dataParse(const String& body, uint32_t nowMs) {
  // Keep only the one field we use, so the document stays small.
  JsonDocument filter;
  filter["total_results"] = true;

  JsonDocument doc;
  DeserializationError err =
      deserializeJson(doc, body.c_str(), body.length(), DeserializationOption::Filter(filter));
  JsonVariant count = doc["total_results"];
  // is<uint32_t>() is false for a missing field, a string, a float or a negative number.
  if (err || !count.is<uint32_t>()) {
    Serial.printf("[AD] parse failed: %s\n", err ? err.c_str() : "total_results missing or not a count");
    dataMarkFailed();
    return false;
  }

  total = count.as<uint32_t>();
  ratePerMin = total / kRateWindowMin;
  lastGoodMs = nowMs;
  hasValue = true;
  return true;
}

void dataMarkFailed() {
  // Logged only: staleness comes from the age of the last good value, so a single failed fetch
  // does not change the light or the wave.
  if (hasValue) {
    Serial.printf("[AD] keeping last good rate (%.1f obs/min)\n", ratePerMin);
  }
}

bool dataHasValue() { return hasValue; }
float dataRatePerMin() { return ratePerMin; }
uint32_t dataTotal() { return total; }
float dataRate01() {
  return constrain((ratePerMin - kRateLowPerMin) / (kRateHighPerMin - kRateLowPerMin), 0.0f, 1.0f);
}

bool dataIsStale(uint32_t nowMs) {
  return hasValue && nowMs - lastGoodMs > kStaleAfterMs;
}

SpeedTier dataTierFor(float rate) {
  // Lower boundary of each tier above slow: index 0 is slow -> okay, index 1 is okay -> FAST.
  const float upAt[] = {kOkayFromPerMin, kFastFromPerMin};
  const float h = tierSet ? kTierHysteresisPerMin : 0.0f;
  int t = currentTier;
  // Step up while the rate is clearly above the next boundary, down while clearly below this one.
  while (t < TIER_FAST && rate >= upAt[t] + h) t++;
  while (t > TIER_OKAY && rate < upAt[t - 1] - h) t--;  // never below okay: two tiers only
  currentTier = (SpeedTier)t;
  tierSet = true;
  return currentTier;
}
