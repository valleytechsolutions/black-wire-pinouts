# ESP32-DevKitC-VE-WROVER

**Espressif** · ESP32 original

Revision: V4 · WROVER-E

Coverage: Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO16 and GPIO17 are reserved on WROVER. Leave GPIO6–11 for flash. GPIO34–39 are input only. UART0 shares the USB bridge.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-devkitc-ve-wrover)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)

- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-DevKitC-VE-WROVER · V4 · WROVER-E schematic](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_sch.pdf) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) · online

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO16 and GPIO17 are reserved on WROVER. Leave GPIO6–11 for flash. GPIO34–39 are input only. UART0 shares the USB bridge.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)

## J2

GPIO16 and GPIO17 are reserved on WROVER. Leave GPIO6–11 for flash. GPIO34–39 are input only. UART0 shares the USB bridge.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V power supply |  |
| EN / 2 | CHIP_PU, Reset |  |
| GPIO36 / 3 | ADC1_CH0, S_VP, INPUT ONLY |  |
| GPIO39 / 4 | ADC1_CH3, S_VN, INPUT ONLY |  |
| GPIO34 / 5 | ADC1_CH6, VDET_1, INPUT ONLY |  |
| GPIO35 / 6 | ADC1_CH7, VDET_2, INPUT ONLY |  |
| GPIO32 / 7 | ADC1_CH4, TOUCH_CH9, XTAL_32K_P |  |
| GPIO33 / 8 | ADC1_CH5, TOUCH_CH8, XTAL_32K_N |  |
| GPIO25 / 9 | ADC2_CH8, DAC_1 |  |
| GPIO26 / 10 | ADC2_CH9, DAC_2 |  |
| GPIO27 / 11 | ADC2_CH7, TOUCH_CH7 |  |
| GPIO14 / 12 | ADC2_CH6, TOUCH_CH6, MTMS |  |
| GPIO12 / 13 | ADC2_CH5, TOUCH_CH5, MTDI, STRAP. Sampled during reset |  |
| GND / 14 | Ground |  |
| GPIO13 / 15 | ADC2_CH4, TOUCH_CH4, MTCK |  |
| GPIO9 / 16 | D2 / flash bus. Do not connect. |  |
| GPIO10 / 17 | D3 / flash bus. Do not connect. |  |
| GPIO11 / 18 | CMD / flash bus. Do not connect. |  |
| 5V / 19 | 5 V power supply |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc.svg) · ESP32-DevKitC-VE-WROVER · J2 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## J3

GPIO16 and GPIO17 are reserved on WROVER. Leave GPIO6–11 for flash. GPIO34–39 are input only. UART0 shares the USB bridge.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| GPIO23 / 2 | Digital I/O |  |
| GPIO22 / 3 | Digital I/O |  |
| GPIO1 / 4 | U0TXD |  |
| GPIO3 / 5 | U0RXD |  |
| GPIO21 / 6 | Digital I/O |  |
| GND / 7 | Ground |  |
| GPIO19 / 8 | Digital I/O |  |
| GPIO18 / 9 | Digital I/O |  |
| GPIO5 / 10 | STRAP. Sampled during reset |  |
| RESERVED / 11 | Reserved on ESP32-WROVER. Do not connect. |  |
| RESERVED / 12 | Reserved on ESP32-WROVER. Do not connect. |  |
| GPIO4 / 13 | ADC2_CH0, TOUCH_CH0 |  |
| GPIO0 / 14 | ADC2_CH1, TOUCH_CH1, STRAP, BOOT. Sampled during reset |  |
| GPIO2 / 15 | ADC2_CH2, TOUCH_CH2, STRAP. Sampled during reset |  |
| GPIO15 / 16 | ADC2_CH3, TOUCH_CH3, MTDO, STRAP. Sampled during reset |  |
| GPIO8 / 17 | D1 / flash bus. Do not connect. |  |
| GPIO7 / 18 | D0 / flash bus. Do not connect. |  |
| GPIO6 / 19 | CLK / flash bus. Do not connect. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc.svg) · ESP32-DevKitC-VE-WROVER · J3 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## ESP32-DevKitC-VE-WROVER · V4 · WROVER-E · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-DevKitC-VE-WROVER reference preview](../../../../library/thumbs/1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc.webp)](../../../../library/media/1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc.svg)

[Open original reference](../../../../library/media/1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO16 and GPIO17 are reserved on WROVER. Leave GPIO6–11 for flash. GPIO34–39 are input only. UART0 shares the USB bridge.

Image revision: V4 · WROVER-E

SHA-256: `1bd49bd8c78762cf1093af0bd63068855f1a4e61767796247af8e562ecc758dc`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
