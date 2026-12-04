"""Casi analitici per l'analisi dei bounce dell'esercizio."""

import io
import unittest
import wave
import zipfile

import numpy as np

from esercizio_mixing import (
    FRAMES, PUBLIC_AUDIO, RATE, SCHEMA, band_change, compare, json_bytes, read_pcm, sha, summarize,
    compare_archives, validate_isolated, verify_archive,
)


def wav24(samples):
    values = np.asarray(samples, dtype="<i4").ravel().view(np.uint8).reshape(-1, 4)
    stream = io.BytesIO()
    with wave.open(stream, "wb") as file:
        file.setparams((2, 3, RATE, 0, "NONE", "not compressed"))
        file.writeframes(values[:, :3].tobytes())
    return stream.getvalue()


def fixture_archive(samples, changed=None, window=(10, 14), kick_db=-15):
    base = wav24(samples)
    entries = {f"audio/{name}.wav": base for name in PUBLIC_AUDIO}
    if changed is not None:
        entries["audio/solo-eq.wav"] = wav24(changed)
    report = {
        "schema": SCHEMA, "engine": "soundcraft-cli 0.21.0", "data_kind": "synthetic",
        "window_seconds": list(window), "sample_rate_hz": RATE, "channels": 2,
        "bits_per_sample": 24, "frames": FRAMES,
        "isolated": {"kick_rms_change_db": kick_db, "bass_low_band_change_db": -9,
                     "bass_reference_band_change_db": -1},
        "cases": {name: {"pcm_sha256": sha(read_pcm(entries[f"audio/{name}.wav"])[0])}
                  for name in PUBLIC_AUDIO},
    }
    entries.update({"README.md": b"Fixture\n", "report.json": json_bytes(report)})
    entries["manifest.json"] = json_bytes({
        "schema": SCHEMA, "files": {name: sha(raw) for name, raw in entries.items()},
    })
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, raw in entries.items():
            archive.writestr(name, raw)
    return zipfile.ZipFile(stream)


class EsercizioMixingTests(unittest.TestCase):
    def tone(self, frequency, level):
        mono = level * np.sin(2 * np.pi * frequency * np.arange(RATE) / RATE)
        return np.column_stack((mono, mono))

    def test_decodes_signed_24_bit_without_wraparound(self):
        values = np.array([[-8388608, 8388607], [-1, 1], [0, -65537]])
        pcm, signal = read_pcm(wav24(values), frames=3)
        self.assertEqual(len(pcm), 18)
        np.testing.assert_array_equal(signal, values / (1 << 23))

    def test_decodes_the_expected_number_of_frames(self):
        with self.assertRaisesRegex(ValueError, "Formato|durata"):
            read_pcm(wav24([[0, 0], [1, 1]]), frames=3)

    def test_rms_peak_headroom_and_sample_change_on_analytic_signal(self):
        reference = self.tone(100, 0.5)
        variant = reference / 2
        summary = summarize(reference)
        self.assertAlmostEqual(summary["sample_peak_dbfs"], 20 * np.log10(0.5))
        self.assertAlmostEqual(summary["rms_dbfs"], 20 * np.log10(0.5 / np.sqrt(2)))
        self.assertAlmostEqual(summary["sample_headroom_db"], 20 * np.log10(2))
        delta = compare(reference, variant)
        self.assertAlmostEqual(delta["rms_change_db"], -20 * np.log10(2))
        self.assertGreater(delta["different_channel_samples"], RATE)

    def test_band_comparison_discriminates_eq_from_broadband_attenuation(self):
        low, high = self.tone(110, 0.3), self.tone(450, 0.2)
        dry = low + high
        eq = low * 10 ** (-12 / 20) + high
        kick = self.tone(80, 0.3)
        result = validate_isolated(kick, kick * 10 ** (-15 / 20), dry, eq)
        self.assertAlmostEqual(result["kick_rms_change_db"], -15, places=6)
        self.assertAlmostEqual(result["bass_low_band_change_db"], -12, places=6)
        self.assertAlmostEqual(result["bass_reference_band_change_db"], 0, places=6)
        with self.assertRaisesRegex(ValueError, "selettivo"):
            validate_isolated(kick, kick * 10 ** (-15 / 20), dry, dry * 0.5)
        with self.assertRaisesRegex(ValueError, "fader"):
            validate_isolated(kick, kick, dry, eq)
        with self.assertRaisesRegex(ValueError, "energia"):
            band_change(np.zeros(dry.shape), dry, (75, 165))

    def test_archive_rejects_a_wave_inconsistent_with_the_measurement_receipt(self):
        samples = np.zeros((FRAMES, 2), dtype=np.int32)
        original = wav24(samples)
        original_pcm, _ = read_pcm(original)
        samples[0, 0] = 100
        edited = wav24(samples)
        report = {"schema": SCHEMA, "cases": {
            name: {"pcm_sha256": sha(original_pcm)} for name in PUBLIC_AUDIO
        }}
        entries = {"README.md": b"Fixture\n", "report.json": json_bytes(report)}
        entries.update({f"audio/{name}.wav": original for name in PUBLIC_AUDIO})
        entries["audio/solo-eq.wav"] = edited
        entries["manifest.json"] = json_bytes({
            "schema": SCHEMA, "files": {name: sha(raw) for name, raw in entries.items()},
        })
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, raw in entries.items():
                archive.writestr(name, raw)
        with zipfile.ZipFile(stream) as archive:
            with self.assertRaisesRegex(ValueError, "PCM diverso.*solo-eq"):
                verify_archive(archive)

    def test_comparison_measures_sample_differences_in_two_valid_archives(self):
        samples = np.zeros((FRAMES, 2), dtype=np.int32)
        samples[100:120, 0] = 1000000
        one_bit = samples.copy()
        one_bit[100, 0] += 1
        with fixture_archive(samples) as reference, fixture_archive(samples, changed=one_bit) as candidate:
            result = compare_archives(reference, candidate)
        self.assertTrue(result["within_tolerance"])
        self.assertEqual(result["audio"]["solo-eq"]["maximum_sample_difference"], 2**-23)
        self.assertEqual(result["audio"]["solo-eq"]["different_channel_samples"], 1)

        with fixture_archive(samples) as reference, fixture_archive(samples, changed=np.roll(samples, 1, axis=0)) as candidate:
            result = compare_archives(reference, candidate)
        self.assertFalse(result["within_tolerance"])
        self.assertFalse(result["audio"]["solo-eq"]["within_tolerance"])
        self.assertTrue(result["audio"]["solo-fader"]["within_tolerance"])

    def test_comparison_detects_mismatched_window_and_isolated_gain(self):
        samples = np.zeros((FRAMES, 2), dtype=np.int32)
        with fixture_archive(samples) as reference, fixture_archive(samples, window=(11, 15)) as candidate:
            with self.assertRaisesRegex(ValueError, "finestra"):
                compare_archives(reference, candidate)
        with fixture_archive(samples) as reference, fixture_archive(samples, kick_db=-14.9) as candidate:
            result = compare_archives(reference, candidate)
        self.assertFalse(result["within_tolerance"])
        self.assertAlmostEqual(result["isolated_delta_db"]["kick_rms_change_db"], 0.1)


if __name__ == "__main__":
    unittest.main()
