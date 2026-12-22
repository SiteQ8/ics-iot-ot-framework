#!/usr/bin/env python3
"""Answers a few lines of the checklist for one device, and lists the ones that need eyes.

It opens a connection to eight ports, one after the other, and closes each without sending anything. A port that
does not answer from where you stand can still answer from somewhere else. It needs Python 3.8 and nothing else.

Use it only on systems that you own or have written permission to test.
"""

import argparse
import json
import socket
import sys
from datetime import datetime

# the line of checklists/ics-baseline.md, what to see, and the ports that must not answer
CHECKS = [
    ("DEV-06", "Telnet is off", [23]),
    ("DEV-06", "FTP is off", [21]),
    ("DEV-06", "The old remote shells are off: rexec, rlogin and rsh", [512, 513, 514]),
    ("NET-08", "Modbus does not answer from here", [502]),
    ("NET-08", "S7 does not answer from here", [102]),
    ("NET-08", "EtherNet/IP does not answer from here", [44818]),
]
BY_HAND = [
    ("NET-04", "Does the firewall allow only what is written down?",
     "Read its last rule. It has to refuse everything."),
    ("NET-06", "Can this device reach the internet?",
     "Look at the firewall, and at any router or modem in the cabinet."),
    ("DEV-10", "Does it take its time from the clock of the plant?",
     "Look in its settings. A device that asks for the time does not answer on port 123."),
    ("DEV-06", "Is SNMP off, or version 3?", "Look in its settings. A silent UDP port says nothing."),
]


def answers(host, port, timeout):
    try:
        socket.create_connection((host, port), timeout=timeout).close()
        return True
    except OSError:
        return False


def check(host, timeout=2.0):
    results = []
    for line, text, ports in CHECKS:
        found = [p for p in ports if answers(host, p, timeout)]
        note = "Port " + " and ".join(map(str, found)) + (" answers" if len(found) == 1 else " answer") if found else ""
        results.append({"line": line, "text": text, "result": "no" if found else "yes", "note": note})
    for line, text, note in BY_HAND:
        results.append({"line": line, "text": text, "result": "by hand", "note": note})
    return results


def show(results):
    for r in results:
        print(f"  {r['result']:<8} {r['line']}  {r['text']}")
        if r["note"]:
            print(f"  {'':<16} {r['note']}")
    yes = sum(r["result"] == "yes" for r in results)
    print(f"\n{yes} of {len(CHECKS)} are as they should be, seen from here. {len(BY_HAND)} more need somebody to look.")


def main(arguments=None):
    parser = argparse.ArgumentParser(
        description="Answers a few lines of the checklist for one device.",
        epilog="Use it only on systems that you own or have written permission to test.")
    parser.add_argument("--target", "-t", required=True, help="the address or the name of one device")
    parser.add_argument("--output", "-o", help="a JSON file for the answers")
    parser.add_argument("--timeout", type=float, default=2.0, help="seconds to wait for each port (default: 2)")
    args = parser.parse_args(arguments)
    try:
        host = socket.gethostbyname(args.target)
    except OSError:
        parser.error(f"there is no device called {args.target}. It takes one address and not a network.")

    print("Use this only on systems that you own or have written permission to test.\n", file=sys.stderr)
    results = check(host, args.timeout)
    show(results)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as out:
            json.dump({"target": args.target, "time": datetime.now().isoformat(timespec="seconds"), "results": results},
                      out, indent=2, ensure_ascii=False)
            out.write("\n")
        print(f"The answers are in {args.output}")


if __name__ == "__main__":
    main()
