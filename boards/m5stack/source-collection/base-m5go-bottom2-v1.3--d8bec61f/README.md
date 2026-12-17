# Base M5GO Bottom2 v1.3

**M5Stack** · Source collection

Revision: Base M5GO Bottom2 v1.3 · A014-C-V13 · v1.3 · J4 schematic v1.31

Coverage: Face the host underside. Align the bus left and the three GND contacts at top left. Core2 GPIO assignments follow J4. The BMI270 and pogo pins share I²C. G25 drives the LED bar. G0 is a boot strap. Keep the microphone clock clear during reset. NC refers only to the base.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-f7de86290aace08049)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3)

- **schematic / board**: [Base M5GO Bottom2 v1.3 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1227/SCH_M5GO-Bottom2_SCH_Main_V1.31_2026_03_16_10_32_04.pdf) · [saved document](../../../../library/media/3763ab7883b2b2b0908c182aeeff385a653fd80707f2d07b1119aa7ddee10e6d.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3) · online
- **hardware-guide / board**: [Base M5GO Bottom2 v1.3 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/base/Base_M5GO_Bottom2_v1.3.pdf) · [saved document](../../../../library/media/7dd4ef888bf00d0cd62b2d1048cbebfde134dc60e72452c2491a6b66b53d3110.pdf)

Face the host underside. Align the bus left and the three GND contacts at top left. Core2 GPIO assignments follow J4. The BMI270 and pogo pins share I²C. G25 drives the LED bar. G0 is a boot strap. Keep the microphone clock clear during reset. NC refers only to the base.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3)

## M5-Bus

Core2 GPIO assignments follow J4. The BMI270 and pogo pins share I²C. G25 drives the LED bar. G0 is a boot strap. Keep the microphone clock clear during reset. NC refers only to the base.

Face the host underside. Align the bus left and the three GND contacts at top left.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| NC / 2 | No connection |  |
| GND / 3 | Ground |  |
| PORT.B / 4 | G36 · input only |  |
| GND / 5 | Ground |  |
| NC / 6 | No connection |  |
| NC / 7 | No connection |  |
| RGB LED / 8 | G25 · LED data |  |
| NC / 9 | No connection |  |
| PORT.B / 10 | G26 · output |  |
| NC / 11 | No connection |  |
| 3V3 / 12 | 3.3 V rail |  |
| NC / 13 | No connection |  |
| NC / 14 | No connection |  |
| UART_RX / 15 | G13 · UART RX |  |
| UART_TX / 16 | G14 · UART TX |  |
| IMU_SDA / 17 | G21 · I²C data |  |
| IMU_SCL / 18 | G22 · I²C clock |  |
| NC / 19 | No connection |  |
| NC / 20 | No connection |  |
| NC / 21 | No connection |  |
| NC / 22 | No connection |  |
| NC / 23 | No connection |  |
| I2S_LRCK / 24 | G0 · mic clock · STRAP |  |
| NC / 25 | No connection |  |
| I2S_DIN / 26 | G34 · mic data · IN ONLY |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ddef68e756b79b671b03bea862d53cb8d833f03347a67675f85b5076c63ad1ca.svg) · M5-Bus · contact numbers · Checked M5-Bus table and J4 and M5Stack A014-C-V13 on 2026-12-17. No electrical test.

## PORT.B / HY2.0-4P

Grove cable contacts only. Use with the matching Core2 host. Check the revision printed on the base.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack A014-C-V13 manual p. 4 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Use with the matching Core2 host. Check the revision printed on the base.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G14 / Yellow | GPIO 14 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G13 / White | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack A014-C-V13 manual p. 4 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Base M5GO Bottom2 v1.3 · A014-C-V13 · M5-Bus

**pinout image** · Checked M5-Bus table and J4 and M5Stack A014-C-V13 on 2026-12-17. No electrical test. · SVG

[![Base M5GO Bottom2 v1.3 reference preview](../../../../library/thumbs/ddef68e756b79b671b03bea862d53cb8d833f03347a67675f85b5076c63ad1ca.webp)](../../../../library/media/ddef68e756b79b671b03bea862d53cb8d833f03347a67675f85b5076c63ad1ca.svg)

[Open original reference](../../../../library/media/ddef68e756b79b671b03bea862d53cb8d833f03347a67675f85b5076c63ad1ca.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ddef68e756b79b671b03bea862d53cb8d833f03347a67675f85b5076c63ad1ca.svg) · [Source 2](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Core2 GPIO assignments follow J4. The BMI270 and pogo pins share I²C. G25 drives the LED bar. G0 is a boot strap. Keep the microphone clock clear during reset. NC refers only to the base.

Image revision: Base M5GO Bottom2 v1.3 · A014-C-V13 · v1.3 · J4 schematic v1.31

SHA-256: `ddef68e756b79b671b03bea862d53cb8d833f03347a67675f85b5076c63ad1ca`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Base M5GO Bottom2 v1.3 reference preview](../../../../library/thumbs/afb95d767fbd7c2d9c66bdbe145055e59f153e651d5e5f5775619a14808a7681.webp)](../../../../library/media/afb95d767fbd7c2d9c66bdbe145055e59f153e651d5e5f5775619a14808a7681.png)

[Open original reference](../../../../library/media/afb95d767fbd7c2d9c66bdbe145055e59f153e651d5e5f5775619a14808a7681.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1227/A014-C-V13_Base_M5GO_Bottom2_v1.3_model_size_page_01.png) · [Source 2](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `afb95d767fbd7c2d9c66bdbe145055e59f153e651d5e5f5775619a14808a7681`

## Base M5GO Bottom2 v1.3 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Base M5GO Bottom2 v1.3 reference preview](../../../../library/thumbs/7dd4ef888bf00d0cd62b2d1048cbebfde134dc60e72452c2491a6b66b53d3110.webp)](../../../../library/media/7dd4ef888bf00d0cd62b2d1048cbebfde134dc60e72452c2491a6b66b53d3110.pdf)

[Open original reference](../../../../library/media/7dd4ef888bf00d0cd62b2d1048cbebfde134dc60e72452c2491a6b66b53d3110.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/base/Base_M5GO_Bottom2_v1.3.pdf) · [Source 2](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `7dd4ef888bf00d0cd62b2d1048cbebfde134dc60e72452c2491a6b66b53d3110`

## Base M5GO Bottom2 v1.3 Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Base M5GO Bottom2 v1.3 reference preview](../../../../library/thumbs/3763ab7883b2b2b0908c182aeeff385a653fd80707f2d07b1119aa7ddee10e6d.webp)](../../../../library/media/3763ab7883b2b2b0908c182aeeff385a653fd80707f2d07b1119aa7ddee10e6d.pdf)

[Open original reference](../../../../library/media/3763ab7883b2b2b0908c182aeeff385a653fd80707f2d07b1119aa7ddee10e6d.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1227/SCH_M5GO-Bottom2_SCH_Main_V1.31_2026_03_16_10_32_04.pdf) · [Source 2](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `3763ab7883b2b2b0908c182aeeff385a653fd80707f2d07b1119aa7ddee10e6d`

## HY2.0-4P · PORT.B, PORT.C · cable view

**connector reference** · M5Stack A014-C-V13 manual p. 4 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Base M5GO Bottom2 v1.3 reference preview](../../../../library/thumbs/0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01.webp)](../../../../library/media/0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01.svg)

[Open original reference](../../../../library/media/0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01.svg) · [Source 2](https://docs.m5stack.com/en/base/Base_M5GO_Bottom2_v1.3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Use with the matching Core2 host. Check the revision printed on the base.

Image revision: Base M5GO Bottom2 v1.3 · A014-C-V13 · M5Stack manual 2026-09-29 · match your PCB revision

SHA-256: `0c9dc9d178786b862f3327283d196e76caef50121c37a15bad7246347011bf01`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
