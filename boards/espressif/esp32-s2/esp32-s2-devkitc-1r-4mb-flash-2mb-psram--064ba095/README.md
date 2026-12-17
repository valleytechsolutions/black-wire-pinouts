# ESP32-S2-DEVKITC-1R (4MB flash/2MB PSRAM)

**Espressif** · ESP32-S2

Revision: V1 · DevKitC-1 layout

Coverage: Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO46 is input only. GPIO18 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the USB bridge.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-s2-devkitc-1r-4mb-flash-2mb-psram)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s2/esp32-s2-devkitc-1/user_guide.html)

- **datasheet / component**: [ESP32-S2 silicon datasheet](https://documentation.espressif.com/esp32-s2_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-S2-DEVKITC-1R (4MB flash/2MB PSRAM) · V1 · DevKitC-1 layout schematic](https://dl.espressif.com/dl/schematics/esp-idf/SCH_ESP32-S2-DEVKITC-1_V1_20220817.pdf) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s2/esp32-s2-devkitc-1/user_guide.html) · online

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO46 is input only. GPIO18 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the USB bridge.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s2/esp32-s2-devkitc-1/user_guide.html)

## J1

GPIO46 is input only. GPIO18 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the USB bridge.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V power supply |  |
| 3V3 / 2 | 3.3 V power supply |  |
| RST / 3 | CHIP_PU |  |
| GPIO4 / 4 | RTC_GPIO4, TOUCH4, ADC1_CH3 |  |
| GPIO5 / 5 | RTC_GPIO5, TOUCH5, ADC1_CH4 |  |
| GPIO6 / 6 | RTC_GPIO6, TOUCH6, ADC1_CH5 |  |
| GPIO7 / 7 | RTC_GPIO7, TOUCH7, ADC1_CH6 |  |
| GPIO15 / 8 | RTC_GPIO15, U0RTS, ADC2_CH4, XTAL_32K_P |  |
| GPIO16 / 9 | RTC_GPIO16, U0CTS, ADC2_CH5, XTAL_32K_N |  |
| GPIO17 / 10 | RTC_GPIO17, U1TXD, ADC2_CH6, DAC_1 |  |
| GPIO18 / 11 | RTC_GPIO18, U1RXD, ADC2_CH7, DAC_2, CLK_OUT3, LED. Shared with RGB LED |  |
| GPIO8 / 12 | RTC_GPIO8, TOUCH8, ADC1_CH7 |  |
| GPIO3 / 13 | RTC_GPIO3, TOUCH3, ADC1_CH2 |  |
| GPIO46 / 14 | STRAP, INPUT ONLY. Sampled during reset |  |
| GPIO9 / 15 | RTC_GPIO9, TOUCH9, ADC1_CH8, FSPIHD |  |
| GPIO10 / 16 | RTC_GPIO10, TOUCH10, ADC1_CH9, FSPICS0, FSPIIO4 |  |
| GPIO11 / 17 | RTC_GPIO11, TOUCH11, ADC2_CH0, FSPID, FSPIIO5 |  |
| GPIO12 / 18 | RTC_GPIO12, TOUCH12, ADC2_CH1, FSPICLK, FSPIIO6 |  |
| GPIO13 / 19 | RTC_GPIO13, TOUCH13, ADC2_CH2, FSPIQ, FSPIIO7 |  |
| GPIO14 / 20 | RTC_GPIO14, TOUCH14, ADC2_CH3, FSPIWP, FSPIDQS |  |
| 5V / 21 | 5 V power supply |  |
| GND / 22 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee.svg) · ESP32-S2-DEVKITC-1R (4MB flash/2MB PSRAM) · J1 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## J3

GPIO46 is input only. GPIO18 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the USB bridge.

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
| GPIO39 / 9 | MTCK, CLK_OUT3 |  |
| GPIO38 / 10 | FSPIWP |  |
| GPIO37 / 11 | SPIDQS, FSPIQ |  |
| GPIO36 / 12 | SPIIO7, FSPICLK |  |
| GPIO35 / 13 | SPIIO6, FSPID |  |
| GPIO0 / 14 | RTC_GPIO0, STRAP, BOOT. Sampled during reset |  |
| GPIO45 / 15 | STRAP. Sampled during reset |  |
| GPIO34 / 16 | SPIIO5, FSPICS0 |  |
| GPIO33 / 17 | SPIIO4, FSPIHD |  |
| GPIO21 / 18 | RTC_GPIO21 |  |
| GPIO20 / 19 | RTC_GPIO20, U1CTS, ADC2_CH9, CLK_OUT1, USB_D+ |  |
| GPIO19 / 20 | RTC_GPIO19, U1RTS, ADC2_CH8, CLK_OUT2, USB_D- |  |
| GND / 21 | Ground |  |
| GND / 22 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee.svg) · ESP32-S2-DEVKITC-1R (4MB flash/2MB PSRAM) · J3 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## ESP32-S2-DEVKITC-1R (4MB flash/2MB PSRAM) · V1 · DevKitC-1 layout · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-S2-DEVKITC-1R (4MB flash/2MB PSRAM) reference preview](../../../../library/thumbs/41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee.webp)](../../../../library/media/41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee.svg)

[Open original reference](../../../../library/media/41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s2/esp32-s2-devkitc-1/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO46 is input only. GPIO18 drives RGB. GPIO19 and GPIO20 share native USB. UART0 shares the USB bridge.

Image revision: V1 · DevKitC-1 layout

SHA-256: `41ab450e12d94cb63ee9c48230783e5ad3af4600bee3b3ba5c6059eb3de947ee`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
