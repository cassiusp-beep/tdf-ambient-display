// The wave's three speed tiers, as camshaft rpm (one camshaft turn = one full wave pass).
// Values from cad/WAVE_DESIGN.md "Motor, speeds and torque". Tune them by eye on the module rig.
#pragma once

enum SpeedTier { TIER_SLOW = 0, TIER_OKAY = 1, TIER_FAST = 2 };

const float kTierCamRpm[] = {
    2.0f,   // slow: UNUSED since Dec 7 (jittered on the assembled box); data.cpp never picks it
    12.0f,  // okay: a wave every 5 s (6 and 8 rpm twitched on the bench, Dec 4: motor resonance)
    20.0f,  // FAST: a wave every 3 s
};

inline const char* tierName(SpeedTier t) {
  switch (t) {
    case TIER_SLOW: return "slow";
    case TIER_OKAY: return "okay";
    case TIER_FAST: return "FAST";
  }
  return "?";
}
