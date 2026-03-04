# 🛡️ ICS/IoT/OT Hardening Framework

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Version](https://img.shields.io/badge/version-1.0.0-green.svg)
![Maintained](https://img.shields.io/badge/maintained-yes-brightgreen.svg)
![ICS](https://img.shields.io/badge/ICS-Hardening-orange.svg)
![OT](https://img.shields.io/badge/OT-Security-red.svg)

**A comprehensive security hardening framework for Industrial Control Systems (ICS), Internet of Things (IoT), and Operational Technology (OT) environments.**

*Developed by [Ali AlEnezi](mailto:Site@hotmail.com) — [@SiteQ8](https://github.com/SiteQ8)*

</div>

---

## 📌 Overview

The **ICS/IoT/OT Hardening Framework** provides structured security controls, step-by-step implementation guides, automation tools, and audit checklists to protect operational technology environments from cyber threats.

This framework aligns with internationally recognized standards including:
- **NIST SP 800-82** (Guide to ICS Security)
- **IEC 62443** (Industrial Automation and Control Systems Security)
- **NERC CIP** (Critical Infrastructure Protection)
- **MITRE ATT&CK for ICS**
- **CIS Controls**
- **ISA/IEC 62443**

---

## 🏗️ Framework Structure

```
ics-iot-ot-framework/
├── 📁 controls/              # Security control definitions
│   ├── access-control.md
│   ├── device-hardening.md
│   ├── network-security.md
│   ├── monitoring-logging.md
│   ├── patch-management.md
│   └── incident-response.md
├── 📁 guides/                # Step-by-step implementation guides
│   ├── plc-hardening.md
│   ├── scada-hardening.md
│   ├── hmi-hardening.md
│   ├── network-segmentation.md
│   ├── iot-device-hardening.md
│   └── remote-access-security.md
├── 📁 tools/                 # Automation & assessment tools
│   ├── asset-inventory/
│   ├── compliance-checker/
│   └── network-scanner/
├── 📁 checklists/            # Audit & baseline checklists
│   ├── ics-baseline.md
│   ├── iot-baseline.md
│   └── ot-baseline.md
├── 📁 policies/              # Security policy templates
│   ├── acceptable-use.md
│   ├── change-management.md
│   └── vendor-access.md
├── 📁 templates/             # Reporting & documentation templates
│   ├── risk-assessment.md
│   └── incident-report.md
└── 📁 docs/                  # Framework documentation
    ├── getting-started.md
    ├── architecture.md
    └── glossary.md
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Network access to target OT/ICS environment
- Administrative privileges on target systems

### Installation

```bash
git clone https://github.com/SiteQ8/ics-iot-ot-framework.git
cd ics-iot-ot-framework
pip install -r requirements.txt
```

### Run Compliance Checker

```bash
cd tools/compliance-checker
python checker.py --target <IP_RANGE> --profile ics-baseline
```

### Run Asset Inventory

```bash
cd tools/asset-inventory
python inventory.py --network <NETWORK_CIDR> --output report.json
```

---

## 🔐 Security Controls

| Domain | Controls | Coverage |
|--------|----------|----------|
| Access Control | IAM, MFA, PAM | ✅ Full |
| Network Security | Segmentation, Firewall, DMZ | ✅ Full |
| Device Hardening | PLCs, RTUs, HMIs, IoT | ✅ Full |
| Monitoring & Logging | SIEM, IDS, Audit Logs | ✅ Full |
| Patch Management | Vulnerability & Updates | ✅ Full |
| Incident Response | Detection, Containment | ✅ Full |
| Physical Security | Access, Environment | ✅ Full |
| Vendor Management | Third-party Access | ✅ Full |

---

## 📋 Supported Technologies

### ICS/SCADA
- Siemens SIMATIC S7 Series
- Rockwell Allen-Bradley PLCs
- Schneider Electric Modicon
- GE iFIX / Proficy
- Inductive Automation Ignition
- Wonderware InTouch

### IoT Protocols
- Modbus TCP/RTU
- DNP3
- IEC 61850
- OPC-UA / OPC-DA
- BACnet
- MQTT / AMQP
- PROFINET / PROFIBUS

### Network Equipment
- Cisco Industrial Ethernet
- Hirschmann / Belden
- Moxa Industrial Switches
- Fortinet FortiGate (OT)

---

## 🗺️ Threat Coverage (MITRE ATT&CK for ICS)

| Tactic | Techniques Covered |
|--------|--------------------|
| Initial Access | Spearphishing, External Remote Services, Drive-by Compromise |
| Execution | Scripting, Command-Line Interface, Native API |
| Persistence | Modify Program, System Firmware, Valid Accounts |
| Evasion | Masquerading, Rootkit, Indicator Removal |
| Discovery | Remote System Discovery, Network Sniffing |
| Lateral Movement | Remote Services, Exploitation of Remote Services |
| Collection | Automated Collection, Screen Capture |
| Inhibit Response | Block Reporting, Activate Firmware Update Mode |
| Impair Process Control | Modify Control Logic, Spoof Reporting Message |

---

## 📖 Documentation

- [Getting Started Guide](docs/getting-started.md)
- [Framework Architecture](docs/architecture.md)
- [Glossary of Terms](docs/glossary.md)

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting pull requests.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-control`)
3. Commit your changes (`git commit -m 'Add new PLC hardening control'`)
4. Push to the branch (`git push origin feature/new-control`)
5. Open a Pull Request

---

## ⚠️ Disclaimer

This framework is intended for **authorized use only**. Always obtain proper authorization before performing any security assessments. The authors are not responsible for misuse or damages caused by using this framework.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 📬 Contact

**Ali AlEnezi**
- GitHub: [@SiteQ8](https://github.com/SiteQ8)
- Email: [Site@hotmail.com](mailto:Site@hotmail.com)

---

<div align="center">
⭐ If this framework helped secure your OT environment, please give it a star!
</div>
