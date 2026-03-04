# SCADA System Hardening Guide

**Guide Type:** Implementation  
**Version:** 1.0  
**Author:** Ali AlEnezi (@SiteQ8)  
**Applies To:** SCADA/DCS Servers, Historians, Communication Servers

---

## Overview

This guide provides step-by-step hardening instructions for SCADA and Distributed Control System (DCS) environments. Follow the steps in order, maintaining a rollback plan at each stage.

> ⚠️ **WARNING:** Always test in a staging environment before applying to production. Notify operations team before making any changes. Have rollback procedures ready.

---

## Phase 1: Pre-Hardening Assessment

### 1.1 Document Current State
```bash
# Windows SCADA Server — Capture baseline
systeminfo > baseline_systeminfo.txt
netstat -an > baseline_network_connections.txt
tasklist /v > baseline_running_processes.txt
sc query type= all > baseline_services.txt
net user > baseline_local_accounts.txt
net localgroup administrators > baseline_admins.txt
wmic startup list full > baseline_startup.txt
```

### 1.2 Asset Documentation
Before hardening, document:
- [ ] Hostname, IP address, MAC address
- [ ] OS version and patch level
- [ ] Installed software (SCADA platform, version, license)
- [ ] Active network connections and dependencies
- [ ] Current user accounts and roles
- [ ] Scheduled tasks and services
- [ ] Backup schedule and location

---

## Phase 2: Operating System Hardening

### 2.1 Account Management

```powershell
# Rename default administrator account
Rename-LocalUser -Name "Administrator" -NewName "OT_SysAdmin"

# Set strong password policy
net accounts /minpwlen:14 /maxpwage:90 /minpwage:1 /uniquepw:12 /lockoutthreshold:5

# Disable Guest account
Disable-LocalUser -Name "Guest"

# List and review all local accounts
Get-LocalUser | Select-Object Name, Enabled, LastLogon, PasswordLastSet
```

### 2.2 Service Hardening

```powershell
# List all running services
Get-Service | Where-Object {$_.Status -eq "Running"} | Sort-Object Name

# Disable common unnecessary services for SCADA servers
$DisableServices = @(
    "WSearch",           # Windows Search
    "XboxGipSvc",        # Xbox accessories
    "lfsvc",             # Geolocation
    "MapsBroker",        # Downloaded Maps Manager
    "SharedAccess",      # Internet Connection Sharing
    "upnphost",          # UPnP Device Host
    "SSDPSRV",           # SSDP Discovery
    "RemoteRegistry"     # Remote Registry
)

foreach ($svc in $DisableServices) {
    try {
        Stop-Service -Name $svc -Force -ErrorAction Stop
        Set-Service -Name $svc -StartupType Disabled
        Write-Host "[DISABLED] $svc" -ForegroundColor Green
    } catch {
        Write-Host "[SKIP] $svc not found or could not be stopped" -ForegroundColor Yellow
    }
}
```

### 2.3 Windows Firewall Configuration

```powershell
# Enable Windows Firewall for all profiles
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True -DefaultInboundAction Block -DefaultOutboundAction Allow

# Allow OPC-UA
New-NetFirewallRule -DisplayName "OPC-UA Inbound" -Direction Inbound -Protocol TCP -LocalPort 4840 -Action Allow -Profile Domain

# Allow Modbus (only from authorized sources)
New-NetFirewallRule -DisplayName "Modbus Inbound" -Direction Inbound -Protocol TCP -LocalPort 502 -RemoteAddress "10.0.1.0/24" -Action Allow -Profile Domain

# Allow RDP only from jump server
New-NetFirewallRule -DisplayName "RDP Jump Server Only" -Direction Inbound -Protocol TCP -LocalPort 3389 -RemoteAddress "10.0.100.10" -Action Allow -Profile Domain

# Block all other inbound by default
Set-NetFirewallProfile -Profile Domain -DefaultInboundAction Block
```

---

## Phase 3: SCADA Application Hardening

### 3.1 Historian Hardening

```sql
-- SQL Server used by OSIsoft PI / Wonderware Historian
-- Disable unnecessary SQL Server features
EXEC sp_configure 'Ole Automation Procedures', 0;
EXEC sp_configure 'xp_cmdshell', 0;
EXEC sp_configure 'CLR enabled', 0;
EXEC sp_configure 'Ad Hoc Distributed Queries', 0;
RECONFIGURE;

-- Create least-privilege historian read account
CREATE LOGIN HistorianReader WITH PASSWORD = 'ComplexPassword!123';
CREATE USER HistorianReader FOR LOGIN HistorianReader;
GRANT SELECT ON SCHEMA::dbo TO HistorianReader;
-- NO INSERT, UPDATE, DELETE, EXECUTE rights

-- Enable SQL Server auditing
CREATE SERVER AUDIT SCADA_Audit
TO FILE (FILEPATH = 'C:\Audit\SCADA\', MAXSIZE = 100 MB);

CREATE SERVER AUDIT SPECIFICATION SCADA_Audit_Spec
FOR SERVER AUDIT SCADA_Audit
ADD (FAILED_LOGIN_GROUP),
ADD (SUCCESSFUL_LOGINS_GROUP),
ADD (SERVER_OBJECT_CHANGE_GROUP);
ALTER SERVER AUDIT SCADA_Audit WITH (STATE = ON);
```

### 3.2 OPC Server Hardening

```xml
<!-- OPC-UA Server Config - Hardened -->
<OpcUaServerConfig>
  <!-- Disable anonymous access -->
  <SecurityPolicies>
    <Policy>
      <SecurityMode>SignAndEncrypt</SecurityMode>
      <SecurityPolicy>Basic256Sha256</SecurityPolicy>
    </Policy>
    <!-- Remove None/Basic128 policies -->
  </SecurityPolicies>
  
  <!-- Certificate validation -->
  <CertificateValidator>
    <AutoAcceptUntrustedCertificates>false</AutoAcceptUntrustedCertificates>
    <RejectSHA1SignedCertificates>true</RejectSHA1SignedCertificates>
    <MinimumCertificateKeySize>2048</MinimumCertificateKeySize>
  </CertificateValidator>
  
  <!-- Session limits -->
  <MaxSessionCount>50</MaxSessionCount>
  <MaxSessionTimeout>3600000</MaxSessionTimeout>
  
  <!-- Audit events -->
  <AuditingEnabled>true</AuditingEnabled>
</OpcUaServerConfig>
```

---

## Phase 4: Network Hardening for SCADA

### 4.1 Host-based Filtering (Windows Firewall Advanced)

Create firewall rules to allow only necessary SCADA communication:

```
SCADA Server → Historian:    TCP/1433 (SQL)        ALLOW
SCADA Server → PLCs:         TCP/102, TCP/502       ALLOW
SCADA Server → HMIs:         TCP/4840 (OPC-UA)     ALLOW
HMI → SCADA Server:          TCP/4840               ALLOW
Jump Server → SCADA Server:  TCP/3389               ALLOW
SCADA Server → Internet:     ANY                    DENY
SCADA Server → Corp Network: ANY (except syslog)   DENY
```

---

## Phase 5: Post-Hardening Verification

### 5.1 Verification Checklist

```
[ ] All default passwords changed
[ ] Unnecessary services disabled
[ ] Firewall enabled and rules verified
[ ] SCADA application communicating normally
[ ] Historian data archiving normally
[ ] All PLCs/RTUs still accessible from authorized HMIs
[ ] Alarms and events displaying correctly
[ ] Remote access tested from jump server (authorized users only)
[ ] Antivirus/whitelisting operational
[ ] Log forwarding to SIEM verified
[ ] Backup completed and verified
[ ] Operations team sign-off obtained
```

### 5.2 Functional Test Script

```python
# scada_health_check.py
import socket
import requests
from opcua import Client

def test_opc_ua_connection(server_url, username, password):
    """Test OPC-UA connectivity post-hardening"""
    client = Client(server_url)
    client.set_user(username)
    client.set_password(password)
    try:
        client.connect()
        print(f"[OK] OPC-UA connection to {server_url} successful")
        client.disconnect()
        return True
    except Exception as e:
        print(f"[FAIL] OPC-UA connection failed: {e}")
        return False

def test_modbus_port(host, port=502):
    """Check if Modbus port is accessible"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            print(f"[OK] Modbus port {port} open on {host}")
        else:
            print(f"[BLOCKED] Modbus port {port} closed on {host}")
    except Exception as e:
        print(f"[ERROR] {e}")

if __name__ == "__main__":
    # Test list
    test_opc_ua_connection("opc.tcp://scada-server:4840", "opsclient", "SecureP@ss!")
    test_modbus_port("10.0.1.10")  # Should be open from control zone
    test_modbus_port("192.168.1.1")  # Should be BLOCKED from IT zone
```

---

## Rollback Procedure

If hardening causes operational issues:

1. **Immediate rollback:** Restore from pre-hardening snapshot (if virtualized)
2. **Service rollback:** Re-enable specific service causing issues
3. **Firewall rollback:** Run `netsh advfirewall reset` to restore defaults
4. **Document:** Record what caused the issue and plan corrective action
5. **Notify:** Inform operations team and security lead

---

## References
- NIST SP 800-82 Rev.3 Chapter 6: Applying Security to ICS
- IEC 62443-2-4: Security Requirements for IACS Service Providers
- Siemens ProductCERT Security Advisories
- Dragos Year in Review: ICS/OT Threat Landscape
