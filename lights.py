#!/usr/bin/python3
"""Turn the Alienware 15 R4's lights and screen backlight off (or on)."""

import fcntl
import sys
import time
from pathlib import Path

SYS = Path("/sys")
CONTROLLER = "0003:0000187C:00000550"  # AW-ELC: bus, vendor, product
# Alien head, logo, touchpad, keyboard, base, lid and macro keys (IDs from OpenRGB).
ZONES = bytes([0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12])
REPORT_SIZE = 34  # report number + 33 data bytes


def hid_ioctl(number):
    return 3 << 30 | REPORT_SIZE << 16 | ord("H") << 8 | number


HIDIOCGINPUT = hid_ioctl(0x0A)
HIDIOCSOUTPUT = hid_ioctl(0x0B)


def dim_report(percent):
    """Build the "dim zones" command: 100 is off, 0 is full brightness."""
    header = bytes([0, 0x03, 0x26, percent, 0, len(ZONES)])
    return (header + ZONES).ljust(REPORT_SIZE, b"\0")


def find_controller(sys_root=SYS):
    for uevent in sys_root.glob("class/hidraw/*/device/uevent"):
        if f"HID_ID={CONTROLLER}" in uevent.read_text().splitlines():
            return Path("/dev") / uevent.parts[-3]
    sys.exit("AW-ELC light controller not found")


def set_lights(on):
    with open(find_controller(), "r+b", buffering=0) as device:
        fcntl.ioctl(device, HIDIOCSOUTPUT, dim_report(0 if on else 100))
        time.sleep(0.1)  # the controller needs a moment before replying
        reply = bytearray(REPORT_SIZE)
        fcntl.ioctl(device, HIDIOCGINPUT, reply)
    if reply[1:3] != b"\x03\x26":
        sys.exit(f"unexpected controller reply: {reply.hex()}")


def set_screen(on, sys_root=SYS):
    for screen in sys_root.glob("class/backlight/*"):
        level = (screen / "max_brightness").read_text().strip() if on else "0"
        (screen / "brightness").write_text(level)
        (screen / "bl_power").write_text("0" if on else "4")


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("on", "off"):
        sys.exit("usage: lights.py on|off")
    on = sys.argv[1] == "on"
    set_screen(on)
    set_lights(on)


if __name__ == "__main__":
    main()
