"""Verifica identità, polarità, livelli e tempi con mutazioni dei WAV."""

import unittest

import numpy as np

from collaudo_ingressi_daw import TRACKS, check_tracks, read_wav, reference_files, wav24


class IngressiDaw(unittest.TestCase):
    def setUp(self):
        self.rate = 48000
        self.files = reference_files(self.rate)
        self.voce = f"{TRACKS[-1]}.wav"
        _, self.signal, _ = read_wav(self.files[self.voce])

    def test_reference_passes_at_both_rates(self):
        for rate in (44100, 48000):
            with self.subTest(rate=rate):
                result = check_tracks(reference_files(rate), 0)
                self.assertTrue(result["passed"])
                self.assertEqual(result["maximum_offset_difference_samples"], 0)

    def test_common_delay_is_allowed_and_relative_skew_is_detected(self):
        for name in TRACKS:
            path = f"{name}.wav"
            _, signal, _ = read_wav(self.files[path])
            self.files[path] = wav24(np.roll(signal, 37), self.rate)
        result = check_tracks(self.files, 1)
        self.assertTrue(result["passed"])
        self.assertEqual(result["tracks"]["voce"]["offset_samples"], 37)
        self.files[self.voce] = wav24(np.roll(self.signal, 40), self.rate)
        result = check_tracks(self.files, 1)
        self.assertFalse(result["passed"])
        self.assertEqual(result["maximum_offset_difference_samples"], 3)

    def test_swapped_tracks_are_identified_by_the_signal(self):
        first, second = (f"{name}.wav" for name in TRACKS[:2])
        self.files[first], self.files[second] = self.files[second], self.files[first]
        result = check_tracks(self.files, 1)
        self.assertFalse(result["passed"])
        self.assertEqual(result["tracks"][TRACKS[0]]["detected_marker"], TRACKS[1])

    def test_inversion_leakage_and_silence_are_rejected(self):
        _, other, _ = read_wav(self.files["basso-di.wav"])
        for signal, key, expected in (
            (-self.signal, "inverted", True),
            (self.signal + other * .02, "other_marker_ratio", .02),
            (np.zeros(self.rate), "detected_marker", None),
        ):
            with self.subTest(key=key):
                self.files[self.voce] = wav24(signal, self.rate)
                result = check_tracks(self.files, 1)
                self.assertFalse(result["passed"])
                value = result["tracks"]["voce"][key]
                if key == "other_marker_ratio":
                    self.assertAlmostEqual(value, expected, places=5)
                else:
                    self.assertEqual(value, expected)

    def test_gain_is_reported_and_full_scale_counted(self):
        self.files[self.voce] = wav24(self.signal * .5, self.rate)
        self.assertAlmostEqual(check_tracks(self.files, 1)["tracks"]["voce"]["relative_gain_db"],
                               -6.0206, places=4)
        self.signal[0] = -1
        self.files[self.voce] = wav24(self.signal, self.rate)
        result = check_tracks(self.files, 1)
        self.assertFalse(result["passed"])
        self.assertEqual(result["tracks"]["voce"]["full_scale_samples"], 1)


if __name__ == "__main__":
    unittest.main()
