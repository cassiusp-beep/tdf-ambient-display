// Overnight sleep for the wave box: motor driver off (EN held HIGH through deep sleep), NeoPixel off,
// then deep sleep with no wake source. Flash with:  pio run -e sleep -t upload
// Wake it by flashing the normal firmware (pio run -t upload): the upload resets the board.
// Unplugging and replugging USB-C also restarts it, but into this sleep firmware again.
#include <Arduino.h>
#include <Adafruit_NeoPixel.h>
#include "driver/gpio.h"
#include "esp_sleep.h"
#include "../motion.h"

Adafruit_NeoPixel pixel(1, PIN_NEOPIXEL, NEO_GRB + NEO_KHZ800);

void setup() {
  // Driver off first: A4988 EN is active low, so HIGH = off, and hold it there through deep sleep
  // (the A4988 pulls EN low itself, so a floating pin would switch the motor coils on).
  pinMode(kPinEnable, OUTPUT);
  digitalWrite(kPinEnable, HIGH);
  gpio_hold_en((gpio_num_t)kPinEnable);
  gpio_deep_sleep_hold_en();

  Serial.begin(115200);
  delay(200);
  Serial.println("\n[AD] sleep: motor driver off, light off, going to deep sleep. Flash the main firmware to wake.");

  pinMode(NEOPIXEL_I2C_POWER, OUTPUT);
  digitalWrite(NEOPIXEL_I2C_POWER, HIGH);
  pixel.begin();
  pixel.clear();
  pixel.show();
  delay(50);
  digitalWrite(NEOPIXEL_I2C_POWER, LOW);  // cut the NeoPixel's power rail too

  Serial.flush();
  esp_deep_sleep_start();  // no wake source: sleeps until reset or reflash
}

void loop() {}
