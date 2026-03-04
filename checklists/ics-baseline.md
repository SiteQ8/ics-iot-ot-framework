# ICS/OT Security Baseline Checklist

**Document Type:** Audit Checklist  
**Version:** 1.0  
**Author:** Ali AlEnezi (@SiteQ8)  
**Standards:** IEC 62443, NIST SP 800-82, NERC CIP, CIS Controls

---

## How to Use This Checklist

- **Rating Scale:** ✅ Compliant | ❌ Non-Compliant | ⚠️ Partial | N/A Not Applicable
- Complete one checklist per site or per defined OT zone
- Document evidence for each control
- Non-compliant findings require a remediation plan with target date

---

## Section 1: Asset Inventory & Management

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| AST-01 | Complete inventory of all OT/ICS assets exists and is current (< 30 days) | ☐ | | |
| AST-02 | Asset inventory includes: hostname, IP, MAC, OS, firmware version, owner | ☐ | | |
| AST-03 | All assets are assigned a criticality classification (Critical/High/Medium/Low) | ☐ | | |
| AST-04 | Unauthorized devices are detected and alerted on within 24 hours | ☐ | | |
| AST-05 | Asset lifecycle process exists (procurement through decommission) | ☐ | | |
| AST-06 | End-of-life systems documented and have compensating controls | ☐ | | |

---

## Section 2: Network Security

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| NET-01 | OT network is physically or logically separated from IT/corporate network | ☐ | | |
| NET-02 | Industrial DMZ exists between OT and IT networks | ☐ | | |
| NET-03 | Firewalls deployed at all network zone boundaries | ☐ | | |
| NET-04 | Default-deny firewall policy implemented | ☐ | | |
| NET-05 | Firewall rule review conducted at least annually | ☐ | | |
| NET-06 | No direct internet connectivity from OT/control network | ☐ | | |
| NET-07 | Wireless networks in OT zones use WPA3-Enterprise or equivalent | ☐ | | |
| NET-08 | All OT network ports documented and unnecessary ports disabled | ☐ | | |
| NET-09 | Network traffic baseline established and monitored | ☐ | | |
| NET-10 | Passive network monitoring solution deployed in OT environment | ☐ | | |

---

## Section 3: Access Control & Identity

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| ACC-01 | All default credentials changed on all OT devices | ☐ | | |
| ACC-02 | Unique accounts for each user (no shared accounts) | ☐ | | |
| ACC-03 | Role-based access control (RBAC) implemented | ☐ | | |
| ACC-04 | Least privilege principle enforced | ☐ | | |
| ACC-05 | MFA required for all remote access | ☐ | | |
| ACC-06 | MFA required for all privileged/admin accounts | ☐ | | |
| ACC-07 | Account review conducted quarterly | ☐ | | |
| ACC-08 | Dormant accounts (90+ days) automatically disabled | ☐ | | |
| ACC-09 | Vendor/third-party access is time-limited and supervised | ☐ | | |
| ACC-10 | All privileged sessions recorded (PAM) | ☐ | | |
| ACC-11 | Password policy enforced: min 14 chars, complexity, 90-day rotation | ☐ | | |
| ACC-12 | Emergency/break-glass accounts exist with dual-auth procedures | ☐ | | |

---

## Section 4: Device Hardening

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| DEV-01 | All PLCs/RTUs have logic protection/write protection enabled | ☐ | | |
| DEV-02 | PLC/RTU configuration baseline documented and stored securely | ☐ | | |
| DEV-03 | HMI/EWS systems not used for email, internet browsing | ☐ | | |
| DEV-04 | Application whitelisting deployed on HMIs and EWS | ☐ | | |
| DEV-05 | USB ports disabled on OT workstations (or strictly controlled) | ☐ | | |
| DEV-06 | Unnecessary services disabled on all OT servers/workstations | ☐ | | |
| DEV-07 | Host-based firewalls enabled on Windows OT systems | ☐ | | |
| DEV-08 | Antivirus/EDR deployed on supported platforms | ☐ | | |
| DEV-09 | Screen lock configured (max 5 minutes inactivity) | ☐ | | |
| DEV-10 | NTP synchronization configured and working on all OT systems | ☐ | | |

---

## Section 5: Patch & Vulnerability Management

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| PAT-01 | Patch management process for OT systems documented and followed | ☐ | | |
| PAT-02 | Vendor security advisories monitored (ICS-CERT, vendor portals) | ☐ | | |
| PAT-03 | Patches tested in staging environment before production deployment | ☐ | | |
| PAT-04 | Firmware versions current or EOL risk accepted and documented | ☐ | | |
| PAT-05 | Vulnerability scanning conducted (passive where active not safe) | ☐ | | |
| PAT-06 | Risk-based prioritization used for patch deployment | ☐ | | |

---

## Section 6: Monitoring & Logging

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| MON-01 | Security event logging enabled on all OT systems | ☐ | | |
| MON-02 | Logs centrally collected in SIEM or log management system | ☐ | | |
| MON-03 | Log retention meets minimum 12-month requirement | ☐ | | |
| MON-04 | Alerts configured for: new devices, PLC changes, auth failures | ☐ | | |
| MON-05 | 24/7 monitoring capability for P1/P2 OT security events | ☐ | | |
| MON-06 | OT-aware monitoring tool deployed (Dragos, Claroty, Nozomi, etc.) | ☐ | | |
| MON-07 | Incident response plan includes OT-specific procedures | ☐ | | |

---

## Section 7: Physical Security

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| PHY-01 | Control rooms require badge/PIN access | ☐ | | |
| PHY-02 | Server/network equipment rooms require two-factor access | ☐ | | |
| PHY-03 | CCTV coverage of control areas, 90-day retention | ☐ | | |
| PHY-04 | Visitor policy exists with mandatory escort requirement | ☐ | | |
| PHY-05 | Removable media policy enforced (scan before use) | ☐ | | |
| PHY-06 | Cable management prevents unauthorized physical tapping | ☐ | | |

---

## Section 8: Incident Response & Recovery

| ID | Control | Status | Evidence | Notes |
|----|---------|--------|----------|-------|
| INC-01 | OT-specific incident response plan documented and current | ☐ | | |
| INC-02 | ICS incident response plan tested (tabletop/simulation) annually | ☐ | | |
| INC-03 | Backups of all PLC logic, HMI configs, SCADA databases | ☐ | | |
| INC-04 | Backups stored offline or in isolated network | ☐ | | |
| INC-05 | Backup restoration tested within last 12 months | ☐ | | |
| INC-06 | Contact list current: ICS-CERT, vendors, regulators, insurance | ☐ | | |
| INC-07 | Out-of-band communication plan for OT incidents | ☐ | | |

---

## Scoring Summary

| Section | Controls | Compliant | Non-Compliant | Partial | N/A |
|---------|----------|-----------|---------------|---------|-----|
| Asset Inventory | 6 | | | | |
| Network Security | 10 | | | | |
| Access Control | 12 | | | | |
| Device Hardening | 10 | | | | |
| Patch Management | 6 | | | | |
| Monitoring & Logging | 7 | | | | |
| Physical Security | 6 | | | | |
| Incident Response | 7 | | | | |
| **TOTAL** | **64** | | | | |

**Compliance Score:** ___ / 64 = ____%

---

## Remediation Tracker

| Finding ID | Control | Risk Level | Remediation Action | Owner | Target Date | Status |
|------------|---------|------------|-------------------|-------|-------------|--------|
| | | | | | | |

---

*Checklist completed by:* ______________________  
*Date:* ______________________  
*Reviewed by:* ______________________  
*Next review date:* ______________________
