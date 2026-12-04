"""Banco SoundCraft per misurare e ascoltare separatamente fader ed EQ."""

import argparse
from dataclasses import dataclass
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import wave
import zipfile

import numpy as np

from craft_apps_comune import sistema, versione_installata


RATE = 48000
START, END = 10, 14
FRAMES = RATE * (END - START)
FULL_SCALE = 1 << 23
BASS_BAND = (75, 165)
REFERENCE_BAND = (350, 700)
EQ_SLOT = 2
EQ_PARAMS = {"low_mid_freq": 110, "low_mid_q": 1}
SCHEMA = "esercizio-mixing-1"
PUBLIC_AUDIO = ("base", "solo-fader", "solo-eq", "fader-eq", "base-rms")
PARITY_LIMITS = {"maximum_sample_difference": 1e-4, "residual_rms": 1e-5, "isolated_delta_db": 0.01}


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_pcm(raw, frames=FRAMES):
    with wave.open(io.BytesIO(raw), "rb") as wav:
        if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth(), wav.getnframes()) != (RATE, 2, 3, frames):
            raise ValueError("Formato o durata del bounce: atteso WAV stereo PCM24 a 48 kHz")
        pcm = wav.readframes(frames)
    if len(pcm) != frames * 6:
        raise ValueError("PCM del bounce troncato")
    packed = np.frombuffer(pcm, np.uint8).reshape(-1, 3).astype(np.int32)
    values = packed[:, 0] | (packed[:, 1] << 8) | (packed[:, 2] << 16)
    values = (values ^ FULL_SCALE) - FULL_SCALE
    return pcm, values.reshape(-1, 2) / FULL_SCALE


def rms(signal):
    return float(np.sqrt(np.mean(signal ** 2)))


def amplitude_db(value):
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Livello privo di energia utile")
    return 20 * math.log10(value)


def summarize(signal):
    peak = float(np.max(np.abs(signal)))
    peak_db = amplitude_db(peak)
    return {
        "sample_peak_dbfs": peak_db,
        "rms_dbfs": amplitude_db(rms(signal)),
        "sample_headroom_db": -peak_db,
        "full_scale_channel_samples": int(np.count_nonzero(np.abs(signal) >= (FULL_SCALE - 1) / FULL_SCALE)),
    }


def compare(original, variant):
    if original.shape != variant.shape:
        raise ValueError("Bounce con griglie di campioni diverse")
    delta = variant - original
    return {
        "rms_change_db": amplitude_db(rms(variant)) - amplitude_db(rms(original)),
        "different_channel_samples": int(np.count_nonzero(delta)),
        "maximum_sample_difference": float(np.max(np.abs(delta))),
    }


def band_change(original, variant, band):
    if original.shape != variant.shape:
        raise ValueError("Bounce con griglie di campioni diverse")
    frequencies = np.fft.rfftfreq(len(original), 1 / RATE)
    keep = (frequencies >= band[0]) & (frequencies < band[1])
    window = np.hanning(len(original))[:, None]

    def level(signal):
        spectrum = np.fft.rfft(signal * window, axis=0)
        return amplitude_db(float(np.linalg.norm(spectrum[keep])))

    return level(variant) - level(original)


def validate_isolated(kick, kick_lower, bass, bass_eq):
    kick_db = compare(kick, kick_lower)["rms_change_db"]
    low_db = band_change(bass, bass_eq, BASS_BAND)
    reference_db = band_change(bass, bass_eq, REFERENCE_BAND)
    if abs(kick_db + 15) > 0.05:
        raise ValueError("Il fader non ha prodotto i -15 dB attesi sul Kick isolato")
    if low_db > -3 or reference_db - low_db < 2:
        raise ValueError("Effetto selettivo dell'EQ sul Bass non osservato")
    return {"kick_rms_change_db": kick_db, "bass_low_band_change_db": low_db,
            "bass_reference_band_change_db": reference_db}


@dataclass(frozen=True)
class MixCase:
    name: str
    kick_db: float = -3
    eq_db: float = 0
    solo: str | None = None
    master_db: float = 0

    def commands(self):
        commands = [
            ("mix.volume", {"track": "Kick", "db": self.kick_db}),
            ("mix.insert", {"track": "Bass", "slot": EQ_SLOT, "plugin": "eq_7band"}),
            ("mix.insert_params", {"track": "Bass", "slot": EQ_SLOT,
                                   "params": {**EQ_PARAMS, "low_mid_gain": self.eq_db}}),
            ("mix.volume", {"track": "Master 1", "db": self.master_db}),
        ]
        if self.solo is not None:
            commands.append(("mix.solo", {"tracks": [self.solo], "value": True, "exclusive": True}))
        return commands

    def verify_state(self, tracks):
        kick, bass, master = (tracks[name] for name in ("Kick", "Bass", "Master 1"))
        eq = next(item for item in bass["inserts"] if item["slot"] == EQ_SLOT)
        solo_tracks = [name for name, row in tracks.items() if row["solo"]]
        if (not math.isclose(kick["volume_db"], self.kick_db, abs_tol=1e-5)
                or not math.isclose(master["volume_db"], self.master_db, abs_tol=1e-5)
                or eq["plugin"] != "eq_7band" or eq["bypass"]
                or solo_tracks != ([] if self.solo is None else [self.solo])):
            raise ValueError(f"{self.name}: stato del mixer diverso dal caso dichiarato")


def engine(cli, directory, *arguments):
    result = subprocess.run([str(cli), *arguments], cwd=directory, capture_output=True,
                            encoding="utf-8", timeout=40)
    if result.returncode:
        raise ValueError(f"SoundCraft ha restituito {result.returncode}: {result.stderr.strip()}")
    return result.stdout.strip()


def inspect_tracks(output):
    state = json.loads(output.splitlines()[-1])
    if state["sample_rate"] != RATE:
        raise ValueError("La demo non ha la frequenza di campionamento prevista")
    return {row["name"]: row for row in state["tracks"]}


def bounce(cli, directory, case):
    path = directory / f"{case.name}.wav"
    arguments = []
    for command, parameters in case.commands():
        arguments.extend(("--cmd", f"{command}={json.dumps(parameters)}"))
    state = engine(cli, directory, "run", "--demo", *arguments, "--start", str(START), "--end", str(END),
                   "--bounce", str(path), "--inspect", "--compact")
    case.verify_state(inspect_tracks(state))
    prefix = "mix.insert_params: "
    receipts = [json.loads(line.removeprefix(prefix)) for line in state.splitlines() if line.startswith(prefix)]
    if receipts != [{"set": len(EQ_PARAMS) + 1}]:
        raise ValueError(f"{case.name}: SoundCraft non ha confermato i tre parametri EQ")
    wav = path.read_bytes()
    pcm, signal = read_pcm(wav)
    stats = summarize(signal)
    if stats["full_scale_channel_samples"]:
        raise ValueError(f"{case.name}: raggiunto il fondo scala")
    return wav, signal, {"commands": case.commands(), "eq_parameters_set": receipts[0]["set"],
                         **stats, "pcm_sha256": sha(pcm)}


def instructions(report):
    result = report["isolated"]
    return f"""# Esercizio di mixing. Fader ed equalizzazione

La demo di SoundCraft 0.21.0 fornisce il materiale sintetico tra 10 e 14 secondi. Importa i bounce stereo nella DAW a 48 kHz, allineati allo stesso istante e con i fader allo stesso livello. Alterna il solo tra le tracce.

1. Ascolta [base](audio/base.wav) e [solo fader](audio/solo-fader.wav). Il fader del Kick passa da -3 a -18 dB. Sul Kick isolato il cambio RMS misurato è {result["kick_rms_change_db"]:+.2f} dB.
2. Ascolta [base a RMS pareggiato](audio/base-rms.wav) e [solo EQ](audio/solo-eq.wav). Annota che cosa cambia nel peso e nella definizione del basso. Sul Bass isolato l'EQ cambia di {result["bass_low_band_change_db"]:+.2f} dB la banda 75-165 Hz e di {result["bass_reference_band_change_db"]:+.2f} dB la banda 350-700 Hz. Il pareggio sul master usa RMS per l'esercizio.
3. Usa [fader ed EQ](audio/fader-eq.wav) per riconoscere entrambi gli interventi nel contesto. In una registrazione propria comincia dal livello in ingresso e annota trim e fader separatamente.

Il [rapporto JSON](report.json) conserva parametri, livelli e impronte del PCM. Nel progetto la guida Home recording collega metodo e riferimenti a Izhaki, Senior e Moylan.
"""


def run_bench(cli, directory):
    version = engine(cli, directory, "--version")
    if version.split()[:2] != ["soundcraft-cli", "0.21.0"]:
        raise ValueError(f"Il banco richiede SoundCraft CLI 0.21.0, rilevato {version}")
    original = inspect_tracks(engine(cli, directory, "run", "--demo", "--inspect", "--compact"))
    if any(item["slot"] == EQ_SLOT for item in original["Bass"]["inserts"]):
        raise ValueError("Lo slot EQ previsto è già occupato nella demo")
    cases = (
        MixCase("base"), MixCase("solo-fader", kick_db=-18), MixCase("solo-eq", eq_db=-12),
        MixCase("fader-eq", kick_db=-18, eq_db=-12), MixCase("ripetizione", kick_db=-18, eq_db=-12),
        MixCase("kick-base", solo="Kick"), MixCase("kick-fader", kick_db=-18, solo="Kick"),
        MixCase("bass-base", solo="Bass"), MixCase("bass-eq", eq_db=-12, solo="Bass"),
    )
    results = {case.name: bounce(cli, directory, case) for case in cases}
    signals = {name: signal for name, (_, signal, _) in results.items()}
    evidence = {name: stats for name, (_, _, stats) in results.items()}
    comparisons = {name: compare(signals["base"], signals[name]) for name in PUBLIC_AUDIO[1:4]}
    if any(value["maximum_sample_difference"] < 1e-4 for value in comparisons.values()):
        raise ValueError("Il cambio del mix non è osservabile nella finestra")
    if evidence["fader-eq"]["pcm_sha256"] != evidence["ripetizione"]["pcm_sha256"]:
        raise ValueError("Le due ripetizioni del mix hanno PCM diverso")
    isolated = validate_isolated(*(signals[name] for name in ("kick-base", "kick-fader", "bass-base", "bass-eq")))
    master_adjustment = comparisons["solo-eq"]["rms_change_db"]
    if master_adjustment > 0:
        raise ValueError("La variante EQ ha superato il livello della base")
    matched_case = MixCase("base-rms", master_db=master_adjustment)
    matched, matched_signal, evidence[matched_case.name] = bounce(cli, directory, matched_case)
    matching = compare(signals["solo-eq"], matched_signal)["rms_change_db"]
    if abs(matching) > 0.01:
        raise ValueError("Il pareggio RMS del confronto A/B non è riuscito")
    report = {
        "schema": SCHEMA, "data_kind": "synthetic", "engine": version,
        "engine_sha256": sha(cli.read_bytes()), "generator_sha256": sha(Path(__file__).read_bytes()),
        "sample_rate_hz": RATE, "channels": 2, "bits_per_sample": 24, "frames": FRAMES,
        "window_seconds": [START, END], "comparisons_vs_base": comparisons,
        "isolated": {**isolated, "bass_low_band_hz": BASS_BAND, "bass_reference_band_hz": REFERENCE_BAND},
        "matched_ab": {"base_master_attenuation_db": master_adjustment, "rms_difference_db": matching},
        "repeated_pcm_identical": True, "cases": evidence,
    }
    files = {f"audio/{name}.wav": results[name][0] for name in PUBLIC_AUDIO[:-1]}
    files["audio/base-rms.wav"] = matched
    files["report.json"] = json_bytes(report)
    files["README.md"] = instructions(report).encode("utf-8")
    files["manifest.json"] = json_bytes({"schema": SCHEMA, "files": {name: sha(raw) for name, raw in files.items()}})
    return files


def verify_archive(archive):
    expected = {"manifest.json", "report.json", "README.md", *(f"audio/{name}.wav" for name in PUBLIC_AUDIO)}
    names = archive.namelist()
    if len(names) != len(expected) or set(names) != expected:
        raise ValueError("File mancanti o inattesi nell'esercizio")
    manifest = json.loads(archive.read("manifest.json"))
    if manifest["schema"] != SCHEMA or set(manifest["files"]) != expected - {"manifest.json"}:
        raise ValueError("Manifesto dell'esercizio incoerente")
    for name, digest in manifest["files"].items():
        if sha(archive.read(name)) != digest:
            raise ValueError(f"Impronta non coincidente: {name}")
    report = json.loads(archive.read("report.json"))
    for name in PUBLIC_AUDIO:
        pcm, _ = read_pcm(archive.read(f"audio/{name}.wav"))
        if sha(pcm) != report["cases"][name]["pcm_sha256"]:
            raise ValueError(f"PCM diverso dal rapporto: {name}")
    return report


def compare_archives(reference, candidate):
    reports = [verify_archive(archive) for archive in (reference, candidate)]
    for report in reports:
        if (report.get("schema") != SCHEMA or report.get("data_kind") != "synthetic"
                or report.get("engine", "").split()[:2] != ["soundcraft-cli", "0.21.0"]
                or report.get("window_seconds") != [START, END]):
            raise ValueError("Il confronto richiede stessa demo, release e finestra dell'esercizio")

    audio = {}
    for name in PUBLIC_AUDIO:
        path = f"audio/{name}.wav"
        _, before = read_pcm(reference.read(path))
        _, after = read_pcm(candidate.read(path))
        residual = after - before
        peak = float(np.max(np.abs(residual)))
        residual_rms = rms(residual)
        audio[name] = {
            "different_channel_samples": int(np.count_nonzero(residual)),
            "maximum_sample_difference": peak,
            "residual_rms": residual_rms,
            "within_tolerance": (peak <= PARITY_LIMITS["maximum_sample_difference"]
                                 and residual_rms <= PARITY_LIMITS["residual_rms"]),
        }

    isolated_delta = {}
    for name in ("kick_rms_change_db", "bass_low_band_change_db", "bass_reference_band_change_db"):
        before, after = (report["isolated"][name] for report in reports)
        if not math.isfinite(before) or not math.isfinite(after):
            raise ValueError(f"Misura isolata non finita: {name}")
        isolated_delta[name] = abs(after - before)
    return {
        "reference_engine": reports[0]["engine"], "candidate_engine": reports[1]["engine"],
        "sample_rate_hz": RATE, "channels": 2, "bits_per_sample": 24, "frames": FRAMES,
        "window_seconds": [START, END], "limits": PARITY_LIMITS,
        "audio": audio, "isolated_delta_db": isolated_delta,
        "within_tolerance": (all(case["within_tolerance"] for case in audio.values())
                             and max(isolated_delta.values()) <= PARITY_LIMITS["isolated_delta_db"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--verify", type=Path)
    mode.add_argument("--compare", type=Path, nargs=2, metavar=("RIFERIMENTO", "CANDIDATO"))
    parser.add_argument("--soundcraft", type=Path)
    args = parser.parse_args()
    try:
        if args.compare:
            with zipfile.ZipFile(args.compare[0]) as reference, zipfile.ZipFile(args.compare[1]) as candidate:
                result = compare_archives(reference, candidate)
            print(json.dumps(result, indent=2, allow_nan=False))
            return 0 if result["within_tolerance"] else 1
        if args.verify:
            with zipfile.ZipFile(args.verify) as archive:
                report = verify_archive(archive)
        else:
            if args.out.exists():
                raise ValueError(f"Destinazione già presente: {args.out}")
            cli = args.soundcraft or versione_installata("soundcraft", sistema())[1]
            if cli is None:
                raise ValueError("SoundCraft CLI non disponibile")
            cli = Path(cli).resolve(strict=True)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(prefix="esercizio-mixing-", dir=args.out.parent) as scratch:
                files = run_bench(cli, Path(scratch).resolve(strict=True))
            package = io.BytesIO()
            with zipfile.ZipFile(package, "w") as archive:
                for name, raw in sorted(files.items()):
                    entry = zipfile.ZipInfo(name)
                    entry.external_attr = 0o644 << 16
                    archive.writestr(entry, raw, compress_type=zipfile.ZIP_DEFLATED)
            with zipfile.ZipFile(package) as archive:
                report = verify_archive(archive)
            with args.out.open("xb") as destination:
                destination.write(package.getvalue())
        print(json.dumps({"engine": report["engine"], **report["isolated"], **report["matched_ab"],
                          "repeated_pcm_identical": report["repeated_pcm_identical"]}))
        return 0
    except (OSError, ValueError, TypeError, KeyError, StopIteration, subprocess.TimeoutExpired,
            wave.Error, zipfile.BadZipFile) as exc:
        print(f"Errore: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
