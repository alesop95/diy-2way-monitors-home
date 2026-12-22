#!/usr/bin/env python3
"""Legge indirizzo IPv4, gateway e MAC dalla console Ubuntu Studio."""
import argparse
from datetime import datetime, timezone
from ipaddress import IPv4Address, IPv4Interface
import json
import re
import subprocess


class OsservazioneIncompleta(Exception):
    """Un dato letto dalla console non soddisfa i prerequisiti della prima LAN."""


def elenco_oggetti(value):
    if not isinstance(value, list) or not all(isinstance(row, dict) for row in value):
        raise ValueError("Formato ip inatteso")
    return value


def leggi_ip(*args):
    result = subprocess.run(["ip", "-j", *args], check=True,
                            capture_output=True, encoding="utf-8", timeout=5)
    return elenco_oggetti(json.loads(result.stdout))


def ipv4_utilizzabile(address):
    return not (address.is_loopback or address.is_link_local
                or address.is_unspecified or address.is_multicast)


def indirizzo_host(address, network):
    return (ipv4_utilizzabile(address) and address in network
            and (network.prefixlen >= 31 or address not in (network.network_address, network.broadcast_address)))


def interfaccia_e_indirizzo(addresses, name):
    if any(not isinstance(row.get("ifname"), str) for row in addresses):
        raise ValueError("Nome interfaccia mancante nell'uscita di ip")
    candidates = [row for row in addresses if row["ifname"] == name]
    if not candidates:
        raise OsservazioneIncompleta("interfaccia_assente")
    if len(candidates) != 1:
        raise ValueError("Interfaccia ripetuta nell'uscita di ip")
    interface = candidates[0]
    flags = interface["flags"]
    if not isinstance(flags, list) or not all(isinstance(flag, str) for flag in flags):
        raise ValueError("Stato dell'interfaccia non leggibile")
    if not {"UP", "LOWER_UP"}.issubset(flags):
        raise OsservazioneIncompleta("collegamento_inattivo")
    mac = interface.get("address")
    if ("LOOPBACK" in flags or interface.get("link_type") != "ether"
            or not isinstance(mac, str) or not re.fullmatch(r"[a-fA-F0-9]{2}(?::[a-fA-F0-9]{2}){5}", mac)
            or int(mac[:2], 16) & 1 or not any(bytes.fromhex(mac.replace(":", "")))):
        raise OsservazioneIncompleta("mac_non_utilizzabile")
    networks = set()
    for row in elenco_oggetti(interface.get("addr_info", [])):
        if row.get("family") == "inet" and row.get("scope") == "global" and not row.get("deprecated"):
            if not isinstance(row.get("local"), str) or type(row.get("prefixlen")) is not int:
                raise ValueError("IPv4 o prefisso non leggibile")
            address = IPv4Interface(f"{row['local']}/{row['prefixlen']}")
            if indirizzo_host(address.ip, address.network):
                networks.add(address)
    if not networks:
        raise OsservazioneIncompleta("ipv4_assente")
    if len(networks) != 1:
        raise OsservazioneIncompleta("ipv4_ambiguo")
    return networks.pop(), mac.lower()


def gateway_interfaccia(routes, name, address):
    gateways = set()
    for row in routes:
        if row.get("dst") != "default" or row.get("dev") != name or "linkdown" in row.get("flags", []):
            continue
        gateway = row.get("gateway")
        if gateway is not None:
            if not isinstance(gateway, str):
                raise ValueError("Gateway non leggibile")
            gateways.add(IPv4Address(gateway))
    if not gateways:
        raise OsservazioneIncompleta("gateway_assente")
    if len(gateways) != 1:
        raise OsservazioneIncompleta("gateway_ambiguo")
    gateway = gateways.pop()
    if gateway == address.ip or not indirizzo_host(gateway, address.network):
        raise OsservazioneIncompleta("gateway_incoerente")
    return gateway


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--interfaccia", required=True, help="Nome dell'interfaccia collegata al router")
    args = parser.parse_args(argv)
    report = {"schema": "diy-studio-lan-1", "osservato_utc": datetime.now(timezone.utc).isoformat(),
              "interfaccia": args.interfaccia, "connessione_provata": False}
    try:
        # Conserva i metadati di link e le interfacce che attendono ancora un IPv4.
        address, mac = interfaccia_e_indirizzo(leggi_ip("address", "show"), args.interfaccia)
        gateway = gateway_interfaccia(leggi_ip("-4", "route", "show", "default"), args.interfaccia, address)
    except OsservazioneIncompleta as error:
        report.update(stato="dati_incompleti", motivo=str(error))
        code = 1
    except FileNotFoundError:
        report.update(stato="lettura_non_riuscita", motivo="ip_non_trovato")
        code = 2
    except subprocess.TimeoutExpired:
        report.update(stato="lettura_non_riuscita", motivo="tempo_scaduto")
        code = 2
    except (OSError, subprocess.CalledProcessError):
        report.update(stato="lettura_non_riuscita", motivo="comando_ip_fallito")
        code = 2
    except (KeyError, TypeError, ValueError):
        report.update(stato="lettura_non_riuscita", motivo="formato_ip_non_valido")
        code = 2
    else:
        report.update(stato="dati_coerenti", ipv4=str(address), gateway=str(gateway), mac=mac)
        code = 0
    print(json.dumps(report, ensure_ascii=False))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
