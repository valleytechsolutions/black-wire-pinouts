# ESP32-S3-DevKitC-1-N8R2 (MicroROS)

**Espressif** · ESP32-S3

Revision: V1.1 · WROOM-1

Coverage: Component side. USB at bottom. Both headers start at the antenna end and count down. Match v1.1 before wiring. GPIO38 drives RGB here. Earlier boards use GPIO48. Octal memory versions reserve GPIO35–37.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-s3-devkitc-1-n8r2-microros)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html)

- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-S3-DevKitC-1-N8R2 (MicroROS) · V1.1 · WROOM-1 schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-S3-DevKitC-1_V1.1_20221130.pdf) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) · online

Component side. USB at bottom. Both headers start at the antenna end and count down. Match v1.1 before wiring. GPIO38 drives RGB here. Earlier boards use GPIO48. Octal memory versions reserve GPIO35–37.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html)

## J1

Match v1.1 before wiring. GPIO38 drives RGB here. Earlier boards use GPIO48. Octal memory versions reserve GPIO35–37.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V power supply |  |
| 3V3 / 2 | 3.3 V power supply |  |
| RST / 3 | EN |  |
| GPIO4 / 4 | RTC_GPIO4, TOUCH4, ADC1_CH3 |  |
| GPIO5 / 5 | RTC_GPIO5, TOUCH5, ADC1_CH4 |  |
| GPIO6 / 6 | RTC_GPIO6, TOUCH6, ADC1_CH5 |  |
| GPIO7 / 7 | RTC_GPIO7, TOUCH7, ADC1_CH6 |  |
| GPIO15 / 8 | RTC_GPIO15, U0RTS, ADC2_CH4, XTAL_32K_P |  |
| GPIO16 / 9 | RTC_GPIO16, U0CTS, ADC2_CH5, XTAL_32K_N |  |
| GPIO17 / 10 | RTC_GPIO17, U1TXD, ADC2_CH6 |  |
| GPIO18 / 11 | RTC_GPIO18, U1RXD, ADC2_CH7, CLK_OUT3 |  |
| GPIO8 / 12 | RTC_GPIO8, TOUCH8, ADC1_CH7, SUBSPICS1 |  |
| GPIO3 / 13 | RTC_GPIO3, TOUCH3, ADC1_CH2, STRAP. Sampled during reset |  |
| GPIO46 / 14 | STRAP. Sampled during reset |  |
| GPIO9 / 15 | RTC_GPIO9, TOUCH9, ADC1_CH8, FSPIHD, SUBSPIHD |  |
| GPIO10 / 16 | RTC_GPIO10, TOUCH10, ADC1_CH9, FSPICS0, FSPIIO4, SUBSPICS0 |  |
| GPIO11 / 17 | RTC_GPIO11, TOUCH11, ADC2_CH0, FSPID, FSPIIO5, SUBSPID |  |
| GPIO12 / 18 | RTC_GPIO12, TOUCH12, ADC2_CH1, FSPICLK, FSPIIO6, SUBSPICLK |  |
| GPIO13 / 19 | RTC_GPIO13, TOUCH13, ADC2_CH2, FSPIQ, FSPIIO7, SUBSPIQ |  |
| GPIO14 / 20 | RTC_GPIO14, TOUCH14, ADC2_CH3, FSPIWP, FSPIDQS, SUBSPIWP |  |
| 5V / 21 | 5 V power supply |  |
| GND / 22 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac.svg) · ESP32-S3-DevKitC-1-N8R2 (MicroROS) · J1 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## J3

Match v1.1 before wiring. GPIO38 drives RGB here. Earlier boards use GPIO48. Octal memory versions reserve GPIO35–37.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| GPIO43 / 2 | U0TXD, CLK_OUT1 |  |
| GPIO44 / 3 | U0RXD, CLK_OUT2 |  |
| GPIO1 / 4 | RTC_GPIO1, TOUCH1, ADC1_CH0 |  |
| GPIO2 / 5 | RTC_GPIO2, TOUCH2, ADC1_CH1 |  |
| GPIO42 / 6 | MTMS |  |
| GPIO41 / 7 | MTDI, CLK_OUT1 |  |
| GPIO40 / 8 | MTDO, CLK_OUT2 |  |
| GPIO39 / 9 | MTCK, CLK_OUT3, SUBSPICS1 |  |
| GPIO38 / 10 | FSPIWP, SUBSPIWP, LED. Shared with RGB LED |  |
| GPIO37 / 11 | SPIDQS, FSPIQ, SUBSPIQ |  |
| GPIO36 / 12 | SPIIO7, FSPICLK, SUBSPICLK |  |
| GPIO35 / 13 | SPIIO6, FSPID, SUBSPID |  |
| GPIO0 / 14 | RTC_GPIO0, STRAP, BOOT. Sampled during reset |  |
| GPIO45 / 15 | STRAP. Sampled during reset |  |
| GPIO48 / 16 | SPICLK_N, SUBSPICLK_N_DIFF |  |
| GPIO47 / 17 | SPICLK_P, SUBSPICLK_P_DIFF |  |
| GPIO21 / 18 | RTC_GPIO21 |  |
| GPIO20 / 19 | RTC_GPIO20, U1CTS, ADC2_CH9, CLK_OUT1, USB_D+ |  |
| GPIO19 / 20 | RTC_GPIO19, U1RTS, ADC2_CH8, CLK_OUT2, USB_D- |  |
| GND / 21 | Ground |  |
| GND / 22 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac.svg) · ESP32-S3-DevKitC-1-N8R2 (MicroROS) · J3 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## ESP32-S3-DevKitC-1-N8R2 (MicroROS) · V1.1 · WROOM-1 · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-S3-DevKitC-1-N8R2 (MicroROS) reference preview](../../../../library/thumbs/9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac.webp)](../../../../library/media/9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac.svg)

[Open original reference](../../../../library/media/9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. USB at bottom. Both headers start at the antenna end and count down. Match v1.1 before wiring. GPIO38 drives RGB here. Earlier boards use GPIO48. Octal memory versions reserve GPIO35–37.

Image revision: V1.1 · WROOM-1

SHA-256: `9a8d34e33c558d6251046a1a7241c918a02b8d7803eff45056cd532b528192ac`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
