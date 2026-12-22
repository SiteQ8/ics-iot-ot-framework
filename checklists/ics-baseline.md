# Baseline checklist

64 lines to go through with the people who run the plant. Fill one copy for each site, or for each zone when they differ.

Write yes, partly, no, or does not apply. A yes needs something you have seen: a screen, a file, a rule. A no needs an owner and a date.

The last column names the control that explains the line. Where it is empty there is no control for it here yet. The lines follow IEC 62443, NIST SP 800-82 Rev. 3 and NERC CIP.

## Inventory

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| AST-01 | Every device of the plant is on one list, and the list is less than 30 days old | | |  |
| AST-02 | For each device the list has its name, address, maker, model, firmware and owner | | |  |
| AST-03 | Each device is marked by what happens when it fails: critical, high, medium or low | | |  |
| AST-04 | A device that is not on the list raises an alarm within a day | | | [NS-06](../controls/network-security.md#ns-06-somebody-watches) |
| AST-05 | There is a way for a device to come into the plant, and a way for it to leave | | |  |
| AST-06 | Devices that their makers no longer update are marked, with what protects them in its place | | | [DH-05](../controls/device-hardening.md#dh-05-firmware) |

## Network

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| NET-01 | The control network is separate from the office network | | | [NS-01](../controls/network-security.md#ns-01-the-plant-is-split-into-zones) |
| NET-02 | There is an industrial DMZ between the two | | | [NS-01](../controls/network-security.md#ns-01-the-plant-is-split-into-zones) |
| NET-03 | A firewall stands at each boundary between zones | | | [NS-01](../controls/network-security.md#ns-01-the-plant-is-split-into-zones) |
| NET-04 | The firewall allows what is written down and nothing else | | | [NS-02](../controls/network-security.md#ns-02-only-what-is-written-down-may-cross) |
| NET-05 | Somebody read through all its rules in the last 12 months | | | [NS-02](../controls/network-security.md#ns-02-only-what-is-written-down-may-cross) |
| NET-06 | Nothing in the control network reaches the internet | | | [NS-02](../controls/network-security.md#ns-02-only-what-is-written-down-may-cross) |
| NET-07 | Wireless in the plant uses WPA3-Enterprise or as good | | | [NS-04](../controls/network-security.md#ns-04-wireless-is-asked-for-not-found) |
| NET-08 | Every open port on every device can be explained, and the rest are closed | | | [NS-02](../controls/network-security.md#ns-02-only-what-is-written-down-may-cross) |
| NET-09 | What normal traffic looks like is written down | | | [ML-03](../controls/monitoring-logging.md#ml-03-what-normal-looks-like) |
| NET-10 | A monitor that only listens watches the control network | | | [NS-06](../controls/network-security.md#ns-06-somebody-watches) |

## Accounts

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| ACC-01 | No device still has the password it was shipped with | | | [DH-01](../controls/device-hardening.md#dh-01-controllers) |
| ACC-02 | Each person has an account of their own | | | [AC-02](../controls/access-control.md#ac-02-an-account-has-a-beginning-and-an-end) |
| ACC-03 | Each role can do only what it needs | | | [AC-01](../controls/access-control.md#ac-01-each-role-has-only-what-it-needs) |
| ACC-04 | Nobody works all day from an administrator account | | | [AC-01](../controls/access-control.md#ac-01-each-role-has-only-what-it-needs) |
| ACC-05 | Every way in from outside asks for a second factor | | | [AC-03](../controls/access-control.md#ac-03-a-second-factor) |
| ACC-06 | Every administrator account asks for a second factor | | | [AC-03](../controls/access-control.md#ac-03-a-second-factor) |
| ACC-07 | Somebody read through all accounts in the last three months | | | [AC-02](../controls/access-control.md#ac-02-an-account-has-a-beginning-and-an-end) |
| ACC-08 | An account that nobody used for 90 days is turned off | | | [AC-02](../controls/access-control.md#ac-02-an-account-has-a-beginning-and-an-end) |
| ACC-09 | A vendor comes in for a work order, for its hours, and somebody watches | | | [NS-03](../controls/network-security.md#ns-03-one-way-in-from-outside) |
| ACC-10 | Sessions with administrator rights are recorded | | | [AC-04](../controls/access-control.md#ac-04-powerful-accounts-are-kept-apart) |
| ACC-11 | Passwords have at least 14 characters, and change when somebody leaves or one gets out | | | [AC-04](../controls/access-control.md#ac-04-powerful-accounts-are-kept-apart) |
| ACC-12 | There is an emergency account, two people open it together, and it was tried | | | [AC-03](../controls/access-control.md#ac-03-a-second-factor) |

## Devices

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| DEV-01 | The program of each controller is protected against reading and writing | | | [DH-01](../controls/device-hardening.md#dh-01-controllers) |
| DEV-02 | The settings of each controller are written down and kept in a safe place | | | [DH-01](../controls/device-hardening.md#dh-01-controllers) |
| DEV-03 | Operator screens and engineering stations have no email and no browsing | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-04 | Only programs that are on a list run on them | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-05 | Their USB ports are blocked, or watched | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-06 | Services that nobody uses are off on every server and screen | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-07 | The local firewall of each Windows machine is on | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-08 | Machines that can have protection against malware have it | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-09 | An unwatched screen cannot be used by a passer-by, and an alarm still shows | | | [DH-02](../controls/device-hardening.md#dh-02-operator-screens-and-other-windows-machines) |
| DEV-10 | Every device takes its time from the same clock | | | [ML-01](../controls/monitoring-logging.md#ml-01-what-is-written-down) |

## Updates

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| PAT-01 | There is a written way to update a device, and people follow it | | | [DH-05](../controls/device-hardening.md#dh-05-firmware) |
| PAT-02 | Somebody reads the advisories of the makers and of CISA | | | [DH-05](../controls/device-hardening.md#dh-05-firmware) |
| PAT-03 | An update is tried on a spare before it goes into the plant | | | [DH-05](../controls/device-hardening.md#dh-05-firmware) |
| PAT-04 | Each firmware is current, or somebody accepted the risk in writing | | | [DH-05](../controls/device-hardening.md#dh-05-firmware) |
| PAT-05 | Known holes are looked for, by listening where asking is not safe | | | [NS-06](../controls/network-security.md#ns-06-somebody-watches) |
| PAT-06 | What is updated first follows from what would happen to the process | | | [DH-05](../controls/device-hardening.md#dh-05-firmware) |

## Logs and alarms

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| MON-01 | Every device that can write a log does | | | [ML-01](../controls/monitoring-logging.md#ml-01-what-is-written-down) |
| MON-02 | The logs come together in one place outside the plant | | | [ML-01](../controls/monitoring-logging.md#ml-01-what-is-written-down) |
| MON-03 | They are kept for 12 months | | | [ML-01](../controls/monitoring-logging.md#ml-01-what-is-written-down) |
| MON-04 | A new device, a program download and a failed sign in raise an alarm | | | [ML-02](../controls/monitoring-logging.md#ml-02-the-first-alarms) |
| MON-05 | Somebody answers the two highest levels at any hour | | | [ML-04](../controls/monitoring-logging.md#ml-04-who-picks-it-up) |
| MON-06 | The monitor understands the protocols of the plant | | | [NS-05](../controls/network-security.md#ns-05-the-firewall-understands-the-protocol) |
| MON-07 | The plan for incidents says who decides to stop the process | | | [ML-04](../controls/monitoring-logging.md#ml-04-who-picks-it-up) |

## Doors and cabinets

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| PHY-01 | The control room opens with a badge and a PIN | | | [AC-05](../controls/access-control.md#ac-05-the-door-counts-too) |
| PHY-02 | The server room needs a second factor | | | [AC-05](../controls/access-control.md#ac-05-the-door-counts-too) |
| PHY-03 | Cameras watch both, and keep 90 days | | | [AC-05](../controls/access-control.md#ac-05-the-door-counts-too) |
| PHY-04 | Visitors are never left alone | | | [AC-05](../controls/access-control.md#ac-05-the-door-counts-too) |
| PHY-05 | What comes in on a stick is scanned before it is used | | | [AC-05](../controls/access-control.md#ac-05-the-door-counts-too) |
| PHY-06 | Network cables and cabinets are out of reach of a passer-by | | | [AC-05](../controls/access-control.md#ac-05-the-door-counts-too) |

## Incidents and recovery

| Line | | Answer | Evidence, owner and date | Control |
| --- | --- | --- | --- | --- |
| INC-01 | There is a plan for an incident in the plant, and not only for one in the offices | | |  |
| INC-02 | It was played through in the last 12 months, with operations at the table | | |  |
| INC-03 | There is a backup of every program, screen and database | | | [DH-01](../controls/device-hardening.md#dh-01-controllers) |
| INC-04 | It is kept where an intruder in the plant cannot reach it | | |  |
| INC-05 | A controller was restored from it in the last 12 months | | |  |
| INC-06 | The list of whom to call is current: makers, regulator, insurer | | |  |
| INC-07 | People can reach each other when the network and the phones are down | | |  |

## Result

| Part | Lines | Yes | Partly | No | Does not apply |
| --- | --- | --- | --- | --- | --- |
| Inventory | 6 | | | | |
| Network | 10 | | | | |
| Accounts | 12 | | | | |
| Devices | 10 | | | | |
| Updates | 6 | | | | |
| Logs and alarms | 7 | | | | |
| Doors and cabinets | 6 | | | | |
| Incidents and recovery | 7 | | | | |
| All | 64 | | | | |

Do not turn this into one percentage. A plant with 60 good answers and a controller on the internet is not a good plant. Start with every no on a line that is about a safety system, then with the ones that let somebody in from outside.

Filled in by:

Read by:

Next time:
