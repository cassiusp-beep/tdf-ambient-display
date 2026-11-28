// Stepper driver for the wave box. See motion.h.
//
// BEFORE FIRST POWER: the A4988 needs a 100 uF 25 V electrolytic capacitor across VMOT and GND,
// right at the driver (stripe to GND). Set the current limit to about 0.35 A with the trim pot
// (Vref = 0.35 A x 8 x Rsense: about 0.19 V with 0.068 ohm sense resistors as on Pololu
// carriers, about 0.28 V with the R100 (0.1 ohm) ones common on clones) before connecting the
// motor. Never unplug the motor while VMOT is powered.
#include "motion.h"

#if MOTION_ENABLED
#include <FastAccelStepper.h>
#endif

namespace {

const uint16_t kMotorStepsPerRev = 200;  // 1.8 degree NEMA-17
const uint8_t kMicrosteps = 16;          // MS1, MS2, MS3 tied to VDD on the A4988 = 1/16
const float kGearRatio = 2.0f;           // motor turns 2x per camshaft turn
const float kStepsPerCamRev = kMotorStepsPerRev * kMicrosteps * kGearRatio;  // 6400

// Ramp rate in microsteps per s^2. 800 takes slow to FAST in about 2.4 s; lower is gentler.
const int32_t kAccelStepsPerS2 = 800;

// Flip if the camshaft turns the wrong way (or swap one coil pair).
const bool kDirHighIsForward = true;

bool running = false;
bool stopping = false;

#if MOTION_ENABLED
FastAccelStepperEngine engine;
FastAccelStepper* stepper = nullptr;
#endif

}  // namespace

float motionStepsPerSecondForRpm(float camRpm) {
  return camRpm * kStepsPerCamRev / 60.0f;
}

void motionBegin() {
  // Driver off first, before the library touches the pins.
  pinMode(kPinEnable, OUTPUT);
  digitalWrite(kPinEnable, HIGH);
#if MOTION_ENABLED
  engine.init(1);  // stepper task on core 1, away from Wi-Fi on core 0
  stepper = engine.stepperConnectToPin(kPinStep);
  if (!stepper) {
    Serial.println("[AD] motion: could not attach stepper to the STEP pin; motor stays off");
    return;
  }
  stepper->setDirectionPin(kPinDir, kDirHighIsForward);
  stepper->setEnablePin(kPinEnable, true);  // active low
  stepper->setAutoEnable(false);            // we enable and disable explicitly
  stepper->disableOutputs();
  stepper->setAcceleration(kAccelStepsPerS2);
  Serial.printf("[AD] motion: ready, %.0f steps per camshaft rev, driver off\n", kStepsPerCamRev);
#else
  Serial.println("[AD] motion: MOTION_ENABLED is 0, motor code stubbed out");
#endif
}

void motionSetTier(SpeedTier tier) {
  float rpm = kTierCamRpm[tier];
  float sps = motionStepsPerSecondForRpm(rpm);
  Serial.printf("[AD] motion: tier %s, camshaft %.1f rpm, motor %.1f rpm, %.1f steps/s\n",
                tierName(tier), rpm, rpm * kGearRatio, sps);
  running = true;
  stopping = false;
#if MOTION_ENABLED
  if (!stepper) return;
  stepper->enableOutputs();
  stepper->setSpeedInMilliHz((uint32_t)(sps * 1000.0f));
  stepper->setAcceleration(kAccelStepsPerS2);
  stepper->runForward();  // starts from rest, or ramps a running motor to the new speed
#endif
}

void motionStop() {
  if (!running) return;
  Serial.println("[AD] motion: stopping (ramp down, then driver off)");
  running = false;
  stopping = true;
#if MOTION_ENABLED
  if (stepper) stepper->stopMove();
#endif
}

void motionUpdate() {
  if (!stopping) return;
#if MOTION_ENABLED
  if (stepper && stepper->isRunning()) return;
  if (stepper) stepper->disableOutputs();
#endif
  stopping = false;
  Serial.println("[AD] motion: stopped, driver off");
}

float motionStepsPerSecond() {
#if MOTION_ENABLED
  if (stepper) return stepper->getCurrentSpeedInMilliHz() / 1000.0f;
#endif
  return 0.0f;
}
