// Ambient Display: live data sets the speed of a mechanical wave (NEMA-17 stepper turning a
// camshaft), and the onboard NeoPixel previews the same tiers in colour.
// Data (DECISIONS 010): iNaturalist observations uploaded worldwide per minute, counted over the
// last 30 min. slow below about 100 per minute, okay 100 to 120, FAST above 120.
// The net / data / display structure and the HTTP fetch pattern are a port of Roopa Ramanujam's
// ESP32 web API tutorial (github.com/roopa-ramanujam/ESP32-web-api-example), split into net
// (Wi-Fi, clock, HTTPS), data (parse, map to 0..1 and to a speed tier), display (NeoPixel) and
// motion (stepper). battery watches the LiPo that powers the board and adds a low-battery blink.
// The wave runs at the slow tier from boot until the first good fetch (the human's choice, so it
// never sits still); stale data keeps the last tier running.
#include <Arduino.h>
#include <esp_task_wdt.h>
#include "net.h"
#include "data.h"
#include "display.h"
#include "motion.h"
#include "battery.h"

namespace {
// Loop watchdog: restart the board if loop() stops running for this long. The stepper keeps
// stepping from its own hardware (RMT) and task, so this only catches a frozen loop.
const uint32_t kLoopWdtMs = 10000;

bool motorStarted = false;
SpeedTier motorTier = TIER_OKAY;

// Subscribe the loop task to the ESP32 task watchdog. The Arduino core already runs the
// watchdog (5 s, idle task on core 0); this lengthens it to kLoopWdtMs and adds the loop task,
// which the core then feeds before every loop() call.
void startLoopWatchdog() {
  esp_task_wdt_config_t cfg = {};
  cfg.timeout_ms = kLoopWdtMs;
  cfg.idle_core_mask = 1 << 0;  // keep watching core 0's idle task, as the core default does
  cfg.trigger_panic = true;     // a timeout prints a backtrace and restarts the board
  if (esp_task_wdt_reconfigure(&cfg) != ESP_OK) Serial.println("[AD] watchdog: reconfigure failed");
  enableLoopWDT();
  Serial.printf("[AD] watchdog: loop task, %lu s\n", (unsigned long)(kLoopWdtMs / 1000));
}

// Called after each good fetch: log the reading (the demo's proof the API works), then move to
// the tier the new rate maps to, if it changed.
void updateWaveSpeed() {
  SpeedTier tier = dataTierFor(dataRatePerMin());
  char batt[32];
  batteryDescribe(batt, sizeof(batt));
  Serial.printf("[AD] iNat: %.1f obs/min (%lu in %.0f min) -> %s, heap %lu, %s\n", dataRatePerMin(),
                (unsigned long)dataTotal(), kRateWindowMin, tierName(tier),
                (unsigned long)ESP.getFreeHeap(), batt);
  if (motorStarted && tier == motorTier) return;
  motorTier = tier;
  motorStarted = true;
  motionSetTier(tier);
}
}  // namespace

void setup() {
  Serial.begin(115200);
  motionBegin();   // driver off before anything else
  Serial.println("\n[AD] Ambient Display: iNaturalist observations per minute (worldwide) drive the wave");
  // 1 = power on, 3 = any ESP.restart() (here: a hung fetch), 4 or 6 = task watchdog (frozen
  // loop), 5 = interrupt watchdog, 9 = brownout.
  Serial.printf("[AD] reset reason %d\n", (int)esp_reset_reason());
  displayBegin();  // light comes up first, in the waiting state
  batteryBegin();
  netBegin();
  // Human's choice (option A): run from boot (okay since Dec 7) until the first good fetch, so the wave never
  // freezes while Wi-Fi joins (CLAUDE.md: never freeze or go dark). The first data tier then
  // ramps from slow, because motorStarted is already true.
  motorTier = TIER_OKAY;  // slow (blue) dropped Dec 7, two tiers only: okay and FAST
  motorStarted = true;
  motionSetTier(TIER_OKAY);
  startLoopWatchdog();  // last, so a slow setup() never trips it
}

void loop() {
  uint32_t now = millis();
  netUpdate(now);

  int httpCode;
  String body;
  if (netTakeResult(httpCode, body)) {
    // dataParse marks the failure itself when the body is bad, so only mark here for bad HTTP.
    if (httpCode != 200) dataMarkFailed();
    else if (dataParse(body, now)) updateWaveSpeed();
  }

  motionUpdate();
  batteryUpdate(now);
  displayUpdate(now, dataHasValue(), motorTier, dataRate01(), dataIsStale(now), batteryLow());
}
