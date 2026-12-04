"""Casi analitici per la traduzione e la misura complessa del crossover."""

import unittest

import numpy as np

from caratterizzazione import Curve
from collauda_somma_camilladsp import FRAMES, IMPULSE, build_profile, measure_side


class CrossoverSuFile(unittest.TestCase):
    def setUp(self):
        self.rate = 48000
        self.branches = {
            "woofer": {"sos": [], "gain_db": 0.0, "polarity": 1, "delay_ms": 0.0},
            "tweeter": {"sos": [], "gain_db": -6.0, "polarity": -1, "delay_ms": 0.125},
        }
        curve = Curve(np.array([100., 2000., 4000.]), np.zeros(3), np.zeros(3))
        self.curves = {"woofer": curve, "tweeter": curve}
        self.pcm = np.zeros((FRAMES, 4))
        self.pcm[0, 0] = IMPULSE
        self.pcm[6, 1] = -IMPULSE * 10**(-6 / 20)

    def test_profile_normalizes_an_a0_other_than_one_and_keeps_fixed_file_devices(self):
        self.branches["woofer"]["sos"] = [[2., 1., 0., 2., -0.5, 0.]]
        config = build_profile(self.rate, self.branches)
        self.assertEqual(config["filters"]["woofer_0"]["parameters"],
                         {"type": "Free", "b0": 1., "b1": .5, "b2": 0., "a1": -.25, "a2": 0.})
        self.assertEqual(config["filters"]["tweeter_ritardo"]["parameters"]["delay"], 6)
        self.assertEqual(config["devices"]["playback"]["filename"], "output.pcm")
        self.assertEqual(config["devices"]["capture"]["type"], "RawFile")
        mapping = config["mixers"]["stereo_quattro_vie"]["mapping"]
        self.assertIn({"dest": 3, "sources": [{"channel": 1, "gain": -6., "inverted": True}]}, mapping)

    def test_declared_fractional_delay_is_not_silently_rounded(self):
        self.branches["tweeter"]["delay_ms"] = 0.13
        with self.assertRaisesRegex(ValueError, "ritardi interi"):
            build_profile(self.rate, self.branches)

    def test_reconstructs_delayed_inverted_branch_and_detects_polarity_error(self):
        result = measure_side(self.pcm, 0, self.curves, self.branches, self.rate)
        self.assertTrue(result["within_tolerance"])
        self.assertLess(result["acoustic_sum_maximum_normalized_error"], 1e-12)
        self.pcm[:, 1] *= -1
        result = measure_side(self.pcm, 0, self.curves, self.branches, self.rate)
        self.assertFalse(result["within_tolerance"])
        self.assertGreater(result["electrical_maximum_error"]["tweeter"], 0.9)

    def test_detects_signal_on_the_opposite_side(self):
        self.pcm[0, 2] = IMPULSE
        result = measure_side(self.pcm, 0, self.curves, self.branches, self.rate)
        self.assertFalse(result["within_tolerance"])
        self.assertEqual(result["opposite_side_peak"], IMPULSE)


if __name__ == "__main__":
    unittest.main()
