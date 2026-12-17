# ESP32-P4X-Function-EV-Board

**Espressif** · ESP32-P4

Revision: V1.6

Coverage: Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge. J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. Check C6 wiring before use.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-p4x-function-ev)

Architecture: **RISC-V**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html)

- **hardware-guide / board**: [ESP32-P4X-Function-EV-Board hardware guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html) · online
- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online

Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge. J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. Check C6 wiring before use.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer hardware documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html)

## J1

J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. Check C6 wiring before use.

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
| GPIO6 / 15 | SPI2_HOLD, CHECK C6 |  |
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
| GPIO54 / 32 | PHY_RXER, ADC2_CH5, CHECK C6 |  |
| GPIO48 / 33 | SD1_DATA7, PHY_RXER |  |
| GND / 34 | Ground |  |
| GPIO53 / 35 | PHY_RXD1, ADC2_CH4, PA CTRL |  |
| GPIO46 / 36 | SD1_DATA5, PHY_RXD0 |  |
| GPIO47 / 37 | SD1_DATA6, PHY_RXD1 |  |
| GPIO27 / 38 | LCD RST |  |
| GND / 39 | Ground |  |
| NC / 40 | Disconnected by default. GPIO45 requires resistor changes and disabling SD_PWRn. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c0bbcd1e0f3e6aa37ce1a4bb27997e6eef163650972bbcfa8b78f0120d8672d9.svg) · ESP32-P4X-Function-EV-Board · J1 · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test.

## J1

Manufacturer signal table. This is not a spatial board pinout.

Use the manufacturer connector drawing to establish pin 1 and viewing side; table order alone is not orientation.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / Pin 1 | P; 3.3 V power supply | Match hardware revision and connector orientation before wiring. |
| 5V / Pin 2 | P; 5 V power supply | Match hardware revision and connector orientation before wiring. |
| 7 / Pin 3 | I/O/T; GPIO7 | Match hardware revision and connector orientation before wiring. |
| 5V / Pin 4 | P; 5 V power supply | Match hardware revision and connector orientation before wiring. |
| 8 / Pin 5 | I/O/T; GPIO8 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 6 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 23 / Pin 7 | I/O/T; GPIO23 | Match hardware revision and connector orientation before wiring. |
| 37 / Pin 8 | I/O/T; U0TXD, GPIO37 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 9 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 38 / Pin 10 | I/O/T; U0RXD, GPIO38 | Match hardware revision and connector orientation before wiring. |
| 21 / Pin 11 | I/O/T; GPIO21 | Match hardware revision and connector orientation before wiring. |
| 22 / Pin 12 | I/O/T; GPIO22 | Match hardware revision and connector orientation before wiring. |
| 20 / Pin 13 | I/O/T; GPIO20 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 14 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 6 / Pin 15 | I/O/T; GPIO6 | Match hardware revision and connector orientation before wiring. |
| 5 / Pin 16 | I/O/T; GPIO5 | Match hardware revision and connector orientation before wiring. |
| 3V3 / Pin 17 | P; 3.3 V power supply | Match hardware revision and connector orientation before wiring. |
| 4 / Pin 18 | I/O/T; GPIO4 | Match hardware revision and connector orientation before wiring. |
| 3 / Pin 19 | I/O/T; GPIO3 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 20 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 2 / Pin 21 | I/O/T; GPIO2 | Match hardware revision and connector orientation before wiring. |
| NC(1) / Pin 22 | I/O/T; GPIO1 [3] | Match hardware revision and connector orientation before wiring. |
| NC(0) / Pin 23 | I/O/T; GPIO0 [3] | Match hardware revision and connector orientation before wiring. |
| 36 / Pin 24 | I/O/T; GPIO36 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 25 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 32 / Pin 26 | I/O/T; GPIO32 | Match hardware revision and connector orientation before wiring. |
| NC / Pin 27 | –; No connection | Match hardware revision and connector orientation before wiring. |
| NC / Pin 28 | –; No connection | Match hardware revision and connector orientation before wiring. |
| 33 / Pin 29 | I/O/T; GPIO33 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 30 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 26 / Pin 31 | I/O/T; GPIO26 | Match hardware revision and connector orientation before wiring. |
| 54 / Pin 32 | I/O/T; GPIO54 | Match hardware revision and connector orientation before wiring. |
| 48 / Pin 33 | I/O/T; GPIO48 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 34 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| 53 / Pin 35 | I/O/T; GPIO53 | Match hardware revision and connector orientation before wiring. |
| 46 / Pin 36 | I/O/T; GPIO46 | Match hardware revision and connector orientation before wiring. |
| 47 / Pin 37 | I/O/T; GPIO47 | Match hardware revision and connector orientation before wiring. |
| 27 / Pin 38 | I/O/T; GPIO27 | Match hardware revision and connector orientation before wiring. |
| GND / Pin 39 | GND; Ground | Match hardware revision and connector orientation before wiring. |
| NC(45) / Pin 40 | I/O/T; GPIO45 [4] | Match hardware revision and connector orientation before wiring. |

[Source evidence](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html) · J1, HTML table 5 · Review status unrecorded. Verify against the source before wiring.

## ESP32-P4X-Function-EV-Board · V1.6 · header positions

**pinout image** · Checked against the Espressif Header Block tables, physical layout and chip restrictions. Confirm the PCB and module markings. No bench test. · SVG

[![ESP32-P4X-Function-EV-Board reference preview](../../../../library/thumbs/c0bbcd1e0f3e6aa37ce1a4bb27997e6eef163650972bbcfa8b78f0120d8672d9.webp)](../../../../library/media/c0bbcd1e0f3e6aa37ce1a4bb27997e6eef163650972bbcfa8b78f0120d8672d9.svg)

[Open original reference](../../../../library/media/c0bbcd1e0f3e6aa37ce1a4bb27997e6eef163650972bbcfa8b78f0120d8672d9.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware facts credited to Espressif.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c0bbcd1e0f3e6aa37ce1a4bb27997e6eef163650972bbcfa8b78f0120d8672d9.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Rotate USB ports to the left. Pin 1 is top left. Even contacts run along the outer edge. J1 only. Pins 22, 23 and 40 ship open. Shared I²C and audio PA. LCD labels assume the 7-inch kit. Check C6 wiring before use.

Image revision: V1.6

SHA-256: `c0bbcd1e0f3e6aa37ce1a4bb27997e6eef163650972bbcfa8b78f0120d8672d9`

## esp32-p4x-function-ev-board-annotated-photo-front v1.6

**board labeling image** · Reviewed source · PNG

[![ESP32-P4X-Function-EV-Board reference preview](../../../../library/thumbs/3b3618994d46d46adfe1d6fd5df41587c264b17d8c70109fa519d4a35fdc2dbe.webp)](../../../../library/media/3b3618994d46d46adfe1d6fd5df41587c264b17d8c70109fa519d4a35fdc2dbe.png)

[Open original reference](../../../../library/media/3b3618994d46d46adfe1d6fd5df41587c264b17d8c70109fa519d4a35fdc2dbe.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/_images/esp32-p4x-function-ev-board-annotated-photo-front_v1.6.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html)

Component and connector locations. Header pin function tables are separate; this image is not classified as a complete physical pinout.

Image revision: V1.6; back illustration reused from V1.5.2

SHA-256: `3b3618994d46d46adfe1d6fd5df41587c264b17d8c70109fa519d4a35fdc2dbe`

## esp32-p4-function-ev-board-annotated-photo-back v1.5.2

**board labeling image** · Reviewed source · PNG

[![ESP32-P4X-Function-EV-Board reference preview](../../../../library/thumbs/dda183b1f5bd32ea3ebecaad3f217f3da2b7ce6365aa75ee4c3f31704b22b34b.webp)](../../../../library/media/dda183b1f5bd32ea3ebecaad3f217f3da2b7ce6365aa75ee4c3f31704b22b34b.png)

[Open original reference](../../../../library/media/dda183b1f5bd32ea3ebecaad3f217f3da2b7ce6365aa75ee4c3f31704b22b34b.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/_images/esp32-p4-function-ev-board-annotated-photo-back_v1.5.2.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-function-ev-board/user_guide.html)

Component and connector locations. Header pin function tables are separate; this image is not classified as a complete physical pinout.

Image revision: V1.5.2 back illustration reused by the V1.6 guide

SHA-256: `dda183b1f5bd32ea3ebecaad3f217f3da2b7ce6365aa75ee4c3f31704b22b34b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
