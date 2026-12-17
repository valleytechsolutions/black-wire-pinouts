# ESP32-P4-WIFI6-Touch-LCD-3.5

**Waveshare** · ESP32-P4

Revision: ESP32-P4-WIFI6-Touch-LCD-3.5 · Revision not stated

Coverage: Rear face, rotate the enclosure so USB-C points up. Pin 1 at upper right. Pins 6 and 8 are disputed. Leave both open. Leave 6 and 8 open. USB polarity differs between enclosure and schematic. Pins 25, 27 and 29 serve C6. Respect straps.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-p4-wifi6-touch-lcd-3-5)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-3.5.htm)

- **schematic / board**: [ESP32-P4-WIFI6-Touch-LCD-3.5 Schematic Diagram](https://github.com/waveshareteam/ESP32-P4-WIFI6-Touch-LCD-3.5/raw/main/schematic/ESP32-P4-WIFI6-Touch-LCD-3.5-schematic.pdf) · [saved document](../../../../library/media/3d8b63f8f2a5a89d00c54eaf9798658f3147774e8d3383a1b0a96d5fb9c82d30.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-3.5) · online
- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **hardware-guide / board**: [ESP32-P4-WIFI6-Touch-LCD-3.5 connector location](https://www.waveshare.com/img/devkit/ESP32-P4-WIFI6-Touch-LCD-3.5/ESP32-P4-WIFI6-Touch-LCD-3.5-details-intro.jpg) · online

Rear face, rotate the enclosure so USB-C points up. Pin 1 at upper right. Pins 6 and 8 are disputed. Leave both open. Leave 6 and 8 open. USB polarity differs between enclosure and schematic. Pins 25, 27 and 29 serve C6. Respect straps.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-3.5.htm)

## J6 • GPIO header

Leave 6 and 8 open. USB polarity differs between enclosure and schematic. Pins 25, 27 and 29 serve C6. Respect straps.

Rear face, rotate the enclosure so USB-C points up. Pin 1 at upper right. Pins 6 and 8 are disputed. Leave both open.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| USB0_5V / 2 | USB 5 V rail |  |
| 3V3 / 1 | Supply rail |  |
| GND / 4 | Ground |  |
| GND / 3 | Ground |  |
| HOLD / 6 | USB pair · disputed |  |
| GPIO7 / 5 | I²C SDA shared · Touch 6 |  |
| HOLD / 8 | USB pair · disputed |  |
| GPIO8 / 7 | I²C SCL shared · Touch 7 |  |
| GND / 10 | Ground |  |
| GPIO2 / 9 | JTAG MTCK · Touch 1 |  |
| VBAT / 12 | Supply rail |  |
| GPIO3 / 11 | JTAG MTDI · Touch 2 |  |
| GPIO34 / 14 | Strap · SPI2 IO4 |  |
| GPIO4 / 13 | JTAG MTMS · Touch 3 |  |
| GPIO35 / 16 | Strap · auto boot |  |
| GPIO5 / 15 | JTAG MTDO · Touch 4 |  |
| GPIO36 / 18 | Strap · SPI2 IO6 |  |
| GPIO30 / 17 | SPI2 CK |  |
| GPIO51 / 20 | ADC2 CH2 |  |
| GPIO31 / 19 | SPI2 Q |  |
| GPIO52 / 22 | ADC2 CH3 |  |
| GPIO32 / 21 | SPI2 HOLD |  |
| GND / 24 | Ground |  |
| GPIO33 / 23 | SPI2 WP |  |
| ESP_LDO_VO4 / 26 | LDO rail · shared |  |
| C6 GPIO17 / 25 | UART0 RX |  |
| GPIO48 / 28 | SD1 DATA7 |  |
| C6 GPIO16 / 27 | UART0 TX |  |
| GPIO47 / 30 | SD1 DATA6 |  |
| C6 GPIO9 / 29 | Boot strap |  |
| GPIO46 / 32 | SD1 DATA5 |  |
| GND / 31 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ed21a44bf387b21ca2a7d73c7cb47741933df51b318858efe64643c9835a03c.svg) · Waveshare p. 1 • J6 Interface and C6 • ESP32-P4 and ESP32-C6 datasheets §2 · Model and physical connector checked against Waveshare p. 1 • J6 Interface and C6 • ESP32-P4 and ESP32-C6 datasheets §2. Match the printed board revision. No bench test.

## J6 • GPIO header · 32 positions

**pinout image** · Model and physical connector checked against Waveshare p. 1 • J6 Interface and C6 • ESP32-P4 and ESP32-C6 datasheets §2. Match the printed board revision. No bench test. · SVG

[![ESP32-P4-WIFI6-Touch-LCD-3.5 reference preview](../../../../library/thumbs/8ed21a44bf387b21ca2a7d73c7cb47741933df51b318858efe64643c9835a03c.webp)](../../../../library/media/8ed21a44bf387b21ca2a7d73c7cb47741933df51b318858efe64643c9835a03c.svg)

[Open original reference](../../../../library/media/8ed21a44bf387b21ca2a7d73c7cb47741933df51b318858efe64643c9835a03c.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ed21a44bf387b21ca2a7d73c7cb47741933df51b318858efe64643c9835a03c.svg) · [Source 2](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-3.5.htm) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Rear face, rotate the enclosure so USB-C points up. Pin 1 at upper right. Pins 6 and 8 are disputed. Leave both open. Leave 6 and 8 open. USB polarity differs between enclosure and schematic. Pins 25, 27 and 29 serve C6. Respect straps.

Image revision: ESP32-P4-WIFI6-Touch-LCD-3.5 · Revision not stated

SHA-256: `8ed21a44bf387b21ca2a7d73c7cb47741933df51b318858efe64643c9835a03c`

## Hardware Description ​

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · JPG

[![ESP32-P4-WIFI6-Touch-LCD-3.5 reference preview](../../../../library/thumbs/e736ba0886508b8ff262b862c42496c7bc8293ac8fc7be42a8a4494ae6c74798.webp)](../../../../library/media/e736ba0886508b8ff262b862c42496c7bc8293ac8fc7be42a8a4494ae6c74798.jpg)

[Open original reference](../../../../library/media/e736ba0886508b8ff262b862c42496c7bc8293ac8fc7be42a8a4494ae6c74798.jpg)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://docs.waveshare.com/assets/images/ESP32-P4-WIFI6-Touch-LCD-3.5-board-source-f699e74df34f1ef0c6cde1f23eaa249a.webp) · [Source 2](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-3.5)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `e736ba0886508b8ff262b862c42496c7bc8293ac8fc7be42a8a4494ae6c74798`

## ESP32-P4-WIFI6-Touch-LCD-3.5 Schematic Diagram

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![ESP32-P4-WIFI6-Touch-LCD-3.5 reference preview](../../../../library/thumbs/3d8b63f8f2a5a89d00c54eaf9798658f3147774e8d3383a1b0a96d5fb9c82d30.webp)](../../../../library/media/3d8b63f8f2a5a89d00c54eaf9798658f3147774e8d3383a1b0a96d5fb9c82d30.pdf)

[Open original reference](../../../../library/media/3d8b63f8f2a5a89d00c54eaf9798658f3147774e8d3383a1b0a96d5fb9c82d30.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://github.com/waveshareteam/ESP32-P4-WIFI6-Touch-LCD-3.5/raw/main/schematic/ESP32-P4-WIFI6-Touch-LCD-3.5-schematic.pdf) · [Source 2](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-3.5/Resources-And-Documents)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `3d8b63f8f2a5a89d00c54eaf9798658f3147774e8d3383a1b0a96d5fb9c82d30`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
