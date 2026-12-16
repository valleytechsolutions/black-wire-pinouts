# Core2 For AWS v1.3

**M5Stack** · Source collection

Revision: Core2 For AWS v1.3 · K010-AWS-V13 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-e26c1d94097665811a)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3)

- **schematic / recorded-source**: [Core2 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [saved document](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)
- **schematic / recorded-source**: [M5GO-Bottom For AWS v1.3 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1226/SCH_M5GO_Bottom2_SCH_Main_V1.3_AWS_Version_2026_01_30_10_06_42.pdf) · [saved document](../../../../library/media/10e007d004efaa888ee524af118f184d6eab7b1b8faef53bd2847cacfc6766ef.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3) · online
- **hardware-guide / board**: [Core2 For AWS v1.3 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2_For_AWS_v1.3.pdf) · [saved document](../../../../library/media/f50fc37ceac17125dd2af1c990f861d18d5b4e8f9d05603e72e6f0cfff0a72fc.pdf)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3)

## M5-Bus

Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | ADC · Analog input |  |
| GND / 3 | Ground |  |
| G36 / 4 | ADC · Analog input |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G23 / 7 | MOSI · SPI data out |  |
| G25 / 8 | DAC · Analog output |  |
| G38 / 9 | MISO · SPI data in |  |
| G26 / 10 | DAC · Analog output |  |
| G18 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | RXD0 · UART0 receive |  |
| G1 / 14 | TXD0 · UART0 transmit |  |
| G13 / 15 | RXD2 · UART2 receive |  |
| G14 / 16 | TXD2 · UART2 transmit |  |
| G21 / 17 | Int SDA · Internal I²C data |  |
| G22 / 18 | Int SCL · Internal I²C clock |  |
| G32 / 19 | PORT.A SDA · Port A data |  |
| G33 / 20 | PORT.A SCL · Port A clock |  |
| G27 / 21 | GPIO · Digital I/O |  |
| G19 / 22 | GPIO · Digital I/O |  |
| G2 / 23 | I2S_DOUT · Audio data out |  |
| G0 / 24 | I2S_LRCK · Audio word select |  |
| NC / 25 | No connection |  |
| G34 / 26 | I2S_DATA · Audio data |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/44e8aff211914a032334823ba7468914a33d42af431414748913826759dfc441.svg) · Core2 For AWS v1.3 - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K010-AWS-V13 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K010-AWS-V13 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G14 / Yellow | GPIO 14 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G13 / White | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K010-AWS-V13 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core2 For AWS v1.3 - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Core2 For AWS v1.3 reference preview](../../../../library/thumbs/44e8aff211914a032334823ba7468914a33d42af431414748913826759dfc441.webp)](../../../../library/media/44e8aff211914a032334823ba7468914a33d42af431414748913826759dfc441.svg)

[Open original reference](../../../../library/media/44e8aff211914a032334823ba7468914a33d42af431414748913826759dfc441.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/44e8aff211914a032334823ba7468914a33d42af431414748913826759dfc441.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Core2 For AWS v1.3 · K010-AWS-V13 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `44e8aff211914a032334823ba7468914a33d42af431414748913826759dfc441`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Core2 For AWS v1.3 reference preview](../../../../library/thumbs/7bd42301cdd368ea1b0020201a84bd2bcdeeb9ac55e9d4913cbb6d1f79208ff2.webp)](../../../../library/media/7bd42301cdd368ea1b0020201a84bd2bcdeeb9ac55e9d4913cbb6d1f79208ff2.png)

[Open original reference](../../../../library/media/7bd42301cdd368ea1b0020201a84bd2bcdeeb9ac55e9d4913cbb6d1f79208ff2.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1226/K010-AWS-V13_Core2_For_AWS_v1.3_Dimension_Diagram_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `7bd42301cdd368ea1b0020201a84bd2bcdeeb9ac55e9d4913cbb6d1f79208ff2`

## Core2 For AWS v1.3 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Core2 For AWS v1.3 reference preview](../../../../library/thumbs/f50fc37ceac17125dd2af1c990f861d18d5b4e8f9d05603e72e6f0cfff0a72fc.webp)](../../../../library/media/f50fc37ceac17125dd2af1c990f861d18d5b4e8f9d05603e72e6f0cfff0a72fc.pdf)

[Open original reference](../../../../library/media/f50fc37ceac17125dd2af1c990f861d18d5b4e8f9d05603e72e6f0cfff0a72fc.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2_For_AWS_v1.3.pdf) · [Source 2](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `f50fc37ceac17125dd2af1c990f861d18d5b4e8f9d05603e72e6f0cfff0a72fc`

## Core2 Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Core2 For AWS v1.3 reference preview](../../../../library/thumbs/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.webp)](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

[Open original reference](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [Source 2](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f`

## M5GO-Bottom For AWS v1.3 Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![Core2 For AWS v1.3 reference preview](../../../../library/thumbs/10e007d004efaa888ee524af118f184d6eab7b1b8faef53bd2847cacfc6766ef.webp)](../../../../library/media/10e007d004efaa888ee524af118f184d6eab7b1b8faef53bd2847cacfc6766ef.pdf)

[Open original reference](../../../../library/media/10e007d004efaa888ee524af118f184d6eab7b1b8faef53bd2847cacfc6766ef.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1226/SCH_M5GO_Bottom2_SCH_Main_V1.3_AWS_Version_2026_01_30_10_06_42.pdf) · [Source 2](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `10e007d004efaa888ee524af118f184d6eab7b1b8faef53bd2847cacfc6766ef`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K010-AWS-V13 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core2 For AWS v1.3 reference preview](../../../../library/thumbs/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.webp)](../../../../library/media/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.svg)

[Open original reference](../../../../library/media/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2_For_AWS_v1.3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Image revision: Core2 For AWS v1.3 · K010-AWS-V13 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `d4e912f8f7e8dba81e8cbdf4b4029b98a510522833b610afe43a2839240dbe68`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
