// Wi-Fi, clock and HTTPS for the Ambient Display.
// The fetch pattern (HTTPClient GET on a 60 s timer, last good value kept) comes from
// Roopa Ramanujam's ESP32 web API tutorial: github.com/roopa-ramanujam/ESP32-web-api-example
// The API is iNaturalist (DECISIONS 010): how many observations were uploaded worldwide in the
// last 30 minutes. It needs https and the current UTC time, so the board syncs its clock over
// NTP once Wi-Fi is up and does not fetch until the clock is valid.
//
// Wi-Fi joins in the background and reconnects on its own. If include/secrets.h also defines
// WIFI_SSID_2 / WIFI_PASS_2, it alternates between the two networks every 15 s until one joins.
// The HTTPS GET runs in its own FreeRTOS task on a 60 s timer, so a slow or failed request never
// stalls the display loop.
#pragma once
#include <Arduino.h>

// Start Wi-Fi (credentials from include/secrets.h), print the MAC once, start the fetch task.
void netBegin();

// Call every loop: watches the Wi-Fi link, logs changes, starts NTP on the first connection and
// nudges a reconnect (or switches to the other network) when it is down. Also restarts the board
// if a fetch has hung for 120 s.
void netUpdate(uint32_t nowMs);

// True once per finished fetch. httpCode is the HTTP status (200 on success) or a negative
// HTTPClient error. body holds the response text only when httpCode is 200.
bool netTakeResult(int& httpCode, String& body);
