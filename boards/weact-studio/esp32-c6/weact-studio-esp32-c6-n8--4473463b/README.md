# WeAct Studio ESP32-C6 N8

**WeAct Studio** · ESP32-C6

Revision: ESP32-C6-A · WROOM-1 N8 · PCB revision unspecified

Coverage: Component side. Antenna up, USB down. Count both rows from the antenna end. Dual USB-C C6-A layout. Match the WROOM-1 N4 or N8 module and the H1/H2 footprint. GPIO12 and GPIO13 are shared with USB. GPIO8 serves RGB and is sampled at reset. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32-c6-n8)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32-C6-A/tree/c5fdb9092771c6d20135280bc555906f2ae8a944)

- **connector-reference / connector**: [WeAct Studio ESP32-C6 N8 · physical header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C6-A/c5fdb9092771c6d20135280bc555906f2ae8a944/Hardware/ESP32C6-A%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

Antenna up and both USB-C ports down. The WeAct ESP32-C6-A schematic specifies both WROOM-1-N4 and WROOM-1-N8 at U5. Use only on that dual USB-C layout.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `32c01b8ea4e6a8881d4f040eebaf058f29cdcf5a1921adcd519ab40a49c1462d`

- **schematic / board**: [WeAct Studio ESP32-C6 N8 · header schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C6-A/c5fdb9092771c6d20135280bc555906f2ae8a944/Hardware/ESP32_C6_A_Sch.pdf) · online
- **design-files / board**: [CircuitPython N8 board pin definitions](https://raw.githubusercontent.com/adafruit/circuitpython/main/ports/espressif/boards/weact_esp32c6_n8/pins.c) · online
- **datasheet / component**: [ESP32-C6 silicon datasheet](https://documentation.espressif.com/esp32-c6_datasheet_en.pdf) · online

Component side. Antenna up, USB down. Count both rows from the antenna end. Dual USB-C C6-A layout. Match the WROOM-1 N4 or N8 module and the H1/H2 footprint. GPIO12 and GPIO13 are shared with USB. GPIO8 serves RGB and is sampled at reset. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32-C6-A/tree/c5fdb9092771c6d20135280bc555906f2ae8a944)

## H1 · left

Antenna up and both USB-C ports down. The WeAct ESP32-C6-A schematic specifies both WROOM-1-N4 and WROOM-1-N8 at U5. Use only on that dual USB-C layout.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3V3 rail | From top. |
| RST / 2 | Reset | From top. |
| IO4 / 3 | GPIO4 | From top. |
| IO5 / 4 | GPIO5 | From top. |
| IO6 / 5 | GPIO6 | From top. |
| IO7 / 6 | GPIO7 | From top. |
| IO0 / 7 | GPIO0 | From top. |
| IO1 / 8 | GPIO1 | From top. |
| IO8 / 9 | GPIO8 | From top. Shared with RGB. |
| IO10 / 10 | GPIO10 | From top. |
| IO11 / 11 | GPIO11 | From top. |
| IO2 / 12 | GPIO2 | From top. |
| IO3 / 13 | GPIO3 | From top. |
| 5V / 14 | 5V rail | From top. |
| G / 15 | Ground | From top. |
| NC / 16 | Unconnected | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C6-A/c5fdb9092771c6d20135280bc555906f2ae8a944/Hardware/ESP32_C6_A_Sch.pdf) · Page 1 · H1 · left · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## H2 · right

Antenna up and both USB-C ports down. The WeAct ESP32-C6-A schematic specifies both WROOM-1-N4 and WROOM-1-N8 at U5. Use only on that dual USB-C layout.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G / 1 | Ground | From top. |
| TX / 2 | UART0 transmit | From top. |
| RX / 3 | UART0 receive | From top. |
| IO15 / 4 | GPIO15 | From top. |
| IO23 / 5 | GPIO23 | From top. |
| IO22 / 6 | GPIO22 | From top. |
| IO21 / 7 | GPIO21 | From top. |
| IO20 / 8 | GPIO20 | From top. |
| IO19 / 9 | GPIO19 | From top. |
| IO18 / 10 | GPIO18 | From top. |
| IO9 / 11 | GPIO9 | From top. BOOT. |
| G / 12 | Ground | From top. |
| IO13 / 13 | GPIO13 | From top. USB. |
| IO12 / 14 | GPIO12 | From top. USB. |
| G / 15 | Ground | From top. |
| NC / 16 | Unconnected | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C6-A/c5fdb9092771c6d20135280bc555906f2ae8a944/Hardware/ESP32_C6_A_Sch.pdf) · Page 1 · H2 · right · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## WeAct Studio ESP32-C6 N8 · Physical GPIO headers

**pinout image** · Cross-checked with WeAct Studio Page 1 · H1 · left and manufacturer layout. Confirm hardware revision. No bench test. · SVG

[![WeAct Studio ESP32-C6 N8 reference preview](../../../../library/thumbs/b7b44bc56d6b5297407dac7d8ff0ed80d9b17caecb087a84b23d57f6ebed3f05.webp)](../../../../library/media/b7b44bc56d6b5297407dac7d8ff0ed80d9b17caecb087a84b23d57f6ebed3f05.svg)

[Open original reference](../../../../library/media/b7b44bc56d6b5297407dac7d8ff0ed80d9b17caecb087a84b23d57f6ebed3f05.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from WeAct Studio.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b7b44bc56d6b5297407dac7d8ff0ed80d9b17caecb087a84b23d57f6ebed3f05.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32-C6-A/tree/c5fdb9092771c6d20135280bc555906f2ae8a944) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Antenna up, USB down. Count both rows from the antenna end. Dual USB-C C6-A layout. Match the WROOM-1 N4 or N8 module and the H1/H2 footprint. GPIO12 and GPIO13 are shared with USB. GPIO8 serves RGB and is sampled at reset. Alternate functions depend on configuration. Check occupied nets before driving pins.

Image revision: ESP32-C6-A · WROOM-1 N8 · PCB revision unspecified

SHA-256: `b7b44bc56d6b5297407dac7d8ff0ed80d9b17caecb087a84b23d57f6ebed3f05`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
