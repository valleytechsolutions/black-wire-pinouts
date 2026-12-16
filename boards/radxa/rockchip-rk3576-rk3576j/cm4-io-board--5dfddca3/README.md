# CM4 IO Board

**Radxa** · Rockchip RK3576 / RK3576J

Revision: CM4 IO Board · CM4 baseboard only

Coverage: Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Development carrier GPIO only. Check the baseboard revision. This drawing excludes the module edge connector.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm4-io-board)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/radxa-docs/docs/blob/8dd1fef56d2ddfdbd89f0674d9b45e0ea827078c/i18n/en/docusaurus-plugin-content-docs/current/som/cm/cm4/README.md)

- **connector-reference / connector**: [CM4 IO Board 40-pin header position key](https://raw.githubusercontent.com/radxa-docs/docs/8dd1fef56d2ddfdbd89f0674d9b45e0ea827078c/static/img/cm4/cm4_base_40_pin.webp) · online

Radxa CM4 on the Radxa CM4 IO Board. The image identifies odd and even positions 1–40. Use the linked Radxa connector table for the function of each pin. The header belongs to the carrier.

Artwork credited to Radxa. The guide links to the original file. Redistribution and print rights for the artwork are unconfirmed.

SHA-256 of manufacturer original: `2f26d9840dc67757f713a686ab468c9bf1d45bd2ae8cd1a298522ab532566d2c`

- **hardware-guide / board**: [CM4 IO Board connector reference and pin functions](https://github.com/radxa-docs/docs/blob/8dd1fef56d2ddfdbd89f0674d9b45e0ea827078c/i18n/en/docusaurus-plugin-content-docs/current/som/cm/cm4/hardware-use/pin_gpio.md) · online
- **hardware-guide / board**: [Radxa   /   CM4 IO Board   ·   GPIO pin assignments](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/som/cm/cm4/hardware-use/pin_gpio.md) · online
- **hardware-guide / board**: [Connector position and board layout](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/static/img/cm4/cm4_base_40_pin.webp) · online
- **schematic / board**: [Radxa CM4 IO Board v1.10 schematic](https://dl.radxa.com/cm4/cm4-io-board/docs/hw/radxa_cm4_io_schematic_v1.10.pdf) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Development carrier GPIO only. Check the baseboard revision. This drawing excludes the module edge connector.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/radxa-docs/docs/blob/8dd1fef56d2ddfdbd89f0674d9b45e0ea827078c/i18n/en/docusaurus-plugin-content-docs/current/som/cm/cm4/README.md)
- [Manufacturer model documentation](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/som/cm/cm4/hardware-use/pin_gpio.md)

## GPIO  /  40-pin

Development carrier GPIO only. Check the baseboard revision. This drawing excludes the module edge connector.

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
| GPIO1_C2_u / 33 | UART4_RTSN_M1 / I2C6_SCL_M1 / SPI2_CSN1_M1 / PWM1_CH2_M1 / UART2_RTSN_M0 |  |
| GND / 34 | Ground |  |
| GPIO1_D2_d / 35 | I3C0_SCL_M1 / PWM1_CH3_M1 / SAI2_LRCK_M0 |  |
| GPIO1_D4_d / 36 | UART10_RTSN_M1 / I2C5_SCL_M1 / SAI2_MCLK_M0 / PDM0_SDI3_M2 |  |
| GPIO3_A3_d / 37 | CAN1_RX_M3 |  |
| GPIO1_D3_d / 38 | I3C0_SDA_M1 / PWM1_CH4_M1 / SAI2_SDI_M0 |  |
| GND / 39 | Ground |  |
| GPIO1_D0_d / 40 | UART10_TX_M1 / SAI2_SDO_M0 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/68bfbddadec98a692c17b44a8fe69201d35a34aeb4d11f4a957ea26e9fb2a08a.svg) · Radxa   /   CM4 IO Board   ·   GPIO pin assignments · Model and physical connector checked against Radxa   /   CM4 IO Board   ·   GPIO pin assignments. Match the printed board revision. No bench test.

## GPIO  /  40-pin · 40 positions

**pinout image** · Model and physical connector checked against Radxa   /   CM4 IO Board   ·   GPIO pin assignments. Match the printed board revision. No bench test. · SVG

[![CM4 IO Board reference preview](../../../../library/thumbs/68bfbddadec98a692c17b44a8fe69201d35a34aeb4d11f4a957ea26e9fb2a08a.webp)](../../../../library/media/68bfbddadec98a692c17b44a8fe69201d35a34aeb4d11f4a957ea26e9fb2a08a.svg)

[Open original reference](../../../../library/media/68bfbddadec98a692c17b44a8fe69201d35a34aeb4d11f4a957ea26e9fb2a08a.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Radxa. Applies only to this drawing.. Source/manufacturer: Radxa.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/68bfbddadec98a692c17b44a8fe69201d35a34aeb4d11f4a957ea26e9fb2a08a.svg) · [Source 2](https://raw.githubusercontent.com/radxa-docs/docs/d53475df3b000a748d2b2819ce9fa8169d4332e1/i18n/en/docusaurus-plugin-content-docs/current/som/cm/cm4/hardware-use/pin_gpio.md) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. Development carrier GPIO only. Check the baseboard revision. This drawing excludes the module edge connector.

Image revision: CM4 IO Board · CM4 baseboard only

SHA-256: `68bfbddadec98a692c17b44a8fe69201d35a34aeb4d11f4a957ea26e9fb2a08a`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
