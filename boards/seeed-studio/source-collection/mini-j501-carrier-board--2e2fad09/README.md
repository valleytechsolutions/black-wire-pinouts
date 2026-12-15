# Mini J501 Carrier Board

**Seeed Studio** · NVIDIA Jetson AGX Orin (carrier)

Revision: reComputer Mini J501 Carrier Board · Jetson AGX Orin · verify PCB revision

Coverage: Mini J501 only. J6 and J7 carry isolated CAN. J9 is I²S. J12 is input and J14 is output. J14 lists UART module names but the default direction is general-purpose output. J8 omitted because the RS485 A/B labels conflict. Check current limits separately.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-452a66d3eb8fbd3417)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/)

- **connector-reference / connector**: [J6 and J7 · CAN · p. 29](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf#page=29) · online

Two four-contact GH-1.25 sockets. J6 is CAN0 and J7 is CAN1. Each has pin 1 on the left.

© 2008–2025 Seeed Technology Co., Ltd. All rights reserved. Manufacturer-hosted PDF link only.

SHA-256 of manufacturer original: `a17446577e5bcb5bbdd3df0c1e79875aa3e7bd3e8301a2f827d9abe5e5ad21af`

- **connector-reference / connector**: [J9 · I²S · p. 31](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf#page=31) · online

GH-1.25 socket for I²S port 2. This is a level-shifted interface.

© 2008–2025 Seeed Technology Co., Ltd. All rights reserved. Manufacturer-hosted PDF link only.

SHA-256 of manufacturer original: `a17446577e5bcb5bbdd3df0c1e79875aa3e7bd3e8301a2f827d9abe5e5ad21af`

- **connector-reference / connector**: [J12 · GPI · p. 32](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf#page=32) · online

GH-1.25 socket. Four 3.3 V inputs. Do not use the J14 output map here.

© 2008–2025 Seeed Technology Co., Ltd. All rights reserved. Manufacturer-hosted PDF link only.

SHA-256 of manufacturer original: `a17446577e5bcb5bbdd3df0c1e79875aa3e7bd3e8301a2f827d9abe5e5ad21af`

- **connector-reference / connector**: [J14 · GPO · p. 33](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf#page=33) · online

GH-1.25 socket. Four 3.3 V outputs. The module signal names do not imply an active UART.

© 2008–2025 Seeed Technology Co., Ltd. All rights reserved. Manufacturer-hosted PDF link only.

SHA-256 of manufacturer original: `a17446577e5bcb5bbdd3df0c1e79875aa3e7bd3e8301a2f827d9abe5e5ad21af`

- **datasheet / board**: [reComputer Mini J501 carrier board datasheet](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf) · online

Mini J501 only. J6 and J7 carry isolated CAN. J9 is I²S. J12 is input and J14 is output. J14 lists UART module names but the default direction is general-purpose output. J8 omitted because the RS485 A/B labels conflict. Check current limits separately.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/)

## J6 · CAN0

Two four-contact GH-1.25 sockets. J6 is CAN0 and J7 is CAN1. Each has pin 1 on the left.

Look into the carrier socket, latch above the contacts. Pin 1 is on the left in the drawing. Do not mirror the cable end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| CAN0_L_ISO / 2 | Isolated CAN low |  |
| CAN0_H_ISO / 3 | Isolated CAN high |  |
| 5V / 4 | Supply |  |

[Source evidence](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf) · PDF p. 29 · J6 · CAN0 · Mating face and numbered endpoints checked against the signal tables in the 34-page Mini J501 carrier datasheet. No bench test.

## J7 · CAN1

Two four-contact GH-1.25 sockets. J6 is CAN0 and J7 is CAN1. Each has pin 1 on the left.

Look into the carrier socket, latch above the contacts. Pin 1 is on the left in the drawing. Do not mirror the cable end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| CAN1_L_ISO / 2 | Isolated CAN low |  |
| CAN1_H_ISO / 3 | Isolated CAN high |  |
| 5V / 4 | Supply |  |

[Source evidence](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf) · PDF p. 29 · J7 · CAN1 · Mating face and numbered endpoints checked against the signal tables in the 34-page Mini J501 carrier datasheet. No bench test.

## J9 · I²S

GH-1.25 socket for I²S port 2. This is a level-shifted interface.

Look into the carrier socket, latch above the contacts. Pin 1 is on the left in the drawing. Do not mirror the cable end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply |  |
| I2S2_DIN / 2 | Audio data input |  |
| I2S2_FS / 3 | Left/right clock |  |
| I2S2_CLK / 4 | Clock |  |
| I2S2_DOUT / 5 | Audio data output |  |
| GND / 6 | Ground |  |

[Source evidence](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf) · PDF p. 31 · J9 · I²S · Mating face and numbered endpoints checked against the signal tables in the 34-page Mini J501 carrier datasheet. No bench test.

## J12 · GPI

GH-1.25 socket. Four 3.3 V inputs. Do not use the J14 output map here.

Look into the carrier socket, latch above the contacts. Pin 1 is on the left in the drawing. Do not mirror the cable end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply |  |
| GPI_1 / 2 | Input · module GPIO17 |  |
| GPI_2 / 3 | Input · module GPIO18 |  |
| GPI_3 / 4 | Input · module GPIO19 |  |
| GPI_4 / 5 | Input · module GPIO33 |  |
| GND / 6 | Ground |  |

[Source evidence](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf) · PDF p. 32 · J12 · GPI · Mating face and numbered endpoints checked against the signal tables in the 34-page Mini J501 carrier datasheet. No bench test.

## J14 · GPO

GH-1.25 socket. Four 3.3 V outputs. The module signal names do not imply an active UART.

Look into the carrier socket, latch above the contacts. Pin 1 is on the left in the drawing. Do not mirror the cable end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply |  |
| GPO_1 / 2 | Output · module UART1_TX |  |
| GPO_2 / 3 | Output · module UART1_RTS |  |
| GPO_3 / 4 | Output · module UART1_RX |  |
| GPO_4 / 5 | Output · module UART1_CTS |  |
| GND / 6 | Ground |  |

[Source evidence](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_mini_J501_datasheet.pdf) · PDF p. 33 · J14 · GPO · Mating face and numbered endpoints checked against the signal tables in the 34-page Mini J501 carrier datasheet. No bench test.

## Hardware Overview (Bottom)

**source reference** · Unreviewed source · PNG

[![Mini J501 Carrier Board reference preview](../../../../library/thumbs/c7880f6b7f72796f6fec33aa3097d63c47a0c7f753b0747fba0fab5fdeb5f594.webp)](../../../../library/media/c7880f6b7f72796f6fec33aa3097d63c47a0c7f753b0747fba0fab5fdeb5f594.png)

[Open original reference](../../../../library/media/c7880f6b7f72796f6fec33aa3097d63c47a0c7f753b0747fba0fab5fdeb5f594.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-j501-mini/bottom.png) · [Source 2](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/)

Original source index: Hardware Overview (Bottom). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `c7880f6b7f72796f6fec33aa3097d63c47a0c7f753b0747fba0fab5fdeb5f594`

## Hardware Overview (Ports)

**source reference** · Unreviewed source · PNG

[![Mini J501 Carrier Board reference preview](../../../../library/thumbs/82909e71baf9d55faf5eedd6da75714267a367f0ca05c9cfb2ad9cfa5e0ee81d.webp)](../../../../library/media/82909e71baf9d55faf5eedd6da75714267a367f0ca05c9cfb2ad9cfa5e0ee81d.png)

[Open original reference](../../../../library/media/82909e71baf9d55faf5eedd6da75714267a367f0ca05c9cfb2ad9cfa5e0ee81d.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-j501-mini/gmsl-Interface.png) · [Source 2](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/)

Original source index: Hardware Overview (Ports). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `82909e71baf9d55faf5eedd6da75714267a367f0ca05c9cfb2ad9cfa5e0ee81d`

## Hardware Overview (Side)

**source reference** · Unreviewed source · PNG

[![Mini J501 Carrier Board reference preview](../../../../library/thumbs/bdf79bde446bd891c58d11d34734f2891585b225c4a23e9b28f3b86a974450b2.webp)](../../../../library/media/bdf79bde446bd891c58d11d34734f2891585b225c4a23e9b28f3b86a974450b2.png)

[Open original reference](../../../../library/media/bdf79bde446bd891c58d11d34734f2891585b225c4a23e9b28f3b86a974450b2.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-j501-mini/side.png) · [Source 2](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/)

Original source index: Hardware Overview (Side). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `bdf79bde446bd891c58d11d34734f2891585b225c4a23e9b28f3b86a974450b2`

## Hardware Overview (Top)

**source reference** · Unreviewed source · PNG

[![Mini J501 Carrier Board reference preview](../../../../library/thumbs/742b909bcfea849c638d17f2150820d66c59e3ff1b60d846cd15cb695bf1938b.webp)](../../../../library/media/742b909bcfea849c638d17f2150820d66c59e3ff1b60d846cd15cb695bf1938b.png)

[Open original reference](../../../../library/media/742b909bcfea849c638d17f2150820d66c59e3ff1b60d846cd15cb695bf1938b.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-j501-mini/top.png) · [Source 2](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/)

Original source index: Hardware Overview (Top). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `742b909bcfea849c638d17f2150820d66c59e3ff1b60d846cd15cb695bf1938b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
