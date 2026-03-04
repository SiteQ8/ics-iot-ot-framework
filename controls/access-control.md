# Access Control for ICS/OT Environments

**Control Domain:** Identity & Access Management  
**Version:** 1.0  
**Author:** Ali AlEnezi (@SiteQ8)  
**Standards Alignment:** IEC 62443-2-1, NIST SP 800-82, NERC CIP-004/007

---

## AC-01: Least Privilege and Role-Based Access Control (RBAC)

### Control Statement
All user accounts in ICS/OT environments SHALL be granted the minimum privileges required to perform their job function.

### OT Role Definitions

| Role | Permissions | Zone Access |
|------|-------------|-------------|
| Operator | Read, Acknowledge Alarms | L2 - Control |
| Senior Operator | Read, Write Setpoints | L2 - Control |
| Engineer | Full Configuration | L1-L3 |
| Administrator | Full System Admin | L1-L4 |
| Vendor | Time-limited, Supervised | Specific assets only |
| Auditor | Read-only, Logs | L3 - Site Ops |
| Emergency | Break-glass, Full Access | All zones |

### Implementation
```yaml
# Example RBAC Policy (OPC-UA Namespace)
roles:
  operator:
    read: [process_data, alarms, trends]
    write: []
    execute: [ack_alarm, silence_alarm]
    
  engineer:
    read: [all]
    write: [setpoints, configuration, tags]
    execute: [all]
    requires_mfa: true
    
  vendor:
    read: [specific_asset_namespace]
    write: [specific_asset_namespace]
    execute: [specific_maintenance_commands]
    valid_from: "{ticket_open_time}"
    valid_until: "{ticket_close_time}"
    supervisor_required: true
```

---

## AC-02: Account Lifecycle Management

### Requirements
- All accounts require formal approval workflow
- Shared/generic accounts are PROHIBITED (exception: emergency break-glass)
- Accounts reviewed quarterly and disabled when no longer needed
- Contractor/vendor accounts auto-expire after project completion
- Dormant accounts (90+ days inactive) auto-disabled

### Account Types
```
Standard User Accounts     → Named individuals, limited scope
Service/Application Accts  → Non-human, strict IP/hostname binding
Emergency (Break-glass)    → Sealed envelope, dual authorization
Vendor Accounts            → Time-limited, supervisor-supervised
```

---

## AC-03: Multi-Factor Authentication (MFA)

### Control Statement
MFA SHALL be required for all privileged access, remote access, and engineering workstation logins.

### Requirements by Access Type
| Access Type | MFA Required | Acceptable Factors |
|-------------|-------------|-------------------|
| Remote Access (VPN) | Mandatory | Hardware token + PIN |
| Engineering Workstations | Mandatory | Smart card + PIN |
| HMI Operator Login | Recommended | Badge + PIN |
| Local Console Access | Conditional | PIN (when remote is unavailable) |
| Emergency Access | Dual Authorization | Two senior engineers |

---

## AC-04: Privileged Access Management (PAM)

### Control Statement
All privileged accounts SHALL be managed through a Privileged Access Management solution with session recording and just-in-time access provisioning.

### PAM Requirements
- **Session recording:** All privileged sessions recorded (video + keystrokes)
- **Password vaulting:** All OT system passwords stored in encrypted vault
- **Just-in-time access:** Privileged access granted only for approved windows
- **Password rotation:** Automatic rotation after each privileged session
- **Audit trail:** Complete audit trail for all privileged actions

### Recommended PAM Tools for OT
- CyberArk (OT edition)
- BeyondTrust
- Delinea (Thycotic)

---

## AC-05: Physical Access Controls

### Requirements
- Control rooms require badge + PIN access
- Visitor access requires escort at all times
- Server rooms require two-factor physical access (badge + biometric)
- USB ports physically disabled or blocked on OT workstations
- Removable media policy: all media scanned in isolated kiosk before use
- CCTV coverage of all control areas with 90-day retention

---

## References
- NERC CIP-004: Personnel & Training
- NERC CIP-007: Systems Security Management
- IEC 62443-2-1: Security Management System
- NIST SP 800-53: AC Control Family
