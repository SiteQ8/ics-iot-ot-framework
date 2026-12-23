# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> ics-iot-ot-framework

<!-- film -->
![Eleven seconds of checker.py: it asks an invented device, port 23 answers and the line about Telnet gets a no. Then the service is turned off, the same question is asked again, and the answer is yes](about/flow.gif)

Twenty controls, a checklist and a guide to copy into your plant’s own standard. The one that scores a plant and writes its firewall rules is ics-iot-ot-hardening.

**[How it works](https://github.3li.info/ics-iot-ot-framework/)** | [بالعربية](#بالعربية)
<!-- /film -->

The checklist has 64 lines, and the guide carries one server from its first command to the signature of operations. Two small Python tools answer a few lines of the checklist and begin the list of devices.

The name is close to [ics-iot-ot-hardening](https://github.com/SiteQ8/ics-iot-ot-hardening), which is a toolkit with a dashboard. This repository is text to copy.

## What is in it

| Document | What it holds |
| --- | --- |
| [Where to begin](docs/getting-started.md) | The first steps, for a plant with no security program and for one that has it |
| [Baseline checklist](checklists/ics-baseline.md) | 64 lines in eight parts, with the control that explains a line where there is one |
| [Access control](controls/access-control.md) | AC-01 to AC-05: roles, accounts, a second factor, administrators, doors |
| [Network security](controls/network-security.md) | NS-01 to NS-06: zones, what may cross, the way in from outside, wireless, protocols, watching |
| [Device hardening](controls/device-hardening.md) | DH-01 to DH-05: controllers, operator screens, connected devices, the engineering station, firmware |
| [Monitoring and logging](controls/monitoring-logging.md) | ML-01 to ML-04: what is written down, the first alarms, what is normal, who picks it up |
| [Hardening a SCADA server](guides/scada-hardening.md) | One server step by step, with its commands and the way back |
| [Glossary](docs/glossary.md) | 31 terms in plain words |

There is no document yet on updates, on incidents or on vendors. The checklist has lines for all three.

The controls follow IEC 62443, NIST SP 800-82 Rev. 3 and NERC CIP, and each document names the parts it takes from them. They do not replace a standard, and following them does not certify anything.

## The two tools

Both open one connection at a time and close it again. The only thing that either of them sends is a question to a Modbus device, for its nameplate. They need Python 3.8 and nothing else.

**The list of devices.** It tries 13 industrial ports on each address, with a pause between them, and asks a Modbus device for its nameplate. It takes at most 256 addresses at a time.

```bash
python3 tools/asset-inventory/inventory.py --network 203.0.113.0/24 --output devices.csv
```

**A few answers for the checklist.** It tries eight ports on one device, says which lines of the checklist they answer, and lists four more that somebody has to look at.

```bash
python3 tools/compliance-checker/checker.py --target 203.0.113.45
```

A port that does not answer from where you stand can still answer from somewhere else, and a device that stays silent is missing from the list. Walk the plant as well.

Use them only on systems that you own or have written permission to test, and tell the control room first. Even a single connection can stop an old controller.

## Tests

```bash
python3 -m unittest discover -s tests
```

They check the two tools without opening a connection, and that every link between the documents leads somewhere.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) says what is missing and how a control is written.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

The checklist and the hardening of the server are in the chapter on operational technology of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). When somebody tells me that a control did not survive the night shift, I change its wording here and in the book.

ics-iot-ot-framework is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
عشرون ضابطا وقائمة فحص ودليل تنقلها إلى معيار مصنعك، أما التي تقيس المصنع وتكتب قواعد جدار الحماية فهي ics-iot-ot-hardening.

**[شرحها](https://github.3li.info/ics-iot-ot-framework/ar/)**
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

القائمة في فصل أمن الأنظمة الصناعية من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/)، وتحصين الخادم إلى توقيع المشغل في فصل أمن الأنظمة، وإذا قال من طبق ضابطا إنه لم ينجح في المناوبة الليلية عدلت صيغته هنا وفي الكتاب.

&rlm;ics-iot-ot-framework من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT, see [LICENSE](LICENSE).
