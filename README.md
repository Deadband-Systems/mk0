# Deadband Systems mk0

**A Raspberry Pi Compute Module 4 carrier board with an 8 × 8 LED matrix built in.**

![mk0 Rev B](images/mk0-revB-top.png)

mk0 turns a CM4 into a small computer with real ports: full-size HDMI, USB-A, microSD, the standard 40-pin GPIO header and a 12 V barrel jack, plus a 64-pixel red LED matrix driven over I²C. Black board, ENIG gold, the Frequency blade mark on the copper.

*Sound is the blade. We are the hand.*

| | |
|---|---|
| Board | 100 × 80 mm, 4 layers, black solder mask, ENIG |
| Module | Raspberry Pi Compute Module 4: any variant (Lite or eMMC, with or without wireless). **Not included.** |
| Power | 12 V DC, 5.5 × 2.1 mm barrel, centre positive. 12 V / 3 A supply recommended |
| Display | 1 × full-size HDMI (HDMI0) |
| USB | 1 × USB-A host (USB 2.0) · 1 × micro-B for flashing eMMC modules (rpiboot) |
| Storage | microSD slot (boots CM4 Lite) or the module's own eMMC |
| GPIO | Standard Raspberry Pi 40-pin header |
| LED matrix | 8 × 8 red, IS31FL3731 driver on I²C bus 1 (GPIO2/3), address `0x74` |
| Revision | **Rev B** (current). Rev A was a prototype run and is retired; see [Known issues](docs/KNOWN-ISSUES.md) |

## Documentation

- [Pinout](docs/PINOUT.md): the 40-pin header, every connector and jumper
- [Bring-up guide](docs/BRINGUP.md): first power-on, flashing, `config.txt`, lighting the matrix
- [LED matrix](docs/LED-MATRIX.md): how the 64 pixels are wired, plus [`led-matrix-map.json`](hardware/led-matrix-map.json)
- [Known issues](docs/KNOWN-ISSUES.md): limits of Rev B, and what changed from Rev A
- [Board drawing (PDF)](hardware/mk0-revB-board-drawing.pdf): top-side outline, connectors and reference designators
- [`tools/matrix_test.py`](tools/matrix_test.py): light the matrix from Python

## What you need

- mk0 board
- A Raspberry Pi CM4 (any variant). A CM4 Lite also needs a microSD card (16 GB or more)
- A 12 V DC supply, 5.5 × 2.1 mm plug, centre positive, 3 A recommended (or a USB-C PD charger with a "PD to 12 V 5.5 × 2.1" trigger cable)
- An HDMI screen, and a USB keyboard (a small hub if you want more than one USB device)

## Status

Rev B: five boards built and in validation. Board 1 boots, runs FrequencyOS, and passes HDMI, USB-A, microSD, GPIO and all 64 LEDs. The first batch goes on sale once all five pass.

## FrequencyOS

mk0 also runs stock Raspberry Pi OS (64-bit). FrequencyOS is our own Linux distribution for mk0: a fullscreen desktop that owns the LED matrix from boot. Images will be posted here when they're ready for the public.

## Licence

© 2026 Deadband Systems. **All rights reserved.** You may read these docs and run the test script on your own mk0 board; no copying, modifying or redistributing. See [LICENSE](LICENSE).

---

Designed by Deadband Systems, the hardware division of Frequency. The Compute Module connector fanout is derived from Raspberry Pi's open CM4 IO Board reference design. Raspberry Pi and Compute Module are trademarks of Raspberry Pi Ltd; mk0 is not made or endorsed by Raspberry Pi Ltd.
