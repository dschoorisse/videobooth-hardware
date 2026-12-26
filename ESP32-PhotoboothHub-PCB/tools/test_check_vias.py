"""Use the actual production files as negative and positive regression fixtures."""

import unittest
from pathlib import Path

from check_vias import check

JLC = Path(__file__).resolve().parents[1] / "JLCPCB"


class ProductionViaTest(unittest.TestCase):
    def test_produced_20_is_rejected(self):
        pads, vias, _, _, errors = check(JLC / "PhotoboothHub-2.0.zip")
        self.assertEqual((pads, vias, len(errors)), (171, 93, 29))
        overlaps = {pad for pad, _, hole, _ in errors if hole < 0}
        self.assertEqual(overlaps, {
            "C8.2", "C9.2", "R15.2", "R20.1", "R26.1", "R28.2",
            "R30.2", "R31.1", "U4.3", "U13.2", "U13.5", "U14.2",
        })
        # C18 clears the drill limit but fails the independent copper-ring limit.
        self.assertTrue(any(p == "C18.2" and h >= .45 and r < .20
                            for p, _, h, r in errors))

    def test_21_clears_both_limits(self):
        pads, vias, hole, ring, errors = check(JLC / "PhotoboothHub-2.1.zip")
        self.assertEqual((pads, vias), (171, 91))
        self.assertEqual(errors, [])
        self.assertGreaterEqual(hole, 0.45)
        self.assertGreaterEqual(ring, 0.20)


if __name__ == "__main__":
    unittest.main()
