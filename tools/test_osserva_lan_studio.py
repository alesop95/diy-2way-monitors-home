"""Casi di console sintetici, senza comandi di rete sul sistema di prova."""
import io
import json
from contextlib import redirect_stdout, redirect_stderr
from ipaddress import IPv4Address
import subprocess
import unittest
from unittest.mock import patch

try:
    import osserva_lan_studio as lan
except ModuleNotFoundError as error:
    if error.name != "osserva_lan_studio":
        raise
    lan = None


IP = str(IPv4Address(0xc0000214))  # Blocco riservato alla documentazione.
GATEWAY = str(IPv4Address(0xc0000201))
MAC = bytes([2, 0, 0, 0, 0, 1]).hex(":")
ADDRESS_COMMAND = ["ip", "-j", "address", "show"]
FILTERED_ADDRESS_COMMAND = ["ip", "-j", "-4", "address", "show"]
ROUTE_COMMAND = ["ip", "-j", "-4", "route", "show", "default"]


class OsservaLanStudioTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(lan, "Il controllo da console non è ancora implementato")
        self.address = {"family": "inet", "local": IP, "prefixlen": 24, "scope": "global"}
        self.interface = {"ifname": "enp2s0", "flags": ["UP", "LOWER_UP"], "link_type": "ether",
                          "address": MAC, "addr_info": [self.address]}
        self.route = {"dst": "default", "gateway": GATEWAY, "dev": "enp2s0", "flags": []}
        self.addresses = [self.interface]
        self.routes = [self.route]

    def run_console(self, side_effect=None):
        def fake_run(command, **kwargs):
            if command == FILTERED_ADDRESS_COMMAND:
                # iproute2 limita l'elenco alla famiglia IPv4 e omette i dati di livello link.
                filtered = [{key: value for key, value in row.items() if key not in ("address", "link_type")}
                            for row in self.addresses if any(addr["family"] == "inet" for addr in row["addr_info"])]
                return subprocess.CompletedProcess(command, 0, json.dumps(filtered), "")
            payload = {tuple(ADDRESS_COMMAND): self.addresses, tuple(ROUTE_COMMAND): self.routes}
            return subprocess.CompletedProcess(command, 0, json.dumps(payload[tuple(command)]), "")

        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(lan.subprocess, "run", side_effect=side_effect or fake_run) as run:
            with redirect_stdout(stdout), redirect_stderr(stderr):
                status = lan.main(["--interfaccia", "enp2s0"])
        return status, json.loads(stdout.getvalue()), stderr.getvalue(), run.call_args_list

    def test_console_reports_only_the_selected_interface_and_gateway(self):
        other = dict(self.interface, ifname="wlan0")
        self.addresses.insert(0, other)
        self.routes.insert(0, dict(self.route, dev="wlan0", gateway=str(IPv4Address(0xc0000202)), metric=1))
        code, report, err, calls = self.run_console()
        self.assertEqual(code, 0, err)
        self.assertEqual(report["stato"], "dati_coerenti")
        self.assertEqual(report["ipv4"], f"{IP}/24")
        self.assertEqual(report["gateway"], GATEWAY)
        self.assertEqual(report["mac"], MAC)
        self.assertEqual(report["interfaccia"], "enp2s0")
        self.assertFalse(report["connessione_provata"])
        self.assertEqual([call.args[0] for call in calls], [ADDRESS_COMMAND, ROUTE_COMMAND])
        self.assertTrue(all(call.kwargs["timeout"] > 0 and not call.kwargs.get("shell") for call in calls))

    def test_disconnected_interface_does_not_pass_even_with_retained_address(self):
        self.interface["flags"] = ["UP"]
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "collegamento_inattivo"))

    def test_missing_interface_and_loopback_do_not_pass(self):
        self.addresses = []
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "interfaccia_assente"))
        self.addresses = [dict(self.interface, flags=["UP", "LOWER_UP", "LOOPBACK"], link_type="loopback")]
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "mac_non_utilizzabile"))

    def test_ipv4_absent_link_local_and_ambiguous_are_distinct(self):
        self.interface["addr_info"] = [dict(self.address, local=str(IPv4Address(0xa9fe0101)), scope="link")]
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "ipv4_assente"))
        self.interface["addr_info"] = [self.address, dict(self.address, local=str(IPv4Address(0xc0000215)))]
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "ipv4_ambiguo"))

    def test_routes_from_another_interface_do_not_fill_missing_gateway(self):
        self.route["dev"] = "wlan0"
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "gateway_assente"))

    def test_interface_with_only_ipv6_is_found_without_a_usable_ipv4(self):
        self.interface["addr_info"] = [{"family": "inet6", "scope": "link", "prefixlen": 64,
                                         "local": "::1"}]
        code, report, _, calls = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "ipv4_assente"))
        self.assertEqual(len(calls), 1)

    def test_gateway_must_be_unique_and_on_the_same_subnet(self):
        self.routes.append(dict(self.route, gateway=str(IPv4Address(0xc0000202)), metric=200))
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "gateway_ambiguo"))
        self.routes = [dict(self.route, gateway=str(IPv4Address(0xc6336401)))]
        code, report, _, _ = self.run_console()
        self.assertEqual((code, report.get("motivo")), (1, "gateway_incoerente"))

    def test_command_failures_and_unreadable_data_are_not_a_missing_address(self):
        failures = [
            FileNotFoundError(), subprocess.TimeoutExpired(ADDRESS_COMMAND, 5),
            subprocess.CalledProcessError(1, ADDRESS_COMMAND),
            lambda command, **_: subprocess.CompletedProcess(command, 0, "banner", ""),
            lambda command, **_: subprocess.CompletedProcess(command, 0, '[{"ifname":1}]', ""),
        ]
        for failure in failures:
            with self.subTest(failure=failure):
                code, report, _, _ = self.run_console(failure)
                self.assertEqual((code, report["stato"]), (2, "lettura_non_riuscita"))
                self.assertFalse(report["connessione_provata"])


if __name__ == "__main__":
    unittest.main()
