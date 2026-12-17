# Fubarino SD

**Seeed Studio** · PIC32MX

Revision: Fubarino SD   /   v1.4

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. D21 is shared with the green LED. The microSD socket uses D24–D27. A8, A9 and RESET are part of the programming interface. VOUT is the former 5V net in the v1.4.1 schematic. Check the MCU marking on early units.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-d220203c496d8c8dd6)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/Fubarino_SD/)

- **schematic / board**: [Seeed Studio · Fubarino SD v1.4 · schematic (PDF)](https://github.com/fubarino/fubarino.github.com/raw/master/sd/v1.4/Fubarino_SD_v14_sch.pdf) · online
- **design-files / board**: [Seeed Studio · Fubarino SD v1.4 · PCB layout (PDF)](https://github.com/fubarino/fubarino.github.com/raw/master/sd/v1.4/Fubarino_SD_v14_brd.pdf) · online
- **datasheet / board**: [Seeed Studio · Fubarino SD · SKU 102990019 · product datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/102990019.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. D21 is shared with the green LED. The microSD socket uses D24–D27. A8, A9 and RESET are part of the programming interface. VOUT is the former 5V net in the v1.4.1 schematic. Check the MCU marking on early units.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/Fubarino_SD/)

## J2  /  LEFT

Fubarino SD   /   v1.4. D21 is shared with the green LED. The microSD socket uses D24–D27. A8, A9 and RESET are part of the programming interface. VOUT is the former 5V net in the v1.4.1 schematic. Check the MCU marking on early units.

Component side. USB at top, microSD at bottom. Read J2 down from pin 1 and J3 down from pin 28. D numbers are board I/O names.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VOUT / 1 | Supply output |  |
| GND / 2 | Ground |  |
| 3V3 / 3 | 3.3 V rail |  |
| D0 / 4 | RD8 |  |
| D1 / 5 | RD9 |  |
| D2 / 6 | RD10 |  |
| D3 / 7 | RD11 |  |
| D4 / 8 | RD0 |  |
| D5 / 9 | RC13 |  |
| D6 / 10 | RC14 |  |
| D7 / 11 | RD1 |  |
| D8 / 12 | RD2 |  |
| D9 / 13 | RD3 |  |
| D10 / 14 | RD4 |  |
| D11 / 15 | RD5 |  |
| D12 / 16 | RD6 |  |
| D13 / 17 | RD7 |  |
| D14 / 18 | RF0 |  |
| D15 / 19 | RF1 |  |
| D16 / 20 | RE0 |  |
| D17 / 21 | RE1 |  |
| D18 / 22 | RE2 |  |
| D19 / 23 | RE3 |  |
| D20 / 24 | RE4 |  |
| D21 / 25 | RE5 · LED |  |
| D22 / 26 | RE6 |  |
| D23 / 27 | RE7 |  |
| GND / 28 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277.svg) · J2  /  LEFT · connector positions · Seeed Studio · Brian Schmalz and Rick Anderson · SD v1.4 PCB and v1.4.1 schematic J2 and J3. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## J3  /  RIGHT

Fubarino SD   /   v1.4. D21 is shared with the green LED. The microSD socket uses D24–D27. A8, A9 and RESET are part of the programming interface. VOUT is the former 5V net in the v1.4.1 schematic. Check the MCU marking on early units.

Component side. USB at top, microSD at bottom. Read J2 down from pin 1 and J3 down from pin 28. D numbers are board I/O names.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VIN / 28 | Board supply |  |
| GND / 27 | Ground |  |
| 3V3 / 26 | 3.3 V rail |  |
| D29 · TX / 25 | RF5 |  |
| D28 · RX / 24 | RF4 |  |
| D44 · A0 / 23 | RB15 |  |
| D43 · A1 / 22 | RB14 |  |
| D42 · A2 / 21 | RB13 |  |
| D41 · A3 / 20 | RB12 |  |
| D40 · A4 / 19 | RB11 |  |
| D39 · A5 / 18 | RB10 |  |
| D38 · A6 / 17 | RB9 |  |
| D37 · A7 / 16 | RB8 |  |
| D36 · A8 / 15 | RB6 |  |
| D35 · A9 / 14 | RB7 |  |
| GND / 13 | Ground |  |
| 3V3 / 12 | 3.3 V rail |  |
| RESET / 11 | MCLR |  |
| D34 · A10 / 10 | RB0 |  |
| D33 · A11 / 9 | RB1 |  |
| D32 · A12 / 8 | RB2 |  |
| D31 · A13 / 7 | RB3 |  |
| D30 · A14 / 6 | RB4 |  |
| D27 · SS / 5 | RG9 |  |
| D26 · SDO / 4 | RG8 |  |
| D25 · SDI / 3 | RG7 |  |
| D24 · SCK / 2 | RG6 |  |
| GND / 1 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277.svg) · J3  /  RIGHT · connector positions · Seeed Studio · Brian Schmalz and Rick Anderson · SD v1.4 PCB and v1.4.1 schematic J2 and J3. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · Fubarino SD   /   v1.4

**pinout image** · Seeed Studio · Brian Schmalz and Rick Anderson · SD v1.4 PCB and v1.4.1 schematic J2 and J3. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![Fubarino SD reference preview](../../../../library/thumbs/db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277.webp)](../../../../library/media/db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277.svg)

[Open original reference](../../../../library/media/db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Brian Schmalz and Rick Anderson / Fubarino. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277.svg) · [Source 2](https://wiki.seeedstudio.com/Fubarino_SD/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Fubarino SD   /   v1.4. D21 is shared with the green LED. The microSD socket uses D24–D27. A8, A9 and RESET are part of the programming interface. VOUT is the former 5V net in the v1.4.1 schematic. Check the MCU marking on early units.

Image revision: Fubarino SD   /   v1.4

SHA-256: `db625de6646f312689eb9e4baa0ed70f15adb9e243a7c015ba944117f391f277`

## Hardware Overview

**source reference** · Unreviewed source · JPG

[![Fubarino SD reference preview](../../../../library/thumbs/8a19615aebd5a5fcd4e8de519b010efcfcc091aa3cd78fcad929b4dea2b5f4c1.webp)](../../../../library/media/8a19615aebd5a5fcd4e8de519b010efcfcc091aa3cd78fcad929b4dea2b5f4c1.jpg)

[Open original reference](../../../../library/media/8a19615aebd5a5fcd4e8de519b010efcfcc091aa3cd78fcad929b4dea2b5f4c1.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/Fubarino_SD/img/Fubarinosd.jpg) · [Source 2](https://wiki.seeedstudio.com/Fubarino_SD/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8a19615aebd5a5fcd4e8de519b010efcfcc091aa3cd78fcad929b4dea2b5f4c1`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
