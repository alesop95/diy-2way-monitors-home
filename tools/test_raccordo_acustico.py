"""Prove su risposte sintetiche e sul pacchetto prodotto dal comando."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

import caratterizzazione


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools/raccordo_acustico.py"


class RaccordoTests(unittest.TestCase):
    def setUp(self):
        build = ROOT / "build"
        build.mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=build)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.manifest = self.root / "raccordo.json"
        self.output = self.root / "risultato"
        self.near = np.geomspace(50, 550, 93)
        self.far = np.geomspace(180, 24000, 221)
        self.save_curve("near", self.near, -6.0, 0.0024)
        self.save_curve("far", self.far, 0.0, 0.0001)
        self.configuration = {
            "schema": "speaker-response-splice-1",
            "data_kind": "synthetic",
            "level_unit": "dB_relative",
            "direction": {"plane": "axial", "angle_deg": 0},
            "target": {
                "minimum_hz": 60,
                "maximum_hz": 20000,
                "reference_db": 0,
                "tolerance_db": 2,
                "max_gap_octaves": 1 / 12,
                "minimum_coherence": 0.9,
            },
            "transition_hz": [250, 400],
            "near_alignment": {
                "gain_db": 6,
                "delay_ms": -2.3,
                "basis": "Fixture con differenza di livello e ritardo nota",
            },
            "agreement": {"maximum_level_difference_db": 0.3, "maximum_phase_difference_deg": 10},
            "near": {"path": "near.frd", "format": "frd", "valid_range_hz": [60, 480]},
            "gated": {"path": "far.frd", "format": "frd", "valid_range_hz": [200, 20000]},
        }

    def save_curve(self, name, frequency, level, delay, coherence=None):
        phase = (-360 * frequency * delay + 180) % 360 - 180
        columns = [frequency, np.broadcast_to(level, frequency.shape), phase]
        if coherence is not None:
            columns.append(np.broadcast_to(coherence, frequency.shape))
        np.savetxt(self.root / f"{name}.frd", np.column_stack(columns), fmt="%.17g")

    def run_cli(self, *flags):
        self.manifest.write_text(json.dumps(self.configuration), encoding="utf-8")
        return self.run_tool(
            CLI, "--manifest", str(self.manifest), "--out", str(self.output), *flags,
        )

    def run_tool(self, script, *args):
        return subprocess.run(
            [sys.executable, "-B", str(script), *args], capture_output=True,
            encoding="utf-8", timeout=20, env=dict(os.environ, PYTHONIOENCODING="utf-8"),
        )

    def build(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((self.output / "report.json").read_bytes())
        summary = json.loads(result.stdout)
        self.assertEqual(summary["data_status"], report["status"])
        self.assertEqual(summary["dataset_available"], (self.output / "dataset.json").exists())
        return report

    def test_gain_and_signed_delay_recover_known_complex_curve(self):
        report = self.build()
        self.assertEqual(report["status"], "within_bounds")
        self.assertFalse(report["hardware_qualified"])
        self.assertLess(report["overlap"]["maximum_phase_difference_deg"], 1e-8)
        output = caratterizzazione.read_curve(self.output / "curves/combined.frd")
        np.testing.assert_allclose(
            output.complex_response(), np.exp(-2j * np.pi * output.frequency_hz * 0.0001), atol=1e-9,
        )
        self.assertEqual(output.frequency_hz[0], 60)
        self.assertEqual(output.frequency_hz[-1], 20000)
        downstream_dir = self.root / "caratterizzazione"
        result = self.run_tool(
            ROOT / "tools/caratterizzazione.py", "--manifest", str(self.output / "dataset.json"),
            "--out", str(downstream_dir),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        downstream = json.loads((downstream_dir / "report.json").read_bytes())
        self.assertEqual(downstream["status"], "within_bounds")
        self.assertEqual((self.output / "inputs/near.frd").read_bytes(), (self.root / "near.frd").read_bytes())

    def test_transition_blends_complex_contributions_on_log_frequency(self):
        middle = np.sqrt(250 * 400)
        self.save_curve("near", np.sort(np.r_[self.near, middle]), -5.8, 0.0024)
        self.build()
        output = caratterizzazione.read_curve(self.output / "curves/combined.frd")
        index = np.argmin(np.abs(output.frequency_hz - middle))
        expected = 20 * np.log10((1 + 10 ** (0.2 / 20)) / 2)
        self.assertAlmostEqual(output.magnitude_db[index], expected, places=9)

    def test_almost_coincident_frequencies_roundtrip_without_duplicates(self):
        point = np.nextafter(250.0, 400.0)
        self.save_curve("near", np.sort(np.r_[self.near, point]), -6.0, 0.0024)
        self.build()
        curve = caratterizzazione.read_curve(self.output / "curves/combined.frd")
        self.assertIn(point, curve.frequency_hz)
        self.assertIn(250.0, curve.frequency_hz)
        self.assertTrue(np.all(np.abs(curve.phase_deg) <= 180))

    def test_wrong_delay_or_gain_blocks_downstream_dataset(self):
        for field, value in (("delay_ms", 0), ("gain_db", 0)):
            with self.subTest(field=field):
                original = self.configuration["near_alignment"][field]
                self.configuration["near_alignment"][field] = value
                self.output = self.root / field
                report = self.build()
                self.assertEqual(report["status"], "overlap_mismatch")
                self.assertFalse((self.output / "dataset.json").exists())
                self.assertFalse((self.output / "curves/combined.frd").exists())
                self.configuration["near_alignment"][field] = original

    def test_insufficient_band_or_coherence_blocks_dataset(self):
        self.configuration["gated"]["valid_range_hz"] = [275, 20000]
        self.assertEqual(self.build()["status"], "input_quality_insufficient")
        self.assertFalse((self.output / "dataset.json").exists())
        self.configuration["gated"]["valid_range_hz"] = [200, 20000]
        self.configuration["gated"]["format"] = "osm_frd"
        coherence = np.where((self.far > 255) & (self.far < 392), 0.7, 1)
        self.save_curve("far", self.far, 0.0, 0.0001, coherence)
        self.output = self.root / "coerenza"
        self.assertEqual(self.build()["status"], "input_quality_insufficient")
        self.assertFalse((self.output / "dataset.json").exists())

    def test_phase_opposition_between_samples_blocks_dataset(self):
        start, stop = 250, 260
        self.configuration["transition_hz"] = [start, stop]
        self.configuration["near_alignment"].update(gain_db=0, delay_ms=0)
        near = np.r_[np.geomspace(50, 245, 50), start, stop, 265]
        gated = np.r_[240, start, stop, np.geomspace(265, 24000, 221)]
        for name, grid, end_phase in (("near", near, 175), ("far", gated, -175)):
            phase = np.where(grid < stop, 0, end_phase)
            np.savetxt(self.root / f"{name}.frd", np.column_stack([grid, np.zeros(len(grid)), phase]))
        report = self.build()
        self.assertEqual(report["status"], "overlap_mismatch")
        self.assertAlmostEqual(report["overlap"]["maximum_phase_difference_deg"], 180)
        self.assertAlmostEqual(report["overlap"]["phase_error_frequency_hz"], start + (stop - start) * 180 / 350)
        self.assertFalse((self.output / "dataset.json").exists())

    def test_native_gap_in_overlap_cannot_be_filled_by_other_curve(self):
        keep = (self.near < 275) | (self.near > 365)
        self.save_curve("near", self.near[keep], -6.0, 0.0024)
        self.assertEqual(self.build()["status"], "input_quality_insufficient")
        self.assertFalse((self.output / "dataset.json").exists())

    def test_invalid_input_does_not_create_output(self):
        self.configuration["near"]["path"] = "../near.frd"
        result = self.run_cli()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("percorso", result.stderr)
        self.assertFalse(self.output.exists())
        self.configuration["near"]["path"] = "near.frd"
        np.savetxt(self.root / "near.frd", np.column_stack([self.near, np.zeros(len(self.near))]))
        result = self.run_cli()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("fase", result.stderr)
        self.assertFalse(self.output.exists())

    def campaign(self):
        directions = [
            {"plane": plane, "angle_deg": angle}
            for plane, angle in (("axial", 0), ("horizontal", -10), ("horizontal", 10),
                                 ("vertical", -10), ("vertical", 10))
        ]
        single = self.configuration
        campaign = {
            "schema": "speaker-response-splice-campaign-1",
            "data_kind": single["data_kind"],
            "level_unit": single["level_unit"],
            "target": single["target"],
            "reference_basis": "Fixture di un esemplare con riferimento di livello e tempo comune",
            "required_directions": directions,
            "splices": [],
        }
        for i, direction in enumerate(directions):
            name = f"misura-{i}.json"
            source = dict(single, direction=direction)
            (self.root / name).write_text(json.dumps(source), encoding="utf-8")
            campaign["splices"].append(name)
        self.configuration = campaign

    def change_splice(self, index, **changes):
        path = self.root / self.configuration["splices"][index]
        data = json.loads(path.read_bytes())
        data.update(changes)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_campaign_preserves_off_axis_level_and_reaches_characterization(self):
        self.campaign()
        self.save_curve("vertical-near", self.near, -9.2, 0.0024)
        self.save_curve("vertical-far", self.far, -3.2, 0.0001)
        self.change_splice(4,
                           near={"path": "vertical-near.frd", "format": "frd", "valid_range_hz": [60, 480]},
                           gated={"path": "vertical-far.frd", "format": "frd", "valid_range_hz": [200, 20000]})
        report = self.build()
        self.assertEqual(report["status"], "outside_bounds")
        self.assertEqual(report["missing_directions"], [])
        self.assertEqual(report["rejected_directions"], [])
        self.assertFalse(report["hardware_qualified"])
        self.assertAlmostEqual(report["directions"][-1]["maximum_deviation_db"], 3.2)
        self.assertEqual(self.run_cli("--check").returncode, 0)
        result = self.run_tool(
            ROOT / "tools/caratterizzazione.py", "--manifest", str(self.output / "dataset.json"),
            "--out", str(self.root / "analisi"),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((self.root / "analisi/report.json").read_bytes())
        self.assertEqual(report["status"], "outside_bounds")
        self.assertEqual(report["missing_directions"], [])
        self.assertEqual(len(report["curves"]), 5)
        vertical_plus = [r for r in report["curves"] if r["plane"] == "vertical" and r["angle_deg"] == 10]
        self.assertEqual(len(vertical_plus), 1)
        self.assertAlmostEqual(vertical_plus[0]["maximum_deviation_db"], 3.2)
        source = self.output / "directions/direction-05/inputs/vertical-far.frd"
        self.assertEqual(source.read_bytes(), (self.root / "vertical-far.frd").read_bytes())
        source.write_bytes(b"misura sostituita")
        self.assertEqual(self.run_cli("--check").returncode, 1)

    def test_campaign_reports_missing_and_rejected_directions_without_dataset(self):
        self.campaign()
        missing = self.configuration["required_directions"][-1]
        rejected = self.configuration["required_directions"][0]
        self.configuration["splices"].pop()
        self.change_splice(0, near_alignment={"gain_db": 0, "delay_ms": 0, "basis": "Errore introdotto"})
        report = self.build()
        self.assertEqual(report["status"], "incomplete")
        self.assertEqual(report["missing_directions"], [missing])
        self.assertEqual(report["rejected_directions"], [rejected])
        self.assertEqual(report["directions"][0]["status"], "overlap_mismatch")
        self.assertIsNone(report["directions"][0]["maximum_deviation_db"])
        self.assertFalse((self.output / "dataset.json").exists())

    def test_campaign_rejects_duplicate_directions_and_incompatible_references(self):
        cases = (
            {"direction": {"plane": "axial", "angle_deg": 0}},
            {"level_unit": "dB_SPL"},
            {"data_kind": "measured"},
            {"target": dict(self.configuration["target"], reference_db=-3.2)},
        )
        for changes in cases:
            with self.subTest(changes=changes):
                single = self.configuration
                self.campaign()
                self.change_splice(4, **changes)
                result = self.run_cli()
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn(self.configuration["splices"][4], result.stderr)
                self.assertFalse(self.output.exists())
                self.configuration = single

    def test_check_detects_tampering_and_generation_preserves_existing_files(self):
        self.build()
        self.assertEqual(self.run_cli("--check").returncode, 0)
        path = self.output / "curves/combined.frd"
        path.write_text("modifica umana\n", encoding="utf-8")
        self.assertEqual(self.run_cli("--check").returncode, 1)
        self.assertEqual(self.run_cli().returncode, 2)
        self.assertEqual(path.read_text(encoding="utf-8"), "modifica umana\n")


if __name__ == "__main__":
    unittest.main()
