# ESP32S3-MINI

**WeAct Studio** · ESP32-S3

Revision: ESP32S3-MINI N4R2 layout · PCB revision unspecified

Coverage: Component side. Antenna up, USB down. Read each bank in pairs, left to right, then down. N4R2 layout. The schematic also mentions R8. Reserve GPIO33–37 pending a memory check. GPIO0 has a separate pad. GPIO3, 45 and 46 are straps. GPIO39–42 overlap JTAG. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-esp32s3-mini)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32S3-MINI/tree/1cc6095a4f8e867c43b59497f444ac8a94b6808c)

- **connector-reference / connector**: [ESP32S3-MINI · physical header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-MINI/1cc6095a4f8e867c43b59497f444ac8a94b6808c/Hardware/ESP32S3-MINI%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) · online

Single USB-C at the bottom for the pin table. The drawing has USB at left. Read the two columns in each bank from the antenna end. IO0 marks a separate pad. Check memory routing before using IO33 to IO37.

WeAct Studio drawing. Link to the manufacturer original. Redistribution and print rights unconfirmed.

SHA-256 of manufacturer original: `916b43195cfdcb036d7ed62f6cf79ae0a2fad792b318ebb592e3a1df54ca8c20`

- **schematic / board**: [ESP32S3-MINI · header schematic](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-MINI/1cc6095a4f8e867c43b59497f444ac8a94b6808c/Hardware/ESP32_S3_MINI_Sch.pdf) · online
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online

Component side. Antenna up, USB down. Read each bank in pairs, left to right, then down. N4R2 layout. The schematic also mentions R8. Reserve GPIO33–37 pending a memory check. GPIO0 has a separate pad. GPIO3, 45 and 46 are straps. GPIO39–42 overlap JTAG. Alternate functions depend on configuration. Check occupied nets before driving pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32S3-MINI/tree/1cc6095a4f8e867c43b59497f444ac8a94b6808c)

## H1 · left bank

Single USB-C at the bottom for the pin table. The drawing has USB at left. Read the two columns in each bank from the antenna end. IO0 marks a separate pad. Check memory routing before using IO33 to IO37.

Component side. Antenna up, USB down. Read each pair left to right, then down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| EN / 1 | Enable / reset | Left column. |
| IO1 / 2 | GPIO1 | Right column. |
| IO2 / 3 | GPIO2 | Left column. |
| IO3 / 4 | GPIO3 | Right column. |
| IO4 / 5 | GPIO4 | Left column. |
| IO5 / 6 | GPIO5 | Right column. |
| IO6 / 7 | GPIO6 | Left column. |
| IO7 / 8 | GPIO7 | Right column. |
| IO8 / 9 | GPIO8 | Left column. |
| IO9 / 10 | GPIO9 | Right column. |
| IO10 / 11 | GPIO10 | Left column. |
| IO11 / 12 | GPIO11 | Right column. |
| IO12 / 13 | GPIO12 | Left column. |
| IO13 / 14 | GPIO13 | Right column. |
| IO14 / 15 | GPIO14 | Left column. |
| IO15 / 16 | GPIO15 | Right column. |
| IO16 / 17 | GPIO16 | Left column. |
| IO17 / 18 | GPIO17 | Right column. |
| 5V / 19 | 5V rail | Left column. |
| GND / 20 | Ground | Right column. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-MINI/1cc6095a4f8e867c43b59497f444ac8a94b6808c/Hardware/ESP32_S3_MINI_Sch.pdf) · Page 1 · H1 · left bank · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## H2 · right bank

Single USB-C at the bottom for the pin table. The drawing has USB at left. Read the two columns in each bank from the antenna end. IO0 marks a separate pad. Check memory routing before using IO33 to IO37.

Component side. Antenna up, USB down. Read each pair left to right, then down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO46 / 1 | GPIO46 | Left column. |
| IO45 / 2 | GPIO45 | Right column. |
| RX / 3 | UART0 receive | Left column. |
| TX / 4 | UART0 transmit | Right column. |
| IO42 / 5 | GPIO42 | Left column. |
| IO41 / 6 | GPIO41 | Right column. |
| IO40 / 7 | GPIO40 | Left column. |
| IO39 / 8 | GPIO39 | Right column. |
| IO38 / 9 | GPIO38 | Left column. |
| IO37 / 10 | GPIO37 | Right column. Check fitted memory routing. |
| IO36 / 11 | GPIO36 | Left column. Check fitted memory routing. |
| IO35 / 12 | GPIO35 | Right column. Check fitted memory routing. |
| IO34 / 13 | GPIO34 | Left column. Check fitted memory routing. |
| IO33 / 14 | GPIO33 | Right column. Check fitted memory routing. |
| IO47 / 15 | GPIO47 | Left column. |
| IO48 / 16 | GPIO48 | Right column. |
| IO21 / 17 | GPIO21 | Left column. |
| IO18 / 18 | GPIO18 | Right column. |
| 3V3 / 19 | 3V3 rail | Left column. |
| GND / 20 | Ground | Right column. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S3-MINI/1cc6095a4f8e867c43b59497f444ac8a94b6808c/Hardware/ESP32_S3_MINI_Sch.pdf) · Page 1 · H2 · right bank · Header labels checked against the WeAct Studio schematic. Verify board and memory variant.

## ESP32S3-MINI · Physical GPIO headers

**pinout image** · Cross-checked with WeAct Studio Page 1 · H1 · left bank and manufacturer layout. Confirm hardware revision. No bench test. · SVG

[![ESP32S3-MINI reference preview](../../../../library/thumbs/6588352df584a138c3230ffc3e968adb3b3fe440314883306339a970a2cdd982.webp)](../../../../library/media/6588352df584a138c3230ffc3e968adb3b3fe440314883306339a970a2cdd982.svg)

[Open original reference](../../../../library/media/6588352df584a138c3230ffc3e968adb3b3fe440314883306339a970a2cdd982.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from WeAct Studio.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6588352df584a138c3230ffc3e968adb3b3fe440314883306339a970a2cdd982.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32S3-MINI/tree/1cc6095a4f8e867c43b59497f444ac8a94b6808c) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Antenna up, USB down. Read each bank in pairs, left to right, then down. N4R2 layout. The schematic also mentions R8. Reserve GPIO33–37 pending a memory check. GPIO0 has a separate pad. GPIO3, 45 and 46 are straps. GPIO39–42 overlap JTAG. Alternate functions depend on configuration. Check occupied nets before driving pins.

Image revision: ESP32S3-MINI N4R2 layout · PCB revision unspecified

SHA-256: `6588352df584a138c3230ffc3e968adb3b3fe440314883306339a970a2cdd982`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
