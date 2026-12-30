# Cubie A7A

**Radxa** · Other SBC

Revision: Cubie A7A · match the PCB and header markings

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-cubie-a7a)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7a/README.md)

- **hardware-guide / board**: [Radxa Cubie A7A product brief](https://dl.radxa.com/cubie/a7a/docs/radxa_cubie_a7a_product_brief.pdf) · online
- **hardware-guide / board**: [Radxa   /   Cubie A7A   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7a/hardware-use/pin-gpio.md) · online
- **hardware-guide / board**: [Connector position and board layout](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/static/img/cubie/a7a/a7a-gpio.webp) · online
- **schematic / board**: [Radxa Cubie A7A v1.10 schematic](https://dl.radxa.com/cubie/a7a/docs/hw/radxa_cubie_a7a_v1.10_schematic.pdf) · online
- **specifications / board**: [Cubie A7A · A733 · LPDDR5 · Specs pp. 4-5](https://dl.radxa.com/cubie/a7a/docs/radxa_cubie_a7a_product_brief.pdf#page=4) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7a/README.md)

## GPIO  /  40-pin

Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| +3.3V / 1 | Supply rail |  |
| +5.0V / 2 | Supply rail |  |
| PJ23 / 3 | PWM1-5 / UART3-RX / UART2-CTS / TWI7-SDA / TWI3-SDA / TWI11-SDA |  |
| +5.0V / 4 | Supply rail |  |
| PJ22 / 5 | PWM1-4 / UART3-TX / UART2-RTS / TWI7-SCK / TWI3-SCK / TWI11-SCK |  |
| GND / 6 | Ground |  |
| PB0 / 7 | UART2-TX / UART0-TX / SPI2-CS0 / JTAG-MS |  |
| PB9 / 8 | UART0-TX / I2S0-DIN2 / I2S0-DOUBT2 / PWM1-1 / WATCHDOG-SIG / TWI8-SCK / TWI0-SCK |  |
| GND / 9 | Ground |  |
| PB10 / 10 | UART0-RX / I2S0-DIN3 / I2S0-DOUBT3 / PWM1-2 / PLL-LOCK-DBG / TWI8-SDA / TWI0-SDA |  |
| PB1 / 11 | UART2-RX / UART0-RX / SPI2-CLK / JTAG-CK |  |
| PK0 / 12 | MCSIA-D0N / UART6-DCD / I2S4-BCLK / HDMI-CEC / TWI1-SDA / NCSI1-HSYNC / SGPIO-SLOAD |  |
| PL6 / 13 | S-JTAG-DO / S-UART0-TX / S-SPI0-MOSI / S-IR-RX / S-PWM0-4 |  |
| GND / 14 | Ground |  |
| PL7 / 15 | S-JTAG-DI / S-UART0-RX / S-SPI0-MISO / S-PWM0-5 |  |
| PJ24 / 16 | PWM1-6 / UART4-TX / TWI4-SCK / SPI3-CLK |  |
| +3.3V / 17 | Supply rail |  |
| PJ25 / 18 | PWM1-7 / UART4-RX / TWI4-SDA / SPI3-MOSI |  |
| PD12 / 19 | LVDS1-D1P / DSI1-D1P / EINK-D12 / SPI1-MOSI / PWM1-2 |  |
| GND / 20 | Ground |  |
| PD13 / 21 | LVDS1-D1N / DSI1-D1N / EINK-D13 / SPI1-MISO / PWM1-3 |  |
| PL10 / 22 | S-UART0-TX / S-TWI2-SCK / S-UART1-TX / S-PWM0-8 |  |
| PD11 / 23 | LVDS1-D0N / DSI1-D0N / EINK-D11 / SPI1-CLK / PWM1-1 |  |
| PD10 / 24 | LVDS1-D0P / DSI1-D0P / EINK-D10 / SPI1-CS0 / PWM1-0 |  |
| GND / 25 | Ground |  |
| PD14 / 26 | LVDS1-D2P / DSI1-CKP / EINK-D14 / SPI1-HOLD / UART3-RTS |  |
| PD17 / 27 | LVDS1-CKN / DSI1-D2N / EINK-LEH / TWI2-SDA / UART3-RX |  |
| PD16 / 28 | LVDS1-CKP / DSI1-D2P / EINK-OEH / TWI2-SCK / UART3-TX |  |
| PK5 / 29 | MCSIA-CKP / PCIE-CLKREQN / PWM1-8 / PWM1-9 / SPI3-CLK / NCSI1-D14 / JTAG-MAS-CK |  |
| GND / 30 | Ground |  |
| PK6 / 31 | MCSIA-D2N / TWI2-SCK / UART4-TX / UART2-RTS / SPI3-MOSI / NCSI1-D13 / JTAG-MAS-DO |  |
| PD20 / 32 | TWI0-SCK / EINK-CKV / PCIE-CLKREQN / UART4-TX / TWI3-SCK / PWM0-2 |  |
| PK7 / 33 | MCSIA-D2P / TWI2-SDA / UART4-RX / UART2-CTS / SPI3-MISO / NCSI1-D12 / JTAG-MAS-DI |  |
| GND / 34 | Ground |  |
| PK2 / 35 | MCSIA-D1N / UART6-DTR / I2S4-LRCK / HDMI-SDA / TWI5-SDA / NCSI1-PCLK / SGPIO-SDATAIN |  |
| PK1 / 36 | MCSIA-D0P / UART6-DSR / I2S4-MCLK / HDMI-SCL / TWI1-SCK / NCSI1-VSYNC / SGPIO-SCLK |  |
| PK8 / 37 | MCSIA-D3N / MCSI0-MCLK / UART4-RTS / UART2-TX / SPI3-CS1 / NCSI1-D11 / JTAG-MAS-NTRST |  |
| PK3 / 38 | MCSIA-D1P / UART6-RI / I2S4-DIN0 / I2S4-DOUBT1 / TWI5-SCK / NCSI1-MCLK / SGPIO-SDATAOUT |  |
| GND / 39 | Ground |  |
| PK4 / 40 | MCSIA-CKN / PCIE-WAKEN / I2S4-DOUBT0 / I2S4-DIN1 / SPI3-CS0 / NCSI1-D15 / JTAG-MAS-MS |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4e6d9713907c89dedb194c67399321289fd662e05ef60d7ed14da520ccbe7fd1.svg) · Radxa   /   Cubie A7A   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   Cubie A7A   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   Cubie A7A   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![Cubie A7A reference preview](../../../../library/thumbs/4e6d9713907c89dedb194c67399321289fd662e05ef60d7ed14da520ccbe7fd1.webp)](../../../../library/media/4e6d9713907c89dedb194c67399321289fd662e05ef60d7ed14da520ccbe7fd1.svg)

[Open original reference](../../../../library/media/4e6d9713907c89dedb194c67399321289fd662e05ef60d7ed14da520ccbe7fd1.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4e6d9713907c89dedb194c67399321289fd662e05ef60d7ed14da520ccbe7fd1.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/cubie/a7a/README.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Image revision: Cubie A7A · match the PCB and header markings

SHA-256: `4e6d9713907c89dedb194c67399321289fd662e05ef60d7ed14da520ccbe7fd1`

## Header orientation and board labels

**board labeling image** · Reviewed source · WEBP

[![Cubie A7A reference preview](../../../../library/thumbs/75f3527d0f6742786a42c1efd535a9d74054de23e781f434d5f1297d689262ac.webp)](../../../../library/media/75f3527d0f6742786a42c1efd535a9d74054de23e781f434d5f1297d689262ac.webp)

[Open original reference](../../../../library/media/75f3527d0f6742786a42c1efd535a9d74054de23e781f434d5f1297d689262ac.webp)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/radxa-docs/docs/df97d99c4e1a12f8f9d2afb129ed86bc33c050b5/static/img/cubie/a7a/a7a-gpio.webp) · [Source 2](https://github.com/radxa-docs/docs/blob/df97d99c4e1a12f8f9d2afb129ed86bc33c050b5/static/img/cubie/a7a/a7a-gpio.webp)



Image revision: Not identified

SHA-256: `75f3527d0f6742786a42c1efd535a9d74054de23e781f434d5f1297d689262ac`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
