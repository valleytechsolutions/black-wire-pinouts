# Cubie A7Z

**Radxa** · Other SBC

Revision: Cubie A7Z · match the PCB and header markings

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-cubie-a7z)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7z/README.md)

- **hardware-guide / board**: [Radxa Cubie A7Z product brief](https://dl.radxa.com/cubie/a7z/docs/radxa_cubie_a7z_product_brief.pdf) · online
- **hardware-guide / board**: [Radxa   /   Cubie A7Z   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7z/hardware-use/pin-gpio.md) · online
- **hardware-guide / board**: [Connector position and board layout](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/static/img/cubie/a7z/a7z-gpio.webp) · online
- **schematic / board**: [Radxa Cubie A7Z v1.10 schematic](https://dl.radxa.com/cubie/a7z/docs/hw/radxa_Cubie_A7Z_v1100__schematic.pdf) · online
- **schematic / board**: [Radxa Cubie A7Z v1.11 schematic](https://dl.radxa.com/cubie/a7z/docs/hw/radxa_cubie_a7z_schematic_v1.11.pdf) · online
- **schematic / board**: [Radxa Cubie A7Z v2.00 schematic](https://dl.radxa.com/cubie/a7z/docs/hw/radxa_cubie_a7z_schematic_v2.00.pdf) · online
- **specifications / board**: [Cubie A7Z · A733 · LPDDR4/4X · Specs p. 7](https://dl.radxa.com/cubie/a7z/docs/radxa_cubie_a7z_product_brief.pdf#page=7) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7z/README.md)

## GPIO  /  40-pin

Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3.3V / 1 | Supply rail |  |
| 5V / 2 | Supply rail |  |
| PJ23 / 3 | PWM1-5 / UART3-RX / UART2-CTS / TWI7-SDA / TWI3-SDA / TWI11-SDA |  |
| 5V / 4 | Supply rail |  |
| PJ22 / 5 | PWM1-4 / UART3-TX / UART2-RTS / TWI7-SCK / TWI3-SCK / TWI11-SCK |  |
| GND / 6 | Ground |  |
| PB0 / 7 | UART2-TX / UART0-TX / SPI2-CS0 / JTAG-MS |  |
| PB9 / 8 | UART0-TX / I2S0-DIN2 / I2S0-DOUBT2 / PWM1-1 / WATCHDOG-SIG / TWI8-SCK / TWI0-SCK |  |
| GND / 9 | Ground |  |
| PB10 / 10 | UART0-RX / I2S0-DIN3 / I2S0-DOUBT3 / PWM1-2 / PLL-LOCK-DBG / TWI8-SDA / TWI0-SDA |  |
| PB1 / 11 | UART2-RX / UART0-RX / SPI2-CLK / JTAG-CK |  |
| PB5 / 12 | I2S0-BCLK / SPI2-CS2 / PWM0-1 / TRACE-DATA0 / TWI1-SDA |  |
| PL6 / 13 | S-JTAG-DO / S-UART0-TX / S-SPI0-MOSI / S-IR-RX / S-PWM0-4 |  |
| GND / 14 | Ground |  |
| PL7 / 15 | S-JTAG-DI / S-UART0-RX / S-SPI0-MISO / S-PWM0-5 |  |
| PJ24 / 16 | PWM1-6 / UART4-TX / TWI4-SCK / SPI3-CLK |  |
| 3.3V / 17 | Supply rail |  |
| PJ25 / 18 | PWM1-7 / UART4-RX / TWI4-SDA / SPI3-MOSI |  |
| PD12 / 19 | LVDS1-D1P / DSI1-D1P / EINK-D12 / SPI1-MOSI / PWM1-2 |  |
| GND / 20 | Ground |  |
| PD13 / 21 | LVDS1-D1N / DSI1-D1N / EINK-D13 / SPI1-MISO / PWM1-3 |  |
| PL5 / 22 | S-JTAG-CK / S-TWI2-SDA / S-SPI0-CLK / S-PWM0-3 |  |
| PD11 / 23 | LVDS1-D0N / DSI1-D0N / EINK-D11 / SPI1-CLK / PWM1-1 |  |
| PD10 / 24 | LVDS1-D0P / DSI1-D0P / EINK-D10 / SPI1-CS0 / PWM1-0 |  |
| GND / 25 | Ground |  |
| PD14 / 26 | LVDS1-D2P / DSI1-CKP / EINK-D14 / SPI1-HOLD / UART3-RTS |  |
| PD17 / 27 | LVDS1-CKN / DSI1-D2N / EINK-LEH / TWI2-SDA / UART3-RX |  |
| PD16 / 28 | LVDS1-CKP / DSI1-D2P / EINK-OEH / TWI2-SCK / UART3-TX |  |
| PB2 / 29 | UART2-RTS / SPI2-MOSI / HDMI-SCL / JTAG-DO / TWI0-SCK |  |
| GND / 30 | Ground |  |
| PB3 / 31 | UART2-CTS / SPI2-MISO / HDMI-SDA / JTAG-DI / TWI0-SDA |  |
| PM5 / 32 | S-UART0-RX / S-TWI2-SDA / S-TWI1-SDA / S-UART1-RX / S-PWM0-1 / S-IR-RX |  |
| PM3 / 33 | S-JTAG-DI / S-SPI0-MISO / S-UART0-RX / S-UART1-RX / S-PWM0-5 |  |
| GND / 34 | Ground |  |
| PB6 / 35 | CLK-FANOUT1 / I2S0-LRCK / SPI2-CS3 / PWM0-2 / PWM0-8 / TRACE-DATA1 |  |
| PB4 / 36 | PWM0-0 / I2S0-MCLK / SPI2-CS1 / HDMI-CEC / TRACE-CLK / TWI1-SCK |  |
| PM4 / 37 | S-UART0-TX / S-TWI2-SCK / S-TWI1-SCK / S-UART1-TX / S-PWM0-0 / S-IR-RX |  |
| PB8 / 38 | CLK-FANOUT3 / I2S0-DIN0 / I2S0-DOUBT1 / PWM1-0 / OWA0-OUT / TRACE-DATA3 / TWI1-SDA |  |
| GND / 39 | Ground |  |
| PB7 / 40 | CLK-FANOUT2 / I2S0-DOUBT0 / I2S0-DIN1 / PWM0-9 / OWA0-IN / TRACE-DATA2 / TWI1-SCK |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6f97da702a4ad078c07621b149d0e0a55bf47569a19e1e113348548c2448360e.svg) · Radxa   /   Cubie A7Z   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   Cubie A7Z   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   Cubie A7Z   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![Cubie A7Z reference preview](../../../../library/thumbs/6f97da702a4ad078c07621b149d0e0a55bf47569a19e1e113348548c2448360e.webp)](../../../../library/media/6f97da702a4ad078c07621b149d0e0a55bf47569a19e1e113348548c2448360e.svg)

[Open original reference](../../../../library/media/6f97da702a4ad078c07621b149d0e0a55bf47569a19e1e113348548c2448360e.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6f97da702a4ad078c07621b149d0e0a55bf47569a19e1e113348548c2448360e.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7z/README.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Image revision: Cubie A7Z · match the PCB and header markings

SHA-256: `6f97da702a4ad078c07621b149d0e0a55bf47569a19e1e113348548c2448360e`

## Header orientation and board labels

**board labeling image** · Reviewed source · WEBP

[![Cubie A7Z reference preview](../../../../library/thumbs/ea1e68a6902cfaed6edc160047ce04ad2012f9392613e7556a4ca8f0c857aaf2.webp)](../../../../library/media/ea1e68a6902cfaed6edc160047ce04ad2012f9392613e7556a4ca8f0c857aaf2.webp)

[Open original reference](../../../../library/media/ea1e68a6902cfaed6edc160047ce04ad2012f9392613e7556a4ca8f0c857aaf2.webp)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/radxa-docs/docs/df97d99c4e1a12f8f9d2afb129ed86bc33c050b5/static/img/cubie/a7z/a7z-gpio.webp) · [Source 2](https://github.com/radxa-docs/docs/blob/df97d99c4e1a12f8f9d2afb129ed86bc33c050b5/static/img/cubie/a7z/a7z-gpio.webp)



Image revision: Not identified

SHA-256: `ea1e68a6902cfaed6edc160047ce04ad2012f9392613e7556a4ca8f0c857aaf2`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
