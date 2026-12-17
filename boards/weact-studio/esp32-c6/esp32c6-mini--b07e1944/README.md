# ESP32C6-MINI

**WeAct Studio** · ESP32-C6

Revision: ESP32C6-N4 MINI V1.0

Coverage: Component side. Antenna up, USB down. Count both rows from the antenna end. Single USB-C MINI V1.0 layout. Two ground contacts end each row. Check the board marking. GPIO12 and GPIO13 share USB. GPIO8 serves RGB. GPIO9 also serves BOOT. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32c6-mini)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32C6-MINI/tree/cf594b8412b8683d17b2666c905668f68bd1152d)

- **connector-reference / connector**: [ESP32C6-MINI · physical header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32C6-MINI/cf594b8412b8683d17b2666c905668f68bd1152d/Hardware/ESP32C6-MINI%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

One USB-C connector. In the dimensioned drawing, USB is on the left. Turn USB down to read the two rows from the antenna. The dual USB-C C6-A is a different board.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `c4bcb4903511e0877688dec54ec39c7a25b7c5388d16cb6cc55958b5c715661e`

- **schematic / board**: [ESP32C6-MINI · header schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32C6-MINI/cf594b8412b8683d17b2666c905668f68bd1152d/Hardware/ESP32_C6_MINI_Sch.pdf) · online
- **datasheet / component**: [ESP32-C6 silicon datasheet](https://documentation.espressif.com/esp32-c6_datasheet_en.pdf) · online

Component side. Antenna up, USB down. Count both rows from the antenna end. Single USB-C MINI V1.0 layout. Two ground contacts end each row. Check the board marking. GPIO12 and GPIO13 share USB. GPIO8 serves RGB. GPIO9 also serves BOOT. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32C6-MINI/tree/cf594b8412b8683d17b2666c905668f68bd1152d)

## Left header

One USB-C connector. In the dimensioned drawing, USB is on the left. Turn USB down to read the two rows from the antenna. The dual USB-C C6-A is a different board.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO0 / 1 | GPIO0 | From top. |
| IO1 / 2 | GPIO1 | From top. |
| IO2 / 3 | GPIO2 | From top. |
| IO3 / 4 | GPIO3 | From top. |
| IO4 / 5 | GPIO4 | From top. |
| IO5 / 6 | GPIO5 | From top. |
| IO6 / 7 | GPIO6 | From top. |
| IO7 / 8 | GPIO7 | From top. |
| IO8 / 9 | GPIO8 | From top. RGB. |
| IO9 / 10 | GPIO9 | From top. BOOT. |
| RST / 11 | Reset | From top. |
| 3V3 / 12 | 3V3 rail | From top. |
| 3V3 / 13 | 3V3 rail | From top. |
| GND / 14 | Ground | From top. |
| GND / 15 | Ground | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32C6-MINI/cf594b8412b8683d17b2666c905668f68bd1152d/Hardware/ESP32_C6_MINI_Sch.pdf) · Page 1 · Left header · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## Right header

One USB-C connector. In the dimensioned drawing, USB is on the left. Turn USB down to read the two rows from the antenna. The dual USB-C C6-A is a different board.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO23 / 1 | GPIO23 | From top. |
| IO22 / 2 | GPIO22 | From top. |
| IO21 / 3 | GPIO21 | From top. |
| IO20 / 4 | GPIO20 | From top. |
| IO19 / 5 | GPIO19 | From top. |
| IO18 / 6 | GPIO18 | From top. |
| RX / 7 | UART0 receive | From top. |
| TX / 8 | UART0 transmit | From top. |
| IO15 / 9 | GPIO15 | From top. |
| IO14 / 10 | GPIO14 | From top. |
| IO13 / 11 | GPIO13 | From top. USB. |
| IO12 / 12 | GPIO12 | From top. USB. |
| 5V / 13 | 5V rail | From top. |
| GND / 14 | Ground | From top. |
| GND / 15 | Ground | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32C6-MINI/cf594b8412b8683d17b2666c905668f68bd1152d/Hardware/ESP32_C6_MINI_Sch.pdf) · Page 1 · Right header · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## ESP32C6-MINI · Physical GPIO headers

**pinout image** · Cross-checked with WeAct Studio Page 1 · Left header and manufacturer layout. Confirm hardware revision. No bench test. · SVG

[![ESP32C6-MINI reference preview](../../../../library/thumbs/c74ae6d8b9b01293ee837ae1019e1b7a7c59d47d83be1624b00e9c7b680ae76c.webp)](../../../../library/media/c74ae6d8b9b01293ee837ae1019e1b7a7c59d47d83be1624b00e9c7b680ae76c.svg)

[Open original reference](../../../../library/media/c74ae6d8b9b01293ee837ae1019e1b7a7c59d47d83be1624b00e9c7b680ae76c.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from WeAct Studio.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c74ae6d8b9b01293ee837ae1019e1b7a7c59d47d83be1624b00e9c7b680ae76c.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32C6-MINI/tree/cf594b8412b8683d17b2666c905668f68bd1152d) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Antenna up, USB down. Count both rows from the antenna end. Single USB-C MINI V1.0 layout. Two ground contacts end each row. Check the board marking. GPIO12 and GPIO13 share USB. GPIO8 serves RGB. GPIO9 also serves BOOT. Alternate functions depend on configuration. Check occupied nets before driving pins.

Image revision: ESP32C6-N4 MINI V1.0

SHA-256: `c74ae6d8b9b01293ee837ae1019e1b7a7c59d47d83be1624b00e9c7b680ae76c`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
