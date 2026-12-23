# Changelog

## Unreleased

**If you used `checker.py` before this, run it again.** It said PASS when Telnet, FTP or the old remote shells were open, and warned when they were closed. It also passed the time and SNMP lines without knowing. It now answers only what a connection can show, and leaves the rest for somebody to look at.

- In a narrow terminal the lines of `checker.py` end at a word.
- The control and the guide for Windows machines name Telnet and FTP among the services to turn off, which is where the checklist sends you for DEV-06.
- `inventory.py` tries one port at a time with a pause, where it used to try twenty devices at once. It takes at most 256 addresses, and needs no other packages.
- Its list says whether each protocol asks who is calling. The risk levels it had before were wrong for Siemens controllers, which came out as low.
- The controls, the checklist and the guide are written again in plain words. The checklist keeps its numbers, and a line points to its control where there is one.
- Corrected: the levels of the Purdue model, the function codes that write in Modbus, the types that are commands in IEC 60870-5-104, the name of port 4843, the services in the Windows script, the SQL Server commands, and the first alarms, which used commands that Splunk does not have.
- The README no longer lists documents, technologies and coverage that were not here.
- The title of the README is the name of this repository. It used to be the name of `ics-iot-ot-hardening`, which is another one.
- A page of its own at https://github.3li.info/ics-iot-ot-framework/, in Arabic and English: one line of the checklist, from its no to the signature of operations.

## 1.0.0, March 2026

- First version.
