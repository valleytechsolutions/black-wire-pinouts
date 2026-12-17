# ESP32 Basic Core IoT

**M5Stack** · ESP32 original

Revision: Basic v2.6 · K001-V26 · M5Stack PinMap · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-esp32-esp32-basic-core-iot)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/basic_v2.6)

- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K001-V26 · online PinMap · HY2.0-4P cable assignments](https://docs.m5stack.com/en/core/basic_v2.6) · online
- **hardware-guide / board**: [M5Stack K001-V26 · Basic v2.6 · Hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Basic_v2.6.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/basic_v2.6)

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/88b49ec70dce6ae4e8c7433c22939231b13ba1f1c96010beca6a8ec314dfeead.svg) · Basic v2.6 - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only the v2.6 assembly listed here. Check the SKU before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/518ac13586b10744ed49266e22eea2a7f9a968fe1525784fc7ec55df674ca440.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K001-V26 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Basic v2.6 - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![ESP32 Basic Core IoT reference preview](../../../../library/thumbs/88b49ec70dce6ae4e8c7433c22939231b13ba1f1c96010beca6a8ec314dfeead.webp)](../../../../library/media/88b49ec70dce6ae4e8c7433c22939231b13ba1f1c96010beca6a8ec314dfeead.svg)

[Open original reference](../../../../library/media/88b49ec70dce6ae4e8c7433c22939231b13ba1f1c96010beca6a8ec314dfeead.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/88b49ec70dce6ae4e8c7433c22939231b13ba1f1c96010beca6a8ec314dfeead.svg) · [Source 2](https://docs.m5stack.com/en/core/basic_v2.6) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Basic v2.6 · K001-V26 · M5Stack PinMap · match your PCB revision

SHA-256: `88b49ec70dce6ae4e8c7433c22939231b13ba1f1c96010beca6a8ec314dfeead`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K001-V26 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![ESP32 Basic Core IoT reference preview](../../../../library/thumbs/518ac13586b10744ed49266e22eea2a7f9a968fe1525784fc7ec55df674ca440.webp)](../../../../library/media/518ac13586b10744ed49266e22eea2a7f9a968fe1525784fc7ec55df674ca440.svg)

[Open original reference](../../../../library/media/518ac13586b10744ed49266e22eea2a7f9a968fe1525784fc7ec55df674ca440.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/518ac13586b10744ed49266e22eea2a7f9a968fe1525784fc7ec55df674ca440.svg) · [Source 2](https://docs.m5stack.com/en/core/basic_v2.6) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the v2.6 assembly listed here. Check the SKU before use.

Image revision: Basic v2.6 · K001-V26 · M5Stack PinMap · match your PCB revision

SHA-256: `518ac13586b10744ed49266e22eea2a7f9a968fe1525784fc7ec55df674ca440`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
