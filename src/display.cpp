// Onboard NeoPixel. See display.h. Colour and rhythm from the data follow Roopa Ramanujam's
// tutorial, with her three colour bands and delay() blink replaced by eased colours and a millis()
// breath. The three bands are now the wave's three speed tiers.
#include "display.h"
#include <Adafruit_NeoPixel.h>

namespace {

Adafruit_NeoPixel pixel(1, PIN_NEOPIXEL, NEO_GRB + NEO_KHZ800);

const float kMaxLevel = 60.0f / 255.0f;  // modest peak brightness for a bare LED on a desk
const uint32_t kFrameMs = 20;            // about 50 frames per second

// Tier colours, indexed by SpeedTier.
const float kTierColor[][3] = {
    {15, 130, 210},   // slow: cool blue-teal
    {60, 200, 35},    // okay: leaf green
    {255, 45, 0},     // FAST: clear orange (green kept low: the NeoPixel green is bright, so 110 read as yellow)
};

// Breath period per tier, mirroring the wave speed. The wave itself is far slower (30 s, 10 s and
// 3 s per wave), too slow to read on an LED, so the breath keeps the ratio's feel, not its value.
const float kBreathSlowMs = 6000.0f;
const float kBreathOkayMs = 3000.0f;
const float kBreathFastMs = 1000.0f;
const float kTierBreathMs[] = {kBreathSlowMs, kBreathOkayMs, kBreathFastMs};
const float kBreathFloor = 0.45f;  // never dimmer than this share of the peak while fresh

// Within a tier the rate nudges the colour (and breath) up to this far toward the next tier, in
// tier steps, so a high "okay" looks a little warmer than a low one. Kept subtle.
const float kRateNudge = 0.15f;

// Waiting for the first fetch: dim warm white.
const float kWaitColor[3] = {255, 170, 110};
const float kWaitLevel = 0.35f;
const float kWaitBreathMs = 4000.0f;

// Stale data: washed toward grey, dimmer, slow breath whatever the tier.
const float kStaleDesaturate = 0.6f;
const float kStaleLevel = 0.45f;
const float kStaleBreathMs = 8000.0f;

// Changes of state (waiting to first data, fresh to stale and back) and one tier step ease over
// this long instead of snapping, so the light never jumps.
const float kMixMs = 2000.0f;

// Battery low: a red double blink every kLowCycleMs over whatever look is showing. The first
// blink comes as soon as the battery goes low. Outside the blinks the normal look shows untouched.
const float kLowColor[3] = {255, 0, 0};
const float kLowLevel = 1.0f;          // full peak (kMaxLevel), so it reads over any tier colour
const uint32_t kLowCycleMs = 5000;     // one double blink this often
const uint32_t kLowFlashMs = 120;      // each red flash
const uint32_t kLowGapMs = 120;        // dark between the two flashes, so they read as two

float phase = 0.0f;  // breath phase in cycles; advanced by elapsed time so speed changes stay smooth
uint32_t lastFrameMs = 0;
float dataMix = 0.0f;   // 0 = waiting look, 1 = data look; moves linearly toward its target
float staleMix = 0.0f;  // 0 = fresh look, 1 = stale look; moves linearly toward its target
float shownPos = 0.0f;  // tier position shown, 0 (slow) to 2 (FAST); eases toward each new target
bool posSet = false;    // the first value is taken as is (dataMix already eases it in)
bool lowShown = false;  // battery-low overlay active
uint32_t lowSinceMs = 0;  // when it started, so the blink cycle begins with a blink

// Move a value toward its target by at most step.
void approach(float& v, float target, float step) {
  if (v < target) v = min(v + step, target);
  else v = max(v - step, target);
}

// Smoothstep, so each transition starts and ends gently.
float ease(float m) { return m * m * (3.0f - 2.0f * m); }

float mixf(float a, float b, float t) { return a + (b - a) * t; }

// Colour and breath period at a tier position 0..2, blending neighbouring tiers.
void tierLook(float pos, float rgb[3], float& periodMs) {
  float x = constrain(pos, 0.0f, (float)TIER_FAST);
  int i = min((int)x, (int)TIER_FAST - 1);
  float f = x - i;
  for (int c = 0; c < 3; c++) rgb[c] = mixf(kTierColor[i][c], kTierColor[i + 1][c], f);
  periodMs = mixf(kTierBreathMs[i], kTierBreathMs[i + 1], f);
}

// Target tier position: the tier, nudged by where the rate sits inside that tier's band. rate01
// spans 80..140 per minute, so each tier is a third of it and its middle is at tier / 3 + 1 / 6.
float targetPos(SpeedTier tier, float rate01) {
  float t = (float)tier;
  float offset = constrain(rate01 - (t / 3.0f + 1.0f / 6.0f), -1.0f / 6.0f, 1.0f / 6.0f);
  // floor at okay (green): the slow tier and its blue were dropped Dec 7
  return constrain(t + offset * 6.0f * kRateNudge, (float)TIER_OKAY, (float)TIER_FAST);
}

// 0..1 breath, smooth at both ends.
float breath(float floorLevel) {
  float wave = 0.5f - 0.5f * cosf(phase * TWO_PI);
  return floorLevel + (1.0f - floorLevel) * wave;
}

// Battery-low overlay at this moment: 1 = red flash, -1 = dark gap, 0 = normal look.
int lowOverlay(uint32_t nowMs) {
  uint32_t t = (nowMs - lowSinceMs) % kLowCycleMs;
  if (t < kLowFlashMs) return 1;
  if (t < kLowFlashMs + kLowGapMs) return -1;
  if (t < 2 * kLowFlashMs + kLowGapMs) return 1;
  return 0;
}

void show(const float rgb[3], float level) {
  float s = level * kMaxLevel;
  pixel.setPixelColor(0, pixel.Color((uint8_t)(rgb[0] * s), (uint8_t)(rgb[1] * s), (uint8_t)(rgb[2] * s)));
  pixel.show();
}

}  // namespace

void displayBegin() {
  pinMode(NEOPIXEL_I2C_POWER, OUTPUT);  // the V2's onboard NeoPixel has its own power pin
  digitalWrite(NEOPIXEL_I2C_POWER, HIGH);
  pixel.begin();
  pixel.setBrightness(255);  // brightness is scaled in show() instead, which keeps more colour detail
  show(kWaitColor, kWaitLevel * kBreathFloor);
  lastFrameMs = millis();  // so the first frame's dt does not jump the breath phase
}

void displayUpdate(uint32_t nowMs, bool hasValue, SpeedTier tier, float rate01, bool stale,
                   bool lowBattery) {
  uint32_t dt = nowMs - lastFrameMs;
  if (dt < kFrameMs) return;
  lastFrameMs = nowMs;

  float step = dt / kMixMs;
  approach(dataMix, hasValue ? 1.0f : 0.0f, step);
  approach(staleMix, (hasValue && stale) ? 1.0f : 0.0f, step);
  float d = ease(dataMix);
  float s = ease(staleMix);
  if (hasValue) {
    float target = targetPos(tier, constrain(rate01, 0.0f, 1.0f));
    if (!posSet) shownPos = target;
    posSet = true;
    approach(shownPos, target, step);  // one tier step per kMixMs, so colour and breath glide
  }

  // Data look: tier colour and breath, washed out, dimmed and slowed by s.
  float rgb[3];
  float freshMs;
  tierLook(shownPos, rgb, freshMs);
  float grey = (rgb[0] + rgb[1] + rgb[2]) / 3.0f;
  for (int c = 0; c < 3; c++) rgb[c] += (grey - rgb[c]) * kStaleDesaturate * s;
  float periodMs = mixf(freshMs, kStaleBreathMs, s);
  float level = mixf(1.0f, kStaleLevel, s);

  // Blend from the waiting look by d. Blending the period keeps the breath phase continuous.
  for (int c = 0; c < 3; c++) rgb[c] = mixf(kWaitColor[c], rgb[c], d);
  periodMs = mixf(kWaitBreathMs, periodMs, d);
  level = mixf(kWaitLevel, level, d);

  phase += dt / periodMs;
  phase -= floorf(phase);

  // Battery low: the blink replaces the output for a moment; the look and breath above keep
  // running underneath, so the light picks up exactly where it would have been.
  if (lowBattery && !lowShown) lowSinceMs = nowMs;
  lowShown = lowBattery;
  int overlay = lowBattery ? lowOverlay(nowMs) : 0;
  if (overlay > 0) show(kLowColor, kLowLevel);
  else if (overlay < 0) show(kLowColor, 0.0f);
  else show(rgb, level * breath(kBreathFloor));
}
