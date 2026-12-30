# ROCK 4D

**Radxa** · Other SBC

Revision: ROCK 4D · match the PCB and header markings

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-rock-4d)

Architecture: **ARM**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer source (recorded link)](https://docs.radxa.com/en/rock4/rock4d)

- **hardware-guide / board**: [Radxa ROCK 4D product brief](https://dl.radxa.com/rock4/4d/docs/radxa_rock4d_product_brief.pdf) · online
- **hardware-guide / board**: [Radxa   /   ROCK 4D   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock4/rock4d/hardware-use/40-pin-gpio.md) · online
- **hardware-guide / board**: [Connector position and board layout](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/static/img/rock4/4d/rock4d-40-pin-gpio.webp) · online
- **schematic / board**: [Radxa ROCK 4D v1.11 schematic](https://dl.radxa.com/rock4/4d/docs/hw/Radxa_ROCK_4D_SCH_V1.11.pdf) · online
- **schematic / board**: [Radxa ROCK 4D v1.12 schematic](https://dl.radxa.com/rock4/4d/docs/hw/Radxa_ROCK_4D_SCH_V1.12.pdf) · online
- **specifications / board**: [ROCK 4D · RK3576 · LPDDR5 · Specs p. 5](https://dl.radxa.com/rock4/4d/docs/radxa_rock4d_product_brief.pdf#page=5) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer hardware documentation](https://docs.radxa.com/en/rock4/rock4d)
- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock4/rock4d/hardware-use/40-pin-gpio.md)

## GPIO  /  40-pin

Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply rail |  |
| 5V / 2 | Supply rail |  |
| GPIO1_C7_d / 3 | UART2_RX_M0 / I2C8_SDA_M1 / PDM0_SDI1_M2 |  |
| 5V / 4 | Supply rail |  |
| GPIO1_C6_d / 5 | UART2_TX_M0 / I2C8_SCL_M1 / PDM0_SDI0_M2 |  |
| GND / 6 | Ground |  |
| GPIO1_C3_u / 7 | UART4_CTSN_M1 / I2C6_SDA_M1 / SPI2_CSN0_M1 |  |
| GPIO0_D4_u / 8 | UART0_TX_M0_DEBUG |  |
| GND / 9 | Ground |  |
| GPIO0_D5_u / 10 | UART0_RX_M0_DEBUG |  |
| GPIO1_C4_d / 11 | UART4_TX_M1 / SPI2_MOSI_M1 / UART2_RTSN_M0 |  |
| GPIO1_D1_d / 12 | UART10_RX_M1 / I3C0_SDA_PU_M1 / SAI2_SCLK_M0 |  |
| GPIO2_C0_d / 13 | PWM1_CH0_M2 |  |
| GND / 14 | Ground |  |
| GPIO1_C5_d / 15 | UART4_RX_M1 / SPI2_MISO_M1 / UART2_CTSN_M0 |  |
| GPIO2_B6_d / 16 | UART7_TX_M0 / I2C8_SCL_M2 |  |
| 3V3 / 17 | Supply rail |  |
| GPIO2_B7_d / 18 | UART7_RX_M0 / I2C8_SDA_M2 |  |
| GPIO1_B5_d / 19 | I2C9_SCL_M1 / SPI1_MOSI_M0 / PWM1_CH1_M1 / SAI3_LRCK_M1 |  |
| GND / 20 | Ground |  |
| GPIO1_B6_d / 21 | UART3_CTSN_M2 / SPI1_MISO_M0 / SAI3_SDO_M1 |  |
| GPIO2_D7_d / 22 | PWM2_CH7_M2 |  |
| GPIO1_B4_d / 23 | I2C9_SDA_M1 / SPI1_CLK_M0 / PWM1_CH0_M1 / SAI3_SCLK_M1 |  |
| GPIO1_B7_d / 24 | SPI1_CSN0_M0 / SAI3_SDI_M1 / UART3_RTSN_M2 |  |
| GND / 25 | Ground |  |
| GPIO1_C0_d / 26 | UART3_TX_M2 / SPI1_CSN1_M0 / PWM0_CH0_M1 / PDM0_SDI2_M2 |  |
| GPIO4_C7_d / 27 | I2C6_SDA_M3 / PWM2_CH3_M1 / SAI4_SCLK_M2 / CAN1_RX_M1 |  |
| GPIO4_C6_d / 28 | I2C6_SCL_M3 / PWM2_CH2_M1 / SAI4_SDI_M2 / CAN1_TX_M1 |  |
| GPIO3_A2_d / 29 | CAN1_TX_M3 |  |
| GND / 30 | Ground |  |
| GPIO1_C1_d / 31 | UART3_RX_M2 / SAI3_MCLK_M1 / PDM0_CLK0_M2 |  |
| GPIO1_D5_d / 32 | UART10_CTSN_M1 / I2C5_SDA_M1 / SPI2_CLK_M1 / PDM0_CLK1_M2 |  |
| GPIO1_C2_u / 33 | UART4_RTSN_M1 / I2C6_SCL_M1 / SPI2_CSN1_M1 / PWM1_CH2_M1 |  |
| GND / 34 | Ground |  |
| GPIO1_D2_d / 35 | I3C0_SCL_M1 / PWM1_CH3_M1 / SAI2_LRCK_M0 |  |
| GPIO1_D4_d / 36 | UART10_RTSN_M1 / I2C5_SCL_M1 / SAI2_MCLK_M0 / PDM0_SDI3_M2 |  |
| GPIO3_A3_d / 37 | CAN1_RX_M3 |  |
| GPIO1_D3_d / 38 | I3C0_SDA_M1 / PWM1_CH4_M1 / SAI2_SDI_M0 |  |
| GND / 39 | Ground |  |
| GPIO1_D0_d / 40 | UART10_TX_M1 / SAI2_SDO_M0 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/687724c7ff0853d943119a65219d5bac0363cca9c444b9cd0f7735c291296dba.svg) · Radxa   /   ROCK 4D   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   ROCK 4D   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   ROCK 4D   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![ROCK 4D reference preview](../../../../library/thumbs/687724c7ff0853d943119a65219d5bac0363cca9c444b9cd0f7735c291296dba.webp)](../../../../library/media/687724c7ff0853d943119a65219d5bac0363cca9c444b9cd0f7735c291296dba.svg)

[Open original reference](../../../../library/media/687724c7ff0853d943119a65219d5bac0363cca9c444b9cd0f7735c291296dba.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/687724c7ff0853d943119a65219d5bac0363cca9c444b9cd0f7735c291296dba.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/rock4/rock4d/hardware-use/40-pin-gpio.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Align 1 and 2 before use. Alternate functions depend on board configuration. Check the manual for shared signals.

Image revision: ROCK 4D · match the PCB and header markings

SHA-256: `687724c7ff0853d943119a65219d5bac0363cca9c444b9cd0f7735c291296dba`

## Header orientation and board labels

**board labeling image** · Reviewed source · WEBP

[![ROCK 4D reference preview](../../../../library/thumbs/c50c95413e33583990648c49a617ff2e625ff5997afd3619490a820b04b736e1.webp)](../../../../library/media/c50c95413e33583990648c49a617ff2e625ff5997afd3619490a820b04b736e1.webp)

[Open original reference](../../../../library/media/c50c95413e33583990648c49a617ff2e625ff5997afd3619490a820b04b736e1.webp)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/radxa-docs/docs/df97d99c4e1a12f8f9d2afb129ed86bc33c050b5/static/img/rock4/4d/rock4d-40-pin-gpio.webp) · [Source 2](https://github.com/radxa-docs/docs/blob/df97d99c4e1a12f8f9d2afb129ed86bc33c050b5/static/img/rock4/4d/rock4d-40-pin-gpio.webp)



Image revision: Not identified

SHA-256: `c50c95413e33583990648c49a617ff2e625ff5997afd3619490a820b04b736e1`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
