# Network Security Controls for ICS/OT Environments

**Control Domain:** Network Security  
**Version:** 1.0  
**Author:** Ali AlEnezi (@SiteQ8)  
**Standards Alignment:** IEC 62443-3-3, NIST SP 800-82, NERC CIP-005

---

## NS-01: Network Segmentation and Zoning

### Control Statement
ICS/OT networks SHALL be segmented from corporate IT networks and the internet using a Defense-in-Depth architecture with clearly defined security zones.

### Implementation Requirements

**Zone Architecture:**
```
[Internet]
    │
[Firewall L1]
    │
[DMZ Zone] ── Historian, Jump Server, Patch Server
    │
[Firewall L2]
    │
[Control Network Zone L3] ── Operator HMI, Engineering Workstations
    │
[Process Control Zone L2] ── DCS, SCADA Servers, PLCs
    │
[Field Zone L1] ── RTUs, Field Devices, Sensors
    │
[Safety Zone L0] ── Safety Instrumented Systems (SIS)
```

**Purdue Model / ISA-95 Alignment:**
| Level | Zone | Devices |
|-------|------|---------|
| 0 | Process | Sensors, Actuators |
| 1 | Field | PLCs, RTUs |
| 2 | Control | SCADA/DCS, HMIs |
| 3 | Site Operations | Historians, Batch Mgmt |
| 3.5 | DMZ | Firewalls, Jump Hosts |
| 4 | Business | ERP, Corporate IT |

### Technical Controls
- Deploy industrial firewalls (Fortinet, Palo Alto, Cisco) at each zone boundary
- Implement unidirectional gateways (data diodes) where applicable
- Use VLAN segmentation within zones
- Enforce strict inter-zone traffic rules — default DENY all

---

## NS-02: Industrial Firewall Rules

### Control Statement
All traffic crossing security zone boundaries SHALL be explicitly permitted via firewall rules. All other traffic SHALL be denied by default.

### Recommended Baseline Rules

```yaml
# ICS Firewall Baseline Policy
default_policy: DENY

allowed_inbound_to_control_zone:
  - source: DMZ
    destination: HMI_Servers
    protocol: OPC-UA
    port: 4840
    action: ALLOW
    log: true

  - source: DMZ
    destination: Historian
    protocol: TCP
    port: 1433  # SQL
    action: ALLOW
    log: true

  - source: DMZ
    destination: Engineering_WS
    protocol: RDP
    port: 3389
    action: ALLOW
    mfa_required: true
    log: true

denied_always:
  - source: ANY
    destination: SIS_Zone
    action: DENY
    log: true
    alert: true

  - source: Internet
    destination: ANY_ICS
    action: DENY
    log: true
    alert: CRITICAL
```

### Prohibited Protocols in OT Zones
- Telnet (use SSH)
- FTP (use SFTP)
- HTTP (use HTTPS)
- SNMPv1/v2 (use SNMPv3)
- RDP without MFA

---

## NS-03: Remote Access Security

### Control Statement
All remote access to ICS/OT environments SHALL be performed through a secure, authenticated, monitored jump server or industrial DMZ. Direct VPN tunnels to the OT network are PROHIBITED.

### Architecture

```
[Remote User]
     │ (MFA Required)
     ▼
[VPN Gateway] ──► [Jump Server in DMZ]
                         │
                   [Session Recording]
                         │
               ┌─────────┴─────────┐
               ▼                   ▼
        [Control Zone]      [Engineering Zone]
```

### Requirements
- All sessions MUST be recorded and stored for minimum 90 days
- MFA mandatory for all remote sessions
- Time-limited session tokens (max 8 hours)
- Vendor remote access requires separate credentials and pre-approval
- Privileged Access Workstations (PAW) for admin connections
- Concurrent sessions limited to 1 per user

---

## NS-04: Wireless Security

### Control Statement
Wireless networks in ICS/OT environments SHALL be strictly controlled. Consumer Wi-Fi standards are PROHIBITED in process control areas.

### Requirements
- Use WPA3-Enterprise with 802.1X authentication
- Separate SSIDs for OT wireless with VLAN isolation
- Deploy WIDS/WIPS to detect rogue access points
- Industrial wireless: ISA100.11a or WirelessHART preferred
- Wireless devices require MAC address whitelisting
- Regular RF surveys to detect unauthorized APs

### Prohibited
- WEP, WPA, WPA2-PSK in OT environments
- Consumer-grade wireless routers
- Bluetooth without formal risk assessment
- Personal mobile hotspots in control rooms

---

## NS-05: Protocol Whitelisting and Deep Packet Inspection

### Control Statement
ICS-specific protocols SHALL be inspected and validated to ensure only legitimate commands and data are transmitted.

### Supported DPI for ICS Protocols
| Protocol | Port | DPI Capability |
|----------|------|----------------|
| Modbus TCP | 502 | Function code validation |
| DNP3 | 20000 | Request/response validation |
| IEC 60870-5-104 | 2404 | ASDU type filtering |
| OPC-UA | 4840 | Session/subscription control |
| EtherNet/IP | 44818 | CIP service filtering |
| BACnet | 47808 | Object type filtering |
| PROFINET | 34962 | I/O data validation |

### Anomaly Detection Rules
```
ALERT: Modbus function code > 6 from unknown source
ALERT: DNP3 direct operate command outside maintenance window
ALERT: New OPC-UA session from unregistered client
ALERT: Unusual polling frequency (>10x baseline)
ALERT: Write commands to SIS from non-engineering workstation
```

---

## NS-06: Network Monitoring and Traffic Baseline

### Control Statement
Continuous network monitoring SHALL be deployed in all ICS/OT environments with anomaly detection capabilities.

### Recommended Monitoring Stack
- **Passive Network Monitoring:** Claroty, Dragos, Nozomi Networks, Tenable OT
- **SIEM Integration:** Splunk ES, IBM QRadar, Microsoft Sentinel
- **Log Retention:** Minimum 12 months for OT events
- **Alerting:** 24/7 SOC coverage or automated escalation

### Key Metrics to Monitor
- New device detection on OT network
- Changes to PLC/RTU configuration
- Unusual inter-zone traffic patterns
- Protocol anomalies and command injection attempts
- Authentication failures
- USB/removable media insertion events

---

## References

- NIST SP 800-82 Rev. 3 — Guide to Operational Technology (OT) Security
- IEC 62443-3-3 — System security requirements and security levels
- NERC CIP-005 — Electronic Security Perimeters
- CISA ICS-CERT Best Practices
- SANS ICS Security Curriculum
