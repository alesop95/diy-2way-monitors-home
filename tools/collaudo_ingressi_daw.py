#!/usr/bin/env python3
"""Genera e riconosce i segnali di riferimento per i cinque ingressi DAW."""

import argparse
import hashlib
import io
import json
import math
from pathlib import Path
import wave
import zipfile

import numpy as np


TRACKS = ("batteria-l", "batteria-r", "chitarra-di", "basso-di", "voce")
RATES = (44100, 48000)
SLOTS_MS = tuple(125 + 145 * i for i in range(len(TRACKS)))
SEARCH_MS = 35
MIN_CORRELATION = 0.98
MAX_LEAKAGE_RATIO = 0.01
FULL_SCALE = 1 << 23
MASTER_RATE = 48000
MASTER_ERROR_LIMIT = 2 / FULL_SCALE
PAN_CENTER = 10 ** (-3 / 20)
CENTER_ROUTE = (PAN_CENTER, PAN_CENTER)
MASTER_GAIN = np.array(((1., 0.), (0., 1.), CENTER_ROUTE, CENTER_ROUTE, CENTER_ROUTE))


def marker(rate):
    length = round(rate * 0.036)
    time = np.arange(length) / rate
    phase = 2 * np.pi * (400 * time + 1600 * time**2 / time[-1])
    pulse = np.hanning(length) * np.sin(phase)
    pulse *= 10**(-18 / 20) / np.max(np.abs(pulse))
    return np.rint(pulse * FULL_SCALE) / FULL_SCALE


def wav24(signal, rate):
    values = np.rint(signal * FULL_SCALE).astype("<i4")
    pcm = values.view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    stream = io.BytesIO()
    with wave.open(stream, "wb") as target:
        target.setparams((1, 3, rate, 0, "NONE", "not compressed"))
        target.writeframes(pcm)
    return stream.getvalue()


def read_wav(raw):
    with wave.open(io.BytesIO(raw), "rb") as source:
        rate, width = source.getframerate(), source.getsampwidth()
        if (rate not in RATES or source.getnchannels() != 1
                or width not in (2, 3, 4) or source.getnframes() != rate):
            raise ValueError("Atteso WAV PCM mono di un secondo a 44,1 o 48 kHz, 16, 24 o 32 bit")
        pcm = source.readframes(rate)
    if len(pcm) != rate * width:
        raise ValueError("PCM WAV troncato")
    full_scale = 1 << (width * 8 - 1)
    values = decode_pcm(pcm, width)
    saturated = int(np.count_nonzero((values == -full_scale) | (values == full_scale - 1)))
    return rate, values / full_scale, saturated


def decode_pcm(pcm, width):
    if width == 3:
        fields = np.frombuffer(pcm, np.uint8).reshape(-1, 3).astype(np.int32)
        values = fields[:, 0] | (fields[:, 1] << 8) | (fields[:, 2] << 16)
        return (values ^ FULL_SCALE) - FULL_SCALE
    return np.frombuffer(pcm, dtype=f"<i{width}")


def check_stereo_master(raw):
    try:
        with wave.open(io.BytesIO(raw), "rb") as source:
            if (source.getframerate(), source.getnchannels(),
                    source.getsampwidth(), source.getnframes()) != (MASTER_RATE, 2, 3, MASTER_RATE):
                raise ValueError("Atteso master stereo PCM24 a 48 kHz di 48000 frame")
            pcm = source.readframes(MASTER_RATE)
    except (EOFError, wave.Error) as error:
        raise ValueError("Intestazione WAV del master illeggibile") from error
    if len(pcm) != MASTER_RATE * 2 * 3:
        raise ValueError("Master WAV troncato")
    values = decode_pcm(pcm, 3)
    samples = values.reshape(-1, 2) / FULL_SCALE
    files = reference_files(MASTER_RATE)
    sources = np.column_stack([read_wav(files[f"{track}.wav"])[1] for track in TRACKS])
    residual = samples - sources @ MASTER_GAIN
    absolute_error = np.abs(residual)
    max_error = float(np.max(absolute_error))
    error_by_channel = {}
    for channel, errors in zip(("left", "right"), absolute_error.T):
        peak_frame = int(np.argmax(errors))
        peak = float(errors[peak_frame])
        error_by_channel[channel] = {
            "peak": peak,
            "peak_pcm_steps": peak * FULL_SCALE,
            "peak_frame_index": peak_frame if peak else None,
            "peak_to_limit_ratio": peak / MASTER_ERROR_LIMIT,
            "samples_above_limit": int(np.count_nonzero(errors > MASTER_ERROR_LIMIT)),
        }
    gains = (sources.T @ samples) / np.sum(sources ** 2, axis=0).reshape(-1, 1)
    return {
        "samplerate_hz": MASTER_RATE, "frames": MASTER_RATE, "bitdepth": 24,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "gains": dict(zip(TRACKS, gains.tolist())), "expected_gains": dict(zip(TRACKS, MASTER_GAIN.tolist())),
        "max_peak_error": max_error, "peak_error_to_limit_ratio": max_error / MASTER_ERROR_LIMIT,
        "error_by_channel": error_by_channel,
        "rms_error_by_channel": np.sqrt(np.mean(residual ** 2, axis=0)).tolist(),
        "peak_by_channel": np.max(np.abs(samples), axis=0).tolist(),
        "peak_error_limit": MASTER_ERROR_LIMIT, "passed": max_error <= MASTER_ERROR_LIMIT,
    }


def reference_files(rate):
    pulse = marker(rate)
    files = {}
    for name, milliseconds in zip(TRACKS, SLOTS_MS):
        track = np.zeros(rate)
        start = round(rate * milliseconds / 1000)
        track[start:start + len(pulse)] = pulse
        files[f"{name}.wav"] = wav24(track, rate)
    protocol = {
        "samplerate_hz": rate, "frames": rate, "bitdepth": 24, "peak_dbfs": -18,
        "marker_start_ms": dict(zip(TRACKS, SLOTS_MS)), "search_margin_ms": SEARCH_MS,
        "sha256": {name: hashlib.sha256(raw).hexdigest() for name, raw in files.items()},
    }
    files["protocollo.json"] = (json.dumps(protocol, indent=2) + "\n").encode()
    return files


def locate_pulse(samples, pulse, nominal, margin):
    region = samples[nominal - margin:nominal + margin + len(pulse)]
    projection = np.correlate(region, pulse, "valid")
    index = int(np.argmax(np.abs(projection)))
    received = region[index:index + len(pulse)]
    pulse_energy = float(pulse @ pulse)
    gain = float(projection[index] / pulse_energy)
    denominator = math.sqrt(float(received @ received) * pulse_energy)
    similarity = abs(float(projection[index])) / denominator if denominator else 0.
    return {"offset_samples": index - margin, "gain": gain, "correlation": similarity}


def check_tracks(files, max_skew):
    recordings = {name: read_wav(files[f"{name}.wav"]) for name in TRACKS}
    rates = {rate for rate, _, _ in recordings.values()}
    if len(rates) != 1:
        raise ValueError("Le cinque tracce devono usare lo stesso campionamento")
    rate = rates.pop()
    pulse = marker(rate)
    margin = round(rate * SEARCH_MS / 1000)
    tracks = {}
    for name, (_, samples, saturated) in recordings.items():
        candidates = {label: locate_pulse(samples, pulse, round(rate * ms / 1000), margin)
                      for label, ms in zip(TRACKS, SLOTS_MS)}
        strongest = max(candidates, key=lambda label: abs(candidates[label]["gain"]))
        best = candidates[strongest]
        recognized = best["correlation"] >= MIN_CORRELATION
        leakage = (max(abs(result["gain"]) for label, result in candidates.items() if label != strongest)
                   / abs(best["gain"]) if recognized else None)
        checks = {
            "correlation_within_limit": recognized,
            "expected_marker": strongest == name if recognized else None,
            "positive_polarity": best["gain"] > 0 if recognized else None,
            "other_markers_within_limit": leakage <= MAX_LEAKAGE_RATIO if recognized else None,
            "zero_full_scale_samples": saturated == 0,
        }
        tracks[name] = {
            "sha256": hashlib.sha256(files[f"{name}.wav"]).hexdigest(),
            "detected_marker": strongest if recognized else None,
            "offset_samples": best["offset_samples"] if recognized else None,
            "relative_gain_db": 20 * math.log10(abs(best["gain"])) if recognized else None,
            "inverted": best["gain"] < 0 if recognized else None,
            "correlation": best["correlation"], "other_marker_ratio": leakage,
            "full_scale_samples": saturated,
            "candidate_markers": candidates, "checks": checks,
            "within_tolerance": all(checks.values()),
        }
    offsets = [result["offset_samples"] for result in tracks.values() if result["offset_samples"] is not None]
    skew = max(offsets) - min(offsets) if len(offsets) == len(TRACKS) else None
    skew_within_limit = skew <= max_skew if skew is not None else None
    return {
        "samplerate_hz": rate, "frames_per_track": rate, "tracks": tracks,
        "maximum_offset_difference_samples": skew, "skew_within_limit": skew_within_limit,
        "skew_limit_samples": max_skew, "search_margin_ms": SEARCH_MS,
        "minimum_correlation": MIN_CORRELATION, "maximum_other_marker_ratio": MAX_LEAKAGE_RATIO,
        "passed": skew_within_limit is True and all(track["within_tolerance"] for track in tracks.values()),
    }


def load_tracks(source):
    names = [f"{track}.wav" for track in TRACKS]
    if source.is_dir():
        files = {}
        for name in names:
            path = source / name
            with path.open("rb") as stream:
                files[name] = stream.read(1024 * 1024 + 1)
    else:
        with zipfile.ZipFile(source) as archive:
            files = {}
            for name in names:
                if sum(member.filename == name for member in archive.infolist()) != 1:
                    raise ValueError(f"WAV assente o duplicato: {name}")
                with archive.open(name) as stream:
                    files[name] = stream.read(1024 * 1024 + 1)
    if any(len(raw) > 1024 * 1024 for raw in files.values()):
        raise ValueError("File WAV oltre il limite di un secondo più intestazione")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--reference", type=Path, help="Nuovo ZIP con i cinque riferimenti")
    mode.add_argument("--check", type=Path, help="Directory o ZIP con i WAV mono esportati")
    mode.add_argument("--check-master", type=Path, help="Master stereo del banco Ardour A24")
    parser.add_argument("--rate", choices=RATES, default=48000, type=int)
    parser.add_argument("--max-skew-samples", default=1, type=int)
    args = parser.parse_args()
    if args.max_skew_samples < 0:
        parser.error("--max-skew-samples deve essere non negativo")
    try:
        if args.reference is not None:
            files = reference_files(args.rate)
            result = check_tracks(files, 0)
            if not result["passed"]:
                raise ValueError("Controllo dei riferimenti generati fallito")
            args.reference.parent.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(args.reference, "x") as archive:
                for name, raw in sorted(files.items()):
                    entry = zipfile.ZipInfo(name)
                    archive.writestr(entry, raw, compress_type=zipfile.ZIP_DEFLATED)
        elif args.check_master is not None:
            with args.check_master.open("rb") as stream:
                raw = stream.read(1024 * 1024 + 1)
            if len(raw) > 1024 * 1024:
                raise ValueError("WAV del master oltre il limite di un secondo più intestazione")
            result = check_stereo_master(raw)
        else:
            result = check_tracks(load_tracks(args.check), args.max_skew_samples)
        print(json.dumps(result, indent=2, allow_nan=False))
        return 0 if result["passed"] else 1
    except (OSError, EOFError, ValueError, wave.Error, zipfile.BadZipFile) as error:
        parser.exit(2, f"Collaudo ingressi: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
