#!/usr/bin/env python3
"""
ICS/OT Asset Inventory Tool
Author: Ali AlEnezi (@SiteQ8)
Description: Passive and active asset discovery for OT/ICS networks
             Supports Modbus, DNP3, OPC-UA, BACnet fingerprinting
"""

import argparse
import json
import csv
import ipaddress
import socket
import struct
import threading
import time
import logging
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass, field, asdict

# Optional imports (install with requirements.txt)
try:
    from pymodbus.client import ModbusTcpClient
    MODBUS_AVAILABLE = True
except ImportError:
    MODBUS_AVAILABLE = False
    
try:
    from opcua import Client as OpcClient
    OPCUA_AVAILABLE = True
except ImportError:
    OPCUA_AVAILABLE = False

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class OTAsset:
    """Represents a discovered OT/ICS asset"""
    ip_address: str
    hostname: Optional[str] = None
    mac_address: Optional[str] = None
    open_ports: List[int] = field(default_factory=list)
    protocols: List[str] = field(default_factory=list)
    vendor: Optional[str] = None
    device_type: Optional[str] = None
    firmware_version: Optional[str] = None
    model: Optional[str] = None
    serial_number: Optional[str] = None
    description: Optional[str] = None
    risk_level: str = "UNKNOWN"
    first_seen: str = field(default_factory=lambda: datetime.now().isoformat())
    last_seen: str = field(default_factory=lambda: datetime.now().isoformat())
    notes: str = ""


# Port-to-protocol mapping for OT environments
OT_PORTS = {
    20000: "DNP3",
    44818: "EtherNet/IP",
    502:   "Modbus TCP",
    4840:  "OPC-UA",
    102:   "S7comm (Siemens)",
    47808: "BACnet/IP",
    2404:  "IEC 60870-5-104",
    4000:  "SRTP (GE SRTP)",
    2222:  "EtherNet/IP UDP",
    1089:  "FF HSE",
    1090:  "FF HSE",
    18245: "GE-SRTP",
    18246: "GE-SRTP",
    4843:  "OPC-UA HTTPS",
    1962:  "PCWorx (Phoenix Contact)",
    9600:  "OMRON FINS",
    34962: "PROFINET",
    34964: "PROFINET",
    2455:  "WAGO Modbus",
    1541:  "Foxboro",
    1200:  "Mitsubishi MELSEC",
    5007:  "Tridium Niagara",
    1911:  "Niagara Fox",
}

# Risk scoring based on exposed protocols
PROTOCOL_RISK = {
    "Modbus TCP":    "HIGH",    # No authentication by design
    "DNP3":          "HIGH",    # Limited auth in older versions
    "S7comm":        "CRITICAL", # Direct PLC access
    "EtherNet/IP":   "HIGH",
    "OPC-UA":        "MEDIUM",  # Has security modes
    "BACnet/IP":     "MEDIUM",
    "IEC 60870-5-104": "HIGH",
    "PROFINET":      "HIGH",
}


def resolve_hostname(ip: str) -> Optional[str]:
    """Reverse DNS lookup"""
    try:
        return socket.gethostbyaddr(ip)[0]
    except socket.herror:
        return None


def scan_port(ip: str, port: int, timeout: float = 1.0) -> bool:
    """Check if TCP port is open"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0
    except Exception:
        return False


def fingerprint_modbus(ip: str, port: int = 502) -> Dict:
    """Query Modbus device identification (Function Code 43)"""
    info = {}
    if not MODBUS_AVAILABLE:
        return info
    try:
        client = ModbusTcpClient(ip, port=port, timeout=3)
        if client.connect():
            # Read device identification
            rr = client.read_device_information()
            if not rr.isError():
                objects = rr.information
                info['vendor'] = objects.get(0, b'').decode('utf-8', errors='ignore').strip()
                info['product_code'] = objects.get(1, b'').decode('utf-8', errors='ignore').strip()
                info['firmware'] = objects.get(2, b'').decode('utf-8', errors='ignore').strip()
            client.close()
    except Exception as e:
        logger.debug(f"Modbus fingerprint failed for {ip}: {e}")
    return info


def fingerprint_opcua(ip: str, port: int = 4840) -> Dict:
    """Query OPC-UA server information"""
    info = {}
    if not OPCUA_AVAILABLE:
        return info
    try:
        url = f"opc.tcp://{ip}:{port}"
        client = OpcClient(url)
        client.session_timeout = 3000
        client.connect()
        node = client.get_server_node()
        info['product_name'] = str(node.get_child(["0:ServerStatus", "0:BuildInfo", "0:ProductName"]).get_value())
        info['software_version'] = str(node.get_child(["0:ServerStatus", "0:BuildInfo", "0:SoftwareVersion"]).get_value())
        info['manufacturer'] = str(node.get_child(["0:ServerStatus", "0:BuildInfo", "0:ManufacturerName"]).get_value())
        client.disconnect()
    except Exception as e:
        logger.debug(f"OPC-UA fingerprint failed for {ip}: {e}")
    return info


def determine_device_type(open_ports: List[int]) -> str:
    """Guess device type from open ports"""
    if 102 in open_ports:
        return "Siemens PLC"
    if 502 in open_ports and 44818 in open_ports:
        return "PLC/Controller"
    if 502 in open_ports and 4840 in open_ports:
        return "SCADA Server / PLC"
    if 4840 in open_ports and 1433 in open_ports:
        return "SCADA/Historian Server"
    if 47808 in open_ports:
        return "BACnet Building Controller"
    if 20000 in open_ports:
        return "RTU / IED"
    if 502 in open_ports:
        return "Modbus Device (PLC/RTU/Sensor)"
    if 4840 in open_ports:
        return "OPC-UA Enabled Device"
    return "Unknown OT Device"


def calculate_risk(asset: OTAsset) -> str:
    """Calculate overall risk level for asset"""
    risk_scores = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1, "UNKNOWN": 0}
    max_risk = 0
    for protocol in asset.protocols:
        level = PROTOCOL_RISK.get(protocol, "LOW")
        if risk_scores[level] > max_risk:
            max_risk = risk_scores[level]
    score_to_level = {4: "CRITICAL", 3: "HIGH", 2: "MEDIUM", 1: "LOW", 0: "UNKNOWN"}
    return score_to_level[max_risk]


def scan_host(ip: str, ports: List[int] = None, timeout: float = 1.0) -> Optional[OTAsset]:
    """Scan a single host for OT presence"""
    if ports is None:
        ports = list(OT_PORTS.keys())
    
    open_ports = []
    for port in ports:
        if scan_port(ip, port, timeout):
            open_ports.append(port)
    
    if not open_ports:
        return None
    
    asset = OTAsset(ip_address=ip)
    asset.open_ports = sorted(open_ports)
    asset.protocols = [OT_PORTS[p] for p in open_ports if p in OT_PORTS]
    asset.hostname = resolve_hostname(ip)
    asset.device_type = determine_device_type(open_ports)
    
    # Fingerprinting
    if 502 in open_ports:
        modbus_info = fingerprint_modbus(ip)
        if modbus_info.get('vendor'):
            asset.vendor = modbus_info['vendor']
        if modbus_info.get('firmware'):
            asset.firmware_version = modbus_info['firmware']
    
    if 4840 in open_ports:
        opcua_info = fingerprint_opcua(ip)
        if opcua_info.get('manufacturer') and not asset.vendor:
            asset.vendor = opcua_info['manufacturer']
        if opcua_info.get('product_name'):
            asset.model = opcua_info['product_name']
    
    asset.risk_level = calculate_risk(asset)
    
    logger.info(f"[FOUND] {ip} | {asset.device_type} | Protocols: {', '.join(asset.protocols)} | Risk: {asset.risk_level}")
    return asset


def scan_network(network_cidr: str, threads: int = 20, timeout: float = 1.0) -> List[OTAsset]:
    """Scan an entire network range for OT devices"""
    network = ipaddress.ip_network(network_cidr, strict=False)
    hosts = list(network.hosts())
    
    logger.info(f"Starting OT asset discovery on {network_cidr} ({len(hosts)} hosts)")
    logger.info(f"Scanning {len(OT_PORTS)} OT-specific ports...")
    
    assets = []
    lock = threading.Lock()
    semaphore = threading.Semaphore(threads)
    
    def scan_worker(ip):
        with semaphore:
            asset = scan_host(str(ip), timeout=timeout)
            if asset:
                with lock:
                    assets.append(asset)
    
    thread_list = []
    for host in hosts:
        t = threading.Thread(target=scan_worker, args=(host,))
        thread_list.append(t)
        t.start()
    
    for t in thread_list:
        t.join()
    
    logger.info(f"Discovery complete. Found {len(assets)} OT devices.")
    return assets


def export_json(assets: List[OTAsset], filepath: str):
    """Export inventory to JSON"""
    data = {
        "generated_at": datetime.now().isoformat(),
        "generated_by": "ICS/OT Asset Inventory Tool v1.0",
        "author": "Ali AlEnezi (@SiteQ8)",
        "total_assets": len(assets),
        "risk_summary": {
            "CRITICAL": sum(1 for a in assets if a.risk_level == "CRITICAL"),
            "HIGH": sum(1 for a in assets if a.risk_level == "HIGH"),
            "MEDIUM": sum(1 for a in assets if a.risk_level == "MEDIUM"),
            "LOW": sum(1 for a in assets if a.risk_level == "LOW"),
        },
        "assets": [asdict(a) for a in assets]
    }
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    logger.info(f"JSON report saved to {filepath}")


def export_csv(assets: List[OTAsset], filepath: str):
    """Export inventory to CSV"""
    if not assets:
        return
    fieldnames = list(asdict(assets[0]).keys())
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for asset in assets:
            row = asdict(asset)
            row['open_ports'] = ', '.join(map(str, row['open_ports']))
            row['protocols'] = ', '.join(row['protocols'])
            writer.writerow(row)
    logger.info(f"CSV report saved to {filepath}")


def print_summary(assets: List[OTAsset]):
    """Print summary table to console"""
    print("\n" + "="*90)
    print(f"  ICS/OT ASSET INVENTORY REPORT — Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("="*90)
    print(f"  Total OT Assets Found: {len(assets)}")
    
    critical = [a for a in assets if a.risk_level == "CRITICAL"]
    high = [a for a in assets if a.risk_level == "HIGH"]
    
    if critical:
        print(f"\n  ⚠️  CRITICAL RISK DEVICES ({len(critical)}):")
        for a in critical:
            print(f"     {a.ip_address:16} | {a.device_type:30} | {', '.join(a.protocols)}")
    
    if high:
        print(f"\n  ⚡ HIGH RISK DEVICES ({len(high)}):")
        for a in high:
            print(f"     {a.ip_address:16} | {a.device_type:30} | {', '.join(a.protocols)}")
    
    print("\n  All Assets:")
    print(f"  {'IP':16} {'Hostname':25} {'Type':28} {'Risk':10} {'Protocols'}")
    print(f"  {'-'*16} {'-'*25} {'-'*28} {'-'*10} {'-'*30}")
    for a in sorted(assets, key=lambda x: x.ip_address):
        hostname = (a.hostname or '')[:24]
        dev_type = (a.device_type or '')[:27]
        protocols = ', '.join(a.protocols)[:40]
        print(f"  {a.ip_address:16} {hostname:25} {dev_type:28} {a.risk_level:10} {protocols}")
    print("="*90 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="ICS/OT Asset Inventory Tool — Discover and catalog OT devices",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python inventory.py --network 10.0.1.0/24
  python inventory.py --network 192.168.100.0/24 --output inventory.json --format json
  python inventory.py --target 10.0.1.10 --output device_report.csv --format csv
  python inventory.py --network 10.0.0.0/16 --threads 50 --timeout 0.5

Author: Ali AlEnezi (@SiteQ8) | Site@hotmail.com
        """
    )
    parser.add_argument('--network', '-n', help='Network CIDR to scan (e.g., 10.0.1.0/24)')
    parser.add_argument('--target', '-t', help='Single target IP address')
    parser.add_argument('--output', '-o', default='ot_inventory', help='Output filename (without extension)')
    parser.add_argument('--format', '-f', choices=['json', 'csv', 'both'], default='both', help='Output format')
    parser.add_argument('--threads', type=int, default=20, help='Number of scan threads (default: 20)')
    parser.add_argument('--timeout', type=float, default=1.0, help='Port scan timeout in seconds (default: 1.0)')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    if not args.network and not args.target:
        parser.error("Specify --network or --target")
    
    print("""
  ██╗ ██████╗███████╗    ██╗ ██████╗ ████████╗    ███████╗ ██████╗ █████╗ ███╗  ██╗
  ██║██╔════╝██╔════╝   ██╔╝██╔═══██╗╚══██╔══╝   ██╔════╝██╔════╝██╔══██╗████╗ ██║
  ██║██║     ███████╗  ██╔╝ ██║   ██║   ██║      ███████╗██║     ███████║██╔██╗██║
  ██║██║     ╚════██║ ██╔╝  ██║   ██║   ██║      ╚════██║██║     ██╔══██║██║╚████║
  ██║╚██████╗███████║██╔╝   ╚██████╔╝   ██║      ███████║╚██████╗██║  ██║██║ ╚███║
  ╚═╝ ╚═════╝╚══════╝╚═╝     ╚═════╝    ╚═╝      ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚══╝
  ICS/OT Asset Inventory Tool v1.0 — @SiteQ8
    """)
    
    assets = []
    
    if args.target:
        asset = scan_host(args.target, timeout=args.timeout)
        if asset:
            assets = [asset]
        else:
            logger.info(f"No OT services detected on {args.target}")
    
    elif args.network:
        assets = scan_network(args.network, threads=args.threads, timeout=args.timeout)
    
    if assets:
        print_summary(assets)
        
        if args.format in ('json', 'both'):
            export_json(assets, f"{args.output}.json")
        
        if args.format in ('csv', 'both'):
            export_csv(assets, f"{args.output}.csv")
    else:
        logger.info("No OT assets found in the scanned range.")


if __name__ == "__main__":
    main()
