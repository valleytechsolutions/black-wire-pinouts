# StamPLC

**M5Stack** · Source collection

Revision: StamPLC · K141 · I/O drawing V10

Coverage: Align VIN at top left and 5V_OUT at right in the third row. Follow J9 pin 1. G15/G13 serve sensors, clock and expanders. G14 is a shared interrupt. G3 resets peripherals and LCD. G9/G7/G8 share card SPI. The LCD uses G7/G8. External CS is G11. The card and LCD use G10 and G12.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-a88a1fadbe8a66e238)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/StamPLC)

- **hardware-guide / board**: [M5Stack K141 · manual p. 11 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/StamPLC.pdf) · online
- **hardware-guide / board**: [M5Stack K141 · StamPLC](https://docs.m5stack.com/en/core/StamPLC) · online
- **schematic / board**: [M5Stack K141 · StamPLC-Bus table and J9](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1129/K141_sch_StamPLC_V10_IO.pdf) · online

Align VIN at top left and 5V_OUT at right in the third row. Follow J9 pin 1. G15/G13 serve sensors, clock and expanders. G14 is a shared interrupt. G3 resets peripherals and LCD. G9/G7/G8 share card SPI. The LCD uses G7/G8. External CS is G11. The card and LCD use G10 and G12.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/StamPLC)

## StamPLC-Bus

G15/G13 serve sensors, clock and expanders. G14 is a shared interrupt. G3 resets peripherals and LCD. G9/G7/G8 share card SPI. The LCD uses G7/G8. External CS is G11. The card and LCD use G10 and G12.

Align VIN at top left and 5V_OUT at right in the third row. Follow J9 pin 1.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VIN / 1 | Supply input |  |
| GND / 2 | Ground |  |
| GND / 3 | Ground |  |
| GND / 4 | Ground |  |
| GND / 5 | Ground |  |
| 5V_OUT / 6 | 5 V output |  |
| G15 / 7 | I²C SCL · ADC2_CH4 |  |
| G13 / 8 | I²C SDA · ADC2_CH2 |  |
| G3 / 9 | PHY_RST · STRAP · ADC1_CH2 |  |
| G14 / 10 | INT · ADC2_CH3 |  |
| G9 / 11 | SPI MISO · ADC1_CH8 |  |
| G7 / 12 | SPI SCK · ADC1_CH6 |  |
| G8 / 13 | SPI MOSI · ADC1_CH7 |  |
| G11 / 14 | SPI CS · EXT · ADC2_CH0 |  |
| G40 / 15 | Custom |  |
| G41 / 16 | Custom |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4b6fc9211771caa86a89b456eb117f2b4f338bdbd0e2466706abbde7b537f529.svg) · StamPLC-Bus · contact numbers · Checked StamPLC-Bus table and J9 and M5Stack K141 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only the Grove ports are shown. This sheet excludes the control terminals.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K141 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Only the Grove ports are shown. This sheet excludes the control terminals.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G5 / Yellow | GPIO 5 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G4 / White | GPIO 4 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K141 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack StamPLC · K141 · StamPLC-Bus

**pinout image** · Checked StamPLC-Bus table and J9 and M5Stack K141 on 2026-12-17. No electrical test. · SVG

[![StamPLC reference preview](../../../../library/thumbs/4b6fc9211771caa86a89b456eb117f2b4f338bdbd0e2466706abbde7b537f529.webp)](../../../../library/media/4b6fc9211771caa86a89b456eb117f2b4f338bdbd0e2466706abbde7b537f529.svg)

[Open original reference](../../../../library/media/4b6fc9211771caa86a89b456eb117f2b4f338bdbd0e2466706abbde7b537f529.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4b6fc9211771caa86a89b456eb117f2b4f338bdbd0e2466706abbde7b537f529.svg) · [Source 2](https://docs.m5stack.com/en/core/StamPLC) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G15/G13 serve sensors, clock and expanders. G14 is a shared interrupt. G3 resets peripherals and LCD. G9/G7/G8 share card SPI. The LCD uses G7/G8. External CS is G11. The card and LCD use G10 and G12.

Image revision: StamPLC · K141 · I/O drawing V10

SHA-256: `4b6fc9211771caa86a89b456eb117f2b4f338bdbd0e2466706abbde7b537f529`

## Dimensions

**source reference** · Unreviewed source · PNG

[![StamPLC reference preview](../../../../library/thumbs/be21af8b6868b44a881893ad9c5c321f3917ffbb6c8836d1da107669ba33b6da.webp)](../../../../library/media/be21af8b6868b44a881893ad9c5c321f3917ffbb6c8836d1da107669ba33b6da.png)

[Open original reference](../../../../library/media/be21af8b6868b44a881893ad9c5c321f3917ffbb6c8836d1da107669ba33b6da.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1129/K141_Model_Size_sch_01.png) · [Source 2](https://docs.m5stack.com/en/core/StamPLC)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `be21af8b6868b44a881893ad9c5c321f3917ffbb6c8836d1da107669ba33b6da`

## HY2.0-4P · PORT.A, PORT.C · cable view

**connector reference** · M5Stack K141 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![StamPLC reference preview](../../../../library/thumbs/dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d.webp)](../../../../library/media/dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d.svg)

[Open original reference](../../../../library/media/dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d.svg) · [Source 2](https://docs.m5stack.com/en/core/StamPLC) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the Grove ports are shown. This sheet excludes the control terminals.

Image revision: StamPLC · K141 · M5Stack manual 2026-11-27 · match your PCB revision

SHA-256: `dd52c58b9f9cec757a8f35fe325356e2135a42f08c9acd6f8b497a1b495b220d`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
