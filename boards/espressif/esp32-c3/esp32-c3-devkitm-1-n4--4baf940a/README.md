# ESP32-C3-DevKitM-1-N4

**Espressif** · ESP32-C3

Revision: V1 · MINI-1

Coverage: Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO8 drives RGB. GPIO9 shares BOOT. UART0 shares the USB bridge. Avoid ADC2 on GPIO5 due to the ESP32-C3 erratum.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-c3-devkitm-1-n4)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html)

- **datasheet / component**: [ESP32-C3 silicon datasheet](https://documentation.espressif.com/esp32-c3_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-C3-DevKitM-1-N4 · V1 · MINI-1 schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-C3-DEVKITM-1_V1_20200915A.pdf) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html) · online

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO8 drives RGB. GPIO9 shares BOOT. UART0 shares the USB bridge. Avoid ADC2 on GPIO5 due to the ESP32-C3 erratum.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html)

## J1

GPIO8 drives RGB. GPIO9 shares BOOT. UART0 shares the USB bridge. Avoid ADC2 on GPIO5 due to the ESP32-C3 erratum.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| 3V3 / 2 | 3.3 V power supply |  |
| 3V3 / 3 | 3.3 V power supply |  |
| GPIO2 / 4 | ADC1_CH2, FSPIQ, STRAP. Sampled during reset |  |
| GPIO3 / 5 | ADC1_CH3 |  |
| GND / 6 | Ground |  |
| RST / 7 | CHIP_PU |  |
| GND / 8 | Ground |  |
| GPIO0 / 9 | ADC1_CH0, XTAL_32K_P |  |
| GPIO1 / 10 | ADC1_CH1, XTAL_32K_N |  |
| GPIO10 / 11 | FSPICS0 |  |
| GND / 12 | Ground |  |
| 5V / 13 | 5 V power supply |  |
| 5V / 14 | 5 V power supply |  |
| GND / 15 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae.svg) · ESP32-C3-DevKitM-1-N4 · J1 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## J3

GPIO8 drives RGB. GPIO9 shares BOOT. UART0 shares the USB bridge. Avoid ADC2 on GPIO5 due to the ESP32-C3 erratum.

Component side. USB at bottom. Both headers start at the antenna end and count down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| GPIO21 / 2 | U0TXD |  |
| GPIO20 / 3 | U0RXD |  |
| GND / 4 | Ground |  |
| GPIO9 / 5 | STRAP, BOOT. Sampled during reset |  |
| GPIO8 / 6 | STRAP, LED. Sampled during reset. Shared with RGB LED |  |
| GND / 7 | Ground |  |
| GPIO7 / 8 | FSPID, MTDO |  |
| GPIO6 / 9 | FSPICLK, MTCK |  |
| GPIO5 / 10 | FSPIWP, MTDI, ADC2 LIMIT. ADC2 unsupported for normal use |  |
| GPIO4 / 11 | ADC1_CH4, FSPIHD, MTMS |  |
| GND / 12 | Ground |  |
| GPIO18 / 13 | USB_D- |  |
| GPIO19 / 14 | USB_D+ |  |
| GND / 15 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae.svg) · ESP32-C3-DevKitM-1-N4 · J3 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## ESP32-C3-DevKitM-1-N4 · V1 · MINI-1 · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-C3-DevKitM-1-N4 reference preview](../../../../library/thumbs/c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae.webp)](../../../../library/media/c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae.svg)

[Open original reference](../../../../library/media/c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. USB at bottom. Both headers start at the antenna end and count down. GPIO8 drives RGB. GPIO9 shares BOOT. UART0 shares the USB bridge. Avoid ADC2 on GPIO5 due to the ESP32-C3 erratum.

Image revision: V1 · MINI-1

SHA-256: `c4c038cedc694e28d2de5d66e1a5d01cce128bff8bcd090358415aa7c9ad72ae`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
