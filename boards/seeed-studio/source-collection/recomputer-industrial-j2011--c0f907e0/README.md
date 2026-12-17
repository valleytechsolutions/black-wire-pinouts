# reComputer Industrial J2011

**Seeed Studio** · NVIDIA Jetson Xavier NX

Revision: reComputer Industrial J2011   /   J201 V1.2

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. This is an isolated industrial interface. GPIO labels describe internal routing only. Observe the separate input, output and CAN returns. Confirm the matching terminal block and load limits before wiring. Seeed’s guide and circuit sheet quote different output current limits. Confirm the rating with Seeed before applying a load.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-d07c7d9d8c8a3d8f38)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_Industrial_J20_Hardware_Interfaces_Usage/)

- **schematic / board**: [Seeed Studio · reComputer Industrial J201 V1.2 schematic (PDF)](https://files.seeedstudio.com/wiki/reComputer-Jetson/reComputer%20Industrial%20J201_V1.2_SCH_240806.pdf) · online
- **datasheet / board**: [Seeed Studio · Industrial full systems · J2011 on p. 2 (PDF)](https://files.seeedstudio.com/products/NVIDIA/reComputer-Industrial-datasheet.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. This is an isolated industrial interface. GPIO labels describe internal routing only. Observe the separate input, output and CAN returns. Confirm the matching terminal block and load limits before wiring. Seeed’s guide and circuit sheet quote different output current limits. Confirm the rating with Seeed before applying a load.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_Industrial_J20_Hardware_Interfaces_Usage/)

## J2   /   INDUSTRIAL I/O + CAN

reComputer Industrial J2011   /   J201 V1.2. This is an isolated industrial interface. GPIO labels describe internal routing only. Observe the separate input, output and CAN returns. Confirm the matching terminal block and load limits before wiring. Seeed’s guide and circuit sheet quote different output current limits. Confirm the rating with Seeed before applying a load.

Numbered connector map. Locate J2 on the PCB and match pins 1 and 2 to the top pair. Read down each column. A cable plug can mirror this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| DI1 / 1 | Input · GPIO01 · PQ.05 |  |
| GND_DI / 2 | Input return |  |
| DI2 / 3 | Input · GPIO09 · PS.04 |  |
| GND_DI / 4 | Input return |  |
| DI3 / 5 | Input · GPIO11 · PQ.06 |  |
| GND_DI / 6 | Input return |  |
| DI4 / 7 | Input · GPIO13 · PN.01 |  |
| GND_DO / 8 | Output return |  |
| DO1 / 9 | PT.06 · I²S0 DOUT |  |
| GND_DO / 10 | Output return |  |
| DO2 / 11 | PT.07 · I²S0 DIN |  |
| GND_ISO / 12 | CAN reference |  |
| DO3 / 13 | PU.00 · I²S0 FS |  |
| CAN_H / 14 | CAN high |  |
| DO4 / 15 | PT.05 · I²S0 SCLK |  |
| CAN_L / 16 | CAN low |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/10a210f52a0157aca0203b2c9542d5125eaf829a8f6f04ed59af4a68fac98b59.svg) · J2   /   INDUSTRIAL I/O + CAN · connector positions · Seeed Studio · J201 V1.2 schematic sheets 3 and 20 and J20 series DI / DO / CAN usage table. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · reComputer Industrial J2011   /   J201 V1.2

**pinout image** · Seeed Studio · J201 V1.2 schematic sheets 3 and 20 and J20 series DI / DO / CAN usage table. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![reComputer Industrial J2011 reference preview](../../../../library/thumbs/10a210f52a0157aca0203b2c9542d5125eaf829a8f6f04ed59af4a68fac98b59.webp)](../../../../library/media/10a210f52a0157aca0203b2c9542d5125eaf829a8f6f04ed59af4a68fac98b59.svg)

[Open original reference](../../../../library/media/10a210f52a0157aca0203b2c9542d5125eaf829a8f6f04ed59af4a68fac98b59.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/10a210f52a0157aca0203b2c9542d5125eaf829a8f6f04ed59af4a68fac98b59.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_Industrial_J20_Hardware_Interfaces_Usage/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer Industrial J2011   /   J201 V1.2. This is an isolated industrial interface. GPIO labels describe internal routing only. Observe the separate input, output and CAN returns. Confirm the matching terminal block and load limits before wiring. Seeed’s guide and circuit sheet quote different output current limits. Confirm the rating with Seeed before applying a load.

Image revision: reComputer Industrial J2011   /   J201 V1.2

SHA-256: `10a210f52a0157aca0203b2c9542d5125eaf829a8f6f04ed59af4a68fac98b59`

## Hardware Overview (Ports)

**source reference** · Unreviewed source · PNG

[![reComputer Industrial J2011 reference preview](../../../../library/thumbs/29ed06a86870f5cbb2b973e5d9411e9d72c21c09becaa06b4b2a68e780e1061c.webp)](../../../../library/media/29ed06a86870f5cbb2b973e5d9411e9d72c21c09becaa06b4b2a68e780e1061c.png)

[Open original reference](../../../../library/media/29ed06a86870f5cbb2b973e5d9411e9d72c21c09becaa06b4b2a68e780e1061c.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer-Industrial/36.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_Industrial_J20_Hardware_Interfaces_Usage/)

Original source index: Hardware Overview (Ports). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `29ed06a86870f5cbb2b973e5d9411e9d72c21c09becaa06b4b2a68e780e1061c`

## Hardware Overview (Top)

**source reference** · Unreviewed source · JPG

[![reComputer Industrial J2011 reference preview](../../../../library/thumbs/76953265c758ed44001879e538fe850c024401b2311c9fa3598a5c213a57ea1d.webp)](../../../../library/media/76953265c758ed44001879e538fe850c024401b2311c9fa3598a5c213a57ea1d.jpg)

[Open original reference](../../../../library/media/76953265c758ed44001879e538fe850c024401b2311c9fa3598a5c213a57ea1d.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer-Industrial/4.jpg) · [Source 2](https://wiki.seeedstudio.com/reComputer_Industrial_Getting_Started/)

Original source index: Hardware Overview (Top). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `76953265c758ed44001879e538fe850c024401b2311c9fa3598a5c213a57ea1d`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
