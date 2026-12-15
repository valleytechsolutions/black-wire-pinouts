# ESP32-C5-A

**WeAct Studio** · ESP32-C5

Revision: ESP32-C5-A · PCB revision unspecified

Coverage: Antenna up, both USB-C ports down. H1 is on the left, H3 on the right. H3 contact 6 is marked N/15. GPIO15 is reserved for PSRAM on modules with in-package SPI PSRAM, including N16R8. See the module datasheet, table 3-2, note 3.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32-c5-a)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32-C5-A/tree/d5019f79805606326918815032a26809b035a5ae)

- **connector-reference / connector**: [ESP32-C5-A · dimensioned header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C5-A/d5019f79805606326918815032a26809b035a5ae/Hardware/ESP32C5-A%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

Antenna up, both USB-C ports down. H1 is on the left, H3 on the right. H3 contact 6 is marked N/15. GPIO15 is reserved for PSRAM on modules with in-package SPI PSRAM, including N16R8. See the module datasheet, table 3-2, note 3.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `773dd0616878db3c355c7ae48fce6d1daaa1ce98bbd4b36adb1a682b6575635f`

- **schematic / board**: [ESP32-C5-A board schematic · H1 and H3](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C5-A/d5019f79805606326918815032a26809b035a5ae/Hardware/ESP32_C5_A_Sch.pdf) · online
- **datasheet / component**: [Espressif ESP32-C5-WROOM-1 / 1U module datasheet · check PSRAM options](https://documentation.espressif.com/esp32-c5-wroom-1_wroom-1u_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online

Antenna up, both USB-C ports down. H1 is on the left, H3 on the right. H3 contact 6 is marked N/15. GPIO15 is reserved for PSRAM on modules with in-package SPI PSRAM, including N16R8. See the module datasheet, table 3-2, note 3.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32-C5-A/tree/d5019f79805606326918815032a26809b035a5ae)

## H1 · left

Antenna up, both USB-C ports down. H1 is on the left, H3 on the right. H3 contact 6 is marked N/15. GPIO15 is reserved for PSRAM on modules with in-package SPI PSRAM, including N16R8. See the module datasheet, table 3-2, note 3.

Component side, antenna up and both USB-C ports down. Read from the top of the header. Count one position per printed signal label on each edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail | Left edge. |
| RST / 2 | CHIP_PU / reset | Left edge. |
| IO2 / 3 | GPIO2 | Left edge. |
| IO3 / 4 | GPIO3 | Left edge. |
| IO0 / 5 | GPIO0 | Left edge. |
| IO1 / 6 | GPIO1 | Left edge. |
| IO6 / 7 | GPIO6 | Left edge. |
| IO7 / 8 | GPIO7 | Left edge. |
| IO8 / 9 | GPIO8 | Left edge. |
| IO9 / 10 | GPIO9 | Left edge. |
| IO10 / 11 | GPIO10 | Left edge. |
| IO26 / 12 | GPIO26 | Left edge. |
| IO25 / 13 | GPIO25 | Left edge. |
| 5V / 14 | 5 V rail | Left edge. |
| G / 15 | Ground | Left edge. |
| NC / 16 | Unconnected | Left edge. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C5-A/d5019f79805606326918815032a26809b035a5ae/Hardware/ESP32_C5_A_Sch.pdf) · Page 1 · H1 header · All 16 positions checked against the board drawing and schematic. Verify board and module revision.

## H3 · right

Antenna up, both USB-C ports down. H1 is on the left, H3 on the right. H3 contact 6 is marked N/15. GPIO15 is reserved for PSRAM on modules with in-package SPI PSRAM, including N16R8. See the module datasheet, table 3-2, note 3.

Component side, antenna up and both USB-C ports down. Read from the top of the header. Count one position per printed signal label on each edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G / 1 | Ground | Right edge. |
| TX0 / 2 | UART0 transmit | Right edge. |
| RX0 / 3 | UART0 receive | Right edge. |
| IO24 / 4 | GPIO24 | Right edge. |
| IO23 / 5 | GPIO23 | Right edge. |
| N/15 / 6 | Conditional GPIO15 | Reserved for PSRAM on N16R8. Check the exact module before use. |
| IO27 / 7 | GPIO27 | Shared with RGB LED. |
| IO4 / 8 | GPIO4 | Right edge. |
| IO5 / 9 | GPIO5 | Right edge. |
| NC / 10 | Unconnected | Right edge. |
| IO28 / 11 | GPIO28 | Shared with BOOT. |
| G / 12 | Ground | Right edge. |
| IO14 / 13 | GPIO14 | USB. |
| IO13 / 14 | GPIO13 | USB. |
| G / 15 | Ground | Right edge. |
| NC / 16 | Unconnected | Right edge. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C5-A/d5019f79805606326918815032a26809b035a5ae/Hardware/ESP32_C5_A_Sch.pdf) · Page 1 · H3 header · All 16 positions checked against the board drawing and schematic. Verify board and module revision.

## Board pinout

**pinout image** · Reviewed source · PNG

[![ESP32-C5-A reference preview](../../../../library/thumbs/e3126a81b18cd178d7e848486181ab0cb9cee86ef4ff51538dc2d5730000fe52.webp)](../../../../library/media/e3126a81b18cd178d7e848486181ab0cb9cee86ef4ff51538dc2d5730000fe52.png)

[Open original reference](../../../../library/media/e3126a81b18cd178d7e848486181ab0cb9cee86ef4ff51538dc2d5730000fe52.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32-C5-A/e7700f044572e25ca5e3de1b5b19281ee8f4b940/Images/介绍 - 1.png) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32-C5-A)



Image revision: Not identified

SHA-256: `e3126a81b18cd178d7e848486181ab0cb9cee86ef4ff51538dc2d5730000fe52`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
