"""Verifica identità, polarità, livelli e tempi con mutazioni dei WAV."""

import hashlib
import io
import json
import sys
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
        self.observations = {}

    def test_reference_passes_at_both_rates(self):
        for rate in (44100, 48000):
            with self.subTest(rate=rate):
                result = check_tracks(reference_files(rate), 0)
                self.assertTrue(result["passed"])
                self.assertEqual(result["maximum_offset_difference_samples"], 0)
                self.observations[str(rate)] = {
                    "passed": result["passed"], "skew_samples": result["maximum_offset_difference_samples"],
                    "min_correlation": min(track["correlation"] for track in result["tracks"].values()),
                    "source_sha256": {name: track["sha256"] for name, track in result["tracks"].items()},
                }

    def test_common_delay_is_allowed_and_relative_skew_is_detected(self):
        for name in TRACKS:
            path = f"{name}.wav"
            _, signal, _ = read_wav(self.files[path])
            self.files[path] = wav24(np.roll(signal, 37), self.rate)
        result = check_tracks(self.files, 1)
        self.assertTrue(result["passed"])
        self.assertEqual(result["tracks"]["voce"]["offset_samples"], 37)
        self.observations["common_delay"] = {name: track["offset_samples"] for name, track in result["tracks"].items()}
        self.files[self.voce] = wav24(np.roll(self.signal, 40), self.rate)
        result = check_tracks(self.files, 1)
        self.assertFalse(result["passed"])
        self.assertEqual(result["maximum_offset_difference_samples"], 3)
        self.observations["relative_delay"] = {key: result[key] for key in (
            "maximum_offset_difference_samples", "skew_limit_samples", "passed",
        )}

    def test_swapped_tracks_are_identified_by_the_signal(self):
        first, second = (f"{name}.wav" for name in TRACKS[:2])
        self.files[first], self.files[second] = self.files[second], self.files[first]
        result = check_tracks(self.files, 1)
        self.assertFalse(result["passed"])
        self.assertEqual(result["tracks"][TRACKS[0]]["detected_marker"], TRACKS[1])
        self.assertEqual(result["tracks"][TRACKS[0]]["sha256"], hashlib.sha256(self.files[first]).hexdigest())
        self.observations = {name: result["tracks"][name] for name in TRACKS[:2]}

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
                self.observations[key] = result["tracks"]["voce"]
                if key == "other_marker_ratio":
                    self.assertAlmostEqual(value, expected, places=5)
                    candidates = result["tracks"]["voce"]["candidate_markers"]
                    self.assertEqual(set(candidates), set(TRACKS))
                    self.assertAlmostEqual(candidates["basso-di"]["gain"], .02, places=5)
                    self.assertAlmostEqual(candidates["voce"]["gain"], 1., places=6)
                    self.assertFalse(result["tracks"]["voce"]["checks"]["other_markers_within_limit"])
                else:
                    self.assertEqual(value, expected)

    def test_gain_is_reported_and_full_scale_counted(self):
        self.files[self.voce] = wav24(self.signal * .5, self.rate)
        reduced = check_tracks(self.files, 1)["tracks"]["voce"]
        self.assertAlmostEqual(reduced["relative_gain_db"], -6.0206, places=4)
        self.observations["half_amplitude"] = reduced
        self.signal[0] = -1
        self.files[self.voce] = wav24(self.signal, self.rate)
        result = check_tracks(self.files, 1)
        self.assertFalse(result["passed"])
        self.assertEqual(result["tracks"]["voce"]["full_scale_samples"], 1)
        self.observations["saturation"] = result["tracks"]["voce"]


class MasterArdour(unittest.TestCase):
    def setUp(self):
        files = reference_files(48000)
        source = [read_wav(files[f"{track}.wav"])[1] for track in TRACKS]
        center = 0.7079457843841379 * sum(source[2:])
        self.samples = np.column_stack((source[0] + center, source[1] + center))
        self.observations = {}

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
        self.observations = result

    def test_rifiuta_lati_scambiati_ritardo_e_abbassamento_del_master(self):
        for case, signal in (("swapped_stereo", self.samples[:, ::-1]),
                             ("delay_one_frame", np.roll(self.samples, 1, axis=0)),
                             ("gain_0_99", self.samples * 0.99)):
            with self.subTest(case=case):
                result = check_stereo_master(self.encode(signal))
                self.assertFalse(result["passed"])
                self.observations[case] = result

    def test_rifiuta_contaminazione_anche_fuori_dai_marcatori(self):
        for steps, passed in ((2, True), (3, False), (4, False)):
            with self.subTest(steps=steps):
                self.samples[100, 1] = steps / (1 << 23)
                result = check_stereo_master(self.encode(self.samples))
                self.assertEqual(result["passed"], passed)
                self.assertEqual(result["max_peak_error"], steps / (1 << 23))
                self.assertEqual(result["peak_error_to_limit_ratio"], steps / 2)
                right = result["error_by_channel"]["right"]
                self.assertEqual(right["peak_frame_index"], 100)
                self.assertEqual(right["peak_pcm_steps"], steps)
                self.assertEqual(right["samples_above_limit"], int(not passed))
                self.assertEqual(result["error_by_channel"]["left"]["samples_above_limit"], 0)
                self.observations[str(steps)] = {
                    "passed": result["passed"], "peak_to_limit_ratio": result["peak_error_to_limit_ratio"],
                    "sha256": result["sha256"], "by_channel": result["error_by_channel"],
                }

    def test_rifiuta_un_master_troncato(self):
        with self.assertRaisesRegex(ValueError, "48000 frame") as short_format:
            check_stereo_master(self.encode(self.samples[:-1]))
        with self.assertRaisesRegex(ValueError, "Master WAV troncato") as short_payload:
            check_stereo_master(self.encode(self.samples)[:-3])
        self.observations = {"short_header": str(short_format.exception), "short_payload": str(short_payload.exception)}


class EvidenceResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cases = {}

    def addSuccess(self, test):
        super().addSuccess(test)
        _, suite, method = test.id().rsplit(".", 2)
        self.cases[f"{suite}.{method}"] = test.observations


def report_suites():
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromNames((__name__, "test_sessione_ardour"))
    result = unittest.TextTestRunner(resultclass=EvidenceResult, verbosity=2).run(suite)
    complete = result.wasSuccessful() and len(result.cases) == result.testsRun
    print(json.dumps({"complete": complete, "test_methods": result.testsRun,
                      "numpy_version": np.__version__, "cases": result.cases}, indent=2, allow_nan=False))
    return 0 if complete else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--report"]:
        raise SystemExit(report_suites())
    unittest.main()
