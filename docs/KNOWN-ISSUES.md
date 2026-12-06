# Known issues and limits

## Rev B (current)

**Limits by design**

- **USB-A is for low-power devices:** keyboards, mice, flash drives, webcams, small hubs. Don't run a bus-powered hard drive from it. The 5 V regulator (3.5 A) also feeds the Compute Module, HDMI and the header.
- **One USB-A port.** Use a small hub for more devices.
- **USB-A needs `otg_mode=1`** in `config.txt`. Without it, the port is powered but no device enumerates.
- **The LED matrix uses I²C bus 1 at `0x74`.** Other I²C devices on GPIO2/GPIO3 are fine, as long as they don't also use `0x74`.
- **Not broken out:** Ethernet, camera (CSI), display (DSI), PCIe, the second HDMI port, a fan header and an RTC battery.
- **No corner mounting holes.** The board mounts through the four holes under the Compute Module.
- **12 V input only.** The board doesn't run from 5 V USB power. A USB-C PD charger works with a "PD to 12 V, 5.5 × 2.1" trigger cable.

**Watch-outs**

- The board drawing labels the 5 V regulator U16 as AP64501SP-13 (5 A). Rev B boards are fitted with its pin-compatible sibling, the **AP64351SP-13 (3.5 A)**, because the AP64501 was out of stock when they were built.

- The eMMC flashing jumper (J2 pins 1–2) must be **removed** after flashing, or the module won't boot from eMMC.
- The microSD slot isn't used by eMMC modules.

## Rev A (retired prototype run, not sold)

Five Rev A boards were built in September 2026. Bring-up found six faults, all fixed in Rev B:

| Rev A fault | Rev B fix |
|---|---|
| USB-A had no 5 V: its power pin wasn't connected, and the power switch's enable floated | Pin on the switched 5 V rail, enable tied high |
| The LED driver had no ground: pin 5 unconnected, no vias under its pad | Pin 5 grounded, four ground vias under the pad |
| The barrel jack faced into the board | Jack turned to face out at the edge |
| The 12 V input ran through a hair-thin trace | Widened to 1.0 mm |
| The HDMI socket sat too far inside the edge for some cables | Board edge notched 20 × 2 mm |
| The 5 V regulator had no input or output capacitors | Three 10 µF in, four 10 µF out, seven output vias |

Found something? Open an issue with your board revision, Compute Module type, power supply and what you saw.
