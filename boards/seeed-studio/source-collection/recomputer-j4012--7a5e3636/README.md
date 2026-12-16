# reComputer J4012

**Seeed Studio** · NVIDIA Jetson Orin NX

Revision: reComputer J4012 · J401 carrier

Coverage: Verify the connector ID, PCB revision, pin 1, and voltage first. Only named contacts are shown. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-1a27b9220305d01d61)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_J4012_Flash_Jetpack/)

- **connector-reference / connector**: [J401 carrier board datasheet, 40-pin J10 tables](https://files.seeedstudio.com/wiki/reComputer-J4012/reComputer-J401-datasheet.pdf#page=15) · online

Pages 15–17 of the J401 carrier datasheet document J10 by header pin number, module signal, default use and alternate function. A separate system datasheet identifies the J401 carrier fitted to the classic J4012. This is tabular supporting documentation.

Seeed Studio publisher-hosted original. Redistribution permission for this drawing was not established.

SHA-256 of manufacturer original: `be813a189bdf7c273741af87a7667e7b32f27c203685123661a4d60acb321e1b`

- **datasheet / board**: [Seeed reComputer J401 carrier board datasheet](https://files.seeedstudio.com/wiki/reComputer-J4012/reComputer-J401-datasheet.pdf) · online
- **datasheet / board**: [Seeed reComputer J4011/J4012 system datasheet](https://files.seeedstudio.com/products/NVIDIA/reComputer-J401x-datasheet.pdf) · online
- **hardware-guide / board**: [40-pin GPIO guide for reComputer Jetson systems](https://wiki.seeedstudio.com/reComputer_Jetson_GPIO/) · online

Verify the connector ID, PCB revision, pin 1, and voltage first. Only named contacts are shown. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_J4012_Flash_Jetpack/)

## J10  /  Module signals

reComputer J4012 · J401 carrier. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

Facing the carrier pins, rotate until pin 1 is upper left and pin 2 upper right. Read down the odd and even columns. Check the pin 1 mark first.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Power rail |  |
| 5V / 2 | Power rail |  |
| I2C1_SDA / 3 | I²C data |  |
| 5V / 4 | Power rail |  |
| I2C1_SCL / 5 | I²C clock |  |
| GND / 6 | Ground |  |
| GPIO09 / 7 | Digital I/O |  |
| UART1_TXD / 8 | UART transmit |  |
| GND / 9 | Ground |  |
| UART1_RXD / 10 | UART receive |  |
| UART1_RTS* / 11 | Request to send |  |
| I2S0_SCLK / 12 | Audio clock |  |
| SPI1_SCK / 13 | SPI clock |  |
| GND / 14 | Ground |  |
| GPIO12 / 15 | Digital I/O |  |
| SPI1_CSI1* / 16 | Chip select |  |
| CHECK 17 / 17 | Do not connect |  |
| SPI1_CSI0* / 18 | Chip select |  |
| SPI0_MOSI / 19 | SPI data out |  |
| GND / 20 | Ground |  |
| SPI0_MISO / 21 | SPI data in |  |
| SPI1_MISO / 22 | SPI data in |  |
| SPI0_SCK / 23 | SPI clock |  |
| SPI0_CS0* / 24 | Chip select |  |
| GND / 25 | Ground |  |
| SPI0_CS1* / 26 | Chip select |  |
| I2C0_SDA / 27 | I²C data |  |
| I2C0_SCL / 28 | I²C clock |  |
| GPIO01 / 29 | Digital I/O |  |
| GND / 30 | Ground |  |
| GPIO11 / 31 | Digital I/O |  |
| GPIO07 / 32 | Digital I/O |  |
| GPIO13 / 33 | Digital I/O |  |
| GND / 34 | Ground |  |
| I2S0_FS / 35 | Frame sync |  |
| UART1_CTS* / 36 | Clear to send |  |
| SPI1_MOSI / 37 | SPI data out |  |
| I2S0_DIN / 38 | Audio data in |  |
| GND / 39 | Ground |  |
| I2S0_DOUT / 40 | Audio data out |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7deefa1fd5eca2506ef840ad06a7e5815b8119032f8bd1d96d8a13f95849fe1f.svg) · J10  /  Module signals · connector positions · Seeed Studio · J10 expansion header · p. 17. Connector order and signals reviewed on 2026-12-16. No electrical tests. Position 17 is unresolved. Leave it disconnected.

## Connector map · reComputer J4012 · J401 carrier

**pinout image** · Seeed Studio · J10 expansion header · p. 17. Connector order and signals reviewed on 2026-12-16. No electrical tests. Position 17 is unresolved. Leave it disconnected. · SVG

[![reComputer J4012 reference preview](../../../../library/thumbs/7deefa1fd5eca2506ef840ad06a7e5815b8119032f8bd1d96d8a13f95849fe1f.webp)](../../../../library/media/7deefa1fd5eca2506ef840ad06a7e5815b8119032f8bd1d96d8a13f95849fe1f.svg)

[Open original reference](../../../../library/media/7deefa1fd5eca2506ef840ad06a7e5815b8119032f8bd1d96d8a13f95849fe1f.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7deefa1fd5eca2506ef840ad06a7e5815b8119032f8bd1d96d8a13f95849fe1f.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_J4012_Flash_Jetpack/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer J4012 · J401 carrier. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

Image revision: reComputer J4012 · J401 carrier

SHA-256: `7deefa1fd5eca2506ef840ad06a7e5815b8119032f8bd1d96d8a13f95849fe1f`

## Pin Functions

**source reference** · Unreviewed source · PNG

[![reComputer J4012 reference preview](../../../../library/thumbs/57f8ccca04ebb18d692c0519cc7fbad0cb929f35f207c67d852c88ee8fab1483.webp)](../../../../library/media/57f8ccca04ebb18d692c0519cc7fbad0cb929f35f207c67d852c88ee8fab1483.png)

[Open original reference](../../../../library/media/57f8ccca04ebb18d692c0519cc7fbad0cb929f35f207c67d852c88ee8fab1483.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Pin Functions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `57f8ccca04ebb18d692c0519cc7fbad0cb929f35f207c67d852c88ee8fab1483`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
