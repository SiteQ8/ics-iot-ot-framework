# Monitoring and logging

What the plant writes down, what raises an alarm, and who picks it up. This page follows IEC 62443-3-3 SR 6.1 and SR 6.2, NERC CIP-007 and NIST SP 800-92.

## ML-01 What is written down

| Device | Events | Keep |
| --- | --- | --- |
| Firewall | Allowed, refused, changes of the rules | 12 months |
| Operator screen and engineering station | Sign ins, failed sign ins, programs that were stopped from running | 12 months |
| Controller | Program downloads, changes of mode, stops | 12 months |
| Jump host | Every session, with its recording | Log 24 months, recording 90 days |
| SCADA server | Changes of the project, of accounts and of set points | 12 months |
| Switch | Ports that go up or down, a new MAC address | 6 months |

- All clocks follow one source. Without that, the logs of an incident cannot be laid side by side.
- Many controllers keep no log. The monitor on the network sees their downloads and stops in their place.
- Logs leave the plant through the DMZ. The system that collects them does not reach into the plant to get them.

## ML-02 The first alarms

Begin with few alarms that are always right. These three are written for Splunk, and the names of the indexes and fields are examples.

A device that is not in the inventory:

```spl
index=ot_network sourcetype=discovery
| stats min(_time) AS first_seen BY src_ip, mac
| where first_seen > relative_time(now(), "-24h")
| lookup asset_inventory mac OUTPUT owner
| where isnull(owner)
```

A program download outside working hours. In most of the Gulf the week runs from Sunday to Thursday. In the United Arab Emirates it runs from Monday to midday on Friday, so change the two days there:

```spl
index=ot_logs sourcetype=plc_audit action=download
| eval hour=tonumber(strftime(_time, "%H")), day=strftime(_time, "%A")
| where hour < 8 OR hour >= 17 OR day="Friday" OR day="Saturday"
```

Many more Modbus writes than usual from one address:

```spl
index=ot_network sourcetype=modbus function_code IN (5, 6, 15, 16, 21, 22, 23)
| bin _time span=5m
| stats count BY _time, src_ip, dest_ip
| eventstats avg(count) AS usual, stdev(count) AS spread BY src_ip, dest_ip
| where count > usual + 3 * spread
```

The second alarm again, as a Sigma rule. It looks for a download that has no work order:

```yaml
title: Program Download To A Controller Without A Work Order
id: 8afcb6fe-545e-4dc1-8d93-85543d8a81f3
status: experimental
description: A program was sent to a controller, and the event carries no number of a work order.
references:
  - https://attack.mitre.org/techniques/T0843/
author: Ali AlEnezi
logsource:
  product: plc
  category: audit
detection:
  download:
    action: download
  work_order:
    work_order|exists: true
  condition: download and not work_order
falsepositives:
  - An emergency repair, before its work order is written
level: high
tags:
  - attack.t0843
```

## ML-03 What normal looks like

Write these down while nothing is wrong:

- which machines talk to each other
- which protocols are in each zone
- how often the SCADA server asks each controller
- who works from outside, and when

| Change | Level |
| --- | --- |
| Two machines that never talked before | High |
| A protocol that was never in this zone | Critical |
| One machine that tries more than ten ports in a minute | Critical |
| A Modbus write to unit 0, which reaches every device on a serial line | High |
| Questions three times as often as usual | Medium |

## ML-04 Who picks it up

| Level | What it means | Somebody answers within |
| --- | --- | --- |
| 1 | Somebody touched a safety system | At once |
| 2 | Somebody touched a controller | 15 minutes |
| 3 | Something looks around, and nothing has changed | 1 hour |
| 4 | A rule was broken, such as a USB stick in an operator screen | The same shift |

1. The analyst reads the alarm and calls the control room. The operator knows whether somebody is working on that machine.
2. The OT security engineer looks at it together with the process engineer.
3. The shift leader decides whether the process goes on. That is not a decision for the security team.
4. The head of security informs the regulator where the law asks for it, in the time the law gives.

Nobody cuts off a controller without the control room. A stopped process can do more harm than the intruder.

## References

- IEC 62443-3-3, SR 6.1 audit log accessibility and SR 6.2 continuous monitoring
- NERC CIP-007, R4 security event monitoring
- NIST SP 800-92, Guide to Computer Security Log Management
- MITRE ATT&CK for ICS, T0843 Program Download
