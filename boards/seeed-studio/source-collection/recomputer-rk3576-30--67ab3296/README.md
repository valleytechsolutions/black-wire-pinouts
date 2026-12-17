# reComputer RK3576-30

**Seeed Studio** · RK3576

Revision: reComputer RK3576-30   /   V1.0 reference circuit

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-fd10e45093cc77bb26)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html)

- **schematic / board**: [Seeed Studio · RK3576 reference board V1.0 schematic (PDF)](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_rk3576/RECOMPUTER%20RK3576_V1.0_SCH_2026.pdf) · online
- **hardware-guide / board**: [Seeed Studio · RK3576-30 · SKU 100052518 · product features pp. 2–3 (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/100052518.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html)

## J3   /   2 × 20   ·   2.54 mm

reComputer RK3576-30   /   V1.0 reference circuit. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b7cd8f2f702837eddedafa5f752dcaef395059d4c4cee94b79d24f8313b3ebfc.svg) · J3   /   2 × 20   ·   2.54 mm · connector positions · Seeed Studio · RK3576 V1.0 reference schematic pp. 9, 16–17, 35 and 38, J3 and level shifters. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · reComputer RK3576-30   /   V1.0 reference circuit

**pinout image** · Seeed Studio · RK3576 V1.0 reference schematic pp. 9, 16–17, 35 and 38, J3 and level shifters. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![reComputer RK3576-30 reference preview](../../../../library/thumbs/b7cd8f2f702837eddedafa5f752dcaef395059d4c4cee94b79d24f8313b3ebfc.webp)](../../../../library/media/b7cd8f2f702837eddedafa5f752dcaef395059d4c4cee94b79d24f8313b3ebfc.svg)

[Open original reference](../../../../library/media/b7cd8f2f702837eddedafa5f752dcaef395059d4c4cee94b79d24f8313b3ebfc.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b7cd8f2f702837eddedafa5f752dcaef395059d4c4cee94b79d24f8313b3ebfc.svg) · [Source 2](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

reComputer RK3576-30   /   V1.0 reference circuit. Use only with the J3 carrier. Pins 8 and 10 serve debug UART0. Shared SPI3 and UART5 routes also reach the optional radio interface. I²C4 shares the expander bus. CAN TX and RX are controller signals requiring a transceiver. The header symbol’s nPi names differ from these Rockchip GPIOs.

Image revision: reComputer RK3576-30   /   V1.0 reference circuit

SHA-256: `b7cd8f2f702837eddedafa5f752dcaef395059d4c4cee94b79d24f8313b3ebfc`

## Dimensions

**source reference** · Unreviewed source · JPG

[![reComputer RK3576-30 reference preview](../../../../library/thumbs/15ee9687a73b5b07a4431ab877853d65c62611240ee9c24eb1f2b09541435212.webp)](../../../../library/media/15ee9687a73b5b07a4431ab877853d65c62611240ee9c24eb1f2b09541435212.jpg)

[Open original reference](../../../../library/media/15ee9687a73b5b07a4431ab877853d65c62611240ee9c24eb1f2b09541435212.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://media-cdn.seeedstudio.com/media/catalog/product/6/-/6-recomputer-rk3576.jpg) · [Source 2](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `15ee9687a73b5b07a4431ab877853d65c62611240ee9c24eb1f2b09541435212`

## Interfaces

**source reference** · Unreviewed source · JPG

[![reComputer RK3576-30 reference preview](../../../../library/thumbs/1f26705cd4e232d488332c805bb60561ef8da728dd02fb9d0caa08882dfcc841.webp)](../../../../library/media/1f26705cd4e232d488332c805bb60561ef8da728dd02fb9d0caa08882dfcc841.jpg)

[Open original reference](../../../../library/media/1f26705cd4e232d488332c805bb60561ef8da728dd02fb9d0caa08882dfcc841.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://media-cdn.seeedstudio.com/media/catalog/product/1/0/10-recomputer-rk3576_1.jpg) · [Source 2](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html)

Original source index: Interfaces. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `1f26705cd4e232d488332c805bb60561ef8da728dd02fb9d0caa08882dfcc841`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
