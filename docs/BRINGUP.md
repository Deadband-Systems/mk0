# mk0 bring-up guide

From a bare board to a lit matrix. Do the steps in order: step 2 is the one that protects your Compute Module.

## You need

- mk0 Rev B and a Raspberry Pi **CM4** (any variant)
- A **12 V DC supply**: 5.5 × 2.1 mm plug, **centre positive**, 3 A recommended
- A microSD card of 16 GB or more (for a CM4 Lite), or a micro-USB cable (for an eMMC CM4)
- An HDMI screen and a USB keyboard
- A multimeter

## 1. Look before you power

Check both sides of the board for anything bent, loose or bridged. The barrel jack (J19) should sit at the board edge with its opening facing out.

## 2. Bare-board power check, with no module fitted

1. Plug in the 12 V supply. Nothing should get warm.
2. Measure **header pin 2** (5 V) against **pin 6** (GND): expect **4.8 to 5.2 V**.
3. Pin 1 (3.3 V) reads near 0 V for now. That's normal: the Compute Module makes the 3.3 V.
4. Unplug the supply.

If pin 2 is far off or anything heats up, stop. Don't fit a module.

## 3. Fit the Compute Module

With the power off, line the CM4 up over its two connectors and press straight down on both evenly until it clicks. Fix it down with M2.5 screws through its four mounting holes.

## 4. Load an operating system

**CM4 Lite (no eMMC): boot from microSD**

1. Flash **Raspberry Pi OS (64-bit)** to the card with Raspberry Pi Imager. Set up your user, Wi-Fi and SSH in Imager's settings.
2. Open the card's `bootfs` partition and add the lines from step 5 to `config.txt`.
3. Put the card in J7.

**CM4 with eMMC: flash through the micro-B port**

1. Fit a jumper on **J2 pins 1–2** (nRPIBOOT).
2. Connect **J11** (micro-B) to your computer and power mk0 from 12 V.
3. Run Raspberry Pi's `rpiboot` tool. The eMMC shows up as a USB drive. Flash it with Raspberry Pi Imager.
4. Add the lines from step 5 to `config.txt`, unplug, and **remove the J2 jumper**.

The microSD slot isn't used by eMMC modules.

## 5. `config.txt`

Add at the end:

```ini
[all]
# USB-A port: the CM4's USB 2.0 port is in device mode until you set this
otg_mode=1
# I2C bus 1 for the LED matrix
dtparam=i2c_arm=on
```

Without `otg_mode=1`, the USB-A port has power but no keyboard will work.

## 6. First boot

1. Connect the screen to **J22** (HDMI) and a keyboard to **J13** (USB-A).
2. Plug in 12 V. The desktop should appear after 20 to 40 seconds (longer on the very first boot).
3. With it running, measure again: **pin 1 = 3.25 to 3.35 V**, **pin 2 = 4.8 V or more**.

## 7. Light the matrix

```sh
sudo apt install -y i2c-tools python3-smbus2
i2cdetect -y 1                  # the matrix answers at 74
python3 tools/matrix_test.py on
python3 tools/matrix_test.py text F
```

All 64 LEDs should light, and the F should read the right way round with the HDMI edge at the bottom. See [LED-MATRIX.md](LED-MATRIX.md).

## 8. GPIO

The 40-pin header follows the standard Raspberry Pi layout ([PINOUT.md](PINOUT.md)), so any GPIO library works. A quick check with an LED and a 330 Ω resistor on GPIO17 (pin 11):

```sh
pinctrl set 17 op dh   # on
pinctrl set 17 op dl   # off
```

## Wireless

If your CM4 has wireless, it uses the module's own antenna by default. To use an external antenna on the module's U.FL socket, add `dtparam=ant2` to `config.txt`.
