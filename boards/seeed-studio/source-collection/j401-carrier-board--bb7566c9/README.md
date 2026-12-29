# J401 Carrier Board

**Seeed Studio** · Source collection

Revision: reComputer J401 carrier

Coverage: Verify the connector ID, PCB revision, pin 1, and voltage first. Only named contacts are shown. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-117e877111f3bbb924)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/J401_carrierboard_Hardware_Interfaces_Usage/)

- **hardware-guide / board**: [reComputer J4011 / J4012 · J401 carrier, pp. 4–23](https://files.seeedstudio.com/products/NVIDIA/reComputer-J401x-datasheet.pdf) · online
- **datasheet / board**: [reComputer J401 carrier board datasheet](https://files.seeedstudio.com/wiki/reComputer-J4012/reComputer-J401-datasheet.pdf) · online
- **schematic / board**: [reComputer J401 carrier schematic · V1.0](https://files.seeedstudio.com/wiki/J401/reComputer_J401_SCH_V1.0.pdf) · online

Verify the connector ID, PCB revision, pin 1, and voltage first. Only named contacts are shown. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/J401_carrierboard_Hardware_Interfaces_Usage/)

## J10  /  Module signals

reComputer J401 carrier. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c3afbbf767602243c2eef2ca4bb35c562191caa3826769ee5cbaad2874dab0e0.svg) · J10  /  Module signals · connector positions · Seeed Studio · J10 expansion header · p. 15. Connector order and signals reviewed on 2026-12-16. No electrical tests. Position 17 is unresolved. Leave it disconnected.

## Connector map · reComputer J401 carrier

**pinout image** · Seeed Studio · J10 expansion header · p. 15. Connector order and signals reviewed on 2026-12-16. No electrical tests. Position 17 is unresolved. Leave it disconnected. · SVG

[![J401 Carrier Board reference preview](../../../../library/thumbs/c3afbbf767602243c2eef2ca4bb35c562191caa3826769ee5cbaad2874dab0e0.webp)](../../../../library/media/c3afbbf767602243c2eef2ca4bb35c562191caa3826769ee5cbaad2874dab0e0.svg)

[Open original reference](../../../../library/media/c3afbbf767602243c2eef2ca4bb35c562191caa3826769ee5cbaad2874dab0e0.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c3afbbf767602243c2eef2ca4bb35c562191caa3826769ee5cbaad2874dab0e0.svg) · [Source 2](https://wiki.seeedstudio.com/J401_carrierboard_Hardware_Interfaces_Usage/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer J401 carrier. Pin 17 unresolved. Seeed’s carrier PDF shows a 3.3 V rail but the interface wiki says GPIO. Leave it disconnected. Names follow the PDF. Check multiplexing.

Image revision: reComputer J401 carrier

SHA-256: `c3afbbf767602243c2eef2ca4bb35c562191caa3826769ee5cbaad2874dab0e0`

## Hardware Overview

**source reference** · Unreviewed source · JPG

[![J401 Carrier Board reference preview](../../../../library/thumbs/48e8827c5136a2a503fd3b18378be6a97f948a96d1e9fcf5b421568503a598f6.webp)](../../../../library/media/48e8827c5136a2a503fd3b18378be6a97f948a96d1e9fcf5b421568503a598f6.jpg)

[Open original reference](../../../../library/media/48e8827c5136a2a503fd3b18378be6a97f948a96d1e9fcf5b421568503a598f6.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://wdcdn.qpic.cn/MTY4ODg1NTkyNTI4NTE1NA_356376_xs4inuEPMdjVeyj__1679475367?w=1200&h=1335) · [Source 2](https://wiki.seeedstudio.com/J401_carrierboard_Hardware_Interfaces_Usage/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `48e8827c5136a2a503fd3b18378be6a97f948a96d1e9fcf5b421568503a598f6`

## Pin Functions (Control Header)

**source reference** · Unreviewed source · PNG

[![J401 Carrier Board reference preview](../../../../library/thumbs/563ea3413fbef33ef74f608e597a85b20a309308eb5e4211c8d5d3a23b926e9c.webp)](../../../../library/media/563ea3413fbef33ef74f608e597a85b20a309308eb5e4211c8d5d3a23b926e9c.png)

[Open original reference](../../../../library/media/563ea3413fbef33ef74f608e597a85b20a309308eb5e4211c8d5d3a23b926e9c.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer-J4012/1.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_J4012_Flash_Jetpack/)

Original source index: Pin Functions (Control Header). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `563ea3413fbef33ef74f608e597a85b20a309308eb5e4211c8d5d3a23b926e9c`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
