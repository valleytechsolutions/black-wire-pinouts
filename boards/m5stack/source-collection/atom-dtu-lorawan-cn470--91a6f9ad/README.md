# Atom DTU LoRaWAN-CN470

**M5Stack** · Source collection

Revision: Atom DTU LoRaWAN-CN470 · A152-CN470 · PCB revision unconfirmed

Coverage: M5Stack Atomic-Bus, top view of the base. Place the five-contact column on the right. Pin 1 is alone at the upper right. Atomic-Bus header only. Atom Lite host · LoRa RX G19 / TX G22. RS485 RX G33 / TX G23. Port A shares G25 and G21. AtomS3 host · LoRa RX G6 / TX G5. RS485 RX G8 / TX G7. TX/RX labels use host directions. A dash means unspecified. Confirm the host PinMap and signal directions before connecting another device.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-208741696f5b5c40f5)

Device category: **Radios & GNSS**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/atom/Atom_DTU_LoRaWAN-CN470)

- **hardware-guide / board**: [Atom DTU LoRaWAN-CN470 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/atom/Atom_DTU_LoRaWAN-CN470.pdf) · [saved document](../../../../library/media/31381565355e150b527268c0d792033ccac61019aa14d5fc08a567f81450978c.pdf)
- **hardware-guide / board**: [M5Stack A152-CN470 · Atom DTU LoRaWAN-CN470](https://docs.m5stack.com/en/atom/Atom_DTU_LoRaWAN-CN470) · online

M5Stack Atomic-Bus, top view of the base. Place the five-contact column on the right. Pin 1 is alone at the upper right. Atomic-Bus header only. Atom Lite host · LoRa RX G19 / TX G22. RS485 RX G33 / TX G23. Port A shares G25 and G21. AtomS3 host · LoRa RX G6 / TX G5. RS485 RX G8 / TX G7. TX/RX labels use host directions. A dash means unspecified. Confirm the host PinMap and signal directions before connecting another device.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/atom/Atom_DTU_LoRaWAN-CN470)

## Atomic-Bus left

Atomic-Bus header only. Atom Lite host · LoRa RX G19 / TX G22. RS485 RX G33 / TX G23. Port A shares G25 and G21. AtomS3 host · LoRa RX G6 / TX G5. RS485 RX G8 / TX G7. TX/RX labels use host directions. A dash means unspecified. Confirm the host PinMap and signal directions before connecting another device.

M5Stack Atomic-Bus, top view of the base. Place the five-contact column on the right. Pin 1 is alone at the upper right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| PORT.A / 2 | Port A route · Atom Lite P2/P3 G21 |  |
| PORT.A / 4 | Port A route · Atom Lite P2/P3 G25 |  |
| 5V / 6 | 5 V rail |  |
| GND / 8 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384.svg) · Atomic-Bus left · contact numbers · Checked PinMap • Atomic-Bus, top view and CN470 schematic P2/P3 and M5Stack A152-CN470 on 2026-12-17. No electrical test.

## Atomic-Bus right

Atomic-Bus header only. Atom Lite host · LoRa RX G19 / TX G22. RS485 RX G33 / TX G23. Port A shares G25 and G21. AtomS3 host · LoRa RX G6 / TX G5. RS485 RX G8 / TX G7. TX/RX labels use host directions. A dash means unspecified. Confirm the host PinMap and signal directions before connecting another device.

M5Stack Atomic-Bus, top view of the base. Place the five-contact column on the right. Pin 1 is alone at the upper right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail |  |
| UART_TX / 3 | UART transmit · Atom Lite P2/P3 G22 |  |
| UART_RX / 5 | UART receive · Atom Lite P2/P3 G19 |  |
| RS485_TX / 7 | RS485 path · TX · Atom Lite P2/P3 G23 |  |
| RS485_RX / 9 | RS485 path · RX · Atom Lite P2/P3 G33 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384.svg) · Atomic-Bus right · contact numbers · Checked PinMap • Atomic-Bus, top view and CN470 schematic P2/P3 and M5Stack A152-CN470 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only with the Atom Lite host. Other Atom variants can route different GPIOs.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G25 (Atom Lite) / Yellow | GPIO 25 (Atom Lite) as labeled by M5Stack. Confirm direction and shared functions. |  |
| G21 (Atom Lite) / White | GPIO 21 (Atom Lite) as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b9d8b001c99a820d8e480baaa61904ece8c30a6c8d3f9451e76fe1f440992955.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack A152-CN470 manual p. 6 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Atom DTU LoRaWAN-CN470 · A152-CN470 · Atomic-Bus header

**pinout image** · Checked PinMap • Atomic-Bus, top view and CN470 schematic P2/P3 and M5Stack A152-CN470 on 2026-12-17. No electrical test. · SVG

[![Atom DTU LoRaWAN-CN470 reference preview](../../../../library/thumbs/37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384.webp)](../../../../library/media/37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384.svg)

[Open original reference](../../../../library/media/37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384.svg) · [Source 2](https://docs.m5stack.com/en/atom/Atom_DTU_LoRaWAN-CN470) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Atomic-Bus header only. Atom Lite host · LoRa RX G19 / TX G22. RS485 RX G33 / TX G23. Port A shares G25 and G21. AtomS3 host · LoRa RX G6 / TX G5. RS485 RX G8 / TX G7. TX/RX labels use host directions. A dash means unspecified. Confirm the host PinMap and signal directions before connecting another device.

Image revision: Atom DTU LoRaWAN-CN470 · A152-CN470 · PCB revision unconfirmed

SHA-256: `37d50c294704e6c4e483b239316da1f9331ab79a7905f5d8c0696c4b20ea4384`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Atom DTU LoRaWAN-CN470 reference preview](../../../../library/thumbs/b650fe051af55f3d28982a78d6ad4d1d87f6cf92aaee3aa57b4009f0f3021077.webp)](../../../../library/media/b650fe051af55f3d28982a78d6ad4d1d87f6cf92aaee3aa57b4009f0f3021077.png)

[Open original reference](../../../../library/media/b650fe051af55f3d28982a78d6ad4d1d87f6cf92aaee3aa57b4009f0f3021077.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1138/A152_Model_Size_page_01.png) · [Source 2](https://docs.m5stack.com/en/atom/Atom%20DTU%20LoRaWAN-CN470)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `b650fe051af55f3d28982a78d6ad4d1d87f6cf92aaee3aa57b4009f0f3021077`

## Atom DTU LoRaWAN-CN470 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Atom DTU LoRaWAN-CN470 reference preview](../../../../library/thumbs/31381565355e150b527268c0d792033ccac61019aa14d5fc08a567f81450978c.webp)](../../../../library/media/31381565355e150b527268c0d792033ccac61019aa14d5fc08a567f81450978c.pdf)

[Open original reference](../../../../library/media/31381565355e150b527268c0d792033ccac61019aa14d5fc08a567f81450978c.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/atom/Atom_DTU_LoRaWAN-CN470.pdf) · [Source 2](https://docs.m5stack.com/en/atom/Atom%20DTU%20LoRaWAN-CN470)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `31381565355e150b527268c0d792033ccac61019aa14d5fc08a567f81450978c`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack A152-CN470 manual p. 6 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Atom DTU LoRaWAN-CN470 reference preview](../../../../library/thumbs/b9d8b001c99a820d8e480baaa61904ece8c30a6c8d3f9451e76fe1f440992955.webp)](../../../../library/media/b9d8b001c99a820d8e480baaa61904ece8c30a6c8d3f9451e76fe1f440992955.svg)

[Open original reference](../../../../library/media/b9d8b001c99a820d8e480baaa61904ece8c30a6c8d3f9451e76fe1f440992955.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b9d8b001c99a820d8e480baaa61904ece8c30a6c8d3f9451e76fe1f440992955.svg) · [Source 2](https://docs.m5stack.com/en/atom/Atom_DTU_LoRaWAN-CN470) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only with the Atom Lite host. Other Atom variants can route different GPIOs.

Image revision: Atom DTU LoRaWAN-CN470 · A152-CN470 · M5Stack manual 2026-12-10 · match your PCB revision

SHA-256: `b9d8b001c99a820d8e480baaa61904ece8c30a6c8d3f9451e76fe1f440992955`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
