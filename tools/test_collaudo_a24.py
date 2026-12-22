"""Prove della consegna di collaudo con risposte sintetiche controllate."""

import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools/collaudo_a24.py"
NEARFIELD = ROOT / "tools/campo_vicino.py"
SPLICE = ROOT / "tools/raccordo_acustico.py"
DIRECTIONS = [
    {"plane": plane, "angle_deg": angle}
    for plane, angle in (("axial", 0), ("horizontal", -10), ("horizontal", 10),
                         ("vertical", -10), ("vertical", 10))
]


class CollaudoA24Tests(unittest.TestCase):
    def setUp(self):
        space = tempfile.TemporaryDirectory(prefix="collaudo-a24-")
        self.addCleanup(space.cleanup)
        self.work = Path(space.name)
        self.inputs = self.work / "misure"
        self.inputs.mkdir()
        self.manifest = self.inputs / "collaudo.json"
        self.output = self.work / "collaudo.zip"
        self.room_grid = np.r_[55, np.geomspace(60, 500, 101), 520]
        self.target = {
            "minimum_hz": 60, "maximum_hz": 20000, "reference_db": 0, "tolerance_db": 2,
            "max_gap_octaves": 0.1, "minimum_coherence": 0.9,
        }
        self.configuration = {
            "schema": "a24-acoustic-check-1",
            "data_kind": "synthetic",
            "profile": {"id": "test-profile", "path": "profilo.json"},
            "direct": {side: f"{side}/dataset.json" for side in ("left", "right")},
            "room": {
                "target_curve": "bersaglio.frd", "level_unit": "dB_relative",
                "reference_basis": "Riferimento comune della fixture",
                "minimum_hz": 60, "maximum_hz": 500, "bass_maximum_hz": 200,
                "tolerance_db": 2, "repeatability_db": 0.5,
                "max_gap_octaves": 0.1, "minimum_coherence": 0.9,
                "positions_m": {"center": [0, 0, 0], "near-left": [-0.1, 0, 0],
                                "near-right": [0.1, 0, 0]},
                "sweeps": {},
            },
            "evidence": ["sessione.txt"],
        }
        (self.inputs / "profilo.json").write_bytes(b'{"profile": "test-profile"}\n')
        (self.inputs / "sessione.txt").write_bytes(b"synthetic measurement notes\n")
        self.curve("bersaglio.frd", self.room_grid, self.room_level(self.room_grid))
        full = np.r_[55, np.geomspace(60, 20000, 221), 21000]
        for side in ("left", "right"):
            (self.inputs / side).mkdir()
            curves = []
            for i, direction in enumerate(DIRECTIONS):
                name = f"direction-{i}.frd"
                self.curve(f"{side}/{name}", full, 0, phase=0)
                curves.append(dict(direction, id=f"d{i}", path=name, valid_range_hz=[60, 20000]))
            self.write_json(f"{side}/dataset.json", {
                "schema": "speaker-response-dataset-1", "data_kind": "synthetic", "level_unit": "dB_relative",
                "target": self.target, "curves": curves, "required_directions": DIRECTIONS,
            })
            positions = self.configuration["room"]["sweeps"].setdefault(side, {})
            for position, offset in (("center", 0), ("near-left", -4), ("near-right", 3)):
                positions[position] = []
                for take in range(2):
                    name = f"{side}/{position}-{take}.frd"
                    levels = self.room_level(self.room_grid) + offset + take * 0.2
                    self.curve(name, self.room_grid, levels)
                    positions[position].append({"path": name, "format": "frd", "valid_range_hz": [60, 500]})

    def write_json(self, name, data):
        (self.inputs / name).write_text(json.dumps(data), encoding="utf-8")

    def curve(self, name, grid, level, *, phase=None, coherence=None):
        columns = [grid, np.broadcast_to(level, grid.shape)]
        if phase is not None:
            columns.append(np.broadcast_to(phase, grid.shape))
        if coherence is not None:
            columns.append(np.broadcast_to(coherence, grid.shape))
        np.savetxt(self.inputs / name, np.column_stack(columns), fmt="%.17g")

    def room_level(self, grid):
        return -3.0 * np.log2(grid / 60)

    def run_tool(self, script, *args):
        return subprocess.run(
            [sys.executable, "-B", str(script), *map(str, args)], capture_output=True,
            encoding="utf-8", timeout=40, env=dict(os.environ, PYTHONIOENCODING="utf-8"),
        )

    def run_cli(self, *args):
        self.write_json(self.manifest.name, self.configuration)
        return self.run_tool(CLI, "--manifest", self.manifest, "--out", self.output, *args)

    def build(self):
        run = self.run_cli()
        self.assertEqual(run.returncode, 0, run.stderr)
        with zipfile.ZipFile(self.output) as archive:
            report = json.loads(archive.read("report.json"))
            self.assertFalse(report["hardware_qualified"])
            self.assertEqual(json.loads(run.stdout)["data_status"], report["status"])
            return report

    def test_complete_portable_bundle_distinguishes_spatial_variation_from_repeats(self):
        report = self.build()
        self.assertEqual(report["status"], "within_bounds")
        self.assertEqual(report["direct_reference"], {"level_unit": "dB_relative", "reference_db": 0.0})
        self.assertEqual(report["room"]["status"], "within_bounds")
        self.assertAlmostEqual(report["room"]["channels"]["left"]["bass_spatial_spread"]["db"], 7)
        center = report["room"]["channels"]["left"]["positions"]["center"]
        self.assertAlmostEqual(center["bass_repeatability"]["db"], 0.2)
        self.assertAlmostEqual(center["maximum_target_error"]["db"], 0.2)
        self.assertEqual(self.run_cli("--check").returncode, 0)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual(archive.read("inputs/sessione.txt"), b"synthetic measurement notes\n")
            self.assertEqual(archive.read("inputs/profilo.json"), b'{"profile": "test-profile"}\n')
            self.assertIn(b"7.00 dB", archive.read("report.md"))
            self.assertIn(b"0.00 dB_relative", archive.read("report.md"))
        self.inputs.rename(self.work / "originali-spostati")
        verified = self.run_tool(CLI, "--verify", self.output)
        self.assertEqual(verified.returncode, 0, verified.stderr)
        self.assertEqual(json.loads(verified.stdout)["data_status"], "within_bounds")
        repeated = self.run_tool(CLI, "--replay", self.output)
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual(json.loads(repeated.stdout)["data_status"], "within_bounds")

    def test_low_frequency_repeatability_uses_breakpoints_from_every_acquisition(self):
        knot = 117.0
        grid = np.sort(np.r_[self.room_grid, knot])
        levels = self.room_level(grid) + np.where(grid == knot, 0.8, 0)
        self.curve("left/near-left-1.frd", grid, levels - 4)
        report = self.build()
        self.assertEqual(report["status"], "outside_bounds")
        room = report["room"]["channels"]["left"]
        point = room["positions"]["near-left"]
        self.assertAlmostEqual(point["bass_repeatability"]["db"], 0.8)
        self.assertAlmostEqual(point["bass_repeatability"]["frequency_hz"], knot)
        self.assertEqual(point["status"], "repeatability_exceeded")

    def test_target_uses_the_central_response_without_normalizing_away_the_error(self):
        self.curve("right/center-0.frd", self.room_grid, self.room_level(self.room_grid) - 2.5)
        self.curve("right/center-1.frd", self.room_grid, self.room_level(self.room_grid) - 2.5)
        report = self.build()
        self.assertEqual(report["status"], "outside_bounds")
        center = report["room"]["channels"]["right"]["positions"]["center"]
        self.assertAlmostEqual(center["maximum_target_error"]["db"], 2.5)
        self.assertAlmostEqual(center["maximum_target_error"]["signed_db"], -2.5)
        self.assertEqual(center["status"], "outside_target")

    def test_missing_direct_angle_and_sweep_remain_incomplete(self):
        data = json.loads((self.inputs / "left/dataset.json").read_bytes())
        data["required_directions"].pop()
        data["curves"].pop()
        self.write_json("left/dataset.json", data)
        self.configuration["room"]["sweeps"]["right"]["near-right"].pop()
        report = self.build()
        self.assertEqual(report["status"], "incomplete")
        self.assertEqual(report["direct"]["left"]["missing_directions"], [DIRECTIONS[-1]])
        self.assertEqual(report["room"]["channels"]["right"]["positions"]["near-right"]["status"],
                         "missing_repeats")

    def test_room_coherence_and_native_coverage_cannot_be_filled_from_another_sweep(self):
        self.curve("left/center-0.frd", self.room_grid, self.room_level(self.room_grid),
                   phase=0, coherence=0.6)
        self.configuration["room"]["sweeps"]["left"]["center"][0]["format"] = "osm_frd"
        grid = self.room_grid[(self.room_grid < 132) | (self.room_grid > 160)]
        self.curve("left/center-1.frd", grid, self.room_level(grid))
        report = self.build()
        center = report["room"]["channels"]["left"]["positions"]["center"]
        self.assertEqual(report["status"], "incomplete")
        self.assertEqual([s["quality"]["status"] for s in center["sweeps"]],
                         ["low_coherence", "insufficient_coverage"])
        self.assertIsNone(center["bass_repeatability"])

    def test_outside_direct_result_is_preserved_when_room_passes(self):
        direction = self.inputs / "right/direction-4.frd"
        grid = np.loadtxt(direction)[:, 0]
        self.curve("right/direction-4.frd", grid, -3.2, phase=0)
        report = self.build()
        self.assertEqual(report["status"], "outside_bounds")
        self.assertEqual(report["direct"]["right"]["status"], "outside_bounds")
        self.assertEqual(report["room"]["status"], "within_bounds")

    def test_diffuser_criterion_cannot_be_replaced_with_a_convenient_sub_band(self):
        data = json.loads((self.inputs / "left/dataset.json").read_bytes())
        data["target"]["minimum_hz"] = 100
        self.write_json("left/dataset.json", data)
        run = self.run_cli()
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("60-20000 Hz", run.stderr)
        self.assertFalse(self.output.exists())

    def test_le_due_casse_non_possono_avere_riferimenti_di_livello_indipendenti(self):
        data = json.loads((self.inputs / "right/dataset.json").read_bytes())
        data["target"]["reference_db"] = 6
        for curve in data["curves"]:
            name = f"right/{curve['path']}"
            grid = np.loadtxt(self.inputs / name)[:, 0]
            self.curve(name, grid, 6, phase=0)
        self.write_json("right/dataset.json", data)

        run = self.run_cli()
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("riferimento di livello comune", run.stderr)
        self.assertFalse(self.output.exists())

    def test_le_due_casse_devono_usare_la_stessa_unita(self):
        data = json.loads((self.inputs / "right/dataset.json").read_bytes())
        data["level_unit"] = "dB_SPL"
        self.write_json("right/dataset.json", data)

        run = self.run_cli()
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("riferimento di livello comune", run.stderr)
        self.assertFalse(self.output.exists())

    def test_verifica_controlla_i_riferimenti_dei_rapporti_archiviati(self):
        self.build()
        name = "direct/right/report.json"
        with zipfile.ZipFile(self.output) as archive:
            files = {path: archive.read(path) for path in archive.namelist()}
        summary = json.loads(files["report.json"])
        del summary["direct_reference"]  # Formato dei rapporti precedenti.
        files["report.json"] = json.dumps(summary).encode()
        manifest = json.loads(files["manifest.json"])
        manifest["files"]["report.json"] = hashlib.sha256(files["report.json"]).hexdigest()
        direct = json.loads(files[name])
        for value, exit_code in ((0, 0), (6, 2)):
            with self.subTest(reference_db=value):
                direct["target"]["reference_db"] = value
                files[name] = json.dumps(direct).encode()
                manifest["files"][name] = hashlib.sha256(files[name]).hexdigest()
                files["manifest.json"] = json.dumps(manifest).encode()
                with zipfile.ZipFile(self.output, "w") as archive:
                    for path, data in files.items():
                        archive.writestr(path, data)

                run = self.run_tool(CLI, "--verify", self.output)
                self.assertEqual(run.returncode, exit_code, run.stderr)
                if exit_code:
                    self.assertIn("riferimento di livello comune", run.stderr)

    def test_replay_rejects_an_unsafe_member_before_writing_any_input(self):
        self.build()
        with zipfile.ZipFile(self.output, "a") as archive:
            archive.writestr("inputs/../unexpected.frd", b"unsafe member")
        run = self.run_tool(CLI, "--replay", self.output)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("Percorso", run.stderr)
        self.assertFalse((self.work / "unexpected.frd").exists())

    def test_repeated_file_and_conflicting_provenance_are_rejected(self):
        repeats = self.configuration["room"]["sweeps"]["left"]["center"]
        previous = repeats[1]
        repeats[1] = repeats[0]
        run = self.run_cli()
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("ripetuta", run.stderr)
        self.assertFalse(self.output.exists())
        repeats[1] = previous
        self.configuration["data_kind"] = "measured"
        run = self.run_cli()
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("provenienza", run.stderr)
        self.assertFalse(self.output.exists())

    def test_byte_tampering_is_rejected_and_archive_is_never_overwritten(self):
        self.build()
        original = self.output.read_bytes()
        self.assertNotEqual(self.run_cli().returncode, 0)
        self.assertEqual(self.output.read_bytes(), original)
        with zipfile.ZipFile(io.BytesIO(original)) as archive:
            files = {name: archive.read(name) for name in archive.namelist()}
        files["inputs/sessione.txt"] = b"changed\n"
        with zipfile.ZipFile(self.output, "w") as archive:
            for name, blob in files.items():
                archive.writestr(name, blob)
        result = self.run_tool(CLI, "--verify", self.output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("sessione.txt", result.stderr)
        self.assertNotEqual(self.run_cli("--check").returncode, 0)

    def test_consumes_the_real_splice_campaign_dataset(self):
        declarations = []
        near = np.geomspace(55, 601, 93)
        far = np.geomspace(180, 21000, 221)
        self.curve("left/near.frd", near, -6.0, phase=0)
        self.curve("left/far.frd", far, 0.0, phase=0)
        for i, direction in enumerate(DIRECTIONS):
            name = f"splice-{i}.json"
            self.write_json(f"left/{name}", {
                "schema": "speaker-response-splice-1",
                "data_kind": "synthetic", "level_unit": "dB_relative",
                "direction": direction, "target": self.target,
                "transition_hz": [250, 400],
                "near_alignment": {"gain_db": 6, "delay_ms": 0, "basis": "Fixture"},
                "agreement": {"maximum_level_difference_db": 0.3, "maximum_phase_difference_deg": 10},
                "near": {"path": "near.frd", "format": "frd", "valid_range_hz": [60, 480]},
                "gated": {"path": "far.frd", "format": "frd", "valid_range_hz": [200, 20000]},
            })
            declarations.append(name)
        self.write_json("left/campagna.json", {
            "schema": "speaker-response-splice-campaign-1",
            "data_kind": "synthetic", "level_unit": "dB_relative", "target": self.target,
            "reference_basis": "Fixture", "required_directions": DIRECTIONS, "splices": declarations,
        })
        dataset = self.inputs / "left/raccordo"
        stitched = self.run_tool(
            SPLICE, "--manifest", self.inputs / "left/campagna.json",
            "--out", dataset,
        )
        self.assertEqual(stitched.returncode, 0, stitched.stderr)
        self.configuration["direct"]["left"] = "left/raccordo/dataset.json"
        self.assertEqual(self.build()["status"], "within_bounds")
        nested_curve = "left/raccordo/directions/direction-05/curves/combined.frd"
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual(archive.read("inputs/" + nested_curve), (self.inputs / nested_curve).read_bytes())
        self.inputs.rename(self.work / "originali-spostati")
        repeated = self.run_tool(CLI, "--replay", self.output)
        self.assertEqual(repeated.returncode, 0, repeated.stderr)

    def build_direct_chain(self, side, level_db, phase_deg):
        source = self.inputs / side / "near-input"
        source.mkdir()
        declaration = json.loads((ROOT / "data/campo-vicino-demo/manifest.json").read_bytes())
        declaration["analysis_band_hz"] = [60, 480]
        declaration["max_gap_octaves"] = 0.1
        near_grid = np.geomspace(60, 480, 93)
        # Le pressioni relative sono 1/2 e 1 prima del peso 1/2 del condotto.
        self.curve(f"{side}/near-input/woofer.frd", near_grid, level_db - 6 - 20*np.log10(2), phase=phase_deg)
        self.curve(f"{side}/near-input/port.frd", near_grid, level_db - 6, phase=phase_deg)
        self.write_json(f"{side}/near-input/manifest.json", declaration)
        near_bundle = self.inputs / side / "near"
        run = self.run_tool(NEARFIELD, "--manifest", source / "manifest.json", "--out", near_bundle)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertTrue(json.loads(run.stdout)["exports_for_splice"])
        near_export = np.loadtxt(near_bundle / "near-equivalent.frd")
        np.testing.assert_allclose(near_export[:, 1], level_db - 6, atol=1e-10)
        np.testing.assert_allclose(near_export[:, 2], phase_deg, atol=1e-10)
        evidence = [f"{side}/near/{name}" for name in (
            "manifest.json", "report.json", "sum.csv", "near-equivalent.frd",
            "inputs/manifest.json", "inputs/woofer.frd", "inputs/port.frd",
        )]
        far_grid = np.geomspace(200, 20000, 221)
        splices = []
        for i, direction in enumerate(DIRECTIONS):
            name, far = f"splice-{i}.json", f"far-{i}.frd"
            self.curve(f"{side}/{far}", far_grid, level_db, phase=phase_deg)
            self.write_json(f"{side}/{name}", {
                "schema": "speaker-response-splice-1",
                "data_kind": "synthetic", "level_unit": "dB_relative",
                "direction": direction, "target": self.target,
                "transition_hz": [250, 400],
                "near_alignment": {"gain_db": 6, "delay_ms": 0, "basis": "Guadagno noto della fixture"},
                "agreement": {"maximum_level_difference_db": 0.3, "maximum_phase_difference_deg": 10},
                "near": {"path": "near/near-equivalent.frd", "format": "frd", "valid_range_hz": [60, 480]},
                "gated": {"path": far, "format": "frd", "valid_range_hz": [200, 20000]},
            })
            splices.append(name)
            evidence.extend((f"{side}/{name}", f"{side}/{far}"))
        campaign = f"{side}/campagna.json"
        self.write_json(campaign, {
            "schema": "speaker-response-splice-campaign-1",
            "data_kind": "synthetic", "level_unit": "dB_relative", "target": self.target,
            "reference_basis": "Riferimento comune della fixture", "required_directions": DIRECTIONS,
            "splices": splices,
        })
        dataset = self.inputs / side / "raccordo"
        run = self.run_tool(SPLICE, "--manifest", self.inputs / campaign, "--out", dataset)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads((dataset / "report.json").read_bytes())["status"], "within_bounds")
        self.configuration["direct"][side] = f"{side}/raccordo/dataset.json"
        self.configuration["evidence"].extend((*evidence, campaign))

    def test_recovers_both_complete_measurement_chains_from_the_a24_archive(self):
        channels = {"left": (0, 0), "right": (1, 20)}
        for side, (level, phase) in channels.items():
            self.build_direct_chain(side, level, phase)
        report = self.build()
        self.assertEqual(report["status"], "within_bounds")
        self.assertEqual(report["data_kind"], "synthetic")
        self.assertEqual(report["direct_reference"], {"level_unit": "dB_relative", "reference_db": 0.0})
        original_zip = self.output.read_bytes()
        self.inputs.rename(self.work / "originali-spostati")
        self.assertFalse(self.inputs.exists())
        repeated = self.run_tool(CLI, "--replay", self.output)
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        recovered = self.work / "recupero"
        with zipfile.ZipFile(self.output) as archive:
            for name in self.configuration["evidence"]:
                # I nomi sono dichiarati dalla fixture, mai ricavati dai percorsi dello ZIP.
                destination = recovered / name
                destination.parent.mkdir(exist_ok=True, parents=True)
                destination.write_bytes(archive.read("inputs/" + name))
            for side, (level, phase) in channels.items():
                with self.subTest(side=side):
                    near = self.run_tool(NEARFIELD, "--replay", recovered / side / "near")
                    self.assertEqual(near.returncode, 0, near.stderr)
                    self.assertTrue(json.loads(near.stdout)["replayed"])
                    dataset = recovered / side / "raccordo"
                    run = self.run_tool(SPLICE, "--manifest", recovered / side / "campagna.json", "--out", dataset)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    base = f"inputs/{side}/raccordo/"
                    self.assertEqual((dataset / "dataset.json").read_bytes(), archive.read(base + "dataset.json"))
                    manifest = json.loads((dataset / "dataset.json").read_bytes())
                    self.assertEqual(len(manifest["curves"]), 5)
                    for direction, row in zip(DIRECTIONS, manifest["curves"], strict=True):
                        self.assertEqual({key: row[key] for key in direction}, direction)
                        blob = (dataset / row["path"]).read_bytes()
                        self.assertEqual(blob, archive.read(base + row["path"]))
                        curve = np.loadtxt(io.BytesIO(blob))
                        np.testing.assert_allclose(curve[[0, -1], 0], [60, 20000])
                        np.testing.assert_allclose(curve[:, 1], level, atol=1e-10)
                        np.testing.assert_allclose(curve[:, 2], phase, atol=1e-10)
        self.assertEqual(self.output.read_bytes(), original_zip)


if __name__ == "__main__":
    unittest.main()
