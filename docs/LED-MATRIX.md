# mk0 LED matrix

64 red 0603 LEDs in an 8 × 8 grid at 3.5 mm pitch, driven by an **IS31FL3731** on **I²C bus 1** (SDA = GPIO2, SCL = GPIO3) at address **`0x74`** (the driver's AD pin is tied to GND).

## Wiring

The LEDs are cross-plexed on the driver's matrix-A pins, CA1 to CA9. Every LED sits between two of those pins: one anode, one cathode. Nine pins can drive 72 LEDs this way, and mk0 uses 64 of them.

Seen from the top, with the HDMI and USB edge at the bottom:

- **Row *r*** (0 = top) has its anodes on **CA(r + 1)**.
- Its cathodes run CA8, CA7 … CA1 from left to right, skipping its own pin, with **CA9** filling the gap on the diagonal.

| Row | Anode | Cathodes, col 0 → col 7 |
|---|---|---|
| 0 | CA1 | 8 7 6 5 4 3 2 **9** |
| 1 | CA2 | 8 7 6 5 4 3 **9** 1 |
| 2 | CA3 | 8 7 6 5 4 **9** 2 1 |
| 3 | CA4 | 8 7 6 5 **9** 3 2 1 |
| 4 | CA5 | 8 7 6 **9** 4 3 2 1 |
| 5 | CA6 | 8 7 **9** 5 4 3 2 1 |
| 6 | CA7 | 8 **9** 6 5 4 3 2 1 |
| 7 | CA8 | **9** 7 6 5 4 3 2 1 |

The full table, with the LED reference (DM1 to DM64) and the position of every pixel, is in [`hardware/led-matrix-map.json`](../hardware/led-matrix-map.json). It was checked against the Rev B board file.

## Driving it

The IS31FL3731 holds an on/off bit and a PWM brightness byte for each LED position *Cx-y*. On mk0, an LED is at **x = its cathode pin** and **y = its anode pin**, counted over the eight pins other than *x*: the anode number if it is lower than the cathode, otherwise one less.

- LED on/off: register `2 × (x − 1)`, bit `y − 1`
- PWM: register `0x24 + 16 × (x − 1) + (y − 1)`

[`tools/matrix_test.py`](../tools/matrix_test.py) does all of this in about 100 lines of Python:

```sh
python3 tools/matrix_test.py on      # all 64 on
python3 tools/matrix_test.py walk    # one pixel at a time: should run left to right, top to bottom
python3 tools/matrix_test.py text F  # the F should read the right way round
python3 tools/matrix_test.py off
```

Each LED draws about 3.2 mA at full brightness (R_EXT = 20 kΩ). Keep the PWM modest when lighting many LEDs at once; the script uses 60/255.
