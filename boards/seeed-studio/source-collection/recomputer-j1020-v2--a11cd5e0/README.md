# reComputer J1020 V2

**Seeed Studio** · Jetson Nano

Revision: reComputer J1020 V2   /   J202 · PCB rev. unspecified

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Read the external J10 net names. The schematic symbol also prints Raspberry Pi labels. Those numbers do not identify Jetson GPIOs.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-1aac133918fc097d3f)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_J1020v2_with_Jetson_getting_start/)

- **datasheet / board**: [Seeed Studio · reComputer J1020 V2 · SKU 110061441 · datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/110061441.pdf) · online
- **hardware-guide / board**: [Seeed Studio · Jetson GPIO carrier compatibility](https://wiki.seeedstudio.com/reComputer_Jetson_GPIO/) · online
- **hardware-guide / board**: [Seeed Studio · reComputer J1020 V2 · expansion guide (PDF)](https://files.seeedstudio.com/wiki/reComputer/reComputer-J1020-v2-datasheet.pdf) · online
- **schematic / board**: [Seeed Studio · J202 V1.0 · carrier schematic (PDF)](https://files.seeedstudio.com/wiki/reComputer-Jetson/reComputer%20J202_V1.0_SCH_PDF_240822.pdf) · online
- **hardware-guide / board**: [Seeed Studio · J202 · carrier pin functions (PDF)](https://files.seeedstudio.com/wiki/reComputer/reComputer-J202-carrier-board-datasheet.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Read the external J10 net names. The schematic symbol also prints Raspberry Pi labels. Those numbers do not identify Jetson GPIOs.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_J1020v2_with_Jetson_getting_start/)

## J10   /   J202 · 40 contacts

reComputer J1020 V2   /   J202 · PCB rev. unspecified. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Read the external J10 net names. The schematic symbol also prints Raspberry Pi labels. Those numbers do not identify Jetson GPIOs.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aad1430502adcdee27c48e4ab048862411e529e54429838f0e49a5b1274342a8.svg) · J10   /   J202 · 40 contacts · connector positions · Seeed Studio · J1020 V2 pp. 16–18 and J202 schematic p. 19. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · reComputer J1020 V2   /   J202 · PCB rev. unspecified

**pinout image** · Seeed Studio · J1020 V2 pp. 16–18 and J202 schematic p. 19. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![reComputer J1020 V2 reference preview](../../../../library/thumbs/aad1430502adcdee27c48e4ab048862411e529e54429838f0e49a5b1274342a8.webp)](../../../../library/media/aad1430502adcdee27c48e4ab048862411e529e54429838f0e49a5b1274342a8.svg)

[Open original reference](../../../../library/media/aad1430502adcdee27c48e4ab048862411e529e54429838f0e49a5b1274342a8.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aad1430502adcdee27c48e4ab048862411e529e54429838f0e49a5b1274342a8.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_J1020v2_with_Jetson_getting_start/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer J1020 V2   /   J202 · PCB rev. unspecified. 3.3 V signals. Port names follow the module table. Use one mux function per pin. Pins 3, 5, 27 and 28 are open-drain I²C lines. Check the selected pinmux and avoid loading the level shifters. Read the external J10 net names. The schematic symbol also prints Raspberry Pi labels. Those numbers do not identify Jetson GPIOs.

Image revision: reComputer J1020 V2   /   J202 · PCB rev. unspecified

SHA-256: `aad1430502adcdee27c48e4ab048862411e529e54429838f0e49a5b1274342a8`

## Hardware Overview (Back)

**source reference** · Unreviewed source · PNG

[![reComputer J1020 V2 reference preview](../../../../library/thumbs/f4cf988a88b0bdffa8f483ea4b3fc9e428510e5b1bcd71bd54991918a1fd0dc0.webp)](../../../../library/media/f4cf988a88b0bdffa8f483ea4b3fc9e428510e5b1bcd71bd54991918a1fd0dc0.png)

[Open original reference](../../../../library/media/f4cf988a88b0bdffa8f483ea4b3fc9e428510e5b1bcd71bd54991918a1fd0dc0.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Hardware Overview (Back). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `f4cf988a88b0bdffa8f483ea4b3fc9e428510e5b1bcd71bd54991918a1fd0dc0`

## Hardware Overview (Front)

**source reference** · Unreviewed source · PNG

[![reComputer J1020 V2 reference preview](../../../../library/thumbs/f0634edbb86265ac370af03b6ba5ee8efbb1044cd9d9c9d0712e5fea804e057c.webp)](../../../../library/media/f0634edbb86265ac370af03b6ba5ee8efbb1044cd9d9c9d0712e5fea804e057c.png)

[Open original reference](../../../../library/media/f0634edbb86265ac370af03b6ba5ee8efbb1044cd9d9c9d0712e5fea804e057c.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Hardware Overview (Front). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `f0634edbb86265ac370af03b6ba5ee8efbb1044cd9d9c9d0712e5fea804e057c`

## Pin Definition

**source reference** · Unreviewed source · PDF

[Open original reference](../../../../library/media/77e39d85a7d13544d39174b89884b15d6c79c292345191f1ca76e5d10569a44b.pdf)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Pin Definition. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `77e39d85a7d13544d39174b89884b15d6c79c292345191f1ca76e5d10569a44b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
