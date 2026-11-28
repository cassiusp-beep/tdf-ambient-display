// Wi-Fi diagnostic: scans nearby networks, then tries to join WIFI_SSID_2 only and prints
// why the router refused, if it did. Never prints passwords.
// Build and flash with: pio run -e wifiscan -t upload
#include <Arduino.h>
#include <WiFi.h>
#include "secrets.h"

#ifndef WIFI_SSID_2
#error "wifiscan needs WIFI_SSID_2 and WIFI_PASS_2 in include/secrets.h"
#endif

const char *reasonName(uint8_t r) {
  switch (r) {
    case 2:   return "auth expired";
    case 15:  return "4-way handshake timeout (usually a wrong password)";
    case 200: return "beacon timeout (signal lost)";
    case 201: return "network not found (not on 2.4 GHz, or out of range)";
    case 202: return "auth failed (usually a wrong password or unsupported security)";
    case 203: return "association failed";
    case 204: return "handshake timeout (usually a wrong password)";
    case 205: return "connection failed";
    default:  return "see esp_wifi_types.h";
  }
}

const char *authName(wifi_auth_mode_t a) {
  switch (a) {
    case WIFI_AUTH_OPEN:            return "open";
    case WIFI_AUTH_WEP:             return "WEP";
    case WIFI_AUTH_WPA_PSK:         return "WPA";
    case WIFI_AUTH_WPA2_PSK:        return "WPA2";
    case WIFI_AUTH_WPA_WPA2_PSK:    return "WPA/WPA2";
    case WIFI_AUTH_WPA2_ENTERPRISE: return "WPA2-Enterprise";
    case WIFI_AUTH_WPA3_PSK:        return "WPA3";
    case WIFI_AUTH_WPA2_WPA3_PSK:   return "WPA2/WPA3";
    default:                        return "other";
  }
}

void onWiFiEvent(WiFiEvent_t event, WiFiEventInfo_t info) {
  if (event == ARDUINO_EVENT_WIFI_STA_DISCONNECTED) {
    uint8_t r = info.wifi_sta_disconnected.reason;
    Serial.printf("[SCAN] refused, reason %u: %s\n", r, reasonName(r));
  } else if (event == ARDUINO_EVENT_WIFI_STA_GOT_IP) {
    Serial.printf("[SCAN] CONNECTED to %s, IP %s, signal %d dBm\n", WIFI_SSID_2,
                  WiFi.localIP().toString().c_str(), WiFi.RSSI());
  }
}

void setup() {
  Serial.begin(115200);
  delay(500);
  WiFi.mode(WIFI_STA);
  WiFi.disconnect();
  delay(100);

  Serial.println("[SCAN] scanning 2.4 GHz networks...");
  int n = WiFi.scanNetworks();
  bool found = false;
  for (int i = 0; i < n; i++) {
    bool mine = WiFi.SSID(i) == WIFI_SSID_2;
    found |= mine;
    Serial.printf("[SCAN] %s %-32s ch %2d  %4d dBm  %s\n", mine ? "*" : " ", WiFi.SSID(i).c_str(),
                  WiFi.channel(i), WiFi.RSSI(i), authName(WiFi.encryptionType(i)));
  }
  Serial.printf("[SCAN] %d networks. Target %s %s\n", n, WIFI_SSID_2,
                found ? "FOUND" : "NOT FOUND (check spelling and the 2.4 GHz band)");
  Serial.printf("[SCAN] password length %u characters\n", (unsigned)strlen(WIFI_PASS_2));

  WiFi.onEvent(onWiFiEvent);
  Serial.printf("[SCAN] joining %s...\n", WIFI_SSID_2);
  WiFi.begin(WIFI_SSID_2, WIFI_PASS_2);
}

void loop() {
  static uint32_t last = 0;
  if (millis() - last > 5000) {
    last = millis();
    Serial.printf("[SCAN] status %d\n", WiFi.status());
  }
}
