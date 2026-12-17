# ESP32S3-B

**WeAct Studio** · ESP32-S3

Revision: ESP32S3-B · PCB revision unspecified

Coverage: Component side. Antenna up, USB down. Count both rows from the antenna end. B layout with ESP32-S3-R8. Leave GPIO35, 36 and 37 to octal PSRAM. GPIO48 serves RGB. GPIO19 and GPIO20 overlap USB. GPIO39–42 overlap JTAG. GPIO0 also serves BOOT. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32s3-b)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32S3-AorB/tree/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e)

- **connector-reference / connector**: [ESP32S3-B · physical header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-AorB/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e/ESP32S3-B/Hardware/ESP32S3-B%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

B layout with ESP32-S3-R8. Treat IO35 through IO37 as reserved for octal PSRAM. Turn USB down. Count both rows from the antenna. The labels show physical nets. Check the fitted memory configuration before using IO35 through IO37.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `6015b6b34a8207da483c3b0cc72c3d408a236c8adfb68dce5523757f13aa229c`

- **schematic / board**: [ESP32S3-B · header schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-AorB/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e/ESP32S3-B/Hardware/ESP32_S3_B_Sch%20.pdf) · online
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online

Component side. Antenna up, USB down. Count both rows from the antenna end. B layout with ESP32-S3-R8. Leave GPIO35, 36 and 37 to octal PSRAM. GPIO48 serves RGB. GPIO19 and GPIO20 overlap USB. GPIO39–42 overlap JTAG. GPIO0 also serves BOOT. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32S3-AorB/tree/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e)

## Left header

B layout with ESP32-S3-R8. Treat IO35 through IO37 as reserved for octal PSRAM. Turn USB down. Count both rows from the antenna. The labels show physical nets. Check the fitted memory configuration before using IO35 through IO37.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3V3 rail | From top. |
| 3V3 / 2 | 3V3 rail | From top. |
| RST / 3 | Reset | From top. |
| IO4 / 4 | GPIO4 | From top. |
| IO5 / 5 | GPIO5 | From top. |
| IO6 / 6 | GPIO6 | From top. |
| IO7 / 7 | GPIO7 | From top. |
| IO15 / 8 | GPIO15 | From top. |
| IO16 / 9 | GPIO16 | From top. |
| IO17 / 10 | GPIO17 | From top. |
| IO18 / 11 | GPIO18 | From top. |
| IO8 / 12 | GPIO8 | From top. |
| IO3 / 13 | GPIO3 | From top. |
| IO46 / 14 | GPIO46 | From top. |
| IO9 / 15 | GPIO9 | From top. |
| IO10 / 16 | GPIO10 | From top. |
| IO11 / 17 | GPIO11 | From top. |
| IO12 / 18 | GPIO12 | From top. |
| IO13 / 19 | GPIO13 | From top. |
| IO14 / 20 | GPIO14 | From top. |
| 5V / 21 | 5V rail | From top. |
| GND / 22 | Ground | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-AorB/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e/ESP32S3-B/Hardware/ESP32_S3_B_Sch%20.pdf) · Page 1 · Left header · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## Right header

B layout with ESP32-S3-R8. Treat IO35 through IO37 as reserved for octal PSRAM. Turn USB down. Count both rows from the antenna. The labels show physical nets. Check the fitted memory configuration before using IO35 through IO37.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground | From top. |
| TX / 2 | UART0 transmit | From top. |
| RX / 3 | UART0 receive | From top. |
| IO1 / 4 | GPIO1 | From top. |
| IO2 / 5 | GPIO2 | From top. |
| IO42 / 6 | GPIO42 | From top. |
| IO41 / 7 | GPIO41 | From top. |
| IO40 / 8 | GPIO40 | From top. |
| IO39 / 9 | GPIO39 | From top. |
| IO38 / 10 | GPIO38 | From top. |
| IO37 / 11 | GPIO37 | From top. Check memory. Reserved with octal PSRAM. |
| IO36 / 12 | GPIO36 | From top. Check memory. Reserved with octal PSRAM. |
| IO35 / 13 | GPIO35 | From top. Check memory. Reserved with octal PSRAM. |
| IO0 / 14 | GPIO0 | From top. |
| IO45 / 15 | GPIO45 | From top. |
| IO48 / 16 | GPIO48 | From top. |
| IO47 / 17 | GPIO47 | From top. |
| IO21 / 18 | GPIO21 | From top. |
| IO20 / 19 | GPIO20 | From top. |
| IO19 / 20 | GPIO19 | From top. |
| GND / 21 | Ground | From top. |
| GND / 22 | Ground | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-AorB/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e/ESP32S3-B/Hardware/ESP32_S3_B_Sch%20.pdf) · Page 1 · Right header · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## ESP32S3-B · Physical GPIO headers

**pinout image** · Cross-checked with WeAct Studio Page 1 · Left header and manufacturer layout. Confirm hardware revision. No bench test. · SVG

[![ESP32S3-B reference preview](../../../../library/thumbs/511189d59382c8310a638051b17c46179d277018013d94b768ab2a46c58c9c90.webp)](../../../../library/media/511189d59382c8310a638051b17c46179d277018013d94b768ab2a46c58c9c90.svg)

[Open original reference](../../../../library/media/511189d59382c8310a638051b17c46179d277018013d94b768ab2a46c58c9c90.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from WeAct Studio.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/511189d59382c8310a638051b17c46179d277018013d94b768ab2a46c58c9c90.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32S3-AorB/tree/c53183ea4aa96c6b7abf2b1dc153bafa22d2b96e) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Antenna up, USB down. Count both rows from the antenna end. B layout with ESP32-S3-R8. Leave GPIO35, 36 and 37 to octal PSRAM. GPIO48 serves RGB. GPIO19 and GPIO20 overlap USB. GPIO39–42 overlap JTAG. GPIO0 also serves BOOT. Alternate functions depend on configuration. Check occupied nets before driving pins.

Image revision: ESP32S3-B · PCB revision unspecified

SHA-256: `511189d59382c8310a638051b17c46179d277018013d94b768ab2a46c58c9c90`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
