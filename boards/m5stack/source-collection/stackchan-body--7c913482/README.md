# StackChan Body

**M5Stack** · Source collection

Revision: StackChan Body · A180 · PCB revision unconfirmed

Coverage: Body facing you. Feet below, bus at right. Pin 1 is top right, next to the edge. G6 and G7 carry servo data. G5 and G10 serve IR. G12 and G11 also serve NFC, touch and monitoring. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-5ecba9322a25331bc8)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/base/StackChan_Body)

- **schematic / recorded-source**: [StackChan Base Adapter Board Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Adapter.pdf) · [saved document](../../../../library/media/8d0b419244dd0ef18ca371742a5f63b5ab9b55712cd97d6a459fad7b27e7dbbb.pdf)
- **schematic / recorded-source**: [StackChan Base Power Board Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Power.pdf) · [saved document](../../../../library/media/cbffdb4b2baee62a13e221b43398f2cbe7f1cd16719aba9782026a902b7dd265.pdf)
- **schematic / recorded-source**: [StackChan Base Ring Board Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Ring.pdf) · [saved document](../../../../library/media/ff0d6ba39502fdbed437828f1b1aedd5e371dd2ea16054d8c7cd114dddc6a10c.pdf)
- **schematic / recorded-source**: [StackChan Base Touch Board Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Touch.pdf) · [saved document](../../../../library/media/75ec0ca5af5c4f03d7abe6a0c7835c9d0ba3a323eb0b723bdf6aeab5a3c2ac1c.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/base/StackChan_Body) · online
- **hardware-guide / board**: [StackChan Body — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/base/StackChan_Body.pdf) · [saved document](../../../../library/media/56f67a002fc9ccd62e8881809cfefd3af7feb2b481ebd19a1ea64182d24bf0d3.pdf)

Body facing you. Feet below, bus at right. Pin 1 is top right, next to the edge. G6 and G7 carry servo data. G5 and G10 serve IR. G12 and G11 also serve NFC, touch and monitoring. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/base/StackChan_Body)

## BUS1

G6 and G7 carry servo data. G5 and G10 serve IR. G12 and G11 also serve NFC, touch and monitoring. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

Body facing you. Feet below, bus at right. Pin 1 is top right, next to the edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G10 / 2 | IR receive |  |
| GND / 3 | Ground |  |
| G8 / 4 | Port B in · ADC1_CH7 |  |
| GND / 5 | Ground |  |
| — / 6 | No body net shown |  |
| — / 7 | No body net shown |  |
| G5 / 8 | IR send · ADC1_CH4 |  |
| — / 9 | No body net shown |  |
| G9 / 10 | Port B out · ADC1_CH8 |  |
| — / 11 | No body net shown |  |
| 3V3 / 12 | 3.3 V rail |  |
| — / 13 | No body net shown |  |
| — / 14 | No body net shown |  |
| G18 / 15 | Port C RX · ADC2_CH7 |  |
| G17 / 16 | Port C TX · ADC2_CH6 |  |
| G12 / 17 | Internal SDA |  |
| G11 / 18 | Internal SCL |  |
| — / 19 | No body net shown |  |
| — / 20 | No body net shown |  |
| G6 / 21 | Servo TX · ADC1_CH5 |  |
| G7 / 22 | Servo RX · ADC1_CH6 |  |
| — / 23 | No body net shown |  |
| — / 24 | No body net shown |  |
| HPWR / 25 | Body tie · reserve |  |
| — / 26 | No body net shown |  |
| HPWR / 27 | Body tie · reserve |  |
| HOLD / 28 | 5 V path · verify |  |
| HPWR / 29 | Body tie · reserve |  |
| HOLD / 30 | BAT path · verify |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/91ca467970a153e107b53c7965f52e164d54b61fcfc9efd070004805be636d7b.svg) · BUS1 · contact numbers · Checked CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15, body Power BUS1 and StackChan PinMap and M5Stack A180 on 2026-12-17. No electrical test.

## M5Stack StackChan Body · A180 · Body M5-Bus

**pinout image** · Checked CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15, body Power BUS1 and StackChan PinMap and M5Stack A180 on 2026-12-17. No electrical test. · SVG

[![StackChan Body reference preview](../../../../library/thumbs/91ca467970a153e107b53c7965f52e164d54b61fcfc9efd070004805be636d7b.webp)](../../../../library/media/91ca467970a153e107b53c7965f52e164d54b61fcfc9efd070004805be636d7b.svg)

[Open original reference](../../../../library/media/91ca467970a153e107b53c7965f52e164d54b61fcfc9efd070004805be636d7b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/91ca467970a153e107b53c7965f52e164d54b61fcfc9efd070004805be636d7b.svg) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G6 and G7 carry servo data. G5 and G10 serve IR. G12 and G11 also serve NFC, touch and monitoring. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

Image revision: StackChan Body · A180 · PCB revision unconfirmed

SHA-256: `91ca467970a153e107b53c7965f52e164d54b61fcfc9efd070004805be636d7b`

## Dimensions

**source reference** · Unreviewed source · PNG

[![StackChan Body reference preview](../../../../library/thumbs/8a0523eb93ac54b244faca289f748a5ed7bf533a68fbb1de486031a89d279187.webp)](../../../../library/media/8a0523eb93ac54b244faca289f748a5ed7bf533a68fbb1de486031a89d279187.png)

[Open original reference](../../../../library/media/8a0523eb93ac54b244faca289f748a5ed7bf533a68fbb1de486031a89d279187.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1255/A180_StackChanBody_model_size_page_01.png) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8a0523eb93ac54b244faca289f748a5ed7bf533a68fbb1de486031a89d279187`

## StackChan Base Adapter Board Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![StackChan Body reference preview](../../../../library/thumbs/8d0b419244dd0ef18ca371742a5f63b5ab9b55712cd97d6a459fad7b27e7dbbb.webp)](../../../../library/media/8d0b419244dd0ef18ca371742a5f63b5ab9b55712cd97d6a459fad7b27e7dbbb.pdf)

[Open original reference](../../../../library/media/8d0b419244dd0ef18ca371742a5f63b5ab9b55712cd97d6a459fad7b27e7dbbb.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Adapter.pdf) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `8d0b419244dd0ef18ca371742a5f63b5ab9b55712cd97d6a459fad7b27e7dbbb`

## StackChan Base Power Board Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![StackChan Body reference preview](../../../../library/thumbs/cbffdb4b2baee62a13e221b43398f2cbe7f1cd16719aba9782026a902b7dd265.webp)](../../../../library/media/cbffdb4b2baee62a13e221b43398f2cbe7f1cd16719aba9782026a902b7dd265.pdf)

[Open original reference](../../../../library/media/cbffdb4b2baee62a13e221b43398f2cbe7f1cd16719aba9782026a902b7dd265.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Power.pdf) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `cbffdb4b2baee62a13e221b43398f2cbe7f1cd16719aba9782026a902b7dd265`

## StackChan Base Ring Board Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![StackChan Body reference preview](../../../../library/thumbs/ff0d6ba39502fdbed437828f1b1aedd5e371dd2ea16054d8c7cd114dddc6a10c.webp)](../../../../library/media/ff0d6ba39502fdbed437828f1b1aedd5e371dd2ea16054d8c7cd114dddc6a10c.pdf)

[Open original reference](../../../../library/media/ff0d6ba39502fdbed437828f1b1aedd5e371dd2ea16054d8c7cd114dddc6a10c.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Ring.pdf) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `ff0d6ba39502fdbed437828f1b1aedd5e371dd2ea16054d8c7cd114dddc6a10c`

## StackChan Base Touch Board Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![StackChan Body reference preview](../../../../library/thumbs/75ec0ca5af5c4f03d7abe6a0c7835c9d0ba3a323eb0b723bdf6aeab5a3c2ac1c.webp)](../../../../library/media/75ec0ca5af5c4f03d7abe6a0c7835c9d0ba3a323eb0b723bdf6aeab5a3c2ac1c.pdf)

[Open original reference](../../../../library/media/75ec0ca5af5c4f03d7abe6a0c7835c9d0ba3a323eb0b723bdf6aeab5a3c2ac1c.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Touch.pdf) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `75ec0ca5af5c4f03d7abe6a0c7835c9d0ba3a323eb0b723bdf6aeab5a3c2ac1c`

## StackChan Body — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![StackChan Body reference preview](../../../../library/thumbs/56f67a002fc9ccd62e8881809cfefd3af7feb2b481ebd19a1ea64182d24bf0d3.webp)](../../../../library/media/56f67a002fc9ccd62e8881809cfefd3af7feb2b481ebd19a1ea64182d24bf0d3.pdf)

[Open original reference](../../../../library/media/56f67a002fc9ccd62e8881809cfefd3af7feb2b481ebd19a1ea64182d24bf0d3.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/base/StackChan_Body.pdf) · [Source 2](https://docs.m5stack.com/en/base/StackChan_Body)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `56f67a002fc9ccd62e8881809cfefd3af7feb2b481ebd19a1ea64182d24bf0d3`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
