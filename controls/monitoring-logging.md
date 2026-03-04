# Monitoring & Logging Controls for ICS/OT Environments

**Control Domain:** Security Monitoring & Incident Detection  
**Version:** 1.0  
**Author:** Ali AlEnezi (@SiteQ8)  
**Standards Alignment:** NERC CIP-007, IEC 62443-3-3 SR 6.1/6.2, NIST SP 800-92

---

## ML-01: Security Event Logging

### Control Statement
All ICS/OT systems SHALL generate security event logs and forward them to a centralized log management system.

### Minimum Log Requirements by Device Type

| Device | Log Events | Retention |
|--------|-----------|-----------|
| Firewall | Allow/Deny, Auth, Config changes | 12 months |
| HMI/EWS | Login/Logout, Alarms, Config changes | 12 months |
| PLC/RTU | Logic downloads, Mode changes, Setpoint writes | 12 months |
| Jump Server | All sessions, Commands executed | 24 months |
| SCADA Server | Database changes, User actions, Connections | 12 months |
| Network Switches | Port status changes, MAC changes | 6 months |
| Historian | Read/Write access, Query logs | 6 months |

### Log Format Standard (CEF)

```
CEF:0|Vendor|Product|Version|EventID|Name|Severity|
    src=192.168.10.5 dst=10.0.1.20 spt=502 dpt=502
    proto=TCP act=PERMIT msg=Modbus_Write_Coil
    cs1=PLC_Line1 cs1Label=AssetName
    cs2=SetpointWrite cs2Label=CommandType
    rt=1704067200000
```

---

## ML-02: OT-Specific Detection Rules (SIEM)

### Splunk SPL Queries

```spl
# Detect new devices on OT network
index=ot_network sourcetype=network_discovery
| stats min(_time) as first_seen by src_ip, mac_address
| where first_seen > relative_time(now(), "-24h")
| lookup asset_inventory mac_address OUTPUT known_asset
| where isnull(known_asset)
| alert

# Detect PLC logic modification outside change window
index=ot_logs sourcetype=plc_audit action="LogicDownload"
| eval change_window=if(
    strftime(_time,"%H")>="08" AND strftime(_time,"%H")<="17"
    AND strftime(_time,"%A") IN ("Monday","Tuesday","Wednesday","Thursday"),
    "AUTHORIZED","UNAUTHORIZED")
| where change_window="UNAUTHORIZED"
| alert priority=HIGH

# Modbus write command spike detection
index=ot_network sourcetype=modbus_dpi function_code IN (5,6,15,16)
| bucket span=5m _time
| stats count by _time, src_ip, dest_ip
| streamstats window=12 avg(count) as avg_count stdev(count) as std_count by src_ip
| eval zscore=abs((count-avg_count)/if(std_count=0,1,std_count))
| where zscore>3
| alert priority=MEDIUM

# Detect unauthorized remote access
index=ot_logs sourcetype=vpn_logs OR sourcetype=jump_server
| search user!="*@company.com"
| stats count by user, src_ip, dest_ip, session_duration
| alert
```

### Sigma Rules

```yaml
title: PLC Configuration Change Outside Maintenance Window
id: 7a8f3c21-1234-5678-abcd-ef0123456789
status: stable
description: Detects configuration downloads to PLCs outside approved maintenance windows
author: Ali AlEnezi (@SiteQ8)
date: 2025/01/01
references:
  - https://attack.mitre.org/techniques/T0843/
logsource:
  category: ot_audit
  product: plc
detection:
  selection:
    EventType: 'LogicDownload'
    Action: 'Write'
  filter_maintenance:
    WorkingHours: true
    ChangeTicket|exists: true
  condition: selection and not filter_maintenance
level: high
tags:
  - attack.ics
  - attack.t0843
```

---

## ML-03: Network Anomaly Detection

### Baseline Metrics to Establish
- Normal communication pairs (src/dst IP matrix)
- Normal protocol distribution per segment
- Normal polling frequencies for each field device
- Normal session durations
- Normal data volumes per historian tag

### Alert Thresholds
```yaml
anomaly_detection:
  new_communication_pair:
    threshold: ANY
    severity: HIGH
    
  protocol_deviation:
    threshold: ANY unexpected protocol
    severity: CRITICAL
    
  polling_frequency_spike:
    threshold: 300% above baseline
    severity: MEDIUM
    
  scan_detection:
    threshold: >10 unique dst ports in 60 seconds
    severity: CRITICAL
    
  modbus_broadcast:
    threshold: ANY broadcast address write
    severity: HIGH
```

---

## ML-04: Security Operations Center (SOC) Procedures

### OT Incident Severity Matrix

| Severity | Definition | Response Time | Example |
|----------|-----------|---------------|---------|
| P1 Critical | Active attack on safety systems | Immediate | SIS tampering detected |
| P2 High | Active attack on control systems | 15 minutes | PLC logic modification |
| P3 Medium | Suspicious activity, no impact | 1 hour | Unusual scanning detected |
| P4 Low | Policy violation, informational | 4 hours | USB insertion on HMI |

### Escalation Path
```
Alert → SOC Tier 1 (acknowledge, initial triage)
     → SOC Tier 2 (investigation, OT context)
     → OT Security Engineer (technical response)
     → OT Operations Manager (business decision)
     → CISO / Crisis Team (major incidents)
     → ICS-CERT / Regulatory (as required)
```

---

## References
- NERC CIP-007-6: Systems Security Management
- IEC 62443-3-3: SR 6.1 Audit Log Accessibility, SR 6.2 Continuous Monitoring
- NIST SP 800-92: Guide to Computer Security Log Management
- SANS ICS Security: Monitoring for ICS Environments
