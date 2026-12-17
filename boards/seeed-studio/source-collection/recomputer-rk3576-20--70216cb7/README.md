# reComputer RK3576-20

**Seeed Studio** · RK3576

Revision: reComputer RK3576-20   /   V1.0 reference circuit

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-4eeb492918be405a72)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://www.seeedstudio.com/reComputer-RK3576-20-p-6816.html)

- **datasheet / board**: [Seeed Studio · reComputer RK3576-20 · system specifications p. 3 · datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/100062096.pdf) · online
- **schematic / board**: [Seeed Studio · RK3576 reference board V1.0 schematic (PDF)](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_rk3576/RECOMPUTER%20RK3576_V1.0_SCH_2026.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://www.seeedstudio.com/reComputer-RK3576-20-p-6816.html)

## J3   /   2 × 20   ·   2.54 mm

reComputer RK3576-20   /   V1.0 reference circuit. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

Numbered connector map. Locate J3 on the PCB and match pins 1 and 2 to the top pair. Read down each column. A cable plug can mirror this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | VSYS_3V3_EXP |  |
| 5V / 2 | VCC5V0_DEVICE_S0 |  |
| GPIO4_B4 / 3 | I²C3 SDA · M0 |  |
| 5V / 4 | VCC5V0_DEVICE_S0 |  |
| GPIO4_B5 / 5 | I²C3 SCL · M0 |  |
| GND / 6 | Ground |  |
| GPIO3_C6 / 7 | I²C3 interrupt |  |
| GPIO0_D4 / 8 | UART0 TX · debug |  |
| GND / 9 | Ground |  |
| GPIO0_D5 / 10 | UART0 RX · debug |  |
| GPIO4_A6 / 11 | CAN0 RX · M2 |  |
| GPIO4_A0 / 12 | UART3 TX · M1 |  |
| GPIO4_A4 / 13 | CAN0 TX · M2 |  |
| GND / 14 | Ground |  |
| GPIO2_B5 / 15 | Digital |  |
| GPIO4_A1 / 16 | UART3 RX · M1 |  |
| 3V3 / 17 | VSYS_3V3_EXP |  |
| GPIO0_C6 / 18 | Digital |  |
| GPIO3_D6 / 19 | SPI3 MOSI · UART5 CTSn |  |
| GND / 20 | Ground |  |
| GPIO3_D5 / 21 | SPI3 MISO · UART5 TX |  |
| GPIO2_B1 / 22 | Digital |  |
| GPIO3_D4 / 23 | SPI3 CLK · UART5 RX |  |
| GPIO3_D7 / 24 | SPI3 CS1 · UART5 RTSn |  |
| GND / 25 | Ground |  |
| GPIO0_C7 / 26 | Digital |  |
| GPIO3_B7 / 27 | I²C4 SDA · M3 |  |
| GPIO3_C0 / 28 | I²C4 SCL · M3 |  |
| GPIO3_C1 / 29 | Digital |  |
| GND / 30 | Ground |  |
| GPIO3_C4 / 31 | Digital |  |
| GPIO0_D3 / 32 | Digital |  |
| GPIO4_A7 / 33 | PWM2 CH6 · M0 |  |
| GND / 34 | Ground |  |
| GPIO0_C4 / 35 | Digital |  |
| GPIO4_C7 / 36 | Digital |  |
| GPIO0_C5 / 37 | Digital |  |
| GPIO3_A3 / 38 | CAN1 RX · M3 |  |
| GND / 39 | Ground |  |
| GPIO3_A2 / 40 | CAN1 TX · M3 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e5f2c9c7498258533509059bb80ec22e0ed0bd03a57e29770380e63c2794fcbb.svg) · J3   /   2 × 20   ·   2.54 mm · connector positions · Seeed Studio · RK3576 V1.0 reference schematic pp. 9, 16–17, 35 and 38, J3 and level shifters. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · reComputer RK3576-20   /   V1.0 reference circuit

**pinout image** · Seeed Studio · RK3576 V1.0 reference schematic pp. 9, 16–17, 35 and 38, J3 and level shifters. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![reComputer RK3576-20 reference preview](../../../../library/thumbs/e5f2c9c7498258533509059bb80ec22e0ed0bd03a57e29770380e63c2794fcbb.webp)](../../../../library/media/e5f2c9c7498258533509059bb80ec22e0ed0bd03a57e29770380e63c2794fcbb.svg)

[Open original reference](../../../../library/media/e5f2c9c7498258533509059bb80ec22e0ed0bd03a57e29770380e63c2794fcbb.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e5f2c9c7498258533509059bb80ec22e0ed0bd03a57e29770380e63c2794fcbb.svg) · [Source 2](https://www.seeedstudio.com/reComputer-RK3576-20-p-6816.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer RK3576-20   /   V1.0 reference circuit. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

Image revision: reComputer RK3576-20   /   V1.0 reference circuit

SHA-256: `e5f2c9c7498258533509059bb80ec22e0ed0bd03a57e29770380e63c2794fcbb`

## Dimensions

**source reference** · Unreviewed source · JPG

[![reComputer RK3576-20 reference preview](../../../../library/thumbs/8b65677b1cd638d7f7d35348266b3b8754eb8e36f0919f7ee202f1b27d4a9300.webp)](../../../../library/media/8b65677b1cd638d7f7d35348266b3b8754eb8e36f0919f7ee202f1b27d4a9300.jpg)

[Open original reference](../../../../library/media/8b65677b1cd638d7f7d35348266b3b8754eb8e36f0919f7ee202f1b27d4a9300.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://media-cdn.seeedstudio.com/media/catalog/product/6/-/6-recomputer-rk3576_1.jpg) · [Source 2](https://www.seeedstudio.com/reComputer-RK3576-20-p-6816.html)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8b65677b1cd638d7f7d35348266b3b8754eb8e36f0919f7ee202f1b27d4a9300`

## Hardware Overview (Front)

**source reference** · Unreviewed source · JPG

[![reComputer RK3576-20 reference preview](../../../../library/thumbs/bac1dca95ba34ab6eb186d2be2d5cd89a6ec9add7475673067f06f3d6a95463f.webp)](../../../../library/media/bac1dca95ba34ab6eb186d2be2d5cd89a6ec9add7475673067f06f3d6a95463f.jpg)

[Open original reference](../../../../library/media/bac1dca95ba34ab6eb186d2be2d5cd89a6ec9add7475673067f06f3d6a95463f.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer_RK/ai_lab/tutorials/2.jpg) · [Source 2](https://sensecraft.seeed.cc/ai-lab/tutorials/rk/getting-start/hardware-connection (linked from the product page's "Wiki & Learn" tab))

Original source index: Hardware Overview (Front). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `bac1dca95ba34ab6eb186d2be2d5cd89a6ec9add7475673067f06f3d6a95463f`

## Hardware Overview (Side)

**source reference** · Unreviewed source · JPG

[![reComputer RK3576-20 reference preview](../../../../library/thumbs/4bdc82a3adc695b226976e45a2a0af0489a15acf1728098c635cf986afd8772b.webp)](../../../../library/media/4bdc82a3adc695b226976e45a2a0af0489a15acf1728098c635cf986afd8772b.jpg)

[Open original reference](../../../../library/media/4bdc82a3adc695b226976e45a2a0af0489a15acf1728098c635cf986afd8772b.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer_RK/ai_lab/tutorials/1.jpg) · [Source 2](https://sensecraft.seeed.cc/ai-lab/tutorials/rk/getting-start/hardware-connection (linked from the product page's "Wiki & Learn" tab))

Original source index: Hardware Overview (Side). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `4bdc82a3adc695b226976e45a2a0af0489a15acf1728098c635cf986afd8772b`

## Interfaces

**source reference** · Unreviewed source · JPG

[![reComputer RK3576-20 reference preview](../../../../library/thumbs/68a5fda5054dcb7679a823257b93cbf3fdbca4a372cbd941ff0aaa7004e163c9.webp)](../../../../library/media/68a5fda5054dcb7679a823257b93cbf3fdbca4a372cbd941ff0aaa7004e163c9.jpg)

[Open original reference](../../../../library/media/68a5fda5054dcb7679a823257b93cbf3fdbca4a372cbd941ff0aaa7004e163c9.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://media-cdn.seeedstudio.com/media/catalog/product/1/0/10-recomputer-rk3576.jpg) · [Source 2](https://www.seeedstudio.com/reComputer-RK3576-20-p-6816.html)

Original source index: Interfaces. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `68a5fda5054dcb7679a823257b93cbf3fdbca4a372cbd941ff0aaa7004e163c9`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
