# IoT Button

**Seeed Studio** · ESP32-C6

Revision: Seeed IoT Button   /   ESP32-C6 · V2.0

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. Pad labels are PCB designators. TP13 controls boot mode and TP18 controls enable. TP20 reaches UART TX through a 499 Ω series resistor. Do not drive these pads while switches or the board are driving the same signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-da3e9881423f9b6dad)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/getting_started_with_seeed_iot_button/)

- **schematic / board**: [IoT Button C6 V2.0 schematic](https://files.seeedstudio.com/wiki/IoT_Botton_ESPHOME/Seeed%20IoT%20Button-C6%20v2.0_SCH_250721.pdf) · online
- **design-files / board**: [Seeed Studio · IoT Button V2 KiCad schematic and board layout (ZIP)](https://files.seeedstudio.com/wiki/IoT_Botton_ESPHOME/Seeed%20IoT%20Button-C6%20v2.0_SCH&PCB_250721.zip) · online

Check the connector, pin 1, PCB revision and voltage before wiring. Pad labels are PCB designators. TP13 controls boot mode and TP18 controls enable. TP20 reaches UART TX through a 499 Ω series resistor. Do not drive these pads while switches or the board are driving the same signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/getting_started_with_seeed_iot_button/)

## TP11–TP20   /   DEBUG PADS

Seeed IoT Button   /   ESP32-C6 · V2.0. Pad labels are PCB designators. TP13 controls boot mode and TP18 controls enable. TP20 reaches UART TX through a 499 Ω series resistor. Do not drive these pads while switches or the board are driving the same signals.

Rear copper view. Face the USB-C socket side with USB-C at the bottom. The two columns of round pads are at the left edge. The USB-C locator shows direction only. Read in physical rows.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| UART0_RX / TP19 | Board receive |  |
| UART0_TX / TP20 | Board TX · R35 |  |
| BOOT / TP13 | GPIO9 · strap |  |
| 3V3 / TP11 | VDD_3V3 |  |
| MTMS / TP14 | JTAG mode |  |
| MTCK / TP16 | JTAG clock |  |
| EN / TP18 | Chip enable |  |
| GND / TP12 | Ground |  |
| MTDI / TP15 | JTAG input |  |
| MTDO / TP17 | JTAG output |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aea3ce0a580cdda5255ee0790a8739feb840d16e875378bb75ad615fecb0615b.svg) · TP11–TP20   /   DEBUG PADS · connector positions · Seeed Studio · IoT Button-C6 V2.0 · schematic sheet 5 and KiCad B.Cu footprints TP11–TP20. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · Seeed IoT Button   /   ESP32-C6 · V2.0

**pinout image** · Seeed Studio · IoT Button-C6 V2.0 · schematic sheet 5 and KiCad B.Cu footprints TP11–TP20. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![IoT Button reference preview](../../../../library/thumbs/aea3ce0a580cdda5255ee0790a8739feb840d16e875378bb75ad615fecb0615b.webp)](../../../../library/media/aea3ce0a580cdda5255ee0790a8739feb840d16e875378bb75ad615fecb0615b.svg)

[Open original reference](../../../../library/media/aea3ce0a580cdda5255ee0790a8739feb840d16e875378bb75ad615fecb0615b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aea3ce0a580cdda5255ee0790a8739feb840d16e875378bb75ad615fecb0615b.svg) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeed_iot_button/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Seeed IoT Button   /   ESP32-C6 · V2.0. Pad labels are PCB designators. TP13 controls boot mode and TP18 controls enable. TP20 reaches UART TX through a 499 Ω series resistor. Do not drive these pads while switches or the board are driving the same signals.

Image revision: Seeed IoT Button   /   ESP32-C6 · V2.0

SHA-256: `aea3ce0a580cdda5255ee0790a8739feb840d16e875378bb75ad615fecb0615b`

## Hardware Overview

**source reference** · Unreviewed source · PNG

[![IoT Button reference preview](../../../../library/thumbs/9226012a7eb18bb6639588d0e01f20f8d589a141d0ecd4d11d695245ebf301d1.webp)](../../../../library/media/9226012a7eb18bb6639588d0e01f20f8d589a141d0ecd4d11d695245ebf301d1.png)

[Open original reference](../../../../library/media/9226012a7eb18bb6639588d0e01f20f8d589a141d0ecd4d11d695245ebf301d1.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/IoT_Botton_ESPHOME/3.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeed_iot_button/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `9226012a7eb18bb6639588d0e01f20f8d589a141d0ecd4d11d695245ebf301d1`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
