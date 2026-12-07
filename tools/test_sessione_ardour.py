#!/usr/bin/env python3
"""Verifica le condizioni che rendono portabile la sessione Ardour A24."""

import unittest
import xml.etree.ElementTree as ET

from sessione_ardour import NAME, validate_state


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

    def check(self, **kwargs):
        validate_state(ET.tostring(self.root), **kwargs)

    def test_accetta_sessione_portabile(self):
        self.check()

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


if __name__ == "__main__":
    unittest.main()
