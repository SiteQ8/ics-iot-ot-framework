#!/usr/bin/env python3
"""
ICS/OT Compliance Checker
Author: Ali AlEnezi (@SiteQ8)
Description: Automated compliance checking against IEC 62443, NIST SP 800-82, and NERC CIP
"""

import argparse
import json
import socket
import subprocess
import platform
import sys
import os
from datetime import datetime
from typing import Dict, List, Tuple
import ipaddress

# ─────────────────────────────────────────────
# CHECK DEFINITIONS
# ─────────────────────────────────────────────

CHECKS = {
    "NET-01": {
        "title": "Default-deny firewall policy",
        "standard": "IEC 62443-3-3 SR 5.1 / NIST SP 800-82",
        "severity": "CRITICAL",
        "description": "Verify network firewall has default-deny policy between IT and OT zones",
        "manual": True,
    },
    "NET-02": {
        "title": "OT network isolated from IT/internet",
        "standard": "NIST SP 800-82 / IEC 62443",
        "severity": "CRITICAL",
        "description": "OT network must not have direct routes to internet",
        "manual": True,
    },
    "ACC-01": {
        "title": "No open Telnet ports (23)",
        "standard": "NIST SP 800-82 / CIS Controls",
        "severity": "HIGH",
        "description": "Telnet transmits credentials in plaintext and must not be used",
        "check_port": 23,
    },
    "ACC-02": {
        "title": "No open FTP port (21)",
        "standard": "IEC 62443-4-2 / NIST SP 800-82",
        "severity": "HIGH",
        "description": "FTP transmits data and credentials in plaintext",
        "check_port": 21,
    },
    "ACC-03": {
        "title": "No open rlogin/rsh ports (512-514)",
        "standard": "NIST SP 800-82",
        "severity": "CRITICAL",
        "description": "Legacy Unix remote services with no authentication",
        "check_port": [512, 513, 514],
    },
    "DEV-01": {
        "title": "Modbus port not universally exposed",
        "standard": "IEC 62443-3-3 / NIST SP 800-82",
        "severity": "HIGH",
        "description": "Modbus TCP (502) should only be accessible to authorized hosts",
        "check_port": 502,
        "warn_if_open": True,
    },
    "DEV-02": {
        "title": "Siemens S7 port (102) not exposed",
        "standard": "IEC 62443-4-2",
        "severity": "CRITICAL",
        "description": "S7comm direct PLC access should be restricted to engineering workstations",
        "check_port": 102,
        "warn_if_open": True,
    },
    "DEV-03": {
        "title": "EtherNet/IP port not universally exposed",
        "standard": "IEC 62443-3-3",
        "severity": "HIGH",
        "description": "EtherNet/IP (44818) provides direct PLC control",
        "check_port": 44818,
        "warn_if_open": True,
    },
    "MON-01": {
        "title": "NTP time synchronization active",
        "standard": "NERC CIP-007 / IEC 62443",
        "severity": "MEDIUM",
        "description": "Accurate timestamps are critical for log correlation",
        "check_port": 123,
        "protocol": "udp",
    },
    "MON-02": {
        "title": "SNMP not using v1/v2c",
        "standard": "NIST SP 800-82 / CIS Controls",
        "severity": "HIGH",
        "description": "SNMPv1/v2c use community strings with no encryption. Use SNMPv3.",
        "check_port": 161,
        "warn_if_open": True,
    },
}


# ─────────────────────────────────────────────
# SCANNER
# ─────────────────────────────────────────────

def check_port_open(host: str, port: int, protocol: str = "tcp", timeout: float = 2.0) -> bool:
    """Check if a port is open"""
    try:
        if protocol == "udp":
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(timeout)
            sock.sendto(b'\x00', (host, port))
            try:
                sock.recvfrom(1024)
                return True
            except socket.timeout:
                return True  # UDP: no response often means open/filtered
        else:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            sock.close()
            return result == 0
    except Exception:
        return False


def run_check(check_id: str, check: Dict, target: str) -> Dict:
    """Run a single compliance check"""
    result = {
        "id": check_id,
        "title": check["title"],
        "standard": check["standard"],
        "severity": check["severity"],
        "status": "UNKNOWN",
        "details": "",
    }
    
    if check.get("manual"):
        result["status"] = "MANUAL"
        result["details"] = "Requires manual verification. Review firewall policies and network diagrams."
        return result
    
    ports = check.get("check_port", [])
    if isinstance(ports, int):
        ports = [ports]
    protocol = check.get("protocol", "tcp")
    warn_if_open = check.get("warn_if_open", False)
    
    open_ports = [p for p in ports if check_port_open(target, p, protocol)]
    
    if not open_ports:
        if warn_if_open:
            # Port should be restricted - not open is good
            result["status"] = "PASS"
            result["details"] = f"Port(s) {ports} not reachable from scanner location."
        else:
            # Port should be open (e.g., NTP) - not open might be a finding
            result["status"] = "WARN"
            result["details"] = f"Port(s) {ports} not responding — verify service is running."
    else:
        if warn_if_open:
            result["status"] = "FAIL"
            result["details"] = f"⚠️  Port(s) {open_ports} are OPEN and reachable. Restrict access immediately."
        else:
            result["status"] = "PASS"
            result["details"] = f"Service responding on port(s) {open_ports}."
    
    return result


# ─────────────────────────────────────────────
# REPORTING
# ─────────────────────────────────────────────

SEVERITY_ORDER = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
STATUS_EMOJI = {"FAIL": "❌", "PASS": "✅", "WARN": "⚠️", "MANUAL": "📋", "UNKNOWN": "❓"}


def print_report(results: List[Dict], target: str):
    """Print formatted compliance report to console"""
    total = len(results)
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    warned = sum(1 for r in results if r["status"] == "WARN")
    manual = sum(1 for r in results if r["status"] == "MANUAL")
    
    print("\n" + "="*80)
    print(f"  ICS/OT COMPLIANCE REPORT — @SiteQ8")
    print(f"  Target: {target} | Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)
    print(f"\n  SUMMARY: {passed} Pass | {failed} Fail | {warned} Warn | {manual} Manual")
    
    if total - manual > 0:
        score = round((passed / (total - manual)) * 100)
        print(f"  AUTOMATED SCORE: {score}% ({passed}/{total - manual} automated checks passed)")
    
    print("\n  FINDINGS:")
    print(f"  {'ID':8} {'Status':8} {'Severity':10} {'Title'}")
    print(f"  {'-'*8} {'-'*8} {'-'*10} {'-'*45}")
    
    for r in sorted(results, key=lambda x: (SEVERITY_ORDER.get(x["severity"], 9), x["status"] != "FAIL")):
        emoji = STATUS_EMOJI.get(r["status"], "?")
        print(f"  {r['id']:8} {emoji} {r['status']:6} {r['severity']:10} {r['title']}")
        if r["status"] in ("FAIL", "WARN"):
            print(f"           └─ {r['details']}")
    
    print("\n" + "="*80)
    
    # Critical findings callout
    critical_fails = [r for r in results if r["status"] == "FAIL" and r["severity"] == "CRITICAL"]
    if critical_fails:
        print(f"\n  🚨 CRITICAL FINDINGS REQUIRING IMMEDIATE ACTION ({len(critical_fails)}):")
        for r in critical_fails:
            print(f"     [{r['id']}] {r['title']}")
            print(f"           → {r['details']}")
    
    print()


def export_json_report(results: List[Dict], target: str, filepath: str):
    """Export results as JSON"""
    report = {
        "generated_at": datetime.now().isoformat(),
        "tool": "ICS/OT Compliance Checker v1.0",
        "author": "Ali AlEnezi (@SiteQ8)",
        "target": target,
        "summary": {
            "total": len(results),
            "pass": sum(1 for r in results if r["status"] == "PASS"),
            "fail": sum(1 for r in results if r["status"] == "FAIL"),
            "warn": sum(1 for r in results if r["status"] == "WARN"),
            "manual": sum(1 for r in results if r["status"] == "MANUAL"),
        },
        "results": results,
    }
    with open(filepath, "w") as f:
        json.dump(report, f, indent=2)
    print(f"  JSON report saved: {filepath}")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="ICS/OT Compliance Checker — Automated security baseline verification",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python checker.py --target 10.0.1.10
  python checker.py --target 192.168.1.100 --output report.json
  python checker.py --target 10.0.1.10 --profile ics-baseline

Author: Ali AlEnezi (@SiteQ8) | Site@hotmail.com
        """
    )
    parser.add_argument('--target', '-t', required=True, help='Target IP address or hostname')
    parser.add_argument('--output', '-o', help='Output JSON report file')
    parser.add_argument('--profile', '-p', default='ics-baseline',
                        choices=['ics-baseline', 'iot-baseline', 'ot-baseline'],
                        help='Compliance profile to use (default: ics-baseline)')
    parser.add_argument('--timeout', type=float, default=2.0, help='Connection timeout (default: 2.0s)')
    
    args = parser.parse_args()
    
    print("""
  ╔══════════════════════════════════════════════════════╗
  ║     ICS/OT Compliance Checker v1.0 — @SiteQ8        ║
  ║     IEC 62443 | NIST SP 800-82 | NERC CIP           ║
  ╚══════════════════════════════════════════════════════╝
    """)
    
    # Validate target
    try:
        socket.inet_aton(args.target)
    except socket.error:
        try:
            args.target = socket.gethostbyname(args.target)
        except socket.gaierror:
            print(f"  [ERROR] Cannot resolve target: {args.target}")
            sys.exit(1)
    
    print(f"  Running compliance checks against: {args.target}")
    print(f"  Profile: {args.profile} | Timeout: {args.timeout}s\n")
    
    results = []
    for check_id, check in CHECKS.items():
        print(f"  Checking [{check_id}] {check['title']}...", end=' ', flush=True)
        result = run_check(check_id, check, args.target)
        results.append(result)
        print(STATUS_EMOJI.get(result["status"], "?"))
    
    print_report(results, args.target)
    
    if args.output:
        export_json_report(results, args.target, args.output)


if __name__ == "__main__":
    main()
