# mk0 Rev B pinout

All pin assignments below are read from the Rev B board file.

## J8: 40-pin GPIO header

The standard Raspberry Pi layout. Pin 1 is the square pad.

| Function | Pin | Pin | Function |
|---|---|---|---|
| 3.3 V | 1 | 2 | 5 V |
| GPIO2 (SDA1) · *LED matrix* | 3 | 4 | 5 V |
| GPIO3 (SCL1) · *LED matrix* | 5 | 6 | GND |
| GPIO4 | 7 | 8 | GPIO14 (TXD) |
| GND | 9 | 10 | GPIO15 (RXD) |
| GPIO17 | 11 | 12 | GPIO18 |
| GPIO27 | 13 | 14 | GND |
| GPIO22 | 15 | 16 | GPIO23 |
| 3.3 V | 17 | 18 | GPIO24 |
| GPIO10 (MOSI) | 19 | 20 | GND |
| GPIO9 (MISO) | 21 | 22 | GPIO25 |
| GPIO11 (SCLK) | 23 | 24 | GPIO8 (CE0) |
| GND | 25 | 26 | GPIO7 (CE1) |
| ID_SD | 27 | 28 | ID_SC |
| GPIO5 | 29 | 30 | GND |
| GPIO6 | 31 | 32 | GPIO12 |
| GPIO13 | 33 | 34 | GND |
| GPIO19 | 35 | 36 | GPIO16 |
| GPIO26 | 37 | 38 | GPIO20 |
| GND | 39 | 40 | GPIO21 |

- **The LED matrix uses I²C bus 1** (GPIO2/GPIO3) at address **`0x74`**. You can add other I²C devices to the same pins, as long as none of them uses `0x74`.
- 3.3 V comes from the Compute Module itself. 5 V comes from mk0's regulator.
- GPIO logic is 3.3 V. Never put 5 V on a GPIO pin.

## Connectors

| Ref | What | Notes |
|---|---|---|
| J19 | 12 V DC in | 5.5 × 2.1 mm barrel, centre positive. Reverse-polarity protected |
| J22 | HDMI | Full size, HDMI0 |
| J13 | USB-A | USB 2.0 host. Needs `otg_mode=1` in `config.txt` |
| J11 | Micro-B | For flashing eMMC modules with `rpiboot` (see J2) |
| J7 | microSD | Boot card for CM4 Lite. Not used by eMMC modules |
| J8 | 40-pin header | See above |

## J2: 2 × 7 module control header

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | GND | 2 | nRPIBOOT |
| 3 | GND | 4 | EEPROM_nWP |
| 5 | AIN0 | 6 | AIN1 |
| 7 | GND | 8 | SYNC_IN |
| 9 | SYNC_OUT | 10 | GND |
| 11 | TV_OUT | 12 | GND |
| 13 | n/c | 14 | GLOBAL_EN |

- **Jumper 1–2** (nRPIBOOT to GND) to put an eMMC module into USB boot mode for flashing through J11. Remove it afterwards.
- **Jumper 3–4** write-protects the module's boot EEPROM.

## J1: 3-pin power / reset header

| Pin | Signal |
|---|---|
| 1 | GLOBAL_EN |
| 2 | GND |
| 3 | RUN_PG |

- A momentary button across **2–3** resets the module.
- A momentary button across **1–2** powers the module off (pulling GLOBAL_EN low).

## J6: 2 × 2 ID-bus jumpers

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | ID_SC | 2 | SCL1 (module) |
| 3 | ID_SD | 4 | SDA1 (module) |

Links header pins 27/28 (the HAT ID bus) to a second module I²C bus. Leave them open unless you know you need it.

## Mounting

mk0 has no corner holes. Its four mounting holes sit under the Compute Module's own mounting holes, so one set of M2.5 screws holds both the module and the board to a case. The holes are at (35.5, 11.6), (68.5, 11.6), (35.5, 59.6) and (68.5, 59.6) mm from the board's top-left corner, seen from the top with the HDMI and USB edge at the bottom.
