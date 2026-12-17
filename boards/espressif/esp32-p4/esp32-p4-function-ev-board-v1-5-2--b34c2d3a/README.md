# ESP32-P4-Function-EV-Board v1.5.2

**Espressif** · ESP32-P4

Revision: V1.5.2

Coverage: Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge. J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. C6 control pins in use.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-p4-function-ev-board)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/user_guide.html)

- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-P4-Function-EV-Board v1.5.2 · V1.5.2 schematic](https://dl.espressif.com/dl/schematics/esp32-p4-function-ev-board-schematics_v1.52.pdf) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/user_guide.html) · online

Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge. J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. C6 control pins in use.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/user_guide.html)

## J1

J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. C6 control pins in use.

Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V power supply |  |
| 5V / 2 | 5 V power supply |  |
| GPIO7 / 3 | SPI2_CS, I2C SDA |  |
| 5V / 4 | 5 V power supply |  |
| GPIO8 / 5 | U0RTS, SPI2_D, I2C SCL |  |
| GND / 6 | Ground |  |
| GPIO23 / 7 | REF_50M_CLK, ADC1_CH7 |  |
| GPIO37 / 8 | U0TXD, SPI2_IO7, STRAP. Sampled during reset |  |
| GND / 9 | Ground |  |
| GPIO38 / 10 | U0RXD, SPI2_DQS, STRAP. Sampled during reset |  |
| GPIO21 / 11 | ADC1_CH5 |  |
| GPIO22 / 12 | ADC1_CH6 |  |
| GPIO20 / 13 | ADC1_CH4 |  |
| GND / 14 | Ground |  |
| GPIO6 / 15 | SPI2_HOLD, C6 WAKE |  |
| GPIO5 / 16 | MTDO |  |
| 3V3 / 17 | 3.3 V power supply |  |
| GPIO4 / 18 | MTMS |  |
| GPIO3 / 19 | MTDI |  |
| GND / 20 | Ground |  |
| GPIO2 / 21 | MTCK |  |
| NC / 22 | Disconnected by default. GPIO1 requires resistor changes and disabling XTAL_32K. |  |
| NC / 23 | Disconnected by default. GPIO0 requires resistor changes and disabling XTAL_32K. |  |
| GPIO36 / 24 | SPI2_IO6, PHY_TXER, STRAP. Sampled during reset |  |
| GND / 25 | Ground |  |
| GPIO32 / 26 | SPI2_HOLD, RMII_CLK |  |
| NC / 27 | No connection |  |
| NC / 28 | No connection |  |
| GPIO33 / 29 | SPI2_WP, PHY_TXEN |  |
| GND / 30 | Ground |  |
| GPIO26 / 31 | LCD PWM |  |
| GPIO54 / 32 | PHY_RXER, ADC2_CH5, C6 EN |  |
| GPIO48 / 33 | SD1_DATA7, PHY_RXER |  |
| GND / 34 | Ground |  |
| GPIO53 / 35 | PHY_RXD1, ADC2_CH4, PA CTRL |  |
| GPIO46 / 36 | SD1_DATA5, PHY_RXD0 |  |
| GPIO47 / 37 | SD1_DATA6, PHY_RXD1 |  |
| GPIO27 / 38 | LCD RST |  |
| GND / 39 | Ground |  |
| NC / 40 | Disconnected by default. GPIO45 requires resistor changes and disabling SD_PWRn. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/739978af296c1c3ae1b9f5ff9e1ba646248f770b0d9cea1b3f116ed6a2e4fc23.svg) · ESP32-P4-Function-EV-Board v1.5.2 · J1 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## ESP32-P4-Function-EV-Board v1.5.2 · V1.5.2 · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-P4-Function-EV-Board v1.5.2 reference preview](../../../../library/thumbs/739978af296c1c3ae1b9f5ff9e1ba646248f770b0d9cea1b3f116ed6a2e4fc23.webp)](../../../../library/media/739978af296c1c3ae1b9f5ff9e1ba646248f770b0d9cea1b3f116ed6a2e4fc23.svg)

[Open original reference](../../../../library/media/739978af296c1c3ae1b9f5ff9e1ba646248f770b0d9cea1b3f116ed6a2e4fc23.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/739978af296c1c3ae1b9f5ff9e1ba646248f770b0d9cea1b3f116ed6a2e4fc23.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge. J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. C6 control pins in use.

Image revision: V1.5.2

SHA-256: `739978af296c1c3ae1b9f5ff9e1ba646248f770b0d9cea1b3f116ed6a2e4fc23`

## Manufacturer schematic — v1.5.2 (6 pages)

**original reference PDF** · Reviewed source · PDF

[Open original reference](../../../../library/media/7a1d12a37e21db20fe7db8092f4428b87465873feab65b3cd90bc6fe7dd6673b.pdf)

**Credit and rights:** Espressif Systems; artwork rights not established; source attribution retained. Source/manufacturer: Espressif.

[Source 1](https://dl.espressif.com/dl/schematics/esp32-p4-function-ev-board-schematics_v1.52.pdf) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/user_guide.html)

v1.5.2 only; do not substitute for v1.4 or ESP32-P4X. The v1.5.2 header removes IO24/IO25 compared with v1.4. A schematic or component-location photo is not a complete physical pinout. See the official J1 table and its NC/resistor-option notes before wiring.

Image revision: v1.5.2

SHA-256: `7a1d12a37e21db20fe7db8092f4428b87465873feab65b3cd90bc6fe7dd6673b`

## Manufacturer front component locations — v1.5.2

**board labeling image** · Reviewed source · PNG

[![ESP32-P4-Function-EV-Board v1.5.2 reference preview](../../../../library/thumbs/65933cd852bec2a97a134d3d6531163d2af7b88ea77387dd9c2140ce1db01612.webp)](../../../../library/media/65933cd852bec2a97a134d3d6531163d2af7b88ea77387dd9c2140ce1db01612.png)

[Open original reference](../../../../library/media/65933cd852bec2a97a134d3d6531163d2af7b88ea77387dd9c2140ce1db01612.png)

**Credit and rights:** Espressif Systems; artwork rights not established; source attribution retained. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/_images/esp32-p4-function-ev-board-annotated-photo-front_v1.5.2.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4-function-ev-board/user_guide.html)

v1.5.2 only; do not substitute for v1.4 or ESP32-P4X. The v1.5.2 header removes IO24/IO25 compared with v1.4. A schematic or component-location photo is not a complete physical pinout. See the official J1 table and its NC/resistor-option notes before wiring.

Image revision: v1.5.2

SHA-256: `65933cd852bec2a97a134d3d6531163d2af7b88ea77387dd9c2140ce1db01612`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
