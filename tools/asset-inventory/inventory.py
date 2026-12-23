#!/usr/bin/env python3
"""Lists the devices of a plant that answer on industrial ports, as a start for the inventory.

It opens a connection to each port, one at a time, and closes it without sending anything. A device that answers
on the Modbus port is then asked for its nameplate, which is a read. It needs Python 3.8 and nothing else.

Use it only on systems that you own or have written permission to test, and tell the control room before you start:
even this can stop an old controller.
"""

import argparse
import csv
import ipaddress
import json
import socket
import struct
import sys
import time
from datetime import datetime

# port: the protocol, and whether it asks who is calling. The ones that only use UDP are not here, such as BACnet,
# because a silent UDP port says nothing.
PORTS = {
    102: ("S7 or IEC 61850", "seldom"),
    502: ("Modbus", "never"),
    1911: ("Niagara Fox", "yes"),
    1962: ("PC Worx", "seldom"),
    2404: ("IEC 60870-5-104", "never"),
    2455: ("WAGO or CODESYS", "seldom"),
    4840: ("OPC UA", "depends on its settings"),
    4843: ("OPC UA over TLS", "depends on its settings"),
    5007: ("MELSEC", "seldom"),
    9600: ("FINS", "never"),
    18245: ("GE SRTP", "seldom"),
    20000: ("DNP3", "seldom"),
    44818: ("EtherNet/IP", "seldom"),
}
LARGEST = 256
COLUMNS = ["address", "ports", "protocols", "maker", "product", "version", "owner", "level", "if it fails"]


def answers(address, port, timeout):
    try:
        socket.create_connection((address, port), timeout=timeout).close()
        return True
    except OSError:
        return False


def read_nameplate(answer):
    """The maker, the product and the version out of a Modbus answer to function 43, or nothing."""
    names = {0: "maker", 1: "product", 2: "version"}
    plate = {}
    body = answer[7:]
    if body[:2] != b"\x2b\x0e" or len(body) < 7:
        return plate
    at = 7
    for _ in range(body[6]):
        if at + 2 > len(body):
            break
        number, length = body[at], body[at + 1]
        text = body[at + 2:at + 2 + length].decode("utf-8", errors="replace")
        if number in names:
            plate[names[number]] = "".join(c for c in text if c.isprintable()).strip()
        at += 2 + length
    return plate


def ask_modbus(address, timeout):
    try:
        with socket.create_connection((address, 502), timeout=timeout) as sock:
            sock.sendall(struct.pack(">HHHB", 1, 0, 5, 1) + b"\x2b\x0e\x01\x00")
            return read_nameplate(sock.recv(1024))
    except OSError:
        return {}


def look_at(address, timeout=1.0, pause=0.15):
    """One line of the inventory, or nothing when no port answers."""
    found = []
    for port in PORTS:
        if answers(address, port, timeout):
            found.append(port)
        time.sleep(pause)
    if not found:
        return None
    device = {
        "address": address,
        "ports": found,
        "protocols": [PORTS[p][0] for p in found],
        "asks_who_is_calling": {PORTS[p][0]: PORTS[p][1] for p in found},
        "maker": "", "product": "", "version": "",
        "owner": "", "level": "", "if_it_fails": "",
    }
    if 502 in found:
        device.update(ask_modbus(address, timeout))
    return device


def addresses(text):
    network = ipaddress.ip_network(text, strict=False)
    if network.num_addresses > LARGEST:
        raise ValueError(f"{text} has {network.num_addresses} addresses. Take at most {LARGEST} at a time, a /24.")
    return [str(a) for a in network.hosts()] or [str(network.network_address)]


def count(number, one, many):
    return f"{number} {one if number == 1 else many}"


def save(devices, path):
    if path.endswith(".csv"):
        with open(path, "w", newline="", encoding="utf-8") as out:
            table = csv.writer(out)
            table.writerow(COLUMNS)
            for d in devices:
                row = [d["address"], " ".join(map(str, d["ports"])), ", ".join(d["protocols"])]
                row += [d["maker"], d["product"], d["version"]]
                # what a device calls itself is text, also when it starts like a formula
                table.writerow(["'" + cell if cell[:1] in tuple("=+-@") else cell for cell in row] + ["", "", ""])
        return
    data = {"time": datetime.now().isoformat(timespec="seconds"), "devices": devices}
    with open(path, "w", encoding="utf-8") as out:
        json.dump(data, out, indent=2, ensure_ascii=False)
        out.write("\n")


def main(arguments=None):
    parser = argparse.ArgumentParser(
        description="Lists the devices that answer on industrial ports, as a start for the inventory.",
        epilog="Use it only on systems that you own or have written permission to test.")
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--network", "-n", help="at most 256 addresses, such as 203.0.113.0/24")
    where.add_argument("--target", "-t", help="one address")
    parser.add_argument("--output", "-o", help="a file that ends in .json or .csv")
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds to wait for each port (default: 1)")
    parser.add_argument("--pause", type=float, default=0.15, help="seconds between two ports (default: 0.15)")
    args = parser.parse_args(arguments)
    if args.output and not args.output.endswith((".json", ".csv")):
        parser.error("the output file ends in .json or .csv")
    try:
        todo = addresses(args.network or args.target)
    except ValueError as problem:
        parser.error(str(problem))

    least = len(todo) * len(PORTS) * args.pause / 60
    print("Use this only on systems that you own or have written permission to test.", file=sys.stderr)
    print(f"{count(len(todo), 'address', 'addresses')}, {len(PORTS)} ports on each, one at a time.", file=sys.stderr)
    print(f"It takes {count(int(least), 'minute', 'minutes')} or more."
          if least >= 1 else "The pauses take less than a minute.", file=sys.stderr)

    devices = []
    for address in todo:
        device = look_at(address, args.timeout, args.pause)
        if device:
            devices.append(device)
            plate = " ".join(filter(None, (device["maker"], device["product"], device["version"])))
            print(f"{address:<16} {', '.join(device['protocols'])}{'  ' + plate if plate else ''}")
    print(f"{len(devices)} answered. Silent ones are missing, so walk the plant as well.", file=sys.stderr)
    if args.output:
        save(devices, args.output)
        print(f"The list is in {args.output}. Fill in the owner and the level of each.", file=sys.stderr)


if __name__ == "__main__":
    main()
