# Network security

How the plant is split, what may cross from one part to the next, and who watches it. This page follows IEC 62443-3-3, NIST SP 800-82 Rev. 3 and NERC CIP-005.

## NS-01 The plant is split into zones

| Level | What is there | Talks to |
| --- | --- | --- |
| 4 | Offices, email, planning | 3.5 only |
| 3.5 | The industrial DMZ: jump host, copy of the historian, update server | 4 and 3 |
| 3 | Site operations: historian, engineering stations, backup | 3.5 and 2 |
| 2 | Supervision: SCADA servers and operator screens | 3 and 1 |
| 1 | Controllers and remote terminal units | 2 and 0 |
| 0 | Sensors, valves and motors | 1 |

Safety systems have a zone of their own beside level 1. Nothing outside writes to it, and the engineering station for it is used for nothing else.

- Put a firewall between 4 and 3.5, and another between 3.5 and 3.
- Split level 2 and level 1 again by process, so that trouble in one line stays in that line.
- A VLAN on its own is not a boundary. It becomes one when a firewall or an access list stands between it and the rest.
- Where data only has to leave, a data diode does more than any rule.

## NS-02 Only what is written down may cross

Begin with nothing allowed, then add one line for each thing the plant needs.

| From | To | What | Why |
| --- | --- | --- | --- |
| Historian, level 3 | Its copy in the DMZ | The port of the historian | The offices read the copy. The plant opens the connection, so nothing has to come in. |
| Jump host, DMZ | Engineering station, level 3 | RDP, 3389 | Work from outside, with a second factor |
| Update server, DMZ | Servers of level 3 and 2 | HTTPS, 443 | Updates that were tried first |
| SCADA server, level 2 | Controllers, level 1 | Modbus 502, S7 102, EtherNet/IP 44818 | Only the ones in use, and only from this server |
| Anything | Safety zone | Nothing | Raise an alarm |
| Anything | Internet | Nothing | Raise an alarm |

- Each line has an owner and a date. Read the whole list once a year and take out what nobody can explain.
- Telnet, FTP, plain HTTP and SNMP versions 1 and 2c do not cross a boundary. Where an old controller has nothing else, keep them inside its zone.

## NS-03 One way in from outside

1. The person signs in to the VPN with a second factor.
2. The VPN ends in the DMZ and not in the plant.
3. From there the person signs in to the jump host, which records the session.
4. The jump host opens a session to one named machine.

- A session ends after eight hours at most, and a recording is kept for 90 days.
- A vendor's way in is closed until somebody in the plant opens it for a work order.
- Nobody installs a remote access tool of their own, and a modem or a 4G router in a cabinet is a finding.

## NS-04 Wireless is asked for, not found

- Use WPA3-Enterprise, or WPA2-Enterprise where a device cannot do better, with a certificate for each device.
- Field instruments use WirelessHART or ISA100.11a.
- The wireless network of the plant is not the one of the offices.
- Walk the plant with a scanner twice a year and look for access points that nobody asked for. Phones that share their connection count.
- A list of allowed MAC addresses stops nobody, so do not count on it.

## NS-05 The firewall understands the protocol

A port that is open for reading is open for writing too, unless the firewall looks inside.

| Protocol | Port | What to allow or stop |
| --- | --- | --- |
| Modbus TCP | TCP 502 | Function codes. 5, 6, 15, 16, 21, 22 and 23 write. |
| DNP3 | TCP 20000 | Operate and direct operate |
| IEC 60870-5-104 | TCP 2404 | Types 45 to 51 and 58 to 64 are commands, and 105 resets the station |
| S7 | TCP 102 | Program download, and stop |
| EtherNet/IP | TCP 44818, UDP 2222 | CIP services that change a tag or a program |
| OPC UA | TCP 4840 | Where it is encrypted the firewall sees nothing, so the server itself has to decide |
| BACnet | UDP 47808 | Write property |
| PROFINET | No IP port for real-time data | It stays inside its zone |

Alarms to begin with:

- a Modbus write from any address but the SCADA server
- a program download outside a work order
- a new pair of machines that talk to each other
- a stop command to a controller
- anything that is sent to the safety zone

## NS-06 Somebody watches

- Copy the traffic of the main switches to a monitor that only listens. An active scan can stop an old controller.
- Let it learn for some weeks, through a night, a weekend and a shift change. What it knows by then is normal.
- Send its alarms to people who know whom to call in the plant.
- Keep what it saw for 12 months.

## References

- IEC 62443-3-3, system security requirements and security levels
- NIST SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security
- NERC CIP-005, electronic security perimeters
- ISA-95 and the Purdue model, for the levels
