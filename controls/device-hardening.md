# Device Hardening Controls for ICS/OT/IoT

**Control Domain:** Endpoint & Device Security  
**Version:** 1.0  
**Author:** Ali AlEnezi (@SiteQ8)  
**Standards Alignment:** IEC 62443-4-2, NIST SP 800-82, CIS Benchmarks

---

## DH-01: PLC / RTU Hardening

### Control Statement
All Programmable Logic Controllers (PLCs) and Remote Terminal Units (RTUs) SHALL be hardened before deployment and regularly audited for configuration drift.

### Hardening Checklist

```
[ ] Change all default credentials
[ ] Disable unused communication ports
[ ] Enable logic change protection / write protection
[ ] Configure communication timeout values
[ ] Disable web server if not required
[ ] Enable audit logging if supported
[ ] Use latest stable firmware (test in staging first)
[ ] Document baseline configuration (hash/checksum)
[ ] Enable CPU protection mode (keyed switch to RUN)
[ ] Restrict communication to authorized IP addresses only
[ ] Disable unused fieldbus protocols
[ ] Implement memory protection where supported
```

### Vendor-Specific Guidance
| Vendor | Key Hardening Actions |
|--------|----------------------|
| Siemens S7 | Enable PG/PC access protection Level 3, disable S7comm legacy |
| Allen-Bradley | Enable Controller Access Level, disable unused CIP services |
| Schneider Modicon | Enable application protection, disable FTP/HTTP if unused |
| GE PACSystems | Enable OPC-UA security, disable legacy Ethernet Global Data |
| Mitsubishi MELSEC | Enable password protection, restrict MELSOFT connection |

---

## DH-02: HMI / Operator Workstation Hardening

### Control Statement
Human Machine Interface (HMI) systems SHALL be hardened to minimize attack surface while maintaining operational functionality.

### Windows-Based HMI Hardening

```powershell
# Disable unnecessary services
$ServicesToDisable = @(
    "RemoteRegistry",
    "Spooler",        # if printer not needed
    "Bluetooth Support Service",
    "SSDP Discovery",
    "UPnP Device Host",
    "Xbox Live",
    "Connected User Experiences and Telemetry"
)
foreach ($service in $ServicesToDisable) {
    Stop-Service -Name $service -Force -ErrorAction SilentlyContinue
    Set-Service -Name $service -StartupType Disabled
}

# Enable Windows Firewall
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True

# Disable USB storage (use Group Policy or this registry key)
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\USBSTOR" `
    -Name "Start" -Value 4

# Configure audit policies
auditpol /set /category:"Logon/Logoff" /success:enable /failure:enable
auditpol /set /category:"Account Logon" /success:enable /failure:enable
auditpol /set /category:"Object Access" /failure:enable
```

### HMI Hardening Checklist
```
[ ] Remove all unnecessary software (games, media players, etc.)
[ ] Disable autorun for all removable media
[ ] Enable application whitelisting (AppLocker / McAfee ACS)
[ ] Configure automatic screen lock (max 5 minutes)
[ ] Restrict internet access (deny-all outbound except required)
[ ] Deploy host-based IDS/IPS
[ ] Enable full disk encryption where operationally viable
[ ] Configure NTP synchronization to trusted OT time server
[ ] Disable Remote Desktop if not required
[ ] Remove local administrator accounts (use domain where applicable)
[ ] Deploy SIEM agent for log forwarding
[ ] Configure backup schedule (config files, logic, HMI screens)
```

---

## DH-03: IoT Device Hardening

### Control Statement
All IoT devices deployed in or connected to OT environments SHALL meet minimum security requirements before deployment.

### Pre-Deployment Assessment Criteria
```
[ ] Device supports encrypted communications (TLS 1.2+)
[ ] Default credentials can be changed
[ ] Vendor provides security patches
[ ] Device does not call home to external servers
[ ] No hardcoded credentials in firmware
[ ] Supports certificate-based authentication
[ ] Provides audit logging
[ ] Can operate in network-restricted mode
```

### IoT Device Hardening Steps
1. **Change all default credentials** — Never deploy with factory defaults
2. **Network isolation** — Place IoT devices in dedicated VLAN/zone
3. **Disable unused features** — Turn off Bluetooth, UPnP, IFTTT, cloud sync if not needed
4. **Firmware updates** — Apply latest firmware in staging environment first
5. **Certificate pinning** — Configure device to only trust known CA certificates
6. **Disable Telnet/HTTP** — Enforce SSH/HTTPS only
7. **Implement device identity** — Use X.509 certificates or TPM-based identity
8. **Monitor behavior** — Establish communication baseline, alert on deviations

### MQTT Security Configuration
```yaml
# mosquitto.conf - Hardened MQTT Broker
listener 8883
protocol mqtt
tls_version tlsv1.2

cafile /etc/mosquitto/certs/ca.crt
certfile /etc/mosquitto/certs/server.crt
keyfile /etc/mosquitto/certs/server.key

require_certificate true
use_identity_as_username true

allow_anonymous false
password_file /etc/mosquitto/passwd

# ACL file
acl_file /etc/mosquitto/acl

# Logging
log_dest file /var/log/mosquitto/mosquitto.log
log_type all
```

---

## DH-04: Engineering Workstation (EWS) Hardening

### Control Statement
Engineering Workstations with direct access to PLC/DCS programming SHALL be treated as critical assets with enhanced security controls.

### Requirements
- Dedicated workstation — NOT used for email, browsing, or general tasks
- Network access strictly limited to devices under maintenance
- All software changes logged and authorized via change management
- Baseline image maintained and integrity-verified monthly
- Physical security: locked cabinet or room when unattended
- Removable media: only pre-approved, scanned, and logged media permitted
- VPN or direct connection: all remote programming sessions recorded

---

## DH-05: Firmware Integrity and Supply Chain

### Requirements
- Verify firmware hashes against vendor-published checksums before installation
- Maintain inventory of all firmware versions deployed
- Subscribe to vendor security advisories (ICS-CERT, vendor portals)
- Test firmware updates in isolated environment before production deployment
- Document change window, rollback plan, and approval for each update
- Prefer signed firmware with PKI verification where supported

---

## References
- IEC 62443-4-2: Technical Security Requirements for IACS Components
- NIST SP 800-82 Rev.3: OT Security Guide
- CIS Benchmarks for Windows, Linux
- NSA Cybersecurity Guidance for OT Environments
- CISA ICS-CERT Advisories
