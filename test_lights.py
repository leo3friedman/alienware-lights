import tempfile
import unittest
from pathlib import Path

import lights


class DimReportTest(unittest.TestCase):
    def test_off_dims_every_zone_fully(self):
        report = lights.dim_report(100)
        self.assertEqual(len(report), 34)
        self.assertEqual(report[:6], bytes([0, 0x03, 0x26, 100, 0, 12]))
        self.assertEqual(report[6:18], bytes([0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12]))
        self.assertEqual(report[18:], bytes(16))


class FindControllerTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def add(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)
        return file

    def test_finds_only_the_led_controller(self):
        self.add("class/hidraw/hidraw0/device/uevent", "HID_ID=0018:000006CB:00008495\n")
        self.add("class/hidraw/hidraw1/device/uevent", "HID_ID=0003:0000187C:00000550\n")
        self.assertEqual(lights.find_controller(self.root), Path("/dev/hidraw1"))

    def test_missing_controller_is_an_error(self):
        with self.assertRaises(SystemExit):
            lights.find_controller(self.root)



if __name__ == "__main__":
    unittest.main()
