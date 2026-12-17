# Module13.2 QRCode

**M5Stack** · Source collection

Revision: Module13.2 QRCode · M145 · PCB revision unconfirmed

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. SW indicates selectable paths. The QR serial lines can share routes with Port C. Check the interface mode. Port B also shares this header. Match the switch settings before enabling a UART. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-b9e9cca64dddf0e6aa)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/module/Module13.2_QRCode)

- **schematic / board**: [Module13.2 QRCode Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1163/SCH_Module13.2_QRCODE_V1.0.pdf) · [saved document](../../../../library/media/3b5a2f96e01b417f534e426401e1afac6b6f08bb81e5de41d42b0f461fc7dfa6.pdf)
- **hardware-guide / board**: [M5Stack M145 · online PinMap · HY2.0-4P cable assignments](https://docs.m5stack.com/en/module/Module13.2_QRCode) · online
- **hardware-guide / board**: [M5Stack M145 · Module13.2 QRCode · Hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/module/Module13.2_QRCode.pdf) · online

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. SW indicates selectable paths. The QR serial lines can share routes with Port C. Check the interface mode. Port B also shares this header. Match the switch settings before enabling a UART. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/module/Module13.2_QRCode)

## M5-Bus

M5-Bus header only. SW indicates selectable paths. The QR serial lines can share routes with Port C. Check the interface mode. Port B also shares this header. Match the switch settings before enabling a UART. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| — / 2 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| GND / 3 | Ground |  |
| PORT.B / 4 | Port B route |  |
| GND / 5 | Ground |  |
| — / 6 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 7 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 8 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 9 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| PORT.B / 10 | Port B route |  |
| — / 11 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 12 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| QR_TX / NC (SW) / 13 | Switch route |  |
| QR_RX / NC (SW) / 14 | Switch route |  |
| QR_TX / PORT.C_UART_RX (SW) / 15 | Switch route |  |
| QR_RX / PORT.C_UART_TX (SW) / 16 | Switch route |  |
| I2C_SDA / 17 | I²C data |  |
| I2C_SCL / 18 | I²C clock |  |
| — / 19 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 20 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| QR_RX / NC (SW) / 21 | Switch route |  |
| QR_TX / NC (SW) / 22 | Switch route |  |
| QR_RX / NC (SW) / 23 | Switch route |  |
| — / 24 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| HPWR / 25 | Power contact |  |
| QR_TX / NC (SW) / 26 | Switch route |  |
| HPWR / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HPWR / 29 | Power contact |  |
| — / 30 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/548ea18abbab2891b7fb124e8487db1b5886af4ae0a6b3504a0b9f7af86ba3be.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and M5Stack M145 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Ports A and B only. Port C is switchable between USB and UART and is excluded.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| I2C_SDA / Yellow | Signal as marked by M5Stack. Check the selected interface or host. |  |
| I2C_SCL / White | Signal as marked by M5Stack. Check the selected interface or host. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack M145 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Ports A and B only. Port C is switchable between USB and UART and is excluded.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| OUT / Yellow | Signal as marked by M5Stack. Check the selected interface or host. |  |
| IN / White | Signal as marked by M5Stack. Check the selected interface or host. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack M145 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Module13.2 QRCode · M145 · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and M5Stack M145 on 2026-12-17. No electrical test. · SVG

[![Module13.2 QRCode reference preview](../../../../library/thumbs/548ea18abbab2891b7fb124e8487db1b5886af4ae0a6b3504a0b9f7af86ba3be.webp)](../../../../library/media/548ea18abbab2891b7fb124e8487db1b5886af4ae0a6b3504a0b9f7af86ba3be.svg)

[Open original reference](../../../../library/media/548ea18abbab2891b7fb124e8487db1b5886af4ae0a6b3504a0b9f7af86ba3be.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/548ea18abbab2891b7fb124e8487db1b5886af4ae0a6b3504a0b9f7af86ba3be.svg) · [Source 2](https://docs.m5stack.com/en/module/Module13.2_QRCode) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. SW indicates selectable paths. The QR serial lines can share routes with Port C. Check the interface mode. Port B also shares this header. Match the switch settings before enabling a UART. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

Image revision: Module13.2 QRCode · M145 · PCB revision unconfirmed

SHA-256: `548ea18abbab2891b7fb124e8487db1b5886af4ae0a6b3504a0b9f7af86ba3be`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Module13.2 QRCode reference preview](../../../../library/thumbs/bd4eb010f45b341a588af717177d44c79ed2ec61edca0ab73c6539e04a249020.webp)](../../../../library/media/bd4eb010f45b341a588af717177d44c79ed2ec61edca0ab73c6539e04a249020.png)

[Open original reference](../../../../library/media/bd4eb010f45b341a588af717177d44c79ed2ec61edca0ab73c6539e04a249020.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1163/qrcoder-module_page_01.png) · [Source 2](https://docs.m5stack.com/en/module/Module13.2_QRCode)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `bd4eb010f45b341a588af717177d44c79ed2ec61edca0ab73c6539e04a249020`

## Module13.2 QRCode Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Module13.2 QRCode reference preview](../../../../library/thumbs/3b5a2f96e01b417f534e426401e1afac6b6f08bb81e5de41d42b0f461fc7dfa6.webp)](../../../../library/media/3b5a2f96e01b417f534e426401e1afac6b6f08bb81e5de41d42b0f461fc7dfa6.pdf)

[Open original reference](../../../../library/media/3b5a2f96e01b417f534e426401e1afac6b6f08bb81e5de41d42b0f461fc7dfa6.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1163/SCH_Module13.2_QRCODE_V1.0.pdf) · [Source 2](https://docs.m5stack.com/en/module/Module13.2_QRCode)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `3b5a2f96e01b417f534e426401e1afac6b6f08bb81e5de41d42b0f461fc7dfa6`

## HY2.0-4P · PORT.A, PORT.B · cable view

**connector reference** · M5Stack M145 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Module13.2 QRCode reference preview](../../../../library/thumbs/00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b.webp)](../../../../library/media/00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b.svg)

[Open original reference](../../../../library/media/00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b.svg) · [Source 2](https://docs.m5stack.com/en/module/Module13.2_QRCode) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Ports A and B only. Port C is switchable between USB and UART and is excluded.

Image revision: Module13.2 QRCode · M145 · M5Stack PinMap · match your PCB revision

SHA-256: `00301e7a9e0fa68f36acb52927dbd210434dc021a4676ab50eaa44f7a1cf280b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
