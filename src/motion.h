// Stepper output for the wave box: NEMA-17 through an A4988 (STEP / DIR / EN), turning the
// camshaft through a 2:1 gear pair. FastAccelStepper 0.33.14 on this core (ESP-IDF 5) drives
// STEP from an RMT channel, a hardware pulse peripheral, fed by a stepper task pinned to core 1
// (Wi-Fi runs on core 0). So Wi-Fi, HTTP and the NeoPixel never stall the motor, and the motor
// never stalls them.
// Every speed change ramps (constant acceleration); the speed never jumps.
#pragma once
#include <Arduino.h>
#include "tier.h"

// Set to 0 (for example build_flags = -DMOTION_ENABLED=0) to build with the motor code stubbed
// out. Tier changes are still logged on Serial.
#ifndef MOTION_ENABLED
#define MOTION_ENABLED 1
#endif

// Driver pins. A0, A1 and A10 are free, are not strapping, SPI, UART or input-only pins, and do
// not pulse at boot. A0 and A1 sit side by side at the USB end of the left header.
const uint8_t kPinStep = A0;    // GPIO 26 -> A4988 STEP
const uint8_t kPinDir = A1;     // GPIO 25 -> A4988 DIR
const uint8_t kPinEnable = A10; // GPIO 27 -> A4988 EN (active low: LOW = driver on)

// Configure the pins with the driver disabled. Call once in setup(), before anything slow.
void motionBegin();

// Ramp to a tier's speed (enables the driver if it was off). Logs the change on Serial.
void motionSetTier(SpeedTier tier);

// Ramp down to a stop, then disable the driver so the motor runs cool and can be turned by hand.
void motionStop();

// Call every loop: finishes a stop by disabling the driver once the motor has stopped.
void motionUpdate();

// Current step rate in steps per second (ramps with the motor; 0 when stopped).
float motionStepsPerSecond();

// Steps per second for a camshaft speed, from the microstepping and gear constants.
float motionStepsPerSecondForRpm(float camRpm);
