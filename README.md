<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="ics-iot-ot-framework">
  </picture>
</p>
<!-- /logo -->

# ICS/IoT/OT Hardening Framework

Twenty controls, a checklist of 64 lines and one guide carried out from beginning to end, for a plant that wants to be harder to attack. They are written to be copied into the plant's own standard. Two small Python tools help to fill the checklist.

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
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

ics-iot-ot-framework is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). When somebody who tried a control in a plant reports that it did not survive the night shift, its wording is changed, here and in the book. It adds:

- A checklist of 64 lines to walk a plant with its operator, with the control that explains a line where there is one (chapter 14, Critical Infrastructure and Operational Technology)
- A SCADA server hardened from the first command to the signature of operations, with the way back if something stops (chapter 14, Critical Infrastructure and Operational Technology)
- The first three alerts for a control network, written for Splunk, and who answers each (chapter 19, Security Operations, Threat Intelligence and Incident Response)

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

عشرون ضابطا وقائمة فحص من 64 سطرا ودليل عملي خطوة بخطوة لتحصين خادم SCADA، كتبت لينقلها من يؤمن المصنع إلى معياره الداخلي، وتعينه على ملء القائمة أداتان صغيرتان بلغة بايثون.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

إذا قال من طبق ضابطا في مصنعه إنه لم ينجح في المناوبة الليلية عدلت صيغته هنا وفي الكتاب.

- تحصين خادم SCADA من أول أمر إلى توقيع المشغل، مع طريق الرجوع إذا توقف شيء (الفصل 8، أمن الأنظمة ونقاط النهاية)
- قائمة من 64 سطرا يمشي بها القارئ في المصنع مع مشغله، ومع السطر الضابط الذي يشرحه إن وجد (الفصل 12، أمن الأنظمة الصناعية وإنترنت الأشياء)
- أول ثلاثة تنبيهات في شبكة المصنع مكتوبة لنظام Splunk، ومن يرد على كل منها (الفصل 14، مراقبة الأمن والعمليات الأمنية)

<br clear="both">

</div>
<!-- /about -->

## License

MIT, see [LICENSE](LICENSE).
