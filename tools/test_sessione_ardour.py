#!/usr/bin/env python3
"""Verifica le condizioni che rendono portabile la sessione Ardour A24."""

from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import wave
import xml.etree.ElementTree as ET
import zipfile

from collaudo_ingressi_daw import reference_files
import sessione_ardour
from sessione_ardour import NAME, render_state, validate_state


TRACKS = ("Batteria L", "Batteria R", "Chitarra DI", "Basso DI", "Voce")


def new_session():
    root = ET.Element("Session", {"name": NAME, "sample-rate": "48000"})
    routes = ET.SubElement(root, "Routes")
    playlists = ET.SubElement(root, "Playlists")

    def route(name, inputs, outputs, index):
        track = ET.SubElement(routes, "Route", name=name, id=str(index))
        flags = "MasterOut" if index == 0 else "AudioTrack"
        ET.SubElement(track, "PresentationInfo", flags=flags, order=str(index))
        if index:
            track.set("audio-playlist", f"playlist-{index}")
            ET.SubElement(playlists, "Playlist", {"id": f"playlist-{index}", "type": "audio",
                                                 "orig-track-id": str(index)})
        for direction, kind, channels in (("Input", "in", inputs), ("Output", "out", outputs)):
            io = ET.SubElement(track, "IO", direction=direction)
            for channel, targets in enumerate(channels, 1):
                port = ET.SubElement(io, "Port", name=f"{name}/audio_{kind} {channel}",
                                     type="audio", direction=direction)
                for target in targets:
                    ET.SubElement(port, "Connection", other=target)
        return track

    route("Master", [[f"{name}/audio_out {i}" for name in TRACKS] for i in (1, 2)], [[], []], 0)
    for index, (name, pan) in enumerate(zip(TRACKS, ("0", "1", "0.5", "0.5", "0.5")), 1):
        track = route(name, [[]], [["Master/audio_in 1"], ["Master/audio_in 2"]], index)
        ET.SubElement(track, "Controllable", name="pan-azimuth", value=pan)
    return root


class RoutingTest(unittest.TestCase):
    def setUp(self):
        self.root = new_session()
        self.observations = {"validations": []}

    def check(self, **kwargs):
        outcome = {"dummy_monitor": kwargs.get("allow_dummy_monitor", False)}
        self.observations["validations"].append(outcome)
        try:
            validate_state(ET.tostring(self.root), **kwargs)
        except ValueError as error:
            outcome.update(passed=False, error=str(error))
            raise
        outcome["passed"] = True

    def test_accetta_sessione_portabile(self):
        self.check()

    def test_rifiuta_id_playlist_duplicati(self):
        ET.SubElement(self.root.find("Playlists"), "Playlist", {
            "id": "playlist-5", "type": "audio", "orig-track-id": "5",
        })
        with self.assertRaisesRegex(ValueError, "ID di playlist"):
            self.check()

    def test_rifiuta_due_tracce_con_lo_stesso_id(self):
        voice = self.root.find("./Routes/Route[@name='Voce']")
        bass = self.root.find("./Routes/Route[@name='Basso DI']")
        bass.set("id", voice.get("id"))
        bass.set("audio-playlist", voice.get("audio-playlist"))
        with self.assertRaisesRegex(ValueError, "ID di traccia"):
            self.check()

    def test_usa_la_playlist_attiva_anche_con_una_playlist_alternativa(self):
        ET.SubElement(self.root.find("Playlists"), "Playlist", {
            "id": "playlist-alternativa", "type": "audio", "orig-track-id": "5",
        })
        for tag in ("Sources", "Regions", "Locations"):
            ET.SubElement(self.root, tag)
        ET.SubElement(self.root, "TempoMap", {"superclocks-per-second": "282240000"})
        self.root.set("id-counter", "1000")
        self.check()
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory) / NAME
            render_state(ET.tostring(self.root), reference_files(48000), folder)
            rendered = ET.parse(folder / f"{NAME}.ardour")
            active = rendered.find("./Playlists/Playlist[@id='playlist-5']")
            alternative = rendered.find("./Playlists/Playlist[@id='playlist-alternativa']")
            active_regions = [region.get("name") for region in active]
            self.assertEqual(active_regions, ["voce"])
            self.assertEqual(len(alternative), 0)
            self.observations.update(active_regions=active_regions, alternative_regions=len(alternative))

    def test_rifiuta_uscite_invertite_anche_se_entrambi_i_canali_sono_presenti(self):
        ports = self.root.findall("./Routes/Route[@name='Voce']/IO[@direction='Output']/Port")
        for port, target in zip(ports, ("Master/audio_in 2", "Master/audio_in 1")):
            port.find("Connection").set("other", target)
        with self.assertRaisesRegex(ValueError, "Routing imprevisto"):
            self.check()

    def test_rifiuta_ingresso_fisico_da_un_altro_backend(self):
        mono = self.root.find("./Routes/Route[@name='Basso DI']/IO[@direction='Input']/Port")
        ET.SubElement(mono, "ExtConnection", other="system:capture_1")
        with self.assertRaisesRegex(ValueError, "collegamenti fuori"):
            self.check()

    def test_rifiuta_bus_che_si_spaccia_per_traccia(self):
        self.root.find("./Routes/Route[@name='Voce']/PresentationInfo").set("flags", "AudioBus")
        with self.assertRaisesRegex(ValueError, "playlist audio dedicata"):
            self.check()

    def test_rifiuta_panorama_destro_al_centro(self):
        self.root.find("./Routes/Route[@name='Batteria R']/Controllable").set("value", "0.5")
        with self.assertRaisesRegex(ValueError, "Panorama imprevisto"):
            self.check()

    def test_rifiuta_tracce_presentate_in_ordine_diverso_dal_banco(self):
        self.root.find("./Routes/Route[@name='Chitarra DI']/PresentationInfo").set("order", "5")
        with self.assertRaisesRegex(ValueError, "Ordine imprevisto"):
            self.check()

    def test_accetta_le_sole_uscite_virtuali_durante_il_secondo_salvataggio(self):
        engine = ET.SubElement(self.root, "EngineState")
        ET.SubElement(engine, "PortEngine", backend="Dummy")
        ports = self.root.findall("./Routes/Route[@name='Master']/IO[@direction='Output']/Port")
        for channel, port in enumerate(ports, 1):
            ET.SubElement(port, "Connection", other=f"system:playback_{channel}")
        self.check(allow_dummy_monitor=True)
        with self.assertRaisesRegex(ValueError, "Routing imprevisto"):
            self.check()
        engine.find("PortEngine").set("backend", "ALSA")
        with self.assertRaisesRegex(ValueError, "backend virtuale"):
            self.check(allow_dummy_monitor=True)

    def test_il_click_del_banco_puo_collegarsi_solo_all_uscita_dummy_corrispondente(self):
        engine = ET.SubElement(self.root, "EngineState")
        ET.SubElement(engine, "PortEngine", backend="Dummy")
        master = self.root.findall("./Routes/Route[@name='Master']/IO[@direction='Output']/Port")
        for channel, port in enumerate(master, 1):
            ET.SubElement(port, "Connection", other=f"system:playback_{channel}")
        io = ET.SubElement(ET.SubElement(self.root, "Click"), "IO", direction="Output")
        right = ET.SubElement(io, "Port", name="Click/audio_out 2", type="audio", direction="Output")
        click_connection = ET.SubElement(right, "Connection", other="system:playback_2")
        self.check(allow_dummy_monitor=True)
        click_connection.set("other", "system:playback_1")
        with self.assertRaisesRegex(ValueError, "collegamenti fuori"):
            self.check(allow_dummy_monitor=True)
        for port in master:
            port.remove(port.find("Connection"))
        with self.assertRaisesRegex(ValueError, "collegamenti fuori"):
            self.check()


class RenderTest(unittest.TestCase):
    def setUp(self):
        self.observations = {}

    def render(self, audio, output, *options):
        session, references = (output.parent / name for name in ("session.zip", "references.zip"))
        raw = ET.tostring(new_session())
        with zipfile.ZipFile(session, "w") as archive:
            archive.writestr(sessione_ardour.SESSION, raw)
            archive.writestr(sessione_ardour.RECEIPT, json.dumps(sessione_ardour.receipt(raw)))
        with zipfile.ZipFile(references, "w") as archive:
            for name, wav in reference_files(48000).items():
                archive.writestr(name, wav)
        arguments = ["sessione_ardour.py", "--render", str(session), "--references", str(references),
                     "--out", str(output), *options]
        stdout = io.StringIO()
        with (patch("sys.argv", arguments), patch.dict("sys.modules", resource=Mock()), redirect_stdout(stdout),
              patch.multiple(sessione_ardour, os=SimpleNamespace(name="posix"),
                             export_master=Mock(return_value=audio))):
            status = sessione_ardour.main()
        return status, json.loads(stdout.getvalue())

    def test_rifiuta_master_invalido_anche_se_ardour_restituisce_successo(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "master.wav"
            stderr = io.StringIO()
            with redirect_stderr(stderr), self.assertRaises(SystemExit) as failure:
                self.render(b"", output)
            self.assertEqual(failure.exception.code, 2)
            self.assertIn("Intestazione WAV del master illeggibile", stderr.getvalue())
            self.assertFalse(output.exists())
            self.observations = {"returncode": failure.exception.code, "error": stderr.getvalue().strip(),
                                 "written": output.exists()}

    def test_il_collaudo_non_scrive_un_master_silenzioso_fuori_soglia(self):
        silence = io.BytesIO()
        with wave.open(silence, "wb") as writer:
            writer.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
            writer.writeframes(bytes(48000 * 2 * 3))
        audio = silence.getvalue()
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "master.wav"
            status, report = self.render(audio, output, "--require-pass")
            self.assertEqual(status, 1)
            self.assertFalse(report["master"]["passed"])
            self.assertEqual(report["sha256"], hashlib.sha256(audio).hexdigest())
            references = json.loads(reference_files(48000)["protocollo.json"])
            self.assertEqual(report["references_sha256"], references["sha256"])
            self.assertFalse(output.exists())
            self.observations["strict"] = {"returncode": status, "written": output.exists(), "report": report}
            status, report = self.render(audio, output)
            self.assertEqual(status, 0)
            self.assertFalse(report["master"]["passed"])
            self.assertEqual(output.read_bytes(), audio)
            self.observations["diagnostic"] = {"returncode": status, "written": output.exists(),
                                               "master_passed": report["master"]["passed"], "sha256": report["sha256"]}


if __name__ == "__main__":
    unittest.main()
