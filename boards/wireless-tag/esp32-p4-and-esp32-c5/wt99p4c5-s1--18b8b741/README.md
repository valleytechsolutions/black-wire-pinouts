# WT99P4C5-S1

**Wireless-Tag** · ESP32-P4 and ESP32-C5

Revision: PCB 1V1 · guide V1.5

Coverage: J5 C5 header, J6 P4 expansion and J14 pads. J5 pin 2 may be isolated by R265. J14 carries shared SDIO signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=wireless-tag-wt99p4c5-s1)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://en.wireless-tag.com/product-item-66.html)

- **connector-reference / connector**: [Board component and expansion-header locations, Figure 3](https://img03.71360.com/w3/77q677/20260616/c999057f8b6152ff47d73479ae2c73a7.pdf#page=7) · online

Top-side figure locates J5, J6, J14, RS485, the two FPCs, USB, Ethernet and other interfaces. Position-to-signal tables for J14, J5, J6 and J13 begin on page 12. Contact 1 and complete per-pad geometry are not marked on the figure.

Wireless-Tag manufacturer artwork. The model documentation provides no verified commercial redistribution grant for this original. Link to the manufacturer.

SHA-256 of manufacturer original: `dbdf7e14341404752c40d52db2ca923bf5b3db5f7f22e67a8d491dc001db0aae`

- **hardware-guide / board**: [WT99P4C5-S1 development board guide V1.5 · English](https://img03.71360.com/w3/77q677/20260616/c999057f8b6152ff47d73479ae2c73a7.pdf?dl=1&dlf=WT99P4C5-S1_UserGuide_v1.5.pdf) · online
- **schematic / board**: [WT99P4C5-S1 1V1 schematic](https://img03.71360.com/w3/77q677/20250605/4d8528bfbd043a5a8789a42c38dab1fc.pdf?dl=1&dlf=SCH_WT99P4C5-S1-1V1.pdf) · online
- **hardware-guide / board**: [WT99P4C5-S1 1V1 component side · USB sockets at the bottom](https://img03.71360.com/w3/77q677/20251013/b295c79cf3b28837c20e3b40d688f5c4.png) · online
- **datasheet / component**: [WT0132P4-A1 module datasheet V1.0](https://res.8ms.xyz/wiki_assets/WT99P4C5-S1/WT0132P4-A1_datasheet_v1.0_en.pdf) · online
- **datasheet / component**: [ESP32-C5-WROOM-1 module datasheet](https://documentation.espressif.com/esp32-c5-wroom-1_wroom-1u_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-P4 chip datasheet](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-C5 chip datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online

J5 C5 header, J6 P4 expansion and J14 pads. J5 pin 2 may be isolated by R265. J14 carries shared SDIO signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://en.wireless-tag.com/product-item-66.html)

## J5 · C5 header

J5 C5 header, J6 P4 expansion and J14 pads. J5 pin 2 may be isolated by R265. J14 carries shared SDIO signals.

Component side, C5 antenna up and USB sockets down. Right of C5. Pin 1 upper left. Odd numbers left and even numbers right, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| EN / Pin 1 | ESP32-C5 enable |  |
| VDD / Pin 2 | VDD pad · verify R265 before use | The guide calls this 3.3 V. R265 is marked NC/0R. Do not assume this pin is powered. |
| TXD / Pin 3 | ESP32-C5 GPIO11 · UART0 TX |  |
| GND / Pin 4 | Ground |  |
| RXD / Pin 5 | ESP32-C5 GPIO12 · UART0 RX |  |
| BOOT / Pin 6 | ESP32-C5 GPIO28 · BOOT |  |
| IO4 / Pin 7 | ESP32-C5 GPIO4 |  |
| IO5 / Pin 8 | ESP32-C5 GPIO5 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.svg) · 1V1 · J5, J6 and J14 physical pinout · J5 · C5 header · Verified V1.5 connector tables against the 1V1 schematic, front legends, rear square pads and product photo. Check resistor R265 before assuming J5 pin 2 is powered.

## J6 · P4 expansion

J5 C5 header, J6 P4 expansion and J14 pads. J5 pin 2 may be isolated by R265. J14 carries shared SDIO signals.

Component side, C5 antenna up and USB sockets down. Right edge. Pin 1 upper left. Odd numbers left and even numbers right, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / Pin 1 | 3.3 V rail |  |
| NC / Pin 2 | No connection |  |
| 3V3 / Pin 3 | 3.3 V rail |  |
| P4 IO0 / Pin 4 | ESP32-P4 GPIO0 |  |
| 5V / Pin 5 | 5 V rail |  |
| P4 IO1 / Pin 6 | ESP32-P4 GPIO1 |  |
| 5V / Pin 7 | 5 V rail |  |
| P4 IO2 / Pin 8 | ESP32-P4 GPIO2 |  |
| NC / Pin 9 | No connection |  |
| P4 IO4 / Pin 10 | ESP32-P4 GPIO4 |  |
| GND / Pin 11 | Ground |  |
| P4 IO5 / Pin 12 | ESP32-P4 GPIO5 |  |
| GND / Pin 13 | Ground |  |
| P4 IO6 / Pin 14 | ESP32-P4 GPIO6 |  |
| GND / Pin 15 | Ground |  |
| P4 IO7 / Pin 16 | ESP32-P4 GPIO7 |  |
| GND / Pin 17 | Ground |  |
| P4 IO8 / Pin 18 | ESP32-P4 GPIO8 |  |
| P4 IO26 / Pin 19 | ESP32-P4 GPIO26 |  |
| P4 IO32 / Pin 20 | ESP32-P4 GPIO32 |  |
| P4 IO27 / Pin 21 | ESP32-P4 GPIO27 |  |
| P4 IO33 / Pin 22 | ESP32-P4 GPIO33 |  |
| P4 IO46 / Pin 23 | ESP32-P4 GPIO46 |  |
| P4 IO36 / Pin 24 | ESP32-P4 GPIO36 |  |
| P4 IO47 / Pin 25 | ESP32-P4 GPIO47 |  |
| P4 IO37 / Pin 26 | ESP32-P4 GPIO37 · UART0 TX |  |
| P4 IO48 / Pin 27 | ESP32-P4 GPIO48 |  |
| P4 IO38 / Pin 28 | ESP32-P4 GPIO38 · UART0 RX |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.svg) · 1V1 · J5, J6 and J14 physical pinout · J6 · P4 expansion · Verified V1.5 connector tables against the 1V1 schematic, front legends, rear square pads and product photo. Check resistor R265 before assuming J5 pin 2 is powered.

## J14 · C5 and shared SDIO pads

J5 C5 header, J6 P4 expansion and J14 pads. J5 pin 2 may be isolated by R265. J14 carries shared SDIO signals.

Component side, C5 antenna up and USB sockets down. Left of C5. Pin 1 at the top, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| C5 EN / Pin 1 | ESP32-C5 enable | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| C5 IO2 / Pin 2 | ESP32-C5 GPIO2 | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| SD2_D1 / Pin 3 | ESP32-P4 GPIO40 · shared SDIO D1 | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| SD2_D0 / Pin 4 | ESP32-P4 GPIO39 · shared SDIO D0 | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| SD2_CLK / Pin 5 | ESP32-P4 GPIO43 · shared SDIO CLK | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| SD2_CMD / Pin 6 | ESP32-P4 GPIO44 · shared SDIO CMD | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| SD2_D3 / Pin 7 | ESP32-P4 GPIO42 · shared SDIO D3 | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |
| SD2_D2 / Pin 8 | ESP32-P4 GPIO41 · shared SDIO D2 | Unpopulated footprint on the pictured PCB. SDIO is shared between processors. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.svg) · 1V1 · J5, J6 and J14 physical pinout · J14 · C5 and shared SDIO pads · Verified V1.5 connector tables against the 1V1 schematic, front legends, rear square pads and product photo. Check resistor R265 before assuming J5 pin 2 is powered.

## 1V1 · J5, J6 and J14 physical pinout

**pinout image** · Verified V1.5 connector tables against the 1V1 schematic, front legends, rear square pads and product photo. Check resistor R265 before assuming J5 pin 2 is powered. Connector scope only. No bench testing. · SVG

[![WT99P4C5-S1 reference preview](../../../../library/thumbs/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.webp)](../../../../library/media/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.svg)

[Open original reference](../../../../library/media/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Wireless-Tag. The license covers this drawing only.. Source/manufacturer: Wireless-Tag.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f.svg) · [Source 2](https://en.wireless-tag.com/product-item-66.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

J5 C5 header, J6 P4 expansion and J14 pads. J5 pin 2 may be isolated by R265. J14 carries shared SDIO signals.

Image revision: PCB 1V1 · guide V1.5

SHA-256: `0460da9a9d21d5fe80c6dea0658664e4d73d63f88a51dcbea203ac4a46409b3f`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
