# Getting Started with the ICS/OT Hardening Framework

**Author:** Ali AlEnezi (@SiteQ8)

---

## Who is This Framework For?

This framework is designed for:
- **ICS/OT Security Engineers** implementing security programs
- **Plant/Operations Managers** understanding security requirements
- **IT Security Teams** extending coverage into OT environments
- **Auditors & Assessors** evaluating OT security posture
- **Vendors & Integrators** building secure OT systems

---

## Where to Start

### New to OT Security?
1. Read [Architecture Overview](architecture.md) to understand the threat landscape
2. Review [Glossary](glossary.md) for key terminology
3. Start with [ICS Baseline Checklist](../checklists/ics-baseline.md) to assess current state
4. Prioritize findings and use the relevant control/guide to remediate

### Experienced OT Security Professional?
1. Jump directly to the relevant [Controls](../controls/) or [Guides](../guides/)
2. Run the [Asset Inventory Tool](../tools/asset-inventory/inventory.py) to discover devices
3. Run the [Compliance Checker](../tools/compliance-checker/checker.py) against key systems
4. Use [Policy Templates](../policies/) to build/update your security policies

---

## Framework Principles

### 1. Availability First
In OT environments, **availability is paramount**. Every hardening action in this framework has been reviewed to ensure it does not interrupt operations. Where risk of disruption exists, a warning is clearly noted.

### 2. Defense in Depth
No single control provides complete protection. This framework implements multiple overlapping layers:
```
Physical Security → Network Segmentation → Host Hardening → 
Application Controls → Monitoring → Incident Response
```

### 3. Risk-Based Prioritization
Not all controls can be implemented simultaneously. Prioritize using:
- **Safety systems (SIS):** Highest priority — protect at all costs
- **Critical control systems:** PLCs, DCS controlling physical processes
- **Support systems:** Historians, HMIs, Engineering Workstations
- **IT/OT boundary systems:** DMZ, firewalls, jump servers

### 4. Change Control is Mandatory
Every hardening action in an OT environment requires:
- Formal change request and approval
- Tested rollback procedure
- Operations team notification
- Maintenance window scheduling

---

## Quick Assessment: Where Are You?

Answer these 5 questions to gauge your starting point:

| Question | Yes | No |
|----------|-----|----|
| Is your OT network isolated from corporate IT? | ✅ Good | ❌ Critical Finding |
| Are all default credentials changed? | ✅ Good | ❌ Critical Finding |
| Do you have an asset inventory of all OT devices? | ✅ Good | ⚠️ Start Here |
| Is there 24/7 monitoring of OT security events? | ✅ Good | ⚠️ Important |
| Do you have an OT incident response plan? | ✅ Good | ⚠️ Important |

---

## Maturity Levels

| Level | Description | Actions |
|-------|-------------|---------|
| **Level 1 — Basic** | No OT-specific security controls | Start with Network Segmentation + Asset Inventory |
| **Level 2 — Developing** | Some controls, not systematic | Complete baseline checklist, implement monitoring |
| **Level 3 — Defined** | Documented policies and procedures | Automate checks, test incident response |
| **Level 4 — Managed** | Measured, continuous improvement | Threat hunting, red team exercises |
| **Level 5 — Optimized** | Proactive, intelligence-driven | ISAC participation, zero-trust OT |

---

## Support

For questions, issues, or contributions:
- Open a [GitHub Issue](https://github.com/SiteQ8/ics-iot-ot-framework/issues)
- Email: [Site@hotmail.com](mailto:Site@hotmail.com)
