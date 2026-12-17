# Dial v1.1

**M5Stack** · Source collection

Revision: Dial v1.1 · K130-V11 · Stamp-S3A · carrier v1.1

Coverage: Rear, USB-C down. Read P2 and P4 from the top under the Stamp-S3A cover. G8 resets both display and RFID. G46 holds power. Keep the DC terminal voltage off these pins. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-2e468ee183dfdf8945)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Dial_v1.1)

- **schematic / board**: [Dial Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/499/Sch_M5Dial.pdf) · [saved document](../../../../library/media/66be81ef2255363bbac105bffb959c33daad6239a0caa6e17f68660d1f6cd99d.pdf)
- **hardware-guide / board**: [Dial v1.1 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Dial_v1.1.pdf) · [saved document](../../../../library/media/fd632251396b25a52527e8d21bc5d1a270f5a49a3663c06f087d7a35f3482f2b.pdf)
- **hardware-guide / board**: [M5Stack K130-V11 · Dial v1.1](https://docs.m5stack.com/en/core/Dial_v1.1) · online
- **schematic / board**: [M5Stack K130-V11 · P2, P4 and M1 on sheet 2, Stamp-S3A pin map and product PinMap](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1126/Sch_Dial_v1.1.pdf) · online

Rear, USB-C down. Read P2 and P4 from the top under the Stamp-S3A cover. G8 resets both display and RFID. G46 holds power. Keep the DC terminal voltage off these pins. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Dial_v1.1)

## P2

G8 resets both display and RFID. G46 holds power. Keep the DC terminal voltage off these pins. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Rear, USB-C down. Read P2 and P4 from the top under the Stamp-S3A cover.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G1 / 1 | Port B · GI · ADC1_CH0 |  |
| G2 / 2 | Port B · GO · ADC1_CH1 |  |
| G3 / 3 | Buzzer · ADC1_CH2 |  |
| G4 / 4 | LCD RS · ADC1_CH3 |  |
| G5 / 5 | LCD MOSI · ADC1_CH4 |  |
| G6 / 6 | LCD clock · ADC1_CH5 |  |
| G7 / 7 | LCD select · ADC1_CH6 |  |
| G8 / 8 | Shared reset · ADC1_CH7 |  |
| G9 / 9 | Backlight · ADC1_CH8 |  |
| G10 / 10 | RFID IRQ · ADC1_CH9 |  |
| GND / 11 | Ground |  |
| G11 / 12 | Internal SDA · ADC2_CH0 |  |
| 5V / 13 | M5V rail |  |
| G12 / 14 | Internal SCL · ADC2_CH1 |  |
| G13 / 15 | Port A SDA · ADC2_CH2 |  |
| G14 / 16 | Touch IRQ · ADC2_CH3 |  |
| G15 / 17 | Port A SCL · ADC2_CH4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529.svg) · P2 · contact numbers · Checked P2, P4 and M1 on sheet 2, Stamp-S3A pin map and product PinMap and M5Stack K130-V11 on 2026-12-17. No electrical test.

## P4

G8 resets both display and RFID. G46 holds power. Keep the DC terminal voltage off these pins. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Rear, USB-C down. Read P2 and P4 from the top under the Stamp-S3A cover.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail |  |
| G46 / 2 | HOLD · STRAP |  |
| G43 / 3 | UART0 TX |  |
| G42 / 4 | WAKE · MTMS |  |
| G44 / 5 | UART0 RX |  |
| G41 / 6 | Encoder A · MTDI |  |
| EN / 7 | Reset enable |  |
| G40 / 8 | Encoder B · MTDO |  |
| G0 / 9 | BOOT · STRAP |  |
| G39 / 10 | JTAG clock · MTCK |  |
| GND / 11 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529.svg) · P4 · contact numbers · Checked P2, P4 and M1 on sheet 2, Stamp-S3A pin map and product PinMap and M5Stack K130-V11 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G13 / Yellow | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G15 / White | GPIO 15 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K130-V11 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K130-V11 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Dial v1.1 · K130-V11 · Carrier P2 and P4

**pinout image** · Checked P2, P4 and M1 on sheet 2, Stamp-S3A pin map and product PinMap and M5Stack K130-V11 on 2026-12-17. No electrical test. · SVG

[![Dial v1.1 reference preview](../../../../library/thumbs/d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529.webp)](../../../../library/media/d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529.svg)

[Open original reference](../../../../library/media/d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529.svg) · [Source 2](https://docs.m5stack.com/en/core/Dial_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G8 resets both display and RFID. G46 holds power. Keep the DC terminal voltage off these pins. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Image revision: Dial v1.1 · K130-V11 · Stamp-S3A · carrier v1.1

SHA-256: `d8ca83facf7f459e476d5370fae5c247a2f1f1fae1edd22fa39478857116f529`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Dial v1.1 reference preview](../../../../library/thumbs/48cb120283c1f06b557707674d76274614ceee86bb3de0d10fbb2d8b112a53c6.webp)](../../../../library/media/48cb120283c1f06b557707674d76274614ceee86bb3de0d10fbb2d8b112a53c6.png)

[Open original reference](../../../../library/media/48cb120283c1f06b557707674d76274614ceee86bb3de0d10fbb2d8b112a53c6.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://static-cdn.m5stack.com/resource/docs/products/core/M5Dial/img-4739e0cc-227a-4f6b-9956-48915212e9c8.png) · [Source 2](https://docs.m5stack.com/en/core/M5Dial%20V1.1)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `48cb120283c1f06b557707674d76274614ceee86bb3de0d10fbb2d8b112a53c6`

## Dial v1.1 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Dial v1.1 reference preview](../../../../library/thumbs/fd632251396b25a52527e8d21bc5d1a270f5a49a3663c06f087d7a35f3482f2b.webp)](../../../../library/media/fd632251396b25a52527e8d21bc5d1a270f5a49a3663c06f087d7a35f3482f2b.pdf)

[Open original reference](../../../../library/media/fd632251396b25a52527e8d21bc5d1a270f5a49a3663c06f087d7a35f3482f2b.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Dial_v1.1.pdf) · [Source 2](https://docs.m5stack.com/en/core/M5Dial%20V1.1)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `fd632251396b25a52527e8d21bc5d1a270f5a49a3663c06f087d7a35f3482f2b`

## Dial Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Dial v1.1 reference preview](../../../../library/thumbs/66be81ef2255363bbac105bffb959c33daad6239a0caa6e17f68660d1f6cd99d.webp)](../../../../library/media/66be81ef2255363bbac105bffb959c33daad6239a0caa6e17f68660d1f6cd99d.pdf)

[Open original reference](../../../../library/media/66be81ef2255363bbac105bffb959c33daad6239a0caa6e17f68660d1f6cd99d.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/499/Sch_M5Dial.pdf) · [Source 2](https://docs.m5stack.com/en/core/M5Dial)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `66be81ef2255363bbac105bffb959c33daad6239a0caa6e17f68660d1f6cd99d`

## HY2.0-4P · PORT.A, PORT.B · cable view

**connector reference** · M5Stack K130-V11 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Dial v1.1 reference preview](../../../../library/thumbs/dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7.webp)](../../../../library/media/dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7.svg)

[Open original reference](../../../../library/media/dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7.svg) · [Source 2](https://docs.m5stack.com/en/core/Dial_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Image revision: Dial v1.1 · K130-V11 · M5Stack manual 2026-12-10 · match your PCB revision

SHA-256: `dbcafa0b4987ddebf7d41b63bf179e3bfd7b6f7426cbab59ceee1f58976d95e7`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
