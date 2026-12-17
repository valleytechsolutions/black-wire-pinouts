# ESP32-S3-DevKitM-1-N8

**Espressif** · ESP32-S3

Revision: V1 · MINI-1

Coverage: Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO48 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the serial bridge. J3 has RX above TX.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-s3-devkitm-1-n8)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitm-1/user_guide.html)

- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-S3-DevKitM-1-N8 · V1 · MINI-1 schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-S3-DEVKITM-1_V1_20210310A.pdf) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitm-1/user_guide.html) · online

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO48 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the serial bridge. J3 has RX above TX.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitm-1/user_guide.html)

## J1

GPIO48 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the serial bridge. J3 has RX above TX.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V power supply |  |
| GPIO0 / 2 | RTC_GPIO0, STRAP, BOOT. Sampled during reset |  |
| GPIO1 / 3 | RTC_GPIO1, TOUCH1, ADC1_CH0 |  |
| GPIO2 / 4 | RTC_GPIO2, TOUCH2, ADC1_CH1 |  |
| GPIO3 / 5 | RTC_GPIO3, TOUCH3, ADC1_CH2, STRAP. Sampled during reset |  |
| GPIO4 / 6 | RTC_GPIO4, TOUCH4, ADC1_CH3 |  |
| GPIO5 / 7 | RTC_GPIO5, TOUCH5, ADC1_CH4 |  |
| GPIO6 / 8 | RTC_GPIO6, TOUCH6, ADC1_CH5 |  |
| GPIO7 / 9 | RTC_GPIO7, TOUCH7, ADC1_CH6 |  |
| GPIO8 / 10 | RTC_GPIO8, TOUCH8, ADC1_CH7, SUBSPICS1 |  |
| GPIO9 / 11 | RTC_GPIO9, TOUCH9, ADC1_CH8, FSPIHD, SUBSPIHD |  |
| GPIO10 / 12 | RTC_GPIO10, TOUCH10, ADC1_CH9, FSPICS0, FSPIIO4, SUBSPICS0 |  |
| GPIO11 / 13 | RTC_GPIO11, TOUCH11, ADC2_CH0, FSPID, FSPIIO5, SUBSPID |  |
| GPIO12 / 14 | RTC_GPIO12, TOUCH12, ADC2_CH1, FSPICLK, FSPIIO6, SUBSPICLK |  |
| GPIO13 / 15 | RTC_GPIO13, TOUCH13, ADC2_CH2, FSPIQ, FSPIIO7, SUBSPIQ |  |
| GPIO14 / 16 | RTC_GPIO14, TOUCH14, ADC2_CH3, FSPIWP, FSPIDQS, SUBSPIWP |  |
| GPIO15 / 17 | RTC_GPIO15, U0RTS, ADC2_CH4, XTAL_32K_P |  |
| GPIO16 / 18 | RTC_GPIO16, U0CTS, ADC2_CH5, XTAL_32K_N |  |
| GPIO17 / 19 | RTC_GPIO17, U1TXD, ADC2_CH6 |  |
| GPIO18 / 20 | RTC_GPIO18, U1RXD, ADC2_CH7, CLK_OUT3 |  |
| 5V / 21 | 5 V power supply |  |
| GND / 22 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151.svg) · ESP32-S3-DevKitM-1-N8 · J1 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## J3

GPIO48 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the serial bridge. J3 has RX above TX.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| RST / 2 | EN |  |
| GPIO46 / 3 | STRAP. Sampled during reset |  |
| GPIO45 / 4 | STRAP. Sampled during reset |  |
| GPIO44 / 5 | U0RXD, CLK_OUT2 |  |
| GPIO43 / 6 | U0TXD, CLK_OUT1 |  |
| GPIO42 / 7 | MTMS |  |
| GPIO41 / 8 | MTDI, CLK_OUT1 |  |
| GPIO40 / 9 | MTDO, CLK_OUT2 |  |
| GPIO39 / 10 | MTCK, CLK_OUT3, SUBSPICS1 |  |
| GPIO38 / 11 | FSPIWP, SUBSPIWP |  |
| GPIO37 / 12 | SPIDQS, FSPIQ, SUBSPIQ |  |
| GPIO36 / 13 | SPIIO7, FSPICLK, SUBSPICLK |  |
| GPIO35 / 14 | SPIIO6, FSPID, SUBSPID |  |
| GPIO34 / 15 | SPIIO5, FSPICS0, SUBSPICS0 |  |
| GPIO33 / 16 | SPIIO4, FSPIHD, SUBSPIHD |  |
| GPIO26 / 17 | SPICS1 |  |
| GPIO21 / 18 | RTC_GPIO21 |  |
| GPIO20 / 19 | RTC_GPIO20, U1CTS, ADC2_CH9, CLK_OUT1, USB_D+ |  |
| GPIO19 / 20 | RTC_GPIO19, U1RTS, ADC2_CH8, CLK_OUT2, USB_D- |  |
| GPIO48 / 21 | SPICLK_N, SUBSPICLK_N_DIFF, LED. Shared with RGB LED |  |
| GPIO47 / 22 | SPICLK_P, SUBSPICLK_P_DIFF |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151.svg) · ESP32-S3-DevKitM-1-N8 · J3 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## ESP32-S3-DevKitM-1-N8 · V1 · MINI-1 · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-S3-DevKitM-1-N8 reference preview](../../../../library/thumbs/978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151.webp)](../../../../library/media/978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151.svg)

[Open original reference](../../../../library/media/978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitm-1/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO48 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the serial bridge. J3 has RX above TX.

Image revision: V1 · MINI-1

SHA-256: `978d193d75604d46e71bb04d726e5703ab8f1f3bb56d53d8b6f057a948191151`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
