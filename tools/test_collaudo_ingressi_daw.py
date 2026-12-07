"""Verifica identità, polarità, livelli e tempi con mutazioni dei WAV."""

import io
import unittest
import wave

import numpy as np

from collaudo_ingressi_daw import TRACKS, check_stereo_master, check_tracks, read_wav, reference_files, wav24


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


class MasterArdour(unittest.TestCase):
    def setUp(self):
        files = reference_files(48000)
        source = [read_wav(files[f"{track}.wav"])[1] for track in TRACKS]
        center = 0.7079457843841379 * sum(source[2:])
        self.samples = np.column_stack((source[0] + center, source[1] + center))

    @staticmethod
    def encode(samples):
        data = np.rint(samples * (1 << 23)).astype("<i4").view(np.uint8)
        stream = io.BytesIO()
        with wave.open(stream, "wb") as target:
            target.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
            target.writeframes(data.reshape(-1, 4)[:, :3].tobytes())
        return stream.getvalue()

    def test_accetta_legge_pan_esatta_e_quantizzata(self):
        result = check_stereo_master(self.encode(self.samples))
        self.assertTrue(result["passed"])
        self.assertAlmostEqual(result["gains"]["voce"][0], 0.7079457843841379, places=6)

    def test_rifiuta_lati_scambiati_ritardo_e_abbassamento_del_master(self):
        for result in (self.samples[:, ::-1], np.roll(self.samples, 1, axis=0), self.samples * 0.99):
            with self.subTest():
                self.assertFalse(check_stereo_master(self.encode(result))["passed"])

    def test_rifiuta_contaminazione_anche_fuori_dai_marcatori(self):
        self.samples[100, 1] = 4 / (1 << 23)
        result = check_stereo_master(self.encode(self.samples))
        self.assertFalse(result["passed"])
        self.assertEqual(result["max_peak_error"], 4 / (1 << 23))

    def test_rifiuta_un_master_troncato(self):
        with self.assertRaisesRegex(ValueError, "48000 frame"):
            check_stereo_master(self.encode(self.samples[:-1]))


if __name__ == "__main__":
    unittest.main()
