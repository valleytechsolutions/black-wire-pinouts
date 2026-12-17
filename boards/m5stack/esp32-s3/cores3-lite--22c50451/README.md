# CoreS3-Lite

**M5Stack** · ESP32-S3

Revision: CoreS3-Lite · K128-LITE/K128-LITE-V1B · combined M5Stack PinMap, confirm PCB marking

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G35 is card MISO and display DC. G37/G36 share SPI. G12/G11 serve internal I²C. G13/G14/G0 carry audio. M5Stack groups both SKUs. Confirm the hardware variant and installed peripherals before use. STRAP affects reset. Check shared nets before assigning secondary functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-cores3-lite)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/CoreS3-Lite)

- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K128-LITE/K128-LITE-V1B · manual p. 13 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3-Lite.pdf) · online
- **hardware-guide / board**: [M5Stack K128-LITE/K128-LITE-V1B · CoreS3-Lite](https://docs.m5stack.com/en/core/CoreS3-Lite) · online

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G35 is card MISO and display DC. G37/G36 share SPI. G12/G11 serve internal I²C. G13/G14/G0 carry audio. M5Stack groups both SKUs. Confirm the hardware variant and installed peripherals before use. STRAP affects reset. Check shared nets before assigning secondary functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/CoreS3-Lite)

## M5-Bus

M5-Bus header only. G35 is card MISO and display DC. G37/G36 share SPI. G12/G11 serve internal I²C. G13/G14/G0 carry audio. M5Stack groups both SKUs. Confirm the hardware variant and installed peripherals before use. STRAP affects reset. Check shared nets before assigning secondary functions.

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G10 / 2 | ADC · Analog input · ADC1_CH9 |  |
| GND / 3 | Ground |  |
| G8 / 4 | PB_IN · Port B input · ADC1_CH7 |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G37 / 7 | MOSI · SPI data out |  |
| G5 / 8 | GPIO · Digital I/O · ADC1_CH4 |  |
| G35 / 9 | MISO · SPI data in |  |
| G9 / 10 | PB_OUT · Port B output · ADC1_CH8 |  |
| G36 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G44 / 13 | RXD0 · UART0 receive |  |
| G43 / 14 | TXD0 · UART0 transmit |  |
| G18 / 15 | PC_RX · Port C receive · ADC2_CH7 |  |
| G17 / 16 | PC_TX · Port C transmit · ADC2_CH6 |  |
| G12 / 17 | Int SDA · Internal I²C data · ADC2_CH1 |  |
| G11 / 18 | Int SCL · Internal I²C clock · ADC2_CH0 |  |
| G2 / 19 | PORT.A SDA · Port A data · ADC1_CH1 |  |
| G1 / 20 | PORT.A SCL · Port A clock · ADC1_CH0 |  |
| G6 / 21 | GPIO · Digital I/O · ADC1_CH5 |  |
| G7 / 22 | GPIO · Digital I/O · ADC1_CH6 |  |
| G13 / 23 | I2S_DOUT · Audio data out · ADC2_CH2 |  |
| G0 / 24 | I2S_MCLK · Audio master clock · STRAP |  |
| NC / 25 | No connection |  |
| G14 / 26 | I2S_DIN · Audio data in · ADC2_CH3 |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1ee46d5f36493d8816cacae3cc9ec1c361bd354a6f7b586d15f59b22ea78ddba.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K128-LITE/K128-LITE-V1B on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only the two K128-LITE variants listed in this manual. Check the installed revision.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7c827ef017ac9751709117ba0d20b17d2cc6d3e6526b9a4be2a24d09c3522f15.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K128-LITE/K128-LITE-V1B manual p. 13 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack CoreS3-Lite · K128-LITE/K128-LITE-V1B · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K128-LITE/K128-LITE-V1B on 2026-12-17. No electrical test. · SVG

[![CoreS3-Lite reference preview](../../../../library/thumbs/1ee46d5f36493d8816cacae3cc9ec1c361bd354a6f7b586d15f59b22ea78ddba.webp)](../../../../library/media/1ee46d5f36493d8816cacae3cc9ec1c361bd354a6f7b586d15f59b22ea78ddba.svg)

[Open original reference](../../../../library/media/1ee46d5f36493d8816cacae3cc9ec1c361bd354a6f7b586d15f59b22ea78ddba.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1ee46d5f36493d8816cacae3cc9ec1c361bd354a6f7b586d15f59b22ea78ddba.svg) · [Source 2](https://docs.m5stack.com/en/core/CoreS3-Lite) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. G35 is card MISO and display DC. G37/G36 share SPI. G12/G11 serve internal I²C. G13/G14/G0 carry audio. M5Stack groups both SKUs. Confirm the hardware variant and installed peripherals before use. STRAP affects reset. Check shared nets before assigning secondary functions.

Image revision: CoreS3-Lite · K128-LITE/K128-LITE-V1B · combined M5Stack PinMap, confirm PCB marking

SHA-256: `1ee46d5f36493d8816cacae3cc9ec1c361bd354a6f7b586d15f59b22ea78ddba`

## Pinout

**GPIO reference image** · Reviewed source · JPG

[![CoreS3-Lite reference preview](../../../../library/thumbs/f0b35444e46b9bbf7f46e2af280e65b27e654affa3ffba4583208549a5787ae3.webp)](../../../../library/media/f0b35444e46b9bbf7f46e2af280e65b27e654affa3ffba4583208549a5787ae3.jpg)

[Open original reference](../../../../library/media/f0b35444e46b9bbf7f46e2af280e65b27e654affa3ffba4583208549a5787ae3.jpg)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/CoreS3/S3.jpg) · [Source 2](https://docs.m5stack.com/en/core/CoreS3-Lite)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `f0b35444e46b9bbf7f46e2af280e65b27e654affa3ffba4583208549a5787ae3`

## Dimensions

**source reference** · Unreviewed source · PNG

[![CoreS3-Lite reference preview](../../../../library/thumbs/67b15f2e0d59864c62e0fe872e9e73924229047389ec81a661b5c4d35b5e5398.webp)](../../../../library/media/67b15f2e0d59864c62e0fe872e9e73924229047389ec81a661b5c4d35b5e5398.png)

[Open original reference](../../../../library/media/67b15f2e0d59864c62e0fe872e9e73924229047389ec81a661b5c4d35b5e5398.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1162/cores3-lite_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/CoreS3-Lite)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `67b15f2e0d59864c62e0fe872e9e73924229047389ec81a661b5c4d35b5e5398`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K128-LITE/K128-LITE-V1B manual p. 13 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![CoreS3-Lite reference preview](../../../../library/thumbs/7c827ef017ac9751709117ba0d20b17d2cc6d3e6526b9a4be2a24d09c3522f15.webp)](../../../../library/media/7c827ef017ac9751709117ba0d20b17d2cc6d3e6526b9a4be2a24d09c3522f15.svg)

[Open original reference](../../../../library/media/7c827ef017ac9751709117ba0d20b17d2cc6d3e6526b9a4be2a24d09c3522f15.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7c827ef017ac9751709117ba0d20b17d2cc6d3e6526b9a4be2a24d09c3522f15.svg) · [Source 2](https://docs.m5stack.com/en/core/CoreS3-Lite) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the two K128-LITE variants listed in this manual. Check the installed revision.

Image revision: CoreS3-Lite · K128-LITE/K128-LITE-V1B · M5Stack manual 2026-12-14 · match your PCB revision

SHA-256: `7c827ef017ac9751709117ba0d20b17d2cc6d3e6526b9a4be2a24d09c3522f15`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
