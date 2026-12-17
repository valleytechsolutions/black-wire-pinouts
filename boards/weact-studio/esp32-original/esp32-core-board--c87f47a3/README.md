# ESP32 Core Board

**WeAct Studio** · ESP32 original

Revision: PCB V1.1

Coverage: Component side. Antenna up, USB down. Read each bank in pairs, left to right, then down. P1 and P2 each have two columns. IN marks input-only GPIO34–39. VB is the battery net. GPIO16 and GPIO17 may serve PSRAM. Check the fitted device. GPIO0, 2, 5, 12 and 15 are straps. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32-core-board)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32CoreBoard/tree/823ee8f58643343854460c12e5730fa75b4ae17f)

- **connector-reference / connector**: [ESP32 Core V1.1 · P1 and P2 bank layout](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/823ee8f58643343854460c12e5730fa75b4ae17f/Hardware/WeAct-ESP32CoreBoard_V11%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

USB down. Use page 1 for the component layout. The reverse side on page 3 has mirrored banks. P1 is on the left on the component side. VB denotes the VBAT net.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `c31b310e05f38c2001b9c8f80f57f5fd74736a3b03aee8b90d7cf0855bb2b8a0`

- **connector-reference / connector**: [ESP32 Core V1.0 · P1 and P2 bank layout](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/823ee8f58643343854460c12e5730fa75b4ae17f/Hardware/WeAct-ESP32CoreBoard_V10%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

USB down. Use page 1 for the component layout. The reverse side on page 3 has mirrored banks. P1 is on the left on the component side. VB denotes the VBAT net.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `3fe4fe2dbb88bdd313c83a17225aaf85bafc8e2409eef8db81074428c189d498`

- **schematic / board**: [ESP32 Core V1.1 · P1 and P2 schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/823ee8f58643343854460c12e5730fa75b4ae17f/Hardware/WeAct-ESP32CoreBoard_V11_SchDoc.pdf) · online
- **schematic / board**: [ESP32 Core V1.0 · P1 and P2 schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/823ee8f58643343854460c12e5730fa75b4ae17f/Hardware/WeAct-ESP32CoreBoard_V10_SchDoc.pdf) · online
- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online

Component side. Antenna up, USB down. Read each bank in pairs, left to right, then down. P1 and P2 each have two columns. IN marks input-only GPIO34–39. VB is the battery net. GPIO16 and GPIO17 may serve PSRAM. Check the fitted device. GPIO0, 2, 5, 12 and 15 are straps. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32CoreBoard/tree/823ee8f58643343854460c12e5730fa75b4ae17f)

## P1 · left

USB down. Use page 1 for the component layout. The reverse side on page 3 has mirrored banks. P1 is on the left on the component side. VB denotes the VBAT net.

Component side with USB down. Read each pair from left to right, then down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO36 / 1 | GPIO36 | Left column. |
| IO37 / 2 | GPIO37 | Right column. |
| IO38 / 3 | GPIO38 | Left column. |
| IO39 / 4 | GPIO39 | Right column. |
| EN / 5 | Enable / reset | Left column. |
| IO34 / 6 | GPIO34 | Right column. |
| IO35 / 7 | GPIO35 | Left column. |
| IO32 / 8 | GPIO32 | Right column. |
| IO33 / 9 | GPIO33 | Left column. |
| IO25 / 10 | GPIO25 | Right column. |
| IO26 / 11 | GPIO26 | Left column. |
| IO27 / 12 | GPIO27 | Right column. |
| IO14 / 13 | GPIO14 | Left column. |
| IO12 / 14 | GPIO12 | Right column. |
| IO13 / 15 | GPIO13 | Left column. |
| IO15 / 16 | GPIO15 | Right column. |
| IO2 / 17 | GPIO2 | Left column. |
| IO0 / 18 | GPIO0 | Right column. |
| GND / 19 | Ground | Left column. |
| GND / 20 | Ground | Right column. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/823ee8f58643343854460c12e5730fa75b4ae17f/Hardware/WeAct-ESP32CoreBoard_V11_SchDoc.pdf) · Page 1 · P1 and P2 · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## P2 · right

USB down. Use page 1 for the component layout. The reverse side on page 3 has mirrored banks. P1 is on the left on the component side. VB denotes the VBAT net.

Component side with USB down. Read each pair from left to right, then down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO21 / 1 | GPIO21 | Left column. |
| TX0 / 2 | UART0 transmit | Right column. |
| RX0 / 3 | UART0 receive | Left column. |
| IO22 / 4 | GPIO22 | Right column. |
| IO19 / 5 | GPIO19 | Left column. |
| IO23 / 6 | GPIO23 | Right column. |
| IO18 / 7 | GPIO18 | Left column. |
| IO5 / 8 | GPIO5 | Right column. |
| IO17 / 9 | GPIO17 | Left column. |
| IO16 / 10 | GPIO16 | Right column. |
| IO4 / 11 | GPIO4 | Left column. |
| GND / 12 | Ground | Right column. |
| 3V3 / 13 | 3V3 rail | Left column. |
| 3V3 / 14 | 3V3 rail | Right column. |
| 5V / 15 | 5V rail | Left column. |
| 5V / 16 | 5V rail | Right column. |
| VB / 17 | VBAT net | Left column. |
| VB / 18 | VBAT net | Right column. |
| GND / 19 | Ground | Left column. |
| GND / 20 | Ground | Right column. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/823ee8f58643343854460c12e5730fa75b4ae17f/Hardware/WeAct-ESP32CoreBoard_V11_SchDoc.pdf) · Page 1 · P1 and P2 · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## ESP32 Core Board · Physical GPIO headers

**pinout image** · Cross-checked with WeAct Studio Page 1 · P1 and P2 and manufacturer layout. Confirm hardware revision. No bench test. · SVG

[![ESP32 Core Board reference preview](../../../../library/thumbs/b7d084f468b6558dfacc0984d0005912b8fb87f00985bc590b94da2dd29bf7a0.webp)](../../../../library/media/b7d084f468b6558dfacc0984d0005912b8fb87f00985bc590b94da2dd29bf7a0.svg)

[Open original reference](../../../../library/media/b7d084f468b6558dfacc0984d0005912b8fb87f00985bc590b94da2dd29bf7a0.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from WeAct Studio.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b7d084f468b6558dfacc0984d0005912b8fb87f00985bc590b94da2dd29bf7a0.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32CoreBoard/tree/823ee8f58643343854460c12e5730fa75b4ae17f) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Antenna up, USB down. Read each bank in pairs, left to right, then down. P1 and P2 each have two columns. IN marks input-only GPIO34–39. VB is the battery net. GPIO16 and GPIO17 may serve PSRAM. Check the fitted device. GPIO0, 2, 5, 12 and 15 are straps. Alternate functions depend on configuration. Check occupied nets before driving pins.

Image revision: PCB V1.1

SHA-256: `b7d084f468b6558dfacc0984d0005912b8fb87f00985bc590b94da2dd29bf7a0`

## Board silkscreen and component labels

**board labeling image** · Reviewed source · PNG

[![ESP32 Core Board reference preview](../../../../library/thumbs/ca48a5c134353e2ccfa988d84a109f0cdad3311c8c3306a768c47d924cf211c8.webp)](../../../../library/media/ca48a5c134353e2ccfa988d84a109f0cdad3311c8c3306a768c47d924cf211c8.png)

[Open original reference](../../../../library/media/ca48a5c134353e2ccfa988d84a109f0cdad3311c8c3306a768c47d924cf211c8.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32CoreBoard/a54db68d20f82cfb2c5e300be60e723732bcaf1f/Images/1.png) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32CoreBoard/blob/a54db68d20f82cfb2c5e300be60e723732bcaf1f/Images/1.png)

Original repository file preserved with commit identifier. Board illustration/silkscreen images are explicitly distinguished from expanded pin-function diagrams.

Image revision: Not identified

SHA-256: `ca48a5c134353e2ccfa988d84a109f0cdad3311c8c3306a768c47d924cf211c8`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
