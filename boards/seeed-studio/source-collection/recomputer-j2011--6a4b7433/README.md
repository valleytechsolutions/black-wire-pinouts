# reComputer J2011

**Seeed Studio** · Jetson Xavier NX

Revision: reComputer J2011   /   A206 · PCB rev. unspecified

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Xavier NX on A206 only. Use this map only for reComputer J2011.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-158f8749acec6e9ad7)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Hardware_Layout/)

- **hardware-guide / board**: [Seeed Studio · Jetson GPIO carrier compatibility](https://wiki.seeedstudio.com/reComputer_Jetson_GPIO/) · online
- **hardware-guide / board**: [Seeed Studio · A206 · contact assignments (PDF)](https://files.seeedstudio.com/products/114110049/A206%20carrier%20board%20pin%20description.pdf) · online
- **hardware-guide / board**: [Seeed Studio · Jetson-20-1 · Xavier NX carrier pin tables (PDF)](https://files.seeedstudio.com/wiki/recomputer-Jetson-20-1-H1/A206-carrier-board.pdf) · online
- **datasheet / board**: [reComputer J2011 product datasheet · SKU 110061363](https://files.seeedstudio.com/Bazaar/product_pdf/110061363.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Xavier NX on A206 only. Use this map only for reComputer J2011.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Hardware_Layout/)

## A206   /   40 contacts

reComputer J2011   /   A206 · PCB rev. unspecified. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Xavier NX on A206 only. Use this map only for reComputer J2011.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/adfe5e4be08550cf33179aa2eb2f8e6690ec085c9592e1e1cd484926f7311653.svg) · A206   /   40 contacts · connector positions · Seeed Studio · Jetson-20-1 PDF pp. 17–19 and A206 pin description pp. 10–11. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · reComputer J2011   /   A206 · PCB rev. unspecified

**pinout image** · Seeed Studio · Jetson-20-1 PDF pp. 17–19 and A206 pin description pp. 10–11. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![reComputer J2011 reference preview](../../../../library/thumbs/adfe5e4be08550cf33179aa2eb2f8e6690ec085c9592e1e1cd484926f7311653.webp)](../../../../library/media/adfe5e4be08550cf33179aa2eb2f8e6690ec085c9592e1e1cd484926f7311653.svg)

[Open original reference](../../../../library/media/adfe5e4be08550cf33179aa2eb2f8e6690ec085c9592e1e1cd484926f7311653.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/adfe5e4be08550cf33179aa2eb2f8e6690ec085c9592e1e1cd484926f7311653.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Hardware_Layout/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer J2011   /   A206 · PCB rev. unspecified. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Xavier NX on A206 only. Use this map only for reComputer J2011.

Image revision: reComputer J2011   /   A206 · PCB rev. unspecified

SHA-256: `adfe5e4be08550cf33179aa2eb2f8e6690ec085c9592e1e1cd484926f7311653`

## Hardware Overview (Back)

**source reference** · Unreviewed source · JPG

[![reComputer J2011 reference preview](../../../../library/thumbs/3287a3fe333dd75f3c263c6a3993ebdb90d21a27b44e82616dbf17584d8eb25e.webp)](../../../../library/media/3287a3fe333dd75f3c263c6a3993ebdb90d21a27b44e82616dbf17584d8eb25e.jpg)

[Open original reference](../../../../library/media/3287a3fe333dd75f3c263c6a3993ebdb90d21a27b44e82616dbf17584d8eb25e.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-Jetson-20-1-H1/Jetsonh02carriedboards.jpg) · [Source 2](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Hardware_Layout/)

Original source index: Hardware Overview (Back). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `3287a3fe333dd75f3c263c6a3993ebdb90d21a27b44e82616dbf17584d8eb25e`

## Hardware Overview (Front)

**source reference** · Unreviewed source · JPG

[![reComputer J2011 reference preview](../../../../library/thumbs/5b0844ef899ebd582173996010b637ce54d3344e7b64fdfdce401216bd09c301.webp)](../../../../library/media/5b0844ef899ebd582173996010b637ce54d3344e7b64fdfdce401216bd09c301.jpg)

[Open original reference](../../../../library/media/5b0844ef899ebd582173996010b637ce54d3344e7b64fdfdce401216bd09c301.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/recomputer-Jetson-20-1-H1/Jetsonh02carriedboard.jpg) · [Source 2](https://wiki.seeedstudio.com/reComputer_Jetson_Series_Hardware_Layout/)

Original source index: Hardware Overview (Front). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `5b0844ef899ebd582173996010b637ce54d3344e7b64fdfdce401216bd09c301`

## Pin Definition

**source reference** · Unreviewed source · PDF

[Open original reference](../../../../library/media/b8319b3bb9e31b6146dfd8f60d91364883df57cf07914d35fcac7d7896e8d1c4.pdf)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Pin Definition. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `b8319b3bb9e31b6146dfd8f60d91364883df57cf07914d35fcac7d7896e8d1c4`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
