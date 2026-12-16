# Basic

**M5Stack** · Source collection

Revision: Basic · K001 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-b39a307feb2956657f)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/basic)

- **hardware-guide / board**: [M5Stack K001 · manual p. 8 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Basic.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/basic)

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/2189dd883d9c4e4700bc58202e0c7cff8dff36dfb744e96fcedcf2c2f94d5c8f.svg) · Basic - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only the named Grove connector is shown. Check the exact SKU before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e71b00ec2639ac04aa8ae9a293aa72d8acaaa2c0ef2e22db78e7afdfce3c78a5.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K001 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Basic - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Basic reference preview](../../../../library/thumbs/2189dd883d9c4e4700bc58202e0c7cff8dff36dfb744e96fcedcf2c2f94d5c8f.webp)](../../../../library/media/2189dd883d9c4e4700bc58202e0c7cff8dff36dfb744e96fcedcf2c2f94d5c8f.svg)

[Open original reference](../../../../library/media/2189dd883d9c4e4700bc58202e0c7cff8dff36dfb744e96fcedcf2c2f94d5c8f.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/2189dd883d9c4e4700bc58202e0c7cff8dff36dfb744e96fcedcf2c2f94d5c8f.svg) · [Source 2](https://docs.m5stack.com/en/core/basic) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Basic · K001 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `2189dd883d9c4e4700bc58202e0c7cff8dff36dfb744e96fcedcf2c2f94d5c8f`

## Dimensions

**source reference** · Unreviewed source · JPG

[![Basic reference preview](../../../../library/thumbs/4c2b32834ed6d6c1100b5b390394abed840e780b8cfe5be2c3a4131ad9b7e4e8.webp)](../../../../library/media/4c2b32834ed6d6c1100b5b390394abed840e780b8cfe5be2c3a4131ad9b7e4e8.jpg)

[Open original reference](../../../../library/media/4c2b32834ed6d6c1100b5b390394abed840e780b8cfe5be2c3a4131ad9b7e4e8.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/BASIC%20v2.6/module%20size.jpg) · [Source 2](https://docs.m5stack.com/en/core/basic)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `4c2b32834ed6d6c1100b5b390394abed840e780b8cfe5be2c3a4131ad9b7e4e8`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K001 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Basic reference preview](../../../../library/thumbs/e71b00ec2639ac04aa8ae9a293aa72d8acaaa2c0ef2e22db78e7afdfce3c78a5.webp)](../../../../library/media/e71b00ec2639ac04aa8ae9a293aa72d8acaaa2c0ef2e22db78e7afdfce3c78a5.svg)

[Open original reference](../../../../library/media/e71b00ec2639ac04aa8ae9a293aa72d8acaaa2c0ef2e22db78e7afdfce3c78a5.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e71b00ec2639ac04aa8ae9a293aa72d8acaaa2c0ef2e22db78e7afdfce3c78a5.svg) · [Source 2](https://docs.m5stack.com/en/core/basic) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the named Grove connector is shown. Check the exact SKU before use.

Image revision: Basic · K001 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `e71b00ec2639ac04aa8ae9a293aa72d8acaaa2c0ef2e22db78e7afdfce3c78a5`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
