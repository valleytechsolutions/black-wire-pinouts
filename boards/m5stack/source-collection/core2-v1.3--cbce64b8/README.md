# Core2 v1.3

**M5Stack** · Source collection

Revision: Core2 v1.3 · K010-V13 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-4bb8e8491bfda69bc4)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2_v1.3)

- **schematic / board**: [Core2 v1.3 Core Section Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [saved document](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)
- **schematic / board**: [Core2 v1.3 Expansion Board Section Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/486/core2_v1.3_SCH_2025_11_14_09_40_33.pdf) · [saved document](../../../../library/media/7b5def96336139b8ff3b91871ffa476c9b8cd845725263db82e4a8ad8881cea9.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/Core2_v1.3) · online
- **hardware-guide / board**: [M5Stack K010-V13 · manual p. 10 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2_v1.3.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2_v1.3)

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e7696f06491c9cc82e22624f26bfdb371570877d41a48c1e0dc86c959ee2169e.svg) · Core2 v1.3 - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Main unit only. Check the attached base separately for B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/26f7140416843943f15a5f08b419f11b77e08c8b0169159eafc88e2a99f70e5c.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K010-V13 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core2 v1.3 - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Core2 v1.3 reference preview](../../../../library/thumbs/e7696f06491c9cc82e22624f26bfdb371570877d41a48c1e0dc86c959ee2169e.webp)](../../../../library/media/e7696f06491c9cc82e22624f26bfdb371570877d41a48c1e0dc86c959ee2169e.svg)

[Open original reference](../../../../library/media/e7696f06491c9cc82e22624f26bfdb371570877d41a48c1e0dc86c959ee2169e.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e7696f06491c9cc82e22624f26bfdb371570877d41a48c1e0dc86c959ee2169e.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Core2 v1.3 · K010-V13 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `e7696f06491c9cc82e22624f26bfdb371570877d41a48c1e0dc86c959ee2169e`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Core2 v1.3 reference preview](../../../../library/thumbs/9b3f628dae16a7e08720c8cf66a70f2dabc3bf93162f0a86c0e8716f16ebb670.webp)](../../../../library/media/9b3f628dae16a7e08720c8cf66a70f2dabc3bf93162f0a86c0e8716f16ebb670.png)

[Open original reference](../../../../library/media/9b3f628dae16a7e08720c8cf66a70f2dabc3bf93162f0a86c0e8716f16ebb670.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1231/K010-V13_Core2_v1.3_model-size_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.3)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `9b3f628dae16a7e08720c8cf66a70f2dabc3bf93162f0a86c0e8716f16ebb670`

## Core2 v1.3 Core Section Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Core2 v1.3 reference preview](../../../../library/thumbs/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.webp)](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

[Open original reference](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.3)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f`

## Core2 v1.3 Expansion Board Section Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![Core2 v1.3 reference preview](../../../../library/thumbs/7b5def96336139b8ff3b91871ffa476c9b8cd845725263db82e4a8ad8881cea9.webp)](../../../../library/media/7b5def96336139b8ff3b91871ffa476c9b8cd845725263db82e4a8ad8881cea9.pdf)

[Open original reference](../../../../library/media/7b5def96336139b8ff3b91871ffa476c9b8cd845725263db82e4a8ad8881cea9.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/486/core2_v1.3_SCH_2025_11_14_09_40_33.pdf) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.3)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `7b5def96336139b8ff3b91871ffa476c9b8cd845725263db82e4a8ad8881cea9`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K010-V13 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core2 v1.3 reference preview](../../../../library/thumbs/26f7140416843943f15a5f08b419f11b77e08c8b0169159eafc88e2a99f70e5c.webp)](../../../../library/media/26f7140416843943f15a5f08b419f11b77e08c8b0169159eafc88e2a99f70e5c.svg)

[Open original reference](../../../../library/media/26f7140416843943f15a5f08b419f11b77e08c8b0169159eafc88e2a99f70e5c.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/26f7140416843943f15a5f08b419f11b77e08c8b0169159eafc88e2a99f70e5c.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Main unit only. Check the attached base separately for B and C.

Image revision: Core2 v1.3 · K010-V13 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `26f7140416843943f15a5f08b419f11b77e08c8b0169159eafc88e2a99f70e5c`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
