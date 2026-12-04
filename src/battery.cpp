// LiPo battery monitor. See battery.h.
#include "battery.h"

namespace {

const uint8_t kPin = BATT_MONITOR;  // GPIO 35 (A13) on the Feather V2, BAT through a divide-by-2
const float kDivider = 2.0f;

const uint32_t kSampleMs = 2000;   // one reading every 2 s
const int kBurstReads = 8;         // ADC reads averaged per reading (a few tens of microseconds each)
const float kEmaAlpha = 0.2f;      // smoothing per reading: about a 10 s time constant

// Plausible LiPo range. Outside it there is no battery (or only the charger's output).
const float kMinPlausibleV = 2.5f;
const float kMaxPlausibleV = 4.4f;
// A real battery is steady. A wider burst, or a bigger jump between readings, is the charger
// hunting with no battery attached (or USB just plugged in), so it counts as no battery for now.
const float kMaxBurstSpreadV = 0.5f;  // wide, so ordinary ESP32 ADC noise never trips it
const float kMaxJumpV = 0.5f;
const int kStableReadings = 3;  // steady readings in a row before the battery counts as present
// While low, one unsteady reading is ignored if at least this many steady ones came just before
// it, so a lone glitch keeps low, but 2 in a row, or a charger hunting every other reading, ends it.
const int kSteadyBeforeGlitch = 3;

// Low with hysteresis.
const float kLowBelowV = 3.55f;
const float kLowClearAboveV = 3.70f;
const int kLowConfirmReadings = 3;  // readings in a row below kLowBelowV before low starts

// Rough LiPo discharge curve, linear between these points (volts, percent).
const float kCurveV[] = {3.30f, 3.50f, 3.70f, 4.20f};
const float kCurvePct[] = {0.0f, 10.0f, 50.0f, 100.0f};
const int kCurvePoints = sizeof(kCurveV) / sizeof(kCurveV[0]);

uint32_t lastSampleMs = 0;
bool sampled = false;     // at least one reading taken
float emaV = 0.0f;        // smoothed voltage; 0 until seeded by a plausible reading
float lastV = 0.0f;       // previous plausible reading, for the jump check
bool haveLast = false;    // lastV holds a plausible reading
int steadyRun = 0;        // steady readings in a row (capped), for the glitch rule
int stableCount = 0;      // steady plausible readings in a row
int belowCount = 0;       // present readings in a row below kLowBelowV
bool present = false;
bool low = false;

// One reading: a short burst of ADC reads, in volts at the battery. Also returns the burst spread.
float readVolts(float& spreadV) {
  uint32_t sum = 0, lo = UINT32_MAX, hi = 0;
  for (int i = 0; i < kBurstReads; i++) {
    uint32_t mv = analogReadMilliVolts(kPin);
    sum += mv;
    lo = min(lo, mv);
    hi = max(hi, mv);
  }
  spreadV = (hi - lo) * kDivider / 1000.0f;
  return (float)sum / kBurstReads * kDivider / 1000.0f;
}

void setLow(bool isLow) {
  if (isLow == low) return;
  low = isLow;
  Serial.printf("[AD] battery: %s (%.2f V)\n", low ? "low" : "ok", emaV);
}

// Go to "no battery": start the steady count over, and never report low from this.
void markAbsent() {
  stableCount = 0;
  present = false;
  belowCount = 0;
  if (low) {
    low = false;
    Serial.println("[AD] battery: none, low cleared");
  }
}

// Feed one reading through the plausibility, steadiness, smoothing and low checks.
void takeReading(float v, float spreadV) {
  if (v < kMinPlausibleV || v > kMaxPlausibleV) {
    haveLast = false;  // no reference for the next jump check
    steadyRun = 0;
    markAbsent();
    return;
  }
  bool steady = spreadV <= kMaxBurstSpreadV && (!haveLast || fabsf(v - lastV) <= kMaxJumpV);
  if (!steady) {
    // While low, a lone stray reading (a Wi-Fi burst, a glitch) is ignored, and lastV keeps the
    // value before it.
    bool lone = steadyRun >= kSteadyBeforeGlitch;
    steadyRun = 0;
    if (low && lone) return;
    lastV = v;
    haveLast = true;
    markAbsent();
    return;
  }
  if (steadyRun < kSteadyBeforeGlitch) steadyRun++;
  emaV = (stableCount == 0) ? v : emaV + kEmaAlpha * (v - emaV);  // first steady reading seeds it
  lastV = v;
  haveLast = true;
  if (stableCount < kStableReadings) stableCount++;
  present = stableCount >= kStableReadings;
  if (!present) return;

  belowCount = (emaV < kLowBelowV) ? belowCount + 1 : 0;
  if (!low && belowCount >= kLowConfirmReadings) setLow(true);
  else if (low && emaV > kLowClearAboveV) setLow(false);
}

}  // namespace

void batteryBegin() {
  // Nothing to set up: the core configures the ADC pin on the first read, at its default 11 dB
  // attenuation (0 to about 3.1 V at the pin; a full LiPo gives 2.1 V there).
}

void batteryUpdate(uint32_t nowMs) {
  if (sampled && nowMs - lastSampleMs < kSampleMs) return;
  sampled = true;
  lastSampleMs = nowMs;
  float spreadV;
  float v = readVolts(spreadV);
  takeReading(v, spreadV);
}

bool batteryPresent() { return present; }
bool batteryLow() { return present && low; }
float batteryVolts() { return emaV; }

int batteryPercent() {
  if (!present) return -1;
  if (emaV <= kCurveV[0]) return 0;
  for (int i = 1; i < kCurvePoints; i++) {
    if (emaV <= kCurveV[i]) {
      float f = (emaV - kCurveV[i - 1]) / (kCurveV[i] - kCurveV[i - 1]);
      return (int)lroundf(kCurvePct[i - 1] + f * (kCurvePct[i] - kCurvePct[i - 1]));
    }
  }
  return 100;
}

void batteryDescribe(char* out, size_t len) {
  if (present) snprintf(out, len, "batt %.2f V %d%%", emaV, batteryPercent());
  else snprintf(out, len, "batt none");
}
