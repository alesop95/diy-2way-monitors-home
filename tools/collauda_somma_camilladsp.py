#!/usr/bin/env python3
"""Traduce il crossover SOS in un profilo CamillaDSP su file e ne misura la risposta."""

import argparse
import json
import math
from pathlib import Path, PurePosixPath
import subprocess
import tempfile

import numpy as np

import caratterizzazione as misure
import somma_acustica as somma


BRANCHES = ("woofer", "tweeter")
FRAMES = 8192
IMPULSE_I16 = 8192
IMPULSE = IMPULSE_I16 / 32768
ELECTRICAL_LIMIT = 1e-5
ACOUSTIC_LIMIT = 1e-5
LEAKAGE_LIMIT = 1e-9


def build_profile(rate, branches):
    if rate not in (44100, 48000):
        raise ValueError("Campionamento del banco ammesso: 44,1 o 48 kHz")
    mapping = []
    filters = {}
    pipeline = [{"type": "Mixer", "name": "stereo_quattro_vie"}]
    for index, name in enumerate(BRANCHES):
        settings = branches[name]
        # La stessa validazione di stabilità usata nella somma.
        somma.sos_response([1000], rate, settings["sos"])
        delay = float(settings["delay_ms"]) * rate / 1000
        samples = round(delay)
        if not math.isclose(delay, samples, abs_tol=1e-8, rel_tol=0) or not 0 <= samples < FRAMES // 2:
            raise ValueError("Il banco richiede ritardi interi in campioni e dentro la finestra")
        for side in range(2):
            mapping.append({
                "dest": side * 2 + index, "sources": [
                    {"channel": side, "gain": float(settings["gain_db"]),
                     "inverted": float(settings["polarity"]) == -1},
                ],
            })
        names = []
        for number, section in enumerate(settings["sos"]):
            b0, b1, b2, a0, a1, a2 = map(float, section)
            label = f"{name}_{number}"
            filters[label] = {"type": "Biquad", "parameters": {
                "type": "Free", "b0": b0 / a0, "b1": b1 / a0, "b2": b2 / a0,
                "a1": a1 / a0, "a2": a2 / a0,
            }}
            names.append(label)
        if samples:
            label = f"{name}_ritardo"
            filters[label] = {"type": "Delay", "parameters": {
                "delay": samples, "unit": "samples", "subsample": False,
            }}
            names.append(label)
        if names:
            pipeline.append({"type": "Filter", "channels": [index, index + 2], "names": names})
    return {
        "title": "LABORATORIO SU FILE - confronto crossover SOS",
        "devices": {
            "samplerate": int(rate), "chunksize": 256,
            "capture": {"type": "RawFile", "channels": 2, "format": "S16_LE", "filename": "input.pcm"},
            "playback": {"type": "File", "channels": 4, "format": "F32_LE", "filename": "output.pcm"},
        },
        "mixers": {"stereo_quattro_vie": {"channels": {"in": 2, "out": 4}, "mapping": mapping}},
        "filters": filters, "pipeline": pipeline,
    }


def response_at(impulses, frequencies, rate):
    time = np.arange(len(impulses)) / rate
    result = []
    for start in range(0, len(frequencies), 64):
        frequency = frequencies[start:start + 64, None]
        result.append(np.exp(-2j * np.pi * frequency * time) @ impulses)
    return np.concatenate(result)


def measure_side(pcm, side, curves, branches, rate):
    if (pcm.shape != (FRAMES, 4) or not np.all(np.isfinite(pcm))
            or np.max(np.abs(pcm)) >= 1):
        raise ValueError("PCM del motore incompleto, non finito o a fondo scala")
    other = (1 - side) * 2
    leakage = float(np.max(np.abs(pcm[:, other:other + 2])))
    active = pcm[:, side * 2:side * 2 + 2]
    frequencies = curves["woofer"].frequency_hz
    actual = response_at(active / IMPULSE, frequencies, rate)
    ideal = misure.Curve(frequencies, np.zeros(len(frequencies)), np.zeros(len(frequencies)))
    electrical = somma.sum_branches(ideal, ideal, rate, branches["woofer"], branches["tweeter"])
    electrical_error = {name: float(np.max(np.abs(actual[:, index] - electrical[name])))
                        for index, name in enumerate(BRANCHES)}
    acoustic = somma.sum_branches(curves["woofer"], curves["tweeter"], rate,
                                 branches["woofer"], branches["tweeter"])
    reconstructed = sum(actual[:, index] * curves[name].complex_response()
                        for index, name in enumerate(BRANCHES))
    acoustic_scale = np.abs(acoustic["woofer"]) + np.abs(acoustic["tweeter"])
    error = np.abs(reconstructed - acoustic["sum"])
    relative_error = float(np.max(error / np.maximum(acoustic_scale, np.finfo(float).tiny)))
    return {
        "opposite_side_peak": leakage, "electrical_maximum_error": electrical_error,
        "acoustic_sum_maximum_normalized_error": relative_error,
        "within_tolerance": (leakage <= LEAKAGE_LIMIT and max(electrical_error.values()) <= ELECTRICAL_LIMIT
                             and relative_error <= ACOUSTIC_LIMIT),
    }


def run_command(command, directory):
    result = subprocess.run(command, cwd=directory, capture_output=True, text=True, timeout=30)
    if result.returncode:
        raise ValueError((result.stderr + result.stdout).strip()[-1500:])
    return result.stdout.strip()


def run_case(manifest, binary, work):
    source, files = somma.analyse_manifest(manifest)
    if source["status"] == "input_quality_insufficient":
        raise ValueError("Banda o coerenza insufficienti per il confronto")
    data = json.loads(files["inputs/" + manifest.resolve().name].decode("utf-8-sig"))
    curves = {name: misure._parse_curve(files["inputs/" + PurePosixPath(row["path"]).as_posix()], row["format"])
              for name, row in data["branches"].items()}
    rate = source["samplerate_hz"]
    profile = misure.json_bytes(build_profile(rate, source["filters"]))
    sides = {}
    with tempfile.TemporaryDirectory(prefix="somma-camilladsp-", dir=work) as temporary:
        directory = Path(temporary).resolve()
        (directory / "profilo.json").write_bytes(profile)
        for side, label in enumerate(("left", "right")):
            impulse = np.zeros((FRAMES, 2), dtype="<i2")
            impulse[0, side] = IMPULSE_I16
            impulse.tofile(directory / "input.pcm")
            if side == 0:
                run_command([str(binary), "--check", "profilo.json"], directory)
            run_command([str(binary), "--gain=0", "profilo.json"], directory)
            output = directory / "output.pcm"
            pcm = np.fromfile(output, dtype="<f4").reshape(-1, 4)
            output.unlink()
            sides[label] = measure_side(pcm, side, curves, source["filters"], rate)
    return {
        "manifest": manifest.name, "input_sha256": source["input_sha256"],
        "profile_sha256": misure.sha(profile), "samplerate_hz": int(rate),
        "frequencies": len(curves["woofer"].frequency_hz), "analytical_status": source["status"],
        "sides": sides, "within_tolerance": all(result["within_tolerance"] for result in sides.values()),
    }, profile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, action="append", required=True)
    parser.add_argument("--work-dir", type=Path, default=Path("build"))
    parser.add_argument("--config-out", type=Path, help="Salva il profilo verificato se il manifesto è uno solo")
    args = parser.parse_args()
    if args.config_out is not None and len(args.manifest) != 1:
        parser.error("--config-out richiede un solo manifesto")
    try:
        binary = args.bin.resolve(strict=True)
        work = args.work_dir.resolve(strict=True)
        version = run_command([str(binary), "--version"], work)
        if version.split()[:2] != ["CamillaDSP", "4.1.3"]:
            raise ValueError(f"CamillaDSP 4.1.3 richiesto, rilevato {version}")
        cases = []
        for manifest in args.manifest:
            result, profile = run_case(manifest, binary, work)
            cases.append(result)
        passed = all(case["within_tolerance"] for case in cases)
        if passed and args.config_out is not None:
            with args.config_out.open("xb") as target:
                target.write(profile)
        report = {
            "engine": version, "binary_sha256": misure.sha(binary.read_bytes()),
            "code_sha256": misure.sha(Path(__file__).read_bytes()), "hardware_qualified": False,
            "electrical_limit": ELECTRICAL_LIMIT, "acoustic_limit": ACOUSTIC_LIMIT, "leakage_limit": LEAKAGE_LIMIT,
            "cases": cases, "passed": passed,
        }
        print(json.dumps(report, indent=2, allow_nan=False))
        return 0 if passed else 1
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(2, f"Banco CamillaDSP: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
