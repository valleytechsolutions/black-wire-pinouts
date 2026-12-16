# Fire

**M5Stack** · Source collection

Revision: Fire · K007 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-5b49f71851046f66df)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/fire)

- **hardware-guide / board**: [M5Stack K007 · manual p. 11 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Fire.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/fire)

## M5-Bus

Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/685d5468406c99ae56651522bcac6577632bb2c99a03637ebfc12724be2d7520.svg) · Fire - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Use only with the K007 assembly and matching bottom module.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K007 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Use only with the K007 assembly and matching bottom module.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K007 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Use only with the K007 assembly and matching bottom module.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G17 / Yellow | GPIO 17 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G16 / White | GPIO 16 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K007 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Fire - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Fire reference preview](../../../../library/thumbs/685d5468406c99ae56651522bcac6577632bb2c99a03637ebfc12724be2d7520.webp)](../../../../library/media/685d5468406c99ae56651522bcac6577632bb2c99a03637ebfc12724be2d7520.svg)

[Open original reference](../../../../library/media/685d5468406c99ae56651522bcac6577632bb2c99a03637ebfc12724be2d7520.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/685d5468406c99ae56651522bcac6577632bb2c99a03637ebfc12724be2d7520.svg) · [Source 2](https://docs.m5stack.com/en/core/fire) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

Image revision: Fire · K007 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `685d5468406c99ae56651522bcac6577632bb2c99a03637ebfc12724be2d7520`

## Dimensions

**source reference** · Unreviewed source · JPG

[![Fire reference preview](../../../../library/thumbs/1d307da6487e9573ed792012bed856839e1e7935cf69508392b2ee9d9db76e48.webp)](../../../../library/media/1d307da6487e9573ed792012bed856839e1e7935cf69508392b2ee9d9db76e48.jpg)

[Open original reference](../../../../library/media/1d307da6487e9573ed792012bed856839e1e7935cf69508392b2ee9d9db76e48.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/fire/module%20size.jpg) · [Source 2](https://docs.m5stack.com/en/core/fire)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `1d307da6487e9573ed792012bed856839e1e7935cf69508392b2ee9d9db76e48`

## Pinout

**source reference** · Unreviewed source · PNG

[![Fire reference preview](../../../../library/thumbs/2a4bbdeb272fde8ad092c3cd4cb333a21b14e3ed0ff1b8d6640bdc79fe4c6d4d.webp)](../../../../library/media/2a4bbdeb272fde8ad092c3cd4cb333a21b14e3ed0ff1b8d6640bdc79fe4c6d4d.png)

[Open original reference](../../../../library/media/2a4bbdeb272fde8ad092c3cd4cb333a21b14e3ed0ff1b8d6640bdc79fe4c6d4d.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://static-cdn.m5stack.com/resource/docs/products/core/gray/mpu6886_bmm150_axis.webp) · [Source 2](https://docs.m5stack.com/en/core/fire)

Original source index: Pinout. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `2a4bbdeb272fde8ad092c3cd4cb333a21b14e3ed0ff1b8d6640bdc79fe4c6d4d`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K007 manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Fire reference preview](../../../../library/thumbs/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.webp)](../../../../library/media/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.svg)

[Open original reference](../../../../library/media/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507.svg) · [Source 2](https://docs.m5stack.com/en/core/fire) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Use only with the K007 assembly and matching bottom module.

Image revision: Fire · K007 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `a64d673c7390aaf16f6621b8c7381426c9db98aae2dd959ba29f0dfe8a823507`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
