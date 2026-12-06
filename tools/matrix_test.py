#!/usr/bin/env python3
"""mk0 LED matrix test (IS31FL3731 on I2C bus 1, address 0x74).

    sudo apt install python3-smbus2      # or: pip install smbus2
    python3 matrix_test.py on            # all 64 LEDs on
    python3 matrix_test.py walk          # one pixel at a time, row by row, top-left first
    python3 matrix_test.py text F        # a single letter (F, Q or 0)
    python3 matrix_test.py off

Enable I2C first: dtparam=i2c_arm=on in config.txt (or raspi-config).

Copyright (c) 2026 Deadband Systems. All rights reserved. For use on your own mk0
board only; no copying, modifying or redistributing. See LICENSE.
"""
import sys, time, json, os
from smbus2 import SMBus

BUS, ADDR = 1, 0x74
BRIGHT = 60                     # 0-255 PWM; keep it modest, 64 LEDs add up
CMD, FUNC = 0xFD, 0x0B          # page-select register, function-register page

MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hardware", "led-matrix-map.json")


def reg_for(anode, cathode):
    """Matrix-A cross-plex: LED at register Cx-y, x = cathode pin, y = anode pin
    counted over the eight pins other than x (1..8)."""
    a, c = int(anode[2:]), int(cathode[2:])
    x, y = c, (a if a < c else a - 1)
    return x, y


def pixels():
    m = json.load(open(MAP))
    return {(p["row"], p["col"]): reg_for(p["anode"], p["cathode"]) for p in m["pixels"]}


def page(bus, n):
    bus.write_byte_data(ADDR, CMD, n)


def init(bus):
    page(bus, FUNC)
    bus.write_byte_data(ADDR, 0x0A, 0x00)   # shutdown while we set up
    bus.write_byte_data(ADDR, 0x00, 0x00)   # picture mode
    bus.write_byte_data(ADDR, 0x01, 0x00)   # show frame 0
    page(bus, 0)
    for r in range(0x00, 0x12):             # LED on/off: 18 bytes
        bus.write_byte_data(ADDR, r, 0x00)
    for r in range(0x12, 0x24):             # blink off
        bus.write_byte_data(ADDR, r, 0x00)
    for r in range(0x24, 0xB4):             # PWM: 144 bytes
        bus.write_byte_data(ADDR, r, 0x00)
    page(bus, FUNC)
    bus.write_byte_data(ADDR, 0x0A, 0x01)   # normal operation
    page(bus, 0)


def show(bus, lit, regs):
    """lit: set of (row, col)."""
    ctrl = [0] * 18
    pwm = [0] * 144
    for rc in lit:
        x, y = regs[rc]
        ctrl[(x - 1) * 2] |= 1 << (y - 1)     # matrix A rows sit at even addresses
        pwm[(x - 1) * 16 + (y - 1)] = BRIGHT
    for i, v in enumerate(ctrl):
        bus.write_byte_data(ADDR, i, v)
    for i, v in enumerate(pwm):
        bus.write_byte_data(ADDR, 0x24 + i, v)


GLYPHS = {
    "F": ["#######.", "##......", "##......", "######..", "##......", "##......", "##......", "........"],
    "Q": [".#####..", "##...##.", "##...##.", "##...##.", "##.#.##.", "##..##..", ".####.#.", "........"],
    "0": [".#####..", "##...##.", "##..###.", "##.#.##.", "###..##.", "##...##.", ".#####..", "........"],
}


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "on"
    regs = pixels()
    with SMBus(BUS) as bus:
        init(bus)
        if mode == "on":
            show(bus, set(regs), regs)
        elif mode == "off":
            show(bus, set(), regs)
        elif mode == "walk":
            for r in range(8):
                for c in range(8):
                    show(bus, {(r, c)}, regs)
                    time.sleep(0.12)
            show(bus, set(), regs)
        elif mode == "text":
            g = GLYPHS[(sys.argv[2] if len(sys.argv) > 2 else "F").upper()]
            show(bus, {(r, c) for r in range(8) for c in range(8) if g[r][c] == "#"}, regs)
        else:
            sys.exit(__doc__)


if __name__ == "__main__":
    main()
