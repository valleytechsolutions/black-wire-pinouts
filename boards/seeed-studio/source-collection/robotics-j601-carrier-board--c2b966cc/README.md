# Robotics J601 Carrier Board

**Seeed Studio** · NVIDIA Jetson AGX Thor

Revision: Robotics J601 Carrier Board   /   J601 V1.0

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. Use J17 for outputs. The V1.0 schematic and Seeed wiki correct the datasheet heading on page 51. J14 is I²S. The 3.3 V signals pass through direction-controlled level shifters. SPI names identify shared module pads.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-f4f10eb1386711951c)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/jetson/recomputer_robotics_j601/hardware_and_interface_usage/)

- **schematic / board**: [Seeed Studio · J601 V1.0 schematic · J20 and J17 on p. 33 (PDF)](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer%20J601%20Carrier%20Board_V1.0_SCH_260612.pdf) · online
- **datasheet / board**: [Seeed Studio · J601 carrier datasheet · GPO heading corrected by Seeed wiki (PDF)](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_J601_datasheet.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. Use J17 for outputs. The V1.0 schematic and Seeed wiki correct the datasheet heading on page 51. J14 is I²S. The 3.3 V signals pass through direction-controlled level shifters. SPI names identify shared module pads.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/jetson/recomputer_robotics_j601/hardware_and_interface_usage/)

## J20   /   DIGITAL INPUTS

Robotics J601 Carrier Board   /   J601 V1.0. Use J17 for outputs. The V1.0 schematic and Seeed wiki correct the datasheet heading on page 51. J14 is I²S. The 3.3 V signals pass through direction-controlled level shifters. SPI names identify shared module pads.

Match the six-contact GH-1.25 sockets by designator. Each row runs from pin 1 (3V3) toward pin 6 (GND). Confirm the pin 1 mark on the board.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply |  |
| GPI_1 / 2 | D62 · SPI2_MISO |  |
| GPI_2 / 3 | J6 · GPIO64 |  |
| GPI_3 / 4 | J7 · GPIO65 |  |
| GPI_4 / 5 | G6 · GPIO49 |  |
| GND / 6 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04.svg) · J20   /   DIGITAL INPUTS · connector positions · Seeed Studio · J601 Hardware & I/O GPIO table, V1.0 schematic p. 33 and carrier datasheet pp. 50–51. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## J17   /   DIGITAL OUTPUTS

Robotics J601 Carrier Board   /   J601 V1.0. Use J17 for outputs. The V1.0 schematic and Seeed wiki correct the datasheet heading on page 51. J14 is I²S. The 3.3 V signals pass through direction-controlled level shifters. SPI names identify shared module pads.

Match the six-contact GH-1.25 sockets by designator. Each row runs from pin 1 (3V3) toward pin 6 (GND). Confirm the pin 1 mark on the board.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply |  |
| GPO_1 / 2 | G7 · GPIO13 |  |
| GPO_2 / 3 | D60 · SPI2_CS0_N |  |
| GPO_3 / 4 | E61 · SPI2_CLK |  |
| GPO_4 / 5 | F60 · SPI2_MOSI |  |
| GND / 6 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04.svg) · J17   /   DIGITAL OUTPUTS · connector positions · Seeed Studio · J601 Hardware & I/O GPIO table, V1.0 schematic p. 33 and carrier datasheet pp. 50–51. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · Robotics J601 Carrier Board   /   J601 V1.0

**pinout image** · Seeed Studio · J601 Hardware & I/O GPIO table, V1.0 schematic p. 33 and carrier datasheet pp. 50–51. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![Robotics J601 Carrier Board reference preview](../../../../library/thumbs/fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04.webp)](../../../../library/media/fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04.svg)

[Open original reference](../../../../library/media/fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04.svg) · [Source 2](https://wiki.seeedstudio.com/jetson/recomputer_robotics_j601/hardware_and_interface_usage/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Robotics J601 Carrier Board   /   J601 V1.0. Use J17 for outputs. The V1.0 schematic and Seeed wiki correct the datasheet heading on page 51. J14 is I²S. The 3.3 V signals pass through direction-controlled level shifters. SPI names identify shared module pads.

Image revision: Robotics J601 Carrier Board   /   J601 V1.0

SHA-256: `fc449d2b8b23bf1e73d13a456a6280da0246aeeaaf5d7d78dd2494ab852ecd04`

## Pin Definition Table (DB9 RS232-RS422-RS485)

**source reference** · Unreviewed source · PNG

[![Robotics J601 Carrier Board reference preview](../../../../library/thumbs/47113be38d8fe05f4f8e4861086d0ec3f0a2eaa9240371adf19db19a380cbaa4.webp)](../../../../library/media/47113be38d8fe05f4f8e4861086d0ec3f0a2eaa9240371adf19db19a380cbaa4.png)

[Open original reference](../../../../library/media/47113be38d8fe05f4f8e4861086d0ec3f0a2eaa9240371adf19db19a380cbaa4.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Pin Definition Table (DB9 RS232-RS422-RS485). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `47113be38d8fe05f4f8e4861086d0ec3f0a2eaa9240371adf19db19a380cbaa4`

## Pin Definition Table (RS-485 Connector)

**source reference** · Unreviewed source · PNG

[![Robotics J601 Carrier Board reference preview](../../../../library/thumbs/bcdcd9936ea1246fe6134512ddce2d75f4b88959874f547df101d7e7ef7e2f9b.webp)](../../../../library/media/bcdcd9936ea1246fe6134512ddce2d75f4b88959874f547df101d7e7ef7e2f9b.png)

[Open original reference](../../../../library/media/bcdcd9936ea1246fe6134512ddce2d75f4b88959874f547df101d7e7ef7e2f9b.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Pin Definition Table (RS-485 Connector). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `bcdcd9936ea1246fe6134512ddce2d75f4b88959874f547df101d7e7ef7e2f9b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
