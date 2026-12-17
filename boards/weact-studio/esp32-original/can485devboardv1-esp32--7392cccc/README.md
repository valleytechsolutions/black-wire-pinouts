# CAN485DevBoardV1 ESP32

**WeAct Studio** · ESP32 original

Revision: PCB V1.1

Coverage: Component side, USB at right. J5 is at the upper edge. Count from right to left. IN marks input-only GPIO34–39. A1.1 means ADC1 channel 1. GPIO25 also provides DAC1. GPIO5 and GPIO12 are straps. Check RAM routing before using GPIO16. V1.0 lacks this connector. Read this as a board view. Cable orientation depends on the contacts of both connectors.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-can485devboardv1-esp32)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/tree/c6d801899bf2c266b9477af1dc9a37581af66dbc)

- **connector-reference / connector**: [CAN485 V1.1 · RS485, CAN and power terminals](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/c6d801899bf2c266b9477af1dc9a37581af66dbc/Hardware/WeAct-CAN485DevBoardV1_ESP32_V1.1%20BoardShape%20%E5%A4%96%E5%BD%A2.pdf#page=3) · online

Back view, USB left. Read the RS485 and CAN blocks on the right. The VIN label in the GPIO key refers to the voltage sense circuit.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `727ab213c5d16fa98a2aede06f07c5b84d362b4855ce6cb37bfa61ec6e53f912`

- **connector-reference / connector**: [CAN485 V1.0 · RS485, CAN and power terminals](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/c6d801899bf2c266b9477af1dc9a37581af66dbc/Hardware/legacy%20version/WeAct-CAN485DevBoardV1_ESP32_V1.0%20BoardShape%20%E5%A4%96%E5%BD%A2.pdf#page=3) · online

Back view, USB right. Read the RS485 and CAN blocks on the left. The VIN label in the GPIO key refers to the voltage sense circuit.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `e0e355ae47c70e4561c429555f0ea60e33664d35acd385d9e0e9790eaad8ecaf`

- **schematic / board**: [CAN485 V1.1 schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/c6d801899bf2c266b9477af1dc9a37581af66dbc/Hardware/WeAct-CAN485DevBoardV1_ESP32_V1.1%20SchDoc.pdf) · online
- **schematic / board**: [CAN485 V1.0 schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/c6d801899bf2c266b9477af1dc9a37581af66dbc/Hardware/legacy%20version/WeAct-CAN485DevBoardV1_ESP32_V1.0%20SchDoc.pdf) · online
- **hardware-guide / board**: [WeAct CAN485 board pin definitions](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/c6d801899bf2c266b9477af1dc9a37581af66dbc/README.md) · online
- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online

Component side, USB at right. J5 is at the upper edge. Count from right to left. IN marks input-only GPIO34–39. A1.1 means ADC1 channel 1. GPIO25 also provides DAC1. GPIO5 and GPIO12 are straps. Check RAM routing before using GPIO16. V1.0 lacks this connector. Read this as a board view. Cable orientation depends on the contacts of both connectors.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/tree/c6d801899bf2c266b9477af1dc9a37581af66dbc)

## J5 · V1.1 only

V1.1 ribbon connector. V1.0 has no J5.

Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| 3V3 / 2 | 3V3 rail | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO37 / 3 | GPIO37 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO38 / 4 | GPIO38 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO39 / 5 | GPIO39 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO34 / 6 | GPIO34 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO35 / 7 | GPIO35 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO32 / 8 | GPIO32 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO33 / 9 | GPIO33 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO25 / 10 | GPIO25 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO12 / 11 | GPIO12 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO5 / 12 | GPIO5 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO23 / 13 | GPIO23 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO19 / 14 | GPIO19 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO16 / 15 | GPIO16 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| IO18 / 16 | GPIO18 | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| 5V / 17 | 5V rail | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |
| GND / 18 | Ground | Use page 2 of the V1.1 drawing, component side, USB right. Start at contact 1 on the right and read leftward. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/c6d801899bf2c266b9477af1dc9a37581af66dbc/README.md) · Pinout / FPC-18Pin-0.5mm Connector · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## CAN485DevBoardV1 ESP32 · J5 expansion contacts

**pinout image** · Cross-checked with WeAct Studio Pinout / FPC-18Pin-0.5mm Connector and manufacturer layout. Confirm hardware revision. No bench test. · SVG

[![CAN485DevBoardV1 ESP32 reference preview](../../../../library/thumbs/6b005ce75454f6fd134ff8c53523689bb0c3bf0f0dc7ad25bcd7a3d059d41b0d.webp)](../../../../library/media/6b005ce75454f6fd134ff8c53523689bb0c3bf0f0dc7ad25bcd7a3d059d41b0d.svg)

[Open original reference](../../../../library/media/6b005ce75454f6fd134ff8c53523689bb0c3bf0f0dc7ad25bcd7a3d059d41b0d.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from WeAct Studio.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6b005ce75454f6fd134ff8c53523689bb0c3bf0f0dc7ad25bcd7a3d059d41b0d.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/tree/c6d801899bf2c266b9477af1dc9a37581af66dbc) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side, USB at right. J5 is at the upper edge. Count from right to left. IN marks input-only GPIO34–39. A1.1 means ADC1 channel 1. GPIO25 also provides DAC1. GPIO5 and GPIO12 are straps. Check RAM routing before using GPIO16. V1.0 lacks this connector. Read this as a board view. Cable orientation depends on the contacts of both connectors.

Image revision: PCB V1.1

SHA-256: `6b005ce75454f6fd134ff8c53523689bb0c3bf0f0dc7ad25bcd7a3d059d41b0d`

## Board silkscreen and component labels

**board labeling image** · Reviewed source · PNG

[![CAN485DevBoardV1 ESP32 reference preview](../../../../library/thumbs/0bfdd27ee76661a349b68fd8bb7618447fed5a54eed854735e4f236b0bc10c0d.webp)](../../../../library/media/0bfdd27ee76661a349b68fd8bb7618447fed5a54eed854735e4f236b0bc10c0d.png)

[Open original reference](../../../../library/media/0bfdd27ee76661a349b68fd8bb7618447fed5a54eed854735e4f236b0bc10c0d.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/0865d397b931602d10bc740aa135b3a2c782340a/Images/1.png) · [Source 2](https://github.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/blob/0865d397b931602d10bc740aa135b3a2c782340a/Images/1.png)

Original repository file preserved with commit identifier. Board illustration/silkscreen images are explicitly distinguished from expanded pin-function diagrams.

Image revision: v1.0

SHA-256: `0bfdd27ee76661a349b68fd8bb7618447fed5a54eed854735e4f236b0bc10c0d`

## Board silkscreen and component labels

**board labeling image** · Reviewed source · PNG

[![CAN485DevBoardV1 ESP32 reference preview](../../../../library/thumbs/2f97fc6d68070f2e4187b089e658775b2419aff043e6026d2d5ebd589e856128.webp)](../../../../library/media/2f97fc6d68070f2e4187b089e658775b2419aff043e6026d2d5ebd589e856128.png)

[Open original reference](../../../../library/media/2f97fc6d68070f2e4187b089e658775b2419aff043e6026d2d5ebd589e856128.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/0865d397b931602d10bc740aa135b3a2c782340a/Images/1_new.png) · [Source 2](https://github.com/WeActStudio/WeActStudio.CAN485DevBoardV1_ESP32/blob/0865d397b931602d10bc740aa135b3a2c782340a/Images/1_new.png)

Original repository file preserved with commit identifier. Board illustration/silkscreen images are explicitly distinguished from expanded pin-function diagrams.

Image revision: v1.1

SHA-256: `2f97fc6d68070f2e4187b089e658775b2419aff043e6026d2d5ebd589e856128`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
