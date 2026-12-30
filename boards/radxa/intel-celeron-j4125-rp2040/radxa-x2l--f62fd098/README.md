# Radxa X2L

**Radxa** · Intel Celeron J4125 / RP2040

Revision: Radxa X2L · RP2040 header

Coverage: Pin 1 at upper left. The second column counts downward from 40. X2L only. Pin 40 faces pin 1. Do not use odd and even row numbering.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-x2l)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.radxa.com/en/x/x2l)

- **connector-reference / connector**: [X2L board and 40-pin header locator](https://raw.githubusercontent.com/radxa-docs/docs/5469dd71ac45e6f2f1a6662e6f1bf6058596a801/static/img/x/x2l/radxa_x2l_ports.webp) · online

Top/bottom board locator identifies the 40-pin header and onboard RP2040. For individual signal assignments, use the linked GPIO table for X2L. Use the X2L-specific numbering and the product brief for orientation.

Publisher-hosted reference. Redistribution permission for this artwork has not been established.

SHA-256 of manufacturer original: `4186a0b4d243801c747b68b916ffc1f4c6655cda3b418a1970f7dceb3a6d33aa`

- **connector-reference / board**: [X2L official 40-pin GPIO assignments](https://docs.radxa.com/en/x/x2l/software-development/gpio) · online
- **hardware-guide / board**: [X2L product brief and GPIO tables, PDF pages 8–9](https://dl.radxa.com/x/x2l/radxa_x2l_product_brief.pdf) · online
- **datasheet / component**: [RP2040 silicon datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) · online
- **hardware-guide / board**: [Radxa   /   Radxa X2L   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/x/x2l/software-development/gpio.md) · online
- **schematic / board**: [Radxa X2L · X2L V1.3 · schematic](https://dl.radxa.com/x/x2l/radxa_x2l_v1300_schematic.pdf) · online
- **specifications / board**: [Radxa X2L · J4125 · LPDDR4 · Specs p. 5](https://dl.radxa.com/x/x2l/radxa_x2l_product_brief.pdf#page=5) · online

Pin 1 at upper left. The second column counts downward from 40. X2L only. Pin 40 faces pin 1. Do not use odd and even row numbering.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.radxa.com/en/x/x2l)
- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/x/x2l/software-development/gpio.md)

## GPIO  /  40-pin

X2L only. Pin 40 faces pin 1. Do not use odd and even row numbering.

Pin 1 at upper left. The second column counts downward from 40.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| +3.3V / 1 | Supply rail |  |
| GPIO28 / 2 | SPI1 RX / UART0 TX / I2C0 SDA / PWM6 A |  |
| GPIO29 / 3 | SPI1 CSn / UART0 RX / I2C0 SCL / PWM6 B |  |
| GPIO04 / 4 | SPI0 RX / UART1 TX / I2C0 SDA / PWM2 A |  |
| GND / 5 | Ground |  |
| GPIO05 / 6 | SPI0 Csn / UART1 RX / I2C0 SCL / PWM2 B |  |
| GPIO06 / 7 | SPI0 SCK / UART1 CTS / I2C1 SDA / PWM3 A |  |
| GPIO03 / 8 | SPI0 TX / UART0 RTS / I2C1 SCL / PWM1 B |  |
| +3.3V / 9 | Supply rail |  |
| GPIO11 / 10 | SPI1 TX / UART1 RTS / I2C1 SCL / PWM5 B |  |
| GPIO08 / 11 | SPI1 RX / UART1 TX / I2C0 SDA / PWM4 A |  |
| GPIO10 / 12 | SPI1 SCK / UART1 CTS / I2C1 SDA / PWM5 A |  |
| GND / 13 | Ground |  |
| GPIO16 / 14 | SPI0 RX / UART0 TX / I2C0 SDA / PWM0 A |  |
| GPIO07 / 15 | SPI0 TX / UART1 RTS / I2C1 SCL / PWM3 B |  |
| GPIO12 / 16 | SPI1 RX / UART0 TX / I2C0 SDA / PWM6 A |  |
| GPIO13 / 17 | SPI1 CSn / UART0 RX / I2C0 SCL / PWM6 B |  |
| GPIO15 / 18 | SPI1 TX / UART0 RTS / I2C1 SCL / PWM7 B |  |
| GPIO14 / 19 | SPI1 SCK / UART0 CTS / I2C1 SDA / PWM7 A |  |
| GND / 20 | Ground |  |
| GPIO25 / 21 | SPI1 CSn / UART1 RX / I2C0 SCL / PWM4 B |  |
| GPIO02 / 22 | SPI0 SCK / UART0 CTS / I2C1 SDA / PWM1 A |  |
| GPIO26 / 23 | SPI1 SCK / UART1 CTS / I2C1 SDA / PWM5 A |  |
| GND / 24 | Ground |  |
| GPIO19 / 25 | SPI0 TX / UART0 RTS / I2C1 SCL / PWM1 B |  |
| GND / 26 | Ground |  |
| GPIO17 / 27 | SPI0 CSn / UART0 RX / I2C0 SCL / PWM0 B |  |
| GPIO18 / 28 | SPI0 SCK / UART0 CTS / I2C1 SDA / PWM1 A |  |
| GPIO09 / 29 | SPI1 CSn / UART1 RX / I2C0 SCL / PWM4 B |  |
| GPIO24 / 30 | SPI1 RX / UART1 TX / I2C0 SDA / PWM4 A |  |
| GND / 31 | Ground |  |
| GPIO27 / 32 | SPI1 TX / UART1 RTS / I2C1 SCL / PWM5 B |  |
| GPIO22 / 33 | SPI0 SCK / UART1 CTS / I2C1 SDA / PWM3 A |  |
| GND / 34 | Ground |  |
| GPIO23 / 35 | SPI0 TX |  |
| GPIO21 / 36 | SPI0 CSn / UART1 RX / I2C0 SCL / PWM2 B |  |
| GPIO20 / 37 | SPI0 RX / UART1 TX / I2C0 SDA / PWM2 A |  |
| GND / 38 | Ground |  |
| +5.0V / 39 | Supply rail |  |
| +5.0V / 40 | Supply rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cb595278cd97b8d5872ff456217990b8f00479cf07ff30a16161423d6ffbf888.svg) · Radxa   /   Radxa X2L   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   Radxa X2L   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   Radxa X2L   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![Radxa X2L reference preview](../../../../library/thumbs/cb595278cd97b8d5872ff456217990b8f00479cf07ff30a16161423d6ffbf888.webp)](../../../../library/media/cb595278cd97b8d5872ff456217990b8f00479cf07ff30a16161423d6ffbf888.svg)

[Open original reference](../../../../library/media/cb595278cd97b8d5872ff456217990b8f00479cf07ff30a16161423d6ffbf888.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cb595278cd97b8d5872ff456217990b8f00479cf07ff30a16161423d6ffbf888.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/x/x2l/software-development/gpio.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at upper left. The second column counts downward from 40. X2L only. Pin 40 faces pin 1. Do not use odd and even row numbering.

Image revision: Radxa X2L · RP2040 header

SHA-256: `cb595278cd97b8d5872ff456217990b8f00479cf07ff30a16161423d6ffbf888`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
