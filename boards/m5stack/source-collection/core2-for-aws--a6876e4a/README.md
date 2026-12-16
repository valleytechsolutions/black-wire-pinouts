# Core2 For AWS

**M5Stack** · Source collection

Revision: Core2 For AWS · K010-AWS · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-d43cf2169f45b52c21)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/core2_for_aws)

- **hardware-guide / board**: [M5Stack K010-AWS · manual p. 10 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2_For_AWS.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/core2_for_aws)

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/52438d3a9666df2834bc0e0204667bd5ea675dfd5836d358c89f029177567570.svg) · Core2 For AWS - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K010-AWS manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K010-AWS manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G14 / Yellow | GPIO 14 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G13 / White | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K010-AWS manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core2 For AWS - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Core2 For AWS reference preview](../../../../library/thumbs/52438d3a9666df2834bc0e0204667bd5ea675dfd5836d358c89f029177567570.webp)](../../../../library/media/52438d3a9666df2834bc0e0204667bd5ea675dfd5836d358c89f029177567570.svg)

[Open original reference](../../../../library/media/52438d3a9666df2834bc0e0204667bd5ea675dfd5836d358c89f029177567570.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/52438d3a9666df2834bc0e0204667bd5ea675dfd5836d358c89f029177567570.svg) · [Source 2](https://docs.m5stack.com/en/core/core2_for_aws) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Core2 For AWS · K010-AWS · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `52438d3a9666df2834bc0e0204667bd5ea675dfd5836d358c89f029177567570`

## Dimensions

**source reference** · Unreviewed source · JPG

[![Core2 For AWS reference preview](../../../../library/thumbs/761a5753d07e9c691340e5588a52e287caf74ef2e134877b9079fcf674c696f2.webp)](../../../../library/media/761a5753d07e9c691340e5588a52e287caf74ef2e134877b9079fcf674c696f2.jpg)

[Open original reference](../../../../library/media/761a5753d07e9c691340e5588a52e287caf74ef2e134877b9079fcf674c696f2.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/core2_for_aws/img-dea808fa-615c-41c0-9d1c-b1c4d56f3900.jpg) · [Source 2](https://docs.m5stack.com/en/core/core2_for_aws)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `761a5753d07e9c691340e5588a52e287caf74ef2e134877b9079fcf674c696f2`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K010-AWS manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core2 For AWS reference preview](../../../../library/thumbs/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.webp)](../../../../library/media/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.svg)

[Open original reference](../../../../library/media/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9.svg) · [Source 2](https://docs.m5stack.com/en/core/core2_for_aws) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Check that the matching base is fitted before using B and C.

Image revision: Core2 For AWS · K010-AWS · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `74691c0785a2f63c082ca0dac3202fecf50101867138508d00281e3529555cf9`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
