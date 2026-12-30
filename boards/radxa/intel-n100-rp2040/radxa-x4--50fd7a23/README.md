# Radxa X4

**Radxa** · Intel N100 / RP2040

Revision: Radxa X4 · v1.110 only

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. X4 v1.110 only. Earlier X4 boards use a different numbering pattern. Check the PCB version before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-x4)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.radxa.com/en/x/x4)

- **connector-reference / connector**: [X4 board and 40-pin header locator](https://raw.githubusercontent.com/radxa-docs/docs/5469dd71ac45e6f2f1a6662e6f1bf6058596a801/static/img/x/x4/radxa_x4_ports.webp) · online

Top/bottom board locator identifies the 40-pin header and onboard RP2040. For individual signal assignments, use the linked GPIO table for X4. Select v1.110 or before v1.110 on the GPIO page to match the PCB; the two headers have different pin assignments.

Publisher-hosted reference. Redistribution permission for this artwork has not been established.

SHA-256 of manufacturer original: `a711343d9a3b6257c462605a58491d7d0c48b420a447c2fdc0a9774b5c4507c6`

- **connector-reference / board**: [X4 official 40-pin GPIO assignments](https://docs.radxa.com/en/x/x4/software/gpio) · online
- **hardware-guide / board**: [X4 product brief and GPIO tables, PDF pages 8–9](https://dl.radxa.com/x/x4/radxa_x4_product_brief_Revision_1.1.pdf) · online
- **datasheet / component**: [RP2040 silicon datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) · online
- **hardware-guide / board**: [Radxa X4 product brief](https://dl.radxa.com/x/x4/radxa_x4_product_brief.pdf) · online
- **hardware-guide / board**: [Radxa   /   Radxa X4   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/x/x4/software/gpio.md) · online
- **schematic / board**: [Radxa X4 · X4 V1.11 · schematic](https://dl.radxa.com/x/x4/radxa_x4_v1.11_schematic.pdf) · online
- **specifications / board**: [Radxa X4 · Intel N100 · LPDDR5 · Specs pp. 4-5](https://dl.radxa.com/x/x4/radxa_x4_product_brief.pdf#page=4) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. X4 v1.110 only. Earlier X4 boards use a different numbering pattern. Check the PCB version before wiring.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.radxa.com/en/x/x4)
- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/x/x4/software/gpio.md)

## GPIO  /  v1.110

X4 v1.110 only. Earlier X4 boards use a different numbering pattern. Check the PCB version before wiring.

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| +3.3V / 1 | Supply rail |  |
| +5.0V / 2 | Supply rail |  |
| GPIO28 / 3 | SPI1 RX / UART0 TX / I2C0 SDA / PWM6 A |  |
| +5.0V / 4 | Supply rail |  |
| GPIO29 / 5 | SPI1 CSn / UART0 RX / I2C0 SCL / PWM6 B |  |
| GND / 6 | Ground |  |
| GPIO04 / 7 | SPI0 RX / UART1 TX / I2C0 SDA / PWM2 A |  |
| GPIO20 / 8 | SPI0 RX / UART1 TX / I2C0 SDA / PWM2 A |  |
| GND / 9 | Ground |  |
| GPIO21 / 10 | SPI0 CSn / UART1 RX / I2C0 SCL / PWM2 B |  |
| GPIO05 / 11 | SPI0 Csn / UART1 RX / I2C0 SCL / PWM2 B |  |
| GPIO23 / 12 | SPI0 TX |  |
| GPIO06 / 13 | SPI0 SCK / UART1 CTS / I2C1 SDA / PWM3 A |  |
| GND / 14 | Ground |  |
| GPIO03 / 15 | SPI0 TX / UART0 RTS / I2C1 SCL / PWM1 B |  |
| GPIO22 / 16 | SPI0 SCK / UART1 CTS / I2C1 SDA / PWM3 A |  |
| +3.3V / 17 | Supply rail |  |
| GPIO27 / 18 | SPI1 TX / UART1 RTS / I2C1 SCL / PWM5 B |  |
| GPIO11 / 19 | SPI1 TX / UART1 RTS / I2C1 SCL / PWM5 B |  |
| GND / 20 | Ground |  |
| GPIO08 / 21 | SPI1 RX / UART1 TX / I2C0 SDA / PWM4 A |  |
| GPIO24 / 22 | SPI1 RX / UART1 TX / I2C0 SDA / PWM4 A |  |
| GPIO10 / 23 | SPI1 SCK / UART1 CTS / I2C1 SDA / PWM5 A |  |
| GPIO09 / 24 | SPI1 CSn / UART1 RX / I2C0 SCL / PWM4 B |  |
| GND / 25 | Ground |  |
| GPIO18 / 26 | SPI0 SCK / UART0 CTS / I2C1 SDA / PWM1 A |  |
| GPIO16 / 27 | SPI0 RX / UART0 TX / I2C0 SDA / PWM0 A |  |
| GPIO17 / 28 | SPI0 CSn / UART0 RX / I2C0 SCL / PWM0 B |  |
| GPIO07 / 29 | SPI0 TX / UART1 RTS / I2C1 SCL / PWM3 B |  |
| GND / 30 | Ground |  |
| GPIO12 / 31 | SPI1 RX / UART0 TX / I2C0 SDA / PWM6 A |  |
| GPIO19 / 32 | SPI0 TX / UART0 RTS / I2C1 SCL / PWM1 B |  |
| GPIO13 / 33 | SPI1 CSn / UART0 RX / I2C0 SCL / PWM6 B |  |
| GND / 34 | Ground |  |
| GPIO15 / 35 | SPI1 TX / UART0 RTS / I2C1 SCL / PWM7 B |  |
| GPIO26 / 36 | SPI1 SCK / UART1 CTS / I2C1 SDA / PWM5 A |  |
| GPIO14 / 37 | SPI1 SCK / UART0 CTS / I2C1 SDA / PWM7 A |  |
| GPIO02 / 38 | SPI0 SCK / UART0 CTS / I2C1 SDA / PWM1 A |  |
| GND / 39 | Ground |  |
| GPIO25 / 40 | SPI1 CSn / UART1 RX / I2C0 SCL / PWM4 B |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c718c8ae0bf89c2e840d6c9f798721671c49306d14b97b1f1f7f693784d10b66.svg) · Radxa   /   Radxa X4   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   Radxa X4   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  v1.110 · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   Radxa X4   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![Radxa X4 reference preview](../../../../library/thumbs/c718c8ae0bf89c2e840d6c9f798721671c49306d14b97b1f1f7f693784d10b66.webp)](../../../../library/media/c718c8ae0bf89c2e840d6c9f798721671c49306d14b97b1f1f7f693784d10b66.svg)

[Open original reference](../../../../library/media/c718c8ae0bf89c2e840d6c9f798721671c49306d14b97b1f1f7f693784d10b66.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c718c8ae0bf89c2e840d6c9f798721671c49306d14b97b1f1f7f693784d10b66.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/x/x4/software/gpio.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. X4 v1.110 only. Earlier X4 boards use a different numbering pattern. Check the PCB version before wiring.

Image revision: Radxa X4 · v1.110 only

SHA-256: `c718c8ae0bf89c2e840d6c9f798721671c49306d14b97b1f1f7f693784d10b66`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
