# CANFD DevBoard V1 ESP32-C5

**WeAct Studio** · ESP32-C5-WROOM-1

Revision: V1.0. The manufacturer documents terminal-block and OBD2 connector assemblies on the same PCB.

Coverage: J2 ribbon connector only. With USB at the bottom and components facing you, start near KEY at contact 1 and read upward. Match the contact numbers on the board. The two assembly drawings show other connectors.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32c5-canfd-devboard-v1)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/tree/143842e3c12bba5c3fd9f02ceb5764410045baa5)

- **connector-reference / connector**: [Terminal-block assembly, connector and GPIO map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/Hardware/WeAct-ESP32C5CANFD_DevBoardV1%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=3) · online

Page 2 shows the connector assembly. Page 3 physically locates the headers, gives the 18-position FPC GPIO/power legend, and lists the OBD2 CANH/CANL, VIN and ground positions. The pictured assembly is the pair of terminal blocks, labeled GND/VIN and G/L/H.

WeAct Studio manufacturer artwork. The hardware artwork in this repository has no express redistribution grant. Link the original.

SHA-256 of manufacturer original: `918e4a2127f35fb508ecde7e2c05d67a7a7caa642968b4eaa8c556cf8ce5899f`

- **connector-reference / connector**: [OBD2 assembly, connector and GPIO map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/Hardware/WeAct-ESP32C5CANFD_DevBoardV1%20OBD2%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=3) · online

Page 2 shows the connector assembly. Page 3 physically locates the headers, gives the 18-position FPC GPIO/power legend, and lists the OBD2 CANH/CANL, VIN and ground positions. The pictured assembly is the OBD2 plug.

WeAct Studio manufacturer artwork. The hardware artwork in this repository has no express redistribution grant. Link the original.

SHA-256 of manufacturer original: `d7b138b39efea86e81664ff121974a91d9c47e241d3c479da7777546edf7ec7b`

- **schematic / board**: [CANFD DevBoard V1 ESP32-C5 schematic · J2 on page 1](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/Hardware/WeAct-ESP32C5CANFD_DevBoardV1%20SchDoc.pdf) · online
- **hardware-guide / board**: [WeAct Studio J2 pin list · Pinout section](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/README.md) · online
- **datasheet / component**: [Espressif ESP32-C5-WROOM-1 / 1U module datasheet · check PSRAM options](https://documentation.espressif.com/esp32-c5-wroom-1_wroom-1u_datasheet_en.pdf) · online

J2 ribbon connector only. With USB at the bottom and components facing you, start near KEY at contact 1 and read upward. Match the contact numbers on the board. The two assembly drawings show other connectors.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5)
- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/tree/143842e3c12bba5c3fd9f02ceb5764410045baa5)

## J2 · 18-contact FPC

GPIO ribbon connector only. Match contact numbers before wiring.

Component side with USB at the bottom. Read upward from contact 1 near KEY to contact 18 near the RGB indicator.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground | Match the J2 contact number on the board. |
| 3V3 / 2 | 3.3 V rail | Match the J2 contact number on the board. |
| IO10 / 3 | GPIO10 | Match the J2 contact number on the board. |
| IO9 / 4 | GPIO9 | Match the J2 contact number on the board. |
| IO8 / 5 | GPIO8 | Match the J2 contact number on the board. |
| IO7 / 6 | GPIO7 | Match the J2 contact number on the board. |
| IO6 / 7 | GPIO6 | Match the J2 contact number on the board. |
| IO0 / 8 | GPIO0 | Match the J2 contact number on the board. |
| IO3 / 9 | GPIO3 | Match the J2 contact number on the board. |
| IO2 / 10 | GPIO2 | Match the J2 contact number on the board. |
| IO26 / 11 | GPIO26 | Match the J2 contact number on the board. |
| IO25 / 12 | GPIO25 | Match the J2 contact number on the board. |
| IO11 / 13 | GPIO11 | Match the J2 contact number on the board. Module TX0. |
| IO12 / 14 | GPIO12 | Match the J2 contact number on the board. Module RX0. |
| IO4 / 15 | GPIO4 | Match the J2 contact number on the board. |
| IO5 / 16 | GPIO5 | Match the J2 contact number on the board. |
| 5V / 17 | 5 V rail | Match the J2 contact number on the board. |
| GND / 18 | Ground | Match the J2 contact number on the board. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/README.md) · Pinout / FPC-18Pin-0.5mm Connector · Matched to manufacturer table, drawing and schematic. Verify PCB revision.

## CANFD V1 ESP32-C5 · J2 GPIO ribbon pinout

**pinout image** · 18 J2 positions compared with the WeAct Studio FPC table, J2 schematic and labeled assembly drawings for terminal and OBD2 variants. Electrical behavior has not been tested. · SVG

[![CANFD DevBoard V1 ESP32-C5 reference preview](../../../../library/thumbs/65458f88843ed2dd3a7a53728c74cd10cb430adb5a38aed4c32765bb664781d9.webp)](../../../../library/media/65458f88843ed2dd3a7a53728c74cd10cb430adb5a38aed4c32765bb664781d9.svg)

[Open original reference](../../../../library/media/65458f88843ed2dd3a7a53728c74cd10cb430adb5a38aed4c32765bb664781d9.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from WeAct Studio. The license covers this drawing only.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/65458f88843ed2dd3a7a53728c74cd10cb430adb5a38aed4c32765bb664781d9.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/tree/143842e3c12bba5c3fd9f02ceb5764410045baa5) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

J2 ribbon connector only. With USB at the bottom and components facing you, start near KEY at contact 1 and read upward. Match the contact numbers on the board. The two assembly drawings show other connectors.

Image revision: V1.0. The manufacturer documents terminal-block and OBD2 connector assemblies on the same PCB.

SHA-256: `65458f88843ed2dd3a7a53728c74cd10cb430adb5a38aed4c32765bb664781d9`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
