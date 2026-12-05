// Wi-Fi, clock and HTTPS. See net.h. Fetch pattern adapted from Roopa Ramanujam's ESP32 web API
// tutorial; the URL and https are new for iNaturalist (DECISIONS 010).
#include "net.h"
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <esp_mac.h>
#include <time.h>
#include <sys/time.h>
#include "secrets.h"
#include "clock.h"
#include "data.h"  // kRateWindowMin, so the request and the rate use the same window

namespace {

// iNaturalist observations created between two UTC times, counted only (per_page=0), about 60
// bytes. Keyless. Plain http answers 301 to https, so https it is. The times are added per fetch.
const char* const kInatUrlStart = "https://api.inaturalist.org/v1/observations?per_page=0";
const uint32_t kWindowSec = (uint32_t)(kRateWindowMin * 60.0f);  // count window, 30 min
// The window ends 2 min ago, not now: the reviewer's spot check (Nov 28) found new uploads take
// about 1 to 2 min to show up in the count, so the last minutes always read low. The window
// length stays kRateWindowMin, so the rate is still the count divided by 30.
const uint32_t kIndexLagSec = 2 * 60;
// Cheap request used only for its Date header when NTP never answers (a single-id count, about
// 54 bytes, the same API family as the real request).
const char* const kClockFallbackUrl = "https://api.inaturalist.org/v1/observations?per_page=0&id=1";
// iNaturalist asks API clients to identify themselves. No personal details here.
const char* const kUserAgent = "tdf-ambient-display/1.0 (ESP32 student project)";

const uint32_t kFetchIntervalMs = 60000;     // one request a minute, as in the tutorial
const uint32_t kHttpTimeoutMs = 4000;        // TCP connect and each read give up after 4 s
const uint32_t kTlsHandshakeSec = 10;        // the library default is 120 s, far too long
const uint32_t kReconnectIntervalMs = 15000; // nudge Wi-Fi this often while it is down
// TLS (mbedTLS) needs more stack than plain http; 12 KB leaves headroom, logged per fetch.
const uint32_t kFetchTaskStack = 12288;

// Hung-fetch watchdog. A silent socket hits the kHttpTimeoutMs read timeout, but HTTPClient's
// timeouts restart on every byte, so a server that trickles data, or a block lower down in lwIP,
// can hold a fetch forever and no new data ever arrives. A normal failure can still take close
// to 80 s: DNS about 21 s per lookup (about 42 s when IPv6 is tried first), TCP connect 4 s, the
// TLS handshake up to kTlsHandshakeSec plus one 4 s read (14 s), the request write up to 10 s,
// then headers and body 4 s each. 120 s leaves about a 1.5x margin, so it only fires on a real
// hang, never on a Wi-Fi or API outage.
const uint32_t kFetchHungMs = 120000;

// NTP. The URL needs the current UTC time; before the first sync the clock reads 1970.
const char* const kNtpServer1 = "pool.ntp.org";
const char* const kNtpServer2 = "time.google.com";
// If NTP has not set the clock this long after Wi-Fi connects (it may be blocked on the network),
// set it from an https reply's Date header instead, and retry that every kClockRetryMs. SNTP keeps
// running, so it corrects the clock later if it ever gets through. The Date header is only
// accurate to about a second, which is plenty for a 30 min window.
const uint32_t kClockFallbackAfterMs = 30000;
const uint32_t kClockRetryMs = 60000;

// Networks to try, in order. The second pair is optional (off campus: home or phone hotspot).
// WiFi.begin() returns at once, so switching networks never stalls the display loop.
struct WifiNet { const char* ssid; const char* pass; };
const WifiNet kNets[] = {
  {WIFI_SSID, WIFI_PASS},
#ifdef WIFI_SSID_2
  {WIFI_SSID_2, WIFI_PASS_2},
#endif
#ifdef WIFI_SSID_3
  {WIFI_SSID_3, WIFI_PASS_3},
#endif
};
const size_t kNetCount = sizeof(kNets) / sizeof(kNets[0]);
size_t netIndex = 0;  // network currently being tried

void joinNet(size_t i) {
  netIndex = i;
  // Drop the previous attempt first. Without this, auto-reconnect keeps retrying the old
  // network and the switch never takes (seen Nov 27: a hidden home network never joined).
  WiFi.disconnect();
  WiFi.begin(kNets[i].ssid, kNets[i].pass);  // background join; returns immediately
  Serial.printf("[AD] Wi-Fi joining %s...\n", kNets[i].ssid);
}

// True once NTP (or the Date fallback) has set the clock. Only reads the clock, never blocks.
bool clockValid() { return clockIsValidTime(time(nullptr)); }

// UTC time as an ISO 8601 stamp, e.g. 2026-11-28T04:30:00Z.
String isoStamp(time_t t) {
  struct tm utc;
  gmtime_r(&t, &utc);
  char stamp[24];
  strftime(stamp, sizeof(stamp), "%Y-%m-%dT%H:%M:%SZ", &utc);
  return String(stamp);
}

// Full request URL: created_d1 = now - 32 min, created_d2 = now - 2 min (a 30 min window that
// ends kIndexLagSec ago).
String buildUrl() {
  time_t end = time(nullptr) - kIndexLagSec;
  return String(kInatUrlStart) + "&created_d1=" + isoStamp(end - kWindowSec) +
         "&created_d2=" + isoStamp(end);
}

// Set by the fetch task around each request, read by netUpdate() on the loop task.
volatile bool fetching = false;
volatile uint32_t fetchStartMs = 0;

SemaphoreHandle_t resultLock = nullptr;
bool resultReady = false;
int resultCode = 0;
String resultBody;

// One https GET. Fills body on 200 and, if date is given, the reply's Date header (any status).
// Marks the fetch for the hung-fetch watchdog while it runs. Returns the HTTP status or a
// negative HTTPClient error.
int httpsGet(const String& url, String& body, String* date) {
  WiFiClientSecure client;
  client.setInsecure();  // no certificate check: accepted here, nothing secret is sent
  client.setHandshakeTimeout(kTlsHandshakeSec);
  HTTPClient http;
  http.setConnectTimeout(kHttpTimeoutMs);
  http.setTimeout(kHttpTimeoutMs);
  http.setUserAgent(kUserAgent);
  if (date != nullptr) {
    const char* keep[] = {"Date"};
    http.collectHeaders(keep, 1);
  }
  int code = -1;
  fetchStartMs = millis();
  fetching = true;
  if (http.begin(client, url)) {
    code = http.GET();
    if (code == HTTP_CODE_OK) body = http.getString();
    if (date != nullptr && code > 0) *date = http.header("Date");
    http.end();
  }
  fetching = false;
  return code;
}

// Clock fallback: set the clock from the Date header of one cheap https request.
void setClockFromHttpDate() {
  String body, date;
  int code = httpsGet(kClockFallbackUrl, body, &date);
  time_t t;
  if (code > 0 && clockParseHttpDate(date.c_str(), t) && clockIsValidTime(t)) {
    struct timeval tv = {t, 0};
    settimeofday(&tv, nullptr);
    Serial.printf("[AD] clock: set from HTTP Date header, %s UTC\n", isoStamp(t).c_str());
  } else {
    Serial.printf("[AD] clock: Date fallback failed (HTTP %d, Date \"%s\")\n", code, date.c_str());
  }
}

// Runs in its own task: waits for Wi-Fi and a valid clock, then fetches right away and every
// kFetchIntervalMs. Everything slow happens here, never on the loop task.
void fetchTask(void*) {
  bool fetchedOnce = false;
  bool wasConnected = false;
  uint32_t connectedSinceMs = 0;
  uint32_t lastWaitLogMs = 0;
  uint32_t lastFallbackMs = 0;
  bool fallbackTried = false;
  uint32_t lastAttemptMs = 0;
  for (;;) {
    uint32_t now = millis();
    bool connected = WiFi.status() == WL_CONNECTED;
    if (connected && !wasConnected) {
      connectedSinceMs = now;
      lastWaitLogMs = now - kClockRetryMs;  // log the first wait at once
      fallbackTried = false;
    }
    wasConnected = connected;

    bool due = !fetchedOnce || now - lastAttemptMs >= kFetchIntervalMs;
    if (due && connected) {
      if (!clockValid()) {
        // No time yet: the wave stays slow. Log every kClockRetryMs, and after
        // kClockFallbackAfterMs try the Date header fallback, then every kClockRetryMs.
        uint32_t upMs = now - connectedSinceMs;
        if (now - lastWaitLogMs >= kClockRetryMs) {
          lastWaitLogMs = now;
          Serial.printf("[AD] clock: waiting for NTP before the first fetch (connected %lu s)\n",
                        (unsigned long)(upMs / 1000));
        }
        if (upMs >= kClockFallbackAfterMs &&
            (!fallbackTried || now - lastFallbackMs >= kClockRetryMs)) {
          fallbackTried = true;
          lastFallbackMs = now;
          setClockFromHttpDate();
        }
        vTaskDelay(pdMS_TO_TICKS(250));
        continue;
      }
      fetchedOnce = true;
      lastAttemptMs = now;

      String body;
      int code = httpsGet(buildUrl(), body, nullptr);
      uint32_t took = millis() - now;
      if (code == HTTP_CODE_OK) {
        Serial.printf("[AD] fetch: HTTP %d, %u bytes, %lu ms, heap %lu (low %lu), stack left %u\n",
                      code, body.length(), (unsigned long)took, (unsigned long)ESP.getFreeHeap(),
                      (unsigned long)ESP.getMinFreeHeap(),
                      (unsigned)uxTaskGetStackHighWaterMark(nullptr));
      } else {
        Serial.printf("[AD] fetch failed: HTTP %d (%s), %lu ms\n", code,
                      code < 0 ? HTTPClient::errorToString(code).c_str() : "server error",
                      (unsigned long)took);
        Serial.printf("[AD] heap %lu (low %lu), stack left %u\n", (unsigned long)ESP.getFreeHeap(),
                      (unsigned long)ESP.getMinFreeHeap(),
                      (unsigned)uxTaskGetStackHighWaterMark(nullptr));
      }

      xSemaphoreTake(resultLock, portMAX_DELAY);
      resultCode = code;
      resultBody = body;
      resultReady = true;
      xSemaphoreGive(resultLock);
    }
    vTaskDelay(pdMS_TO_TICKS(250));
  }
}

}  // namespace

void netBegin() {
  resultLock = xSemaphoreCreateMutex();
  // The station MAC is the one Berkeley IoT registers. Read it from eFuse, because
  // WiFi.macAddress() returns zeros until the Wi-Fi driver has fully started.
  uint8_t mac[6];
  esp_read_mac(mac, ESP_MAC_WIFI_STA);
  Serial.printf("[AD] MAC %02X:%02X:%02X:%02X:%02X:%02X\n", mac[0], mac[1], mac[2], mac[3], mac[4], mac[5]);
  WiFi.mode(WIFI_STA);
  WiFi.setAutoReconnect(true);
  joinNet(0);  // joins in the background; loop keeps running
  xTaskCreatePinnedToCore(fetchTask, "fetch", kFetchTaskStack, nullptr, 1, nullptr, 0);
}

void netUpdate(uint32_t nowMs) {
  // A hung fetch never returns, so restart the board. The wave stops for a few seconds, then
  // runs slow from boot as usual until the first good fetch. The difference is signed because
  // the fetch task can stamp fetchStartMs a moment after this loop read nowMs.
  if (fetching && (int32_t)(nowMs - fetchStartMs) > (int32_t)kFetchHungMs) {
    Serial.println("[AD] fetch hung, restarting");
    Serial.flush();
    ESP.restart();
  }

  static bool wasConnected = false;
  static bool ntpStarted = false;
  static bool clockLogged = false;
  static uint32_t lastNudgeMs = 0;
  bool connected = WiFi.status() == WL_CONNECTED;

  if (connected && !wasConnected) {
    Serial.printf("[AD] Wi-Fi connected to %s, IP %s, signal %d dBm\n", WiFi.SSID().c_str(),
                  WiFi.localIP().toString().c_str(), WiFi.RSSI());
    if (!ntpStarted) {
      // Starts SNTP in the background and returns at once; it re-syncs on its own after that.
      configTime(0, 0, kNtpServer1, kNtpServer2);
      ntpStarted = true;
      Serial.println("[AD] clock: NTP started");
    }
  } else if (!connected && wasConnected) {
    Serial.println("[AD] Wi-Fi lost, reconnecting");
    lastNudgeMs = nowMs;
  }
  wasConnected = connected;

  if (ntpStarted && !clockLogged && clockValid()) {
    clockLogged = true;
    time_t t = time(nullptr);
    struct tm utc;
    gmtime_r(&t, &utc);
    char stamp[24];
    strftime(stamp, sizeof(stamp), "%Y-%m-%d %H:%M:%S", &utc);
    Serial.printf("[AD] clock: valid, %s UTC\n", stamp);
  }

  // Auto-reconnect usually handles a drop; this is a backstop if it stalls.
  // With two networks, each failed 15 s window hands over to the other one.
  if (!connected && nowMs - lastNudgeMs >= kReconnectIntervalMs) {
    lastNudgeMs = nowMs;
    Serial.printf("[AD] Wi-Fi still down on %s (status %d)\n", kNets[netIndex].ssid, WiFi.status());
    if (kNetCount > 1) {
      joinNet((netIndex + 1) % kNetCount);
    } else {
      WiFi.reconnect();
    }
  }
}

bool netTakeResult(int& httpCode, String& body) {
  if (resultLock == nullptr) return false;
  bool got = false;
  xSemaphoreTake(resultLock, portMAX_DELAY);
  if (resultReady) {
    httpCode = resultCode;
    body = resultBody;
    resultBody = String();
    resultReady = false;
    got = true;
  }
  xSemaphoreGive(resultLock);
  return got;
}
