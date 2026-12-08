// Motor-only test for the wave box: no Wi-Fi, no data. Build and flash with:
//   pio run -e motortest -t upload
// Cycles slow, okay and FAST for 10 s each, forever, ramping between them, and prints the
// target and actual step rate once a second. The NeoPixel shows the tier: blue slow,
// green okay, orange FAST. Check the capacitor and the 0.35 A current limit first (motion.cpp).
#include <Arduino.h>
#include <Adafruit_NeoPixel.h>
#include "../motion.h"

namespace {

const uint32_t kTierMs = 10000;   // time spent in each tier
const uint32_t kPrintMs = 1000;   // how often to print the step rate

const SpeedTier kOrder[] = {TIER_OKAY, TIER_FAST};  // slow dropped Dec 7
const int kOrderCount = sizeof(kOrder) / sizeof(kOrder[0]);
const uint32_t kTierColor[] = {0x0000FF, 0x00FF00, 0xFF5000};

Adafruit_NeoPixel pixel(1, PIN_NEOPIXEL, NEO_GRB + NEO_KHZ800);
int step = 0;
uint32_t tierStartMs = 0;
uint32_t lastPrintMs = 0;

void startTier(uint32_t nowMs) {
  SpeedTier t = kOrder[step];
  motionSetTier(t);
  tierStartMs = nowMs;
  pixel.setPixelColor(0, kTierColor[t]);
  pixel.show();
}

}  // namespace

void setup() {
  Serial.begin(115200);
  motionBegin();
  pinMode(NEOPIXEL_I2C_POWER, OUTPUT);
  digitalWrite(NEOPIXEL_I2C_POWER, HIGH);
  pixel.begin();
  pixel.setBrightness(30);
  Serial.println("\n[AD] motortest: okay, FAST for 10 s each");
  startTier(millis());
}

void loop() {
  uint32_t now = millis();
  if (now - tierStartMs >= kTierMs) {
    step = (step + 1) % kOrderCount;
    startTier(now);
  }
  if (now - lastPrintMs >= kPrintMs) {
    lastPrintMs = now;
    SpeedTier t = kOrder[step];
    Serial.printf("[AD] motortest: %s, target %.1f steps/s, actual %.1f steps/s\n", tierName(t),
                  motionStepsPerSecondForRpm(kTierCamRpm[t]), motionStepsPerSecond());
  }
  motionUpdate();
}
