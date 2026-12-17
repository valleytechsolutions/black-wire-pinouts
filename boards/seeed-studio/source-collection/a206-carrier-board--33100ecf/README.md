# A206 Carrier Board

**Seeed Studio** · Jetson

Revision: A206 carrier   /   40-pin expansion · PCB rev. unspecified

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Use the A206 carrier table only. Match your installed Jetson module.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-ea5a9400b09023d4d4)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Introduction/)

- **hardware-guide / board**: [Seeed Studio · Jetson GPIO carrier compatibility](https://wiki.seeedstudio.com/reComputer_Jetson_GPIO/) · online
- **hardware-guide / board**: [Seeed Studio · A206 · contact assignments (PDF)](https://files.seeedstudio.com/products/114110049/A206%20carrier%20board%20pin%20description.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Use the A206 carrier table only. Match your installed Jetson module.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Introduction/)

## A206   /   40 contacts

A206 carrier   /   40-pin expansion · PCB rev. unspecified. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Use the A206 carrier table only. Match your installed Jetson module.

Numbered header key. Find the marked pin 1 and verify the pin 2 side. Read odd numbers down the left and even numbers down the right. Do not count from an unmarked edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail |  |
| 5V / 2 | 5 V rail |  |
| I2C1_SDA / 3 | Data · open drain |  |
| 5V / 4 | 5 V rail |  |
| I2C1_SCL / 5 | Clock · open drain |  |
| GND / 6 | Ground |  |
| GPIO09 / 7 | PS.04 · Audio MCLK |  |
| UART1_TXD / 8 | PR.02 · TX |  |
| GND / 9 | Ground |  |
| UART1_RXD / 10 | PR.03 · RX |  |
| UART1_RTS / 11 | PR.04 · RTS |  |
| I2S0_SCLK / 12 | PT.05 · Bit clock |  |
| SPI1_SCK / 13 | PY.00 · Clock |  |
| GND / 14 | Ground |  |
| GPIO12 / 15 | PCC.04 · Digital I/O |  |
| SPI1_CS1 / 16 | PY.04 · Select 1 |  |
| 3V3 / 17 | 3.3 V rail |  |
| SPI1_CS0 / 18 | PY.03 · Select 0 |  |
| SPI0_MOSI / 19 | PZ.05 · Data out |  |
| GND / 20 | Ground |  |
| SPI0_MISO / 21 | PZ.04 · Data in |  |
| SPI1_MISO / 22 | PY.01 · Data in |  |
| SPI0_SCK / 23 | PZ.03 · Clock |  |
| SPI0_CS0 / 24 | PZ.06 · Select 0 |  |
| GND / 25 | Ground |  |
| SPI0_CS1 / 26 | PZ.07 · Select 1 |  |
| I2C0_SDA / 27 | PDD.00 · Data |  |
| I2C0_SCL / 28 | PCC.07 · Clock |  |
| GPIO01 / 29 | PQ.05 · GP clock 0 |  |
| GND / 30 | Ground |  |
| GPIO11 / 31 | PQ.06 · GP clock 1 |  |
| GPIO07 / 32 | PR.00 · PWM |  |
| GPIO13 / 33 | PN.01 · PWM |  |
| GND / 34 | Ground |  |
| I2S0_FS / 35 | PU.00 · Frame sync |  |
| UART1_CTS / 36 | PR.05 · CTS |  |
| SPI1_MOSI / 37 | PY.02 · Data out |  |
| I2S0_DIN / 38 | PT.07 · Audio in |  |
| GND / 39 | Ground |  |
| I2S0_DOUT / 40 | PT.06 · Audio out |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4a1d3de22718438014c24bf002a7020cb4599f307adccf08c11625cd6a302777.svg) · A206   /   40 contacts · connector positions · Seeed Studio · A206 pin description pp. 10–11. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · A206 carrier   /   40-pin expansion · PCB rev. unspecified

**pinout image** · Seeed Studio · A206 pin description pp. 10–11. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![A206 Carrier Board reference preview](../../../../library/thumbs/4a1d3de22718438014c24bf002a7020cb4599f307adccf08c11625cd6a302777.webp)](../../../../library/media/4a1d3de22718438014c24bf002a7020cb4599f307adccf08c11625cd6a302777.svg)

[Open original reference](../../../../library/media/4a1d3de22718438014c24bf002a7020cb4599f307adccf08c11625cd6a302777.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4a1d3de22718438014c24bf002a7020cb4599f307adccf08c11625cd6a302777.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Introduction/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

A206 carrier   /   40-pin expansion · PCB rev. unspecified. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Use the A206 carrier table only. Match your installed Jetson module.

Image revision: A206 carrier   /   40-pin expansion · PCB rev. unspecified

SHA-256: `4a1d3de22718438014c24bf002a7020cb4599f307adccf08c11625cd6a302777`

## Hardware Overview (Back)

**source reference** · Unreviewed source · PNG

[![A206 Carrier Board reference preview](../../../../library/thumbs/9d0bdce2b4c0abbc782e40ff1e3b9c3d6e1162e3f5179e2a1db1c499cc463ff6.webp)](../../../../library/media/9d0bdce2b4c0abbc782e40ff1e3b9c3d6e1162e3f5179e2a1db1c499cc463ff6.png)

[Open original reference](../../../../library/media/9d0bdce2b4c0abbc782e40ff1e3b9c3d6e1162e3f5179e2a1db1c499cc463ff6.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-Jetson-20-1-H1/frontview5.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Introduction/)

Original source index: Hardware Overview (Back). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `9d0bdce2b4c0abbc782e40ff1e3b9c3d6e1162e3f5179e2a1db1c499cc463ff6`

## Hardware Overview (Ports)

**source reference** · Unreviewed source · PNG

[![A206 Carrier Board reference preview](../../../../library/thumbs/62b863bc813b0cf1d2aa77c7a83303899346635de55b6bbe64fb8820a3dd98b4.webp)](../../../../library/media/62b863bc813b0cf1d2aa77c7a83303899346635de55b6bbe64fb8820a3dd98b4.png)

[Open original reference](../../../../library/media/62b863bc813b0cf1d2aa77c7a83303899346635de55b6bbe64fb8820a3dd98b4.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-Jetson-20-1-H1/jetson-h01mark.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Introduction/)

Original source index: Hardware Overview (Ports). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `62b863bc813b0cf1d2aa77c7a83303899346635de55b6bbe64fb8820a3dd98b4`

## Hardware Overview (Top)

**source reference** · Unreviewed source · PNG

[![A206 Carrier Board reference preview](../../../../library/thumbs/8f41f85b5cede887df18e7fd0308f15d55ff139105e0c4c6ed3fd25dd40144e9.webp)](../../../../library/media/8f41f85b5cede887df18e7fd0308f15d55ff139105e0c4c6ed3fd25dd40144e9.png)

[Open original reference](../../../../library/media/8f41f85b5cede887df18e7fd0308f15d55ff139105e0c4c6ed3fd25dd40144e9.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer-Jetson-Nano/J202-b.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_J1020_A206_Flash_JetPack/)

Original source index: Hardware Overview (Top). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8f41f85b5cede887df18e7fd0308f15d55ff139105e0c4c6ed3fd25dd40144e9`

## Pin Definition

**source reference** · Unreviewed source · PDF

[Open original reference](../../../../library/media/5662324ce759e1a4043775e89f8a7f65971b8f0efb745e4e2c67b9eb1a36f832.pdf)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer-Jetson/reComputer-Jetson-J1020-w_o-power-adapter-datasheet.pdf) · [Source 2](https://wiki.seeedstudio.com/reComputer_J1020_A206_Flash_JetPack/)

Original source index: Pin Definition. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `5662324ce759e1a4043775e89f8a7f65971b8f0efb745e4e2c67b9eb1a36f832`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
