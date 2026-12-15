# WTDKP4C5-S1

**Wireless-Tag** · ESP32-P4 / ESP32-C5

Revision: PCB 1V3 · guide V1.1

Coverage: J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=wireless-tag-wtdkp4c5-s1)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_features.html)

- **hardware-guide / board**: [Manufacturer specifications and hardware documentation](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_resources.html) · online
- **hardware-guide / board**: [2. WTDKP4C5-S1 User Guide](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/WTDKP4C5-S1_%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97_V1.1.pdf) · [saved document](../../../../library/media/901e7a14d5fb0f75c5b42e49f325fd4d1ef592d4c03de9ac03a9797a76cf32ca.pdf)
- **schematic / board**: [3. WTDKP4C5-S1 Schematic](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/WTDKP4C5-S1-1V3_SCH_V1.1.pdf) · [saved document](../../../../library/media/3453057d8817e2389128f7ea66e19d61a3beae1a68b068a227d3f6bfa65e4c31.pdf)
- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online
- **hardware-guide / board**: [WTDKP4C5-S1 development board guide V1.1 · English](https://img03.71360.com/w3/77q677/20260128/b2b3d030136dbea3938890af290e2a5a.pdf?dl=1&dlf=WTDKP4C5-S1_UserGuide_V1.1.pdf) · online
- **design-files / board**: [WTDKP4C5-S1 outline V1.0 · pin 1 pad locations](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/WTDKP4C5-S1_OutlineSize_V1.0.pdf) · online
- **hardware-guide / board**: [WTDKP4C5-S1 connector locations](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/%E7%BB%84%E4%BB%B6%E4%BB%8B%E7%BB%8D%E5%9B%BE.png) · online
- **datasheet / component**: [WT01P4C5-S1 core module specification V1.1 · Chinese](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/WT01P4C5-S1_%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6_V1.1.pdf) · online

J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer hardware specifications](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_resources.html)
- [Manufacturer model documentation](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_features.html)

## J2 · Left expansion

J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

Component side, DC barrel upper left. Pin 1 upper left below J7. Odd numbers left and even numbers right, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / Pin 1 | 3.3 V rail |  |
| C5 IO1 / Pin 2 | ESP32-C5 GPIO1 |  |
| 3V3 / Pin 3 | 3.3 V rail |  |
| C5 IO2 / Pin 4 | ESP32-C5 GPIO2 | Schematic and module specification confirm C5_IO2. The guide repeats the pin 2 function in error. |
| C5 EN / Pin 5 | ESP32-C5 enable |  |
| GND / Pin 6 | Ground |  |
| C5 IO28 / Pin 7 | ESP32-C5 GPIO28 · BOOT |  |
| GND / Pin 8 | Ground |  |
| C5 IO11 / Pin 9 | ESP32-C5 GPIO11 · UART0 TX |  |
| C5 IO27 / Pin 10 | ESP32-C5 GPIO27 |  |
| C5 IO12 / Pin 11 | ESP32-C5 GPIO12 · UART0 RX |  |
| C5 IO26 / Pin 12 | ESP32-C5 GPIO26 |  |
| C5 IO3 / Pin 13 | ESP32-C5 GPIO3 |  |
| C5 IO25 / Pin 14 | ESP32-C5 GPIO25 |  |
| C5 IO4 / Pin 15 | ESP32-C5 GPIO4 |  |
| C5 IO24 / Pin 16 | ESP32-C5 GPIO24 |  |
| C5 IO5 / Pin 17 | ESP32-C5 GPIO5 |  |
| C5 IO23 / Pin 18 | ESP32-C5 GPIO23 |  |
| C5 IO6 / Pin 19 | ESP32-C5 GPIO6 |  |
| NC / Pin 20 | No connection |  |
| NC / Pin 21 | No connection |  |
| NC / Pin 22 | No connection |  |
| PWR_CTRL / Pin 23 | Core power control · low powers down |  |
| P4 IO6 / Pin 24 | ESP32-P4 GPIO6 |  |
| P4 IO0 / Pin 25 | ESP32-P4 GPIO0 |  |
| P4 IO7 / Pin 26 | ESP32-P4 GPIO7 |  |
| P4 IO1 / Pin 27 | ESP32-P4 GPIO1 |  |
| P4 IO8 / Pin 28 | ESP32-P4 GPIO8 |  |
| P4 IO2 / Pin 29 | ESP32-P4 GPIO2 |  |
| P4 IO11 / Pin 30 | ESP32-P4 GPIO11 |  |
| P4 IO3 / Pin 31 | ESP32-P4 GPIO3 |  |
| P4 IO20 / Pin 32 | ESP32-P4 GPIO20 |  |
| P4 IO4 / Pin 33 | ESP32-P4 GPIO4 |  |
| P4 IO21 / Pin 34 | ESP32-P4 GPIO21 |  |
| P4 IO9 / Pin 35 | ESP32-P4 GPIO9 |  |
| P4 IO22 / Pin 36 | ESP32-P4 GPIO22 |  |
| P4 IO10 / Pin 37 | ESP32-P4 GPIO10 |  |
| P4 IO23 / Pin 38 | ESP32-P4 GPIO23 |  |
| GND / Pin 39 | Ground |  |
| GND / Pin 40 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg) · 1V3 · J2, J3, J7 and J8 physical pinout · J2 · Left expansion · Checked the V1.1 connector tables against the 1V3 schematic, component photo and outline. J2 pin 4 follows the schematic and WT01P4C5-S1 core specification, correcting a duplicate GPIO1 description.

## J3 · Right expansion

J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

Component side, DC barrel upper left. Pin 1 upper left below J8. Odd numbers left and even numbers right, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 5V / Pin 1 | 5 V rail |  |
| P4 IO54 / Pin 2 | ESP32-P4 GPIO54 |  |
| 5V / Pin 3 | 5 V rail |  |
| P4 IO53 / Pin 4 | ESP32-P4 GPIO53 |  |
| P4 EN / Pin 5 | ESP32-P4 enable |  |
| GND / Pin 6 | Ground |  |
| P4 IO35 / Pin 7 | ESP32-P4 GPIO35 · BOOT |  |
| GND / Pin 8 | Ground |  |
| P4 IO38 / Pin 9 | ESP32-P4 GPIO38 · UART0 RX |  |
| P4 IO52 / Pin 10 | ESP32-P4 GPIO52 |  |
| P4 IO37 / Pin 11 | ESP32-P4 GPIO37 · UART0 TX |  |
| P4 IO51 / Pin 12 | ESP32-P4 GPIO51 |  |
| GND / Pin 13 | Ground |  |
| P4 IO50 / Pin 14 | ESP32-P4 GPIO50 |  |
| P4 IO36 / Pin 15 | ESP32-P4 GPIO36 |  |
| P4 IO49 / Pin 16 | ESP32-P4 GPIO49 |  |
| P4 IO34 / Pin 17 | ESP32-P4 GPIO34 |  |
| P4 IO48 / Pin 18 | ESP32-P4 GPIO48 |  |
| P4 IO33 / Pin 19 | ESP32-P4 GPIO33 |  |
| P4 IO47 / Pin 20 | ESP32-P4 GPIO47 |  |
| P4 IO32 / Pin 21 | ESP32-P4 GPIO32 |  |
| P4 IO46 / Pin 22 | ESP32-P4 GPIO46 |  |
| P4 IO31 / Pin 23 | ESP32-P4 GPIO31 |  |
| P4 IO45 / Pin 24 | ESP32-P4 GPIO45 |  |
| P4 IO30 / Pin 25 | ESP32-P4 GPIO30 |  |
| P4 IO44 / Pin 26 | ESP32-P4 GPIO44 |  |
| P4 IO29 / Pin 27 | ESP32-P4 GPIO29 |  |
| P4 IO43 / Pin 28 | ESP32-P4 GPIO43 |  |
| P4 IO28 / Pin 29 | ESP32-P4 GPIO28 |  |
| P4 IO42 / Pin 30 | ESP32-P4 GPIO42 |  |
| P4 IO27 / Pin 31 | ESP32-P4 GPIO27 |  |
| P4 IO41 / Pin 32 | ESP32-P4 GPIO41 |  |
| P4 IO26 / Pin 33 | ESP32-P4 GPIO26 |  |
| P4 IO40 / Pin 34 | ESP32-P4 GPIO40 |  |
| NC / Pin 35 | No connection | NC in guide V1.1 and schematic 1V3. Earlier guide differs. |
| P4 IO39 / Pin 36 | ESP32-P4 GPIO39 |  |
| NC / Pin 37 | No connection | NC in guide V1.1 and schematic 1V3. Earlier guide differs. |
| LDO_VO4 / Pin 38 | P4 adjustable LDO output · check configuration |  |
| GND / Pin 39 | Ground |  |
| GND / Pin 40 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg) · 1V3 · J2, J3, J7 and J8 physical pinout · J3 · Right expansion · Checked the V1.1 connector tables against the 1V3 schematic, component photo and outline. J2 pin 4 follows the schematic and WT01P4C5-S1 core specification, correcting a duplicate GPIO1 description.

## J7 · C5 programming

J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

Component side, DC barrel upper left. Pin 1 at the top above J2, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Pin 1 | Ground | Optional footprint. Check connector population. |
| C5 IO28 / Pin 2 | ESP32-C5 GPIO28 · BOOT | Optional footprint. Check connector population. |
| C5 EN / Pin 3 | ESP32-C5 enable | Optional footprint. Check connector population. |
| C5 IO12 / Pin 4 | ESP32-C5 GPIO12 · UART0 RX | Optional footprint. Check connector population. |
| C5 IO11 / Pin 5 | ESP32-C5 GPIO11 · UART0 TX | Optional footprint. Check connector population. |
| NC / Pin 6 | No connection | Optional footprint. Check connector population. |
| 5V / Pin 7 | 5 V rail | Optional footprint. Check connector population. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg) · 1V3 · J2, J3, J7 and J8 physical pinout · J7 · C5 programming · Checked the V1.1 connector tables against the 1V3 schematic, component photo and outline. J2 pin 4 follows the schematic and WT01P4C5-S1 core specification, correcting a duplicate GPIO1 description.

## J8 · P4 programming

J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

Component side, DC barrel upper left. Pin 1 at the top above J3, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Pin 1 | Ground | Optional footprint. Check connector population. |
| P4 IO35 / Pin 2 | ESP32-P4 GPIO35 · BOOT | Optional footprint. Check connector population. |
| P4 EN / Pin 3 | ESP32-P4 enable | Optional footprint. Check connector population. |
| P4 IO38 / Pin 4 | ESP32-P4 GPIO38 · UART0 RX | Optional footprint. Check connector population. |
| P4 IO37 / Pin 5 | ESP32-P4 GPIO37 · UART0 TX | Optional footprint. Check connector population. |
| NC / Pin 6 | No connection | Optional footprint. Check connector population. |
| 5V / Pin 7 | 5 V rail | Optional footprint. Check connector population. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg) · 1V3 · J2, J3, J7 and J8 physical pinout · J8 · P4 programming · Checked the V1.1 connector tables against the 1V3 schematic, component photo and outline. J2 pin 4 follows the schematic and WT01P4C5-S1 core specification, correcting a duplicate GPIO1 description.

## 1V3 · J2, J3, J7 and J8 physical pinout

**pinout image** · Checked the V1.1 connector tables against the 1V3 schematic, component photo and outline. J2 pin 4 follows the schematic and WT01P4C5-S1 core specification, correcting a duplicate GPIO1 description. Connector scope only. No bench testing. · SVG

[![WTDKP4C5-S1 reference preview](../../../../library/thumbs/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.webp)](../../../../library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg)

[Open original reference](../../../../library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Wireless-Tag. The license covers this drawing only.. Source/manufacturer: Wireless-Tag.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35.svg) · [Source 2](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_features.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

J2 and J3 expansion headers plus optional J7 and J8 programming footprints. J2 pin 4 is C5 GPIO2. J3 pins 35 and 37 are NC for this revision.

Image revision: PCB 1V3 · guide V1.1

SHA-256: `43d5bba5a50303a97463e201d2ddbfbbab30242895a152c558ee6a4627c70c35`

## 2. WTDKP4C5-S1 User Guide

**reference PDF** · Source identity and visual scope reviewed on 2026-10-30; independent electrical and all-connector review pending · PDF

[![WTDKP4C5-S1 reference preview](../../../../library/thumbs/901e7a14d5fb0f75c5b42e49f325fd4d1ef592d4c03de9ac03a9797a76cf32ca.webp)](../../../../library/media/901e7a14d5fb0f75c5b42e49f325fd4d1ef592d4c03de9ac03a9797a76cf32ca.pdf)

[Open original reference](../../../../library/media/901e7a14d5fb0f75c5b42e49f325fd4d1ef592d4c03de9ac03a9797a76cf32ca.pdf)

**Credit and rights:** Original manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: Wireless-Tag.

[Source 1](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/WTDKP4C5-S1_%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97_V1.1.pdf) · [Source 2](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_resources.html)

Source retained unchanged. Connector scope and electrical limits require the matching manufacturer documentation.

Image revision: Match the source and PCB revision

SHA-256: `901e7a14d5fb0f75c5b42e49f325fd4d1ef592d4c03de9ac03a9797a76cf32ca`

## 3. WTDKP4C5-S1 Schematic

**reference PDF** · Source identity and visual scope reviewed on 2026-10-30; independent electrical and all-connector review pending · PDF

[![WTDKP4C5-S1 reference preview](../../../../library/thumbs/3453057d8817e2389128f7ea66e19d61a3beae1a68b068a227d3f6bfa65e4c31.webp)](../../../../library/media/3453057d8817e2389128f7ea66e19d61a3beae1a68b068a227d3f6bfa65e4c31.pdf)

[Open original reference](../../../../library/media/3453057d8817e2389128f7ea66e19d61a3beae1a68b068a227d3f6bfa65e4c31.pdf)

**Credit and rights:** Original manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: Wireless-Tag.

[Source 1](https://res.8ms.xyz/wiki_assets/WTDKP4C5-S1/WTDKP4C5-S1-1V3_SCH_V1.1.pdf) · [Source 2](https://wiki.wireless-tag.com/docs/en/WTDKP4C5-S1/board_resources.html)

Source retained unchanged. Connector scope and electrical limits require the matching manufacturer documentation.

Image revision: Match the source and PCB revision

SHA-256: `3453057d8817e2389128f7ea66e19d61a3beae1a68b068a227d3f6bfa65e4c31`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
