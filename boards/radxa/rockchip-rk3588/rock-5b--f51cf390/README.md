# ROCK 5B

**Radxa** · Rockchip RK3588

Revision: ROCK 5B · ROCK 5B

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-rock-5b)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.radxa.com/en/rock5/rock5b/hardware-design/hardware-interface)

- **connector-reference / connector**: [ROCK 5B front and rear connector locator](https://raw.githubusercontent.com/radxa-docs/docs/5469dd71ac45e6f2f1a6662e6f1bf6058596a801/static/img/rock5b/rock-5b-overview-v1-45.webp) · online

Top and underside connector locator marks the physical 40-pin header, PoE header, expansion ports and fan connection. Individual signal names are in the linked hardware guide, under ROCK 5B. Select the matching model and PCB revision.

Publisher-hosted reference. Redistribution permission for this artwork has not been established.

SHA-256 of manufacturer original: `c38c47c50354ac92d468be3541ddcb8556011ee57113d9a8c253ca103c7bddd2`

- **hardware-guide / board**: [Hardware interfaces and model-specific 40-pin GPIO table](https://docs.radxa.com/en/rock5/rock5b/hardware-design/hardware-interface) · online
- **schematic / board**: [ROCK 5B V1.45 board schematic](https://dl.radxa.com/rock5/5b/docs/hw/radxa_rock_5b_v1450_schematic.pdf) · online
- **hardware-guide / board**: [Radxa ROCK 5B product brief](https://dl.radxa.com/rock5/5b/docs/hw/radxa_rock5b_product_brief_Revision_1.2.pdf) · online
- **hardware-guide / board**: [Radxa   /   ROCK 5B   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock5/rock5b/hardware-design/hardware-interface.md) · online
- **schematic / board**: [Radxa ROCK 5B v2.20 schematic](https://dl.radxa.com/rock5/5b/docs/hw/radxa_rock_5b_schematic_v2.20.pdf) · online
- **specifications / board**: [ROCK 5B · RK3588 · LPDDR4X · Specs p. 6](https://dl.radxa.com/rock5/5b/docs/hw/radxa_rock5b_product_brief_Revision_1.2.pdf#page=6) · online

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
| GPIO1_D7 / 29 | PWM15_IR_M3 / UART1_CTSN_M1 |  |
| GND / 30 | Ground |  |
| GPIO1_B7 / 31 | PWM13_M2 / UART1_RX_M1 / SPDIF_TX_M0 |  |
| GPIO3_C2 / 32 | PWM14_M0 / UART7_RTSN_M1 / I2C8_SCL_M4 / SPI1_CS0_M1 |  |
| GPIO3_A7 / 33 | PWM8_M0 |  |
| GND / 34 | Ground |  |
| GPIO3_B6 / 35 | PWM13_M0 / UART3_RX_M1 / I2S2_LRCK_M1 |  |
| GPIO3_B1 / 36 | PWM2_M1 / UART2_TX_M2 |  |
| GPIO0_A0 / 37 | Signal |  |
| GPIO3_B2 / 38 | PWM3_IR_M1 / UART2_RX_M2 / I2S2_SDI_M1 |  |
| GND / 39 | Ground |  |
| GPIO3_B3 / 40 | UART2_RTSN / I2S2_SDO_M1 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9e736703dbdcd34c3b6dad9c1defe2aa1c160cc34d6abc6a308f817f5560bb64.svg) · Radxa   /   ROCK 5B   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   ROCK 5B   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   ROCK 5B   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![ROCK 5B reference preview](../../../../library/thumbs/9e736703dbdcd34c3b6dad9c1defe2aa1c160cc34d6abc6a308f817f5560bb64.webp)](../../../../library/media/9e736703dbdcd34c3b6dad9c1defe2aa1c160cc34d6abc6a308f817f5560bb64.svg)

[Open original reference](../../../../library/media/9e736703dbdcd34c3b6dad9c1defe2aa1c160cc34d6abc6a308f817f5560bb64.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9e736703dbdcd34c3b6dad9c1defe2aa1c160cc34d6abc6a308f817f5560bb64.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock5/rock5b/hardware-design/hardware-interface.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Image revision: ROCK 5B · ROCK 5B

SHA-256: `9e736703dbdcd34c3b6dad9c1defe2aa1c160cc34d6abc6a308f817f5560bb64`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
