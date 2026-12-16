# Core Metal

**M5Stack** · Source collection

Revision: Core Metal · C001-CNC · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-7248f9fc326a4d6853)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Core_Metal)

- **hardware-guide / board**: [M5Stack C001-CNC · manual p. 10 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core_Metal.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/CORE%20Metal)
- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Core_Metal)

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
| G25 / 8 | DAC/SPK · Analog out / speaker |  |
| G19 / 9 | MISO · SPI data in |  |
| G26 / 10 | DAC · Analog output |  |
| G18 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | RXD0 · UART0 receive |  |
| G1 / 14 | TXD0 · UART0 transmit |  |
| G16 / 15 | RXD2 · UART2 receive |  |
| G17 / 16 | TXD2 · UART2 transmit |  |
| G21 / 17 | Int SDA · Internal I²C data |  |
| G22 / 18 | Int SCL · Internal I²C clock |  |
| G2 / 19 | GPIO · Digital I/O |  |
| G5 / 20 | GPIO · Digital I/O |  |
| G12 / 21 | I2S_SK · Audio serial clock |  |
| G13 / 22 | I2S_WS · Audio word select |  |
| G15 / 23 | I2S_OUT · Audio data out |  |
| G0 / 24 | I2S_MK · Audio master clock |  |
| HPWR / 25 | Power contact |  |
| G34 / 26 | I2S_IN · Audio data in |  |
| HPWR / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HPWR / 29 | Power contact |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fb68c5628f9f99ae9b7a2591fb71230efddd952ed10a1cea57f1960a0f7ac209.svg) · Core Metal - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Main unit Port A only. Ports on an attached base depend on the selected accessory.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8a6771fdeada90728df6e249964ca1c93243ec93b387922aadd5d94b25560961.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack C001-CNC manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core Metal - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Core Metal reference preview](../../../../library/thumbs/fb68c5628f9f99ae9b7a2591fb71230efddd952ed10a1cea57f1960a0f7ac209.webp)](../../../../library/media/fb68c5628f9f99ae9b7a2591fb71230efddd952ed10a1cea57f1960a0f7ac209.svg)

[Open original reference](../../../../library/media/fb68c5628f9f99ae9b7a2591fb71230efddd952ed10a1cea57f1960a0f7ac209.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fb68c5628f9f99ae9b7a2591fb71230efddd952ed10a1cea57f1960a0f7ac209.svg) · [Source 2](https://docs.m5stack.com/en/core/Core_Metal) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Core Metal · C001-CNC · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `fb68c5628f9f99ae9b7a2591fb71230efddd952ed10a1cea57f1960a0f7ac209`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Core Metal reference preview](../../../../library/thumbs/a9f605998089945bdb0b87709bfbf08cd2bd6208b338c6620c106f7421c55cc8.webp)](../../../../library/media/a9f605998089945bdb0b87709bfbf08cd2bd6208b338c6620c106f7421c55cc8.png)

[Open original reference](../../../../library/media/a9f605998089945bdb0b87709bfbf08cd2bd6208b338c6620c106f7421c55cc8.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://static-cdn.m5stack.com/resource/docs/products/core/CORE Metal/img-0b4fe9a8-a7b8-4619-9e2b-a91b163b78d8.png) · [Source 2](https://docs.m5stack.com/en/core/CORE%20Metal)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `a9f605998089945bdb0b87709bfbf08cd2bd6208b338c6620c106f7421c55cc8`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack C001-CNC manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core Metal reference preview](../../../../library/thumbs/8a6771fdeada90728df6e249964ca1c93243ec93b387922aadd5d94b25560961.webp)](../../../../library/media/8a6771fdeada90728df6e249964ca1c93243ec93b387922aadd5d94b25560961.svg)

[Open original reference](../../../../library/media/8a6771fdeada90728df6e249964ca1c93243ec93b387922aadd5d94b25560961.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8a6771fdeada90728df6e249964ca1c93243ec93b387922aadd5d94b25560961.svg) · [Source 2](https://docs.m5stack.com/en/core/CORE%20Metal) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Main unit Port A only. Ports on an attached base depend on the selected accessory.

Image revision: Core Metal · C001-CNC · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `8a6771fdeada90728df6e249964ca1c93243ec93b387922aadd5d94b25560961`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
