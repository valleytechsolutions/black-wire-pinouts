# ROCK 5B+

**Radxa** · Rockchip RK3588

Revision: ROCK 5B+ · ROCK 5B+

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-rock-5b-plus)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.radxa.com/en/rock5/rock5b/hardware-design/hardware-interface)

- **connector-reference / connector**: [ROCK 5B+ front and rear connector locator](https://raw.githubusercontent.com/radxa-docs/docs/5469dd71ac45e6f2f1a6662e6f1bf6058596a801/static/img/rock5b/rock5b-plus-overview.webp) · online

Top and underside connector locator marks the physical 40-pin header, PoE header, expansion ports and fan connection. Individual signal names are in the linked hardware guide, under ROCK 5B+. Select the matching model and PCB revision.

Publisher-hosted reference. Redistribution permission for this artwork has not been established.

SHA-256 of manufacturer original: `96ab2f70e27ce297223969bb7e8bdc70ee67b56dc771ef8ab041dfa3cb00bf1d`

- **hardware-guide / board**: [Hardware interfaces and model-specific 40-pin GPIO table](https://docs.radxa.com/en/rock5/rock5b/hardware-design/hardware-interface) · online
- **schematic / board**: [ROCK 5B+ V1.2 board schematic](https://dl.radxa.com/rock5/5b%2B/docs/hw/radxa_rock5bp_v1.2_schematic.pdf) · online
- **hardware-guide / board**: [ROCK 5B+ product brief, GPIO assignment table on PDF page 9](https://dl.radxa.com/rock5/5b%2B/docs/radxa_rock5bp_product_brief.pdf) · online
- **hardware-guide / board**: [Radxa   /   ROCK 5B+   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock5/rock5b/hardware-design/hardware-interface.md) · online
- **schematic / board**: [Radxa ROCK 5B+ v1.21 schematic](https://dl.radxa.com/rock5/5b%2B/docs/hw/radxa_rock_5b%2B_schematic_v1.21.pdf) · online
- **specifications / board**: [ROCK 5B+ · RK3588 · LPDDR5 · Specs p. 5](https://dl.radxa.com/rock5/5b%2B/docs/radxa_rock5bp_product_brief.pdf#page=5) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.radxa.com/en/rock5/rock5b/hardware-design/hardware-interface)
- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock5/rock5b/hardware-design/hardware-interface.md)

## GPIO  /  40-pin

Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| +3.3V / 1 | Supply rail |  |
| +5.0V / 2 | Supply rail |  |
| GPIO4_B3 / 3 | PWM15_IR_M1 / UART8_CTSN_M0 / I2C7_SDA_M3 / I2S1_SDO2_M0 |  |
| +5.0V / 4 | Supply rail |  |
| GPIO4_B2 / 5 | PWM14_M1 / UART8_RTSN_M0 / I2C7_SCL_M3 / I2S1_SDO1_M0 |  |
| GND / 6 | Ground |  |
| GPIO3_C3 / 7 | PWM15_IR_M0 / UART7_CTSN_M1 / I2C8_SDA_M4 / SPI1_CS1_M1 |  |
| GPIO0_B5 / 8 | UART2_TX_M0 / I2C1_SCL_M0 / I2S1_MCLK_M1 |  |
| GND / 9 | Ground |  |
| GPIO0_B6 / 10 | UART2_RX_M0 / I2C1_SDA_M0 / I2S1_SCLK_M1 |  |
| GPIO3_C1 / 11 | UART7_RX_M1 / SPI1_CLK_M1 |  |
| GPIO3_B5 / 12 | PWM12_M0 / UART3_TX_M1 / I2S2_SCLK_M1 |  |
| GPIO3_B7 / 13 | I2C3_SCL_M1 / SPI1_MOSI_M1 |  |
| GND / 14 | Ground |  |
| GPIO3_C0 / 15 | UART7_TX_M1 / I2C3_SDA_M1 / SPI1_MISO_M1 |  |
| GPIO3_A4 / 16 | Signal |  |
| +3.3V / 17 | Supply rail |  |
| GPIO4_C4 / 18 | PWM5_M2 / SPI3_MISO_M0 |  |
| GPIO1_B2 / 19 | UART4_RX_M2 / SPI0_MOSI_M2 |  |
| GND / 20 | Ground |  |
| GPIO1_B1 / 21 | SPI0_MISO_M2 |  |
| SARADC_IN4 / 22 | Signal |  |
| GPIO1_B3 / 23 | UART4_TX_M2 / SPI0_CLK_M2 |  |
| GPIO1_B4 / 24 | UART7_RX_M2 / SPI0_CS0_M2 |  |
| GND / 25 | Ground |  |
| GPIO1_B5 / 26 | UART7_TX_M2 / SPI0_CS1_M2 |  |
| GPIO4_C6 / 27 | PWM7_IR_M3 / I2C0_SDA_M1 / SPI3_CLK_M0 |  |
| GPIO4_C5 / 28 | PWM6_M2 / I2C0_SCL_M1 / SPI3_MOSI_M0 |  |
| GPIO1_A3 / 29 | PWM1_M2 / I2C4_SCL_M3 |  |
| GND / 30 | Ground |  |
| GPIO1_A2 / 31 | PWM0_M2 / I2C4_SDA_M3 |  |
| GPIO3_C2 / 32 | PWM14_M0 / UART7_RTSN_M1 / I2C8_SCL_M4 / SPI1_CS0_M1 |  |
| GPIO3_A7 / 33 | PWM8_M0 |  |
| GND / 34 | Ground |  |
| GPIO3_B6 / 35 | PWM13_M0 / UART3_RX_M1 / I2S2_LRCK_M1 |  |
| GPIO3_B1 / 36 | PWM2_M1 / UART2_TX_M2 |  |
| GPIO0_A0 / 37 | Signal |  |
| GPIO3_B2 / 38 | PWM3_IR_M1 / UART2_RX_M2 / I2S2_SDI_M1 |  |
| GND / 39 | Ground |  |
| GPIO3_B3 / 40 | UART2_RTSN / I2S2_SDO_M1 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/210ea437075662c9b49ddd35a7c57a3de6f31e4fefc6bac675f3e5143e516d7d.svg) · Radxa   /   ROCK 5B+   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   ROCK 5B+   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   ROCK 5B+   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![ROCK 5B+ reference preview](../../../../library/thumbs/210ea437075662c9b49ddd35a7c57a3de6f31e4fefc6bac675f3e5143e516d7d.webp)](../../../../library/media/210ea437075662c9b49ddd35a7c57a3de6f31e4fefc6bac675f3e5143e516d7d.svg)

[Open original reference](../../../../library/media/210ea437075662c9b49ddd35a7c57a3de6f31e4fefc6bac675f3e5143e516d7d.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/210ea437075662c9b49ddd35a7c57a3de6f31e4fefc6bac675f3e5143e516d7d.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock5/rock5b/hardware-design/hardware-interface.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Image revision: ROCK 5B+ · ROCK 5B+

SHA-256: `210ea437075662c9b49ddd35a7c57a3de6f31e4fefc6bac675f3e5143e516d7d`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
