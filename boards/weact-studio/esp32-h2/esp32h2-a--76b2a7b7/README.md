# ESP32H2-A

**WeAct Studio** · ESP32-H2

Revision: ESP32H2-A · PCB revision unspecified

Coverage: Antenna right in the drawing. Turn both USB-C ports down to read H1 left and H2 right. Treat H1 contacts 7 and 8 as conditional. Check module population and the R15 and R16 links before using IO13 or IO14.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32h2-a)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32H2-A/tree/c53418dd9ca43a7e8243c68474f27160b4a60666)

- **connector-reference / connector**: [ESP32H2-A · physical header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32H2-A/c53418dd9ca43a7e8243c68474f27160b4a60666/Hardware/ESP32_H2_A_Sch%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

Antenna right in the drawing. Turn both USB-C ports down to read H1 left and H2 right. Treat H1 contacts 7 and 8 as conditional. Check module population and the R15 and R16 links before using IO13 or IO14.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `59abc2e7db7f3cb29f9cf666dfca81667cc9fccd173c38723e5cf1b1218237b5`

- **schematic / board**: [ESP32H2-A · header schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32H2-A/c53418dd9ca43a7e8243c68474f27160b4a60666/Hardware/ESP32_H2_A_Sch.pdf) · online
- **datasheet / component**: [ESP32-H2 silicon datasheet](https://documentation.espressif.com/esp32-h2_datasheet_en.pdf) · online

Antenna right in the drawing. Turn both USB-C ports down to read H1 left and H2 right. Treat H1 contacts 7 and 8 as conditional. Check module population and the R15 and R16 links before using IO13 or IO14.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32H2-A/tree/c53418dd9ca43a7e8243c68474f27160b4a60666)

## H1 · left

Antenna right in the drawing. Turn both USB-C ports down to read H1 left and H2 right. Treat H1 contacts 7 and 8 as conditional. Check module population and the R15 and R16 links before using IO13 or IO14.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3V3 rail | From top. |
| RST / 2 | Reset | From top. |
| IO0 / 3 | GPIO0 | From top. |
| IO1 / 4 | GPIO1 | From top. |
| IO2 / 5 | GPIO2 | From top. |
| IO3 / 6 | GPIO3 | From top. |
| 13/N / 7 | Conditional GPIO13 | From top. Check fitted option. |
| 14/N / 8 | Conditional GPIO14 | From top. Check fitted option. |
| IO4 / 9 | GPIO4 | From top. |
| IO5 / 10 | GPIO5 | From top. |
| NC / 11 | Unconnected | From top. |
| VBAT / 12 | Battery net | From top. Consult schematic before power use. |
| G / 13 | Ground | From top. |
| 5V / 14 | 5V rail | From top. |
| G / 15 | Ground | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32H2-A/c53418dd9ca43a7e8243c68474f27160b4a60666/Hardware/ESP32_H2_A_Sch.pdf) · Page 1 · H1 · left · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## H2 · right

Antenna right in the drawing. Turn both USB-C ports down to read H1 left and H2 right. Treat H1 contacts 7 and 8 as conditional. Check module population and the R15 and R16 links before using IO13 or IO14.

Component side, antenna up and USB down. Count from the top of each header.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G / 1 | Ground | From top. |
| TX / 2 | UART0 transmit | From top. |
| RX / 3 | UART0 receive | From top. |
| IO10 / 4 | GPIO10 | From top. |
| IO11 / 5 | GPIO11 | From top. |
| IO25 / 6 | GPIO25 | From top. |
| IO12 / 7 | GPIO12 | From top. |
| IO8 / 8 | GPIO8 | From top. |
| IO22 / 9 | GPIO22 | From top. |
| G / 10 | Ground | From top. |
| IO9 / 11 | GPIO9 | From top. |
| G / 12 | Ground | From top. |
| IO27 / 13 | GPIO27 | From top. |
| IO26 / 14 | GPIO26 | From top. |
| G / 15 | Ground | From top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32H2-A/c53418dd9ca43a7e8243c68474f27160b4a60666/Hardware/ESP32_H2_A_Sch.pdf) · Page 1 · H2 · right · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

Pin assignments have not been independently electrically verified. Check board revision before wiring.
