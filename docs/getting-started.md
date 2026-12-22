# Where to begin

## If the plant has no security program yet

1. Walk the plant with somebody who runs it, and write down every device you see. A list from a drawing is always older than the plant.
2. Go through the [checklist](../checklists/ics-baseline.md) with the same person.
3. Look at three things first: is there a way in from the internet, is there a way in for a vendor, and is there a backup of each controller's program that somebody has restored.
4. Take the controls that answer each no, and write them into the standard of the plant in its own words.

## If it has one

Take the [controls](../controls/) you are missing. Each has a number, so your own standard can point to it. The [guide for a SCADA server](../guides/scada-hardening.md) shows one of them carried out from beginning to end.

## Four rules for every change

- The process comes first. If a step can stop it, the step waits for a planned stop.
- Operations knows before you begin, and says when it is over.
- The way back is ready and was tried.
- What you changed is written down on the same day.

## What to protect first

1. The safety systems, because they stand between a fault and an injury.
2. The controllers and the servers that run the process.
3. The machines that can change them: engineering stations and the jump host.
4. The boundary with the offices.

## How far along you are

| Step | What it looks like | What comes next |
| --- | --- | --- |
| 1 | Nobody has a full list of the devices | The list, and a firewall between the offices and the plant |
| 2 | There are some controls, each done by one person | The checklist, and a monitor that listens |
| 3 | The rules are written and people follow them | An exercise with operations at the table |
| 4 | Changes are measured, and old findings close | Looking for an intruder without waiting for an alarm |

A question or a mistake goes into an [issue](https://github.com/SiteQ8/ics-iot-ot-framework/issues), or to site@hotmail.com.
