# Wave box motor: wiring and first power

For Wed Dec 2, with the parts in hand. Read the whole guide once, then follow the steps in order.

**Never connect or disconnect the motor while the 12 V adapter is plugged in. It can destroy the driver.**

## Parts

| Part | Qty | Notes |
|---|---|---|
| Adafruit ESP32 Feather V2 | 1 | Stays on USB-C the whole time. |
| A4988 stepper driver carrier | 1 | The small board that drives the motor. |
| NEMA-17 stepper motor | 1 | 200 steps per turn, 12 V, 350 mA, 4 wires. |
| 12 V 1 A wall adapter | 1 | Inline 5.5 x 2.1 mm jack, solder type. |
| 100 uF electrolytic capacitor, 25 V or higher | 1 | ALLECIN kit: use the **100 uF 25 V** slot, bottom row, first. **Not the 100 uF 16 V slot.** |
| 10k resistor | 2 | Already in the class kit. |
| Breadboard and jumper wires | 1 set | |
| Multimeter | 1 | For resistance and voltage. |
| Small screwdriver | 1 | For the trim pot on the driver. |
| Header pins for the A4988 | 1 set | Most A4988 carriers ship with loose headers. If yours does, solder them on first (long side down into the breadboard). |
| Motor cable to the breadboard | 1 | The Adafruit 324 NEMA-17 has bare AWG24 leads, about 20 to 30 cm: they go straight into the breadboard and reach the tray (about 15 cm along the base groove from the motor). If yours has a JST or other plug, use a matching cable or cut the plug off. |
| Hookup wire, 22 AWG, red and black, about 20 cm each | 2 | From the inline 12 V jack's solder lugs to the breadboard (VMOT and GND rails). Mark the red one +. |
| Heat-shrink tubing (or electrical tape) | a few cm | Over the jack's solder joints, so 12 V can't short. |
| USB-C data cable, long enough to reach the box's port, plus a USB wall charger (5 V) | 1 each | Powers the Feather in the box and at the showcase. |
| Adafruit LiPo 3.7 V 2000 mAh (optional, Feather only) | 1 | Plugs into the Feather's BAT socket (JST-PH, polarity matches Adafruit boards). The Feather charges it over USB-C at about 200 mA (up to about 10 h from empty; the CHG LED is on while charging). It runs the board, Wi-Fi and LED for roughly 12 to 20 h, **not the motor**. **Never connect 12 V to BAT.** Unplug USB-C before plugging or unplugging the battery, and pull the plug, never the wires. |

Low battery: when the LiPo runs low (below about 3.55 V), the NeoPixel blinks red twice every few seconds over its normal colour. Charge it over USB-C (the CHG LED is on while charging).

On USB-C with **no** LiPo plugged in, the serial log may show `batt 4.2 V 100%`: that is the charger's output, not a battery. It is harmless (it can never trigger or hide the low-battery blink). Bench, Dec 4: no LiPo read 4.22 V; the real LiPo read 4.05 V while charging.

## Step 1: Find the motor's coil pairs (no power)

**No multimeter?** Hold two motor wires' bare tips together and spin the shaft by hand. If it suddenly feels bumpy and harder to turn, those two are one coil. The other two are the second coil. (On the bench, Dec 4: red and yellow, then green and grey.)

1. Set the multimeter to resistance (ohms).
2. Touch the probes to each pair of motor wires.
3. About **34 ohm** across a pair means that pair is one coil. No reading between pairs.
4. **Do not trust the wire colours.** Use the meter. Mark the two pairs so you can tell them apart.

## Step 2: Wire the logic side (Feather to A4988)

| From (Feather) | To (A4988) | Notes |
|---|---|---|
| A0 (GPIO 26) | STEP | Sends each step. |
| A1 (GPIO 25) | DIR | Sets the direction. |
| A10 (GPIO 27) | EN | Enable. Active low. |
| 3V | VDD | Logic power. |
| GND | GND next to VDD | Logic ground. |
| EN | 3V (through a 10k resistor) | **REQUIRED.** Keeps the driver off during reset, boot and flashing. |
| STEP | GND (through a 10k resistor) | Recommended. Stops stray steps during reset. |
| MS1, MS2, MS3 | VDD | All three. Sets 1/16 microstepping, which matches the firmware. |
| SLEEP | RESET | Jumper the two pins together. RESET must not float. |

## Step 3: Wire the power side (12 V)

| From | To | Notes |
|---|---|---|
| 12 V adapter + | VMOT | Motor power. |
| 12 V adapter - | GND next to VMOT | Motor ground. |
| Both A4988 GND pins | Each other | Wire **both** GND pins. The Feather ground and the motor ground meet through the driver. |
| 100 uF capacitor + (long leg) | VMOT | Across VMOT and GND. |
| 100 uF capacitor - (stripe, short leg) | GND beside VMOT | Mount it as close to the driver as possible. |

**Do not power the A4988 without the capacitor.**

## Step 4: Set the current limit (motor still NOT connected)

1. Plug the Feather into USB-C.
2. Plug in the 12 V adapter.
3. Set the multimeter to DC volts. Touch one probe to the trim pot's metal top and the other to GND.
4. Turn the pot gently until the reading is:
   - **about 0.19 V** if the small sense resistors near the chip are marked **R068**
   - **about 0.28 V** if they are marked **R100**
5. Unplug the 12 V adapter.

**No multimeter?** This motor (12 V, about 34 ohm per coil) cannot draw more than about 0.35 A from 12 V, so it cannot be overdriven. The risk is the opposite: a pot turned too low makes the motor buzz or wiggle in place. Start with the 12 V unplugged, turn the pot a quarter turn clockwise at a time, test, and stop at 3 quarter turns in total. On the bench (Dec 4) the motor went from wiggling to turning after the pot was turned up; the driver stayed only slightly warm.

## Step 5: Connect the motor

1. Confirm the 12 V adapter is unplugged.
2. Connect one coil pair to **1A and 1B**. Connect the other pair to **2A and 2B**.
3. If the camshaft turns the wrong way later, swap the two wires of one pair. Or change `kDirHighIsForward` in `src/motion.cpp`.

## Step 6: Power order

1. Feather on USB-C first.
2. **Plug the 12 V adapter in last.**
3. The 12 V feeds only the A4988. The Feather stays on USB-C.
4. With the optional LiPo plugged in, the Feather keeps running when USB-C is unplugged (LED and data only). The wave stops unless the 12 V adapter is in.

## Step 7: First test (motor only)

1. Flash the motor test:

   ```bash
   ~/.platformio/penv/bin/pio run -e motortest -t upload
   ```

2. Open the serial monitor at **115200** baud.
3. The test cycles slow, okay and FAST, 10 seconds each.

| Tier | NeoPixel colour | Target steps/s |
|---|---|---|
| Slow | Blue | 213 |
| Okay | Green | 1280 |
| FAST | Orange | 2133 |

Serial prints a line like `[AD] motortest: <tier>, target X steps/s, actual Y steps/s`.

**Watch for:**
- **Twitching or buzzing at one tier.** This is the resonance of a NEMA-17. If it happens, move that tier's rpm in `src/tier.h`. On the bench (Dec 4), okay twitched at 6 and 8 rpm and ran smoothly at 12 rpm (a short twitch while it speeds up is normal).
- **Skipped steps.** The actual steps/s falls well below the target, or the motor stalls.
- **A hot driver.** Warm is fine at 0.35 A. No heatsink is needed.

4. When the test looks right, flash the main firmware:

   ```bash
   ~/.platformio/penv/bin/pio run -t upload
   ```

5. The wave runs slow from boot, then follows the data.

## Before you power on

- [ ] Capacitor in, from the **25 V** slot, and the right way round (stripe to GND).
- [ ] 10k pull-up fitted from EN to 3V.
- [ ] Both A4988 GND pins wired.
- [ ] Current limit set (about 0.19 V for R068, about 0.28 V for R100).
- [ ] Motor plugged in **before** the 12 V adapter.
