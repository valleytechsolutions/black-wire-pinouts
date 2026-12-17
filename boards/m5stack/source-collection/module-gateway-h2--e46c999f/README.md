# Module Gateway H2

**M5Stack** · Source collection

Revision: Module Gateway H2 · M141 · PCB revision unconfirmed

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. Check DIP routing. RXD/TXD use host directions. G9 is an H2 signal. BT/WL indicate radio coexistence. * J3/J4 in the v0.4 schematic show IN+, 5V and BAT. Check the revision before connecting power. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-c6c79d67f42fa85245)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/module/Module%20Gateway%20H2)

- **hardware-guide / board**: [M5Stack M141 · Module Gateway H2](https://docs.m5stack.com/en/module/Module%20Gateway%20H2) · online
- **hardware-guide / board**: [M5Stack M141 · Module Gateway H2 · Hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/module/Module_Gateway_H2.pdf) · online

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. Check DIP routing. RXD/TXD use host directions. G9 is an H2 signal. BT/WL indicate radio coexistence. * J3/J4 in the v0.4 schematic show IN+, 5V and BAT. Check the revision before connecting power. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/module/Module%20Gateway%20H2)

## M5-Bus

M5-Bus header only. Check DIP routing. RXD/TXD use host directions. G9 is an H2 signal. BT/WL indicate radio coexistence. * J3/J4 in the v0.4 schematic show IN+, 5V and BAT. Check the revision before connecting power. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| RXD / 2 | UART receive |  |
| GND / 3 | Ground |  |
| — / 4 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| GND / 5 | Ground |  |
| — / 6 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| SPI_MOSI / 7 | SPI MOSI data |  |
| BT_PRIORITY / 8 | Radio priority |  |
| SPI_MISO / 9 | SPI MISO data |  |
| — / 10 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| SPI_CLK / 11 | SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| — / 13 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 14 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| G9 / 15 | H2 GPIO label |  |
| TXD / 16 | UART transmit |  |
| — / 17 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 18 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 19 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| — / 20 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| BT_ACTIVE / 21 | Bluetooth active |  |
| H2-EN / 22 | ESP32-H2 enable |  |
| SPI_CS / 23 | SPI select |  |
| WL_ACTIVE / 24 | Wireless active |  |
| IN+ * / 25 | Power · J3/J4 |  |
| — / 26 | No signal specified in the module PinMap. Do not assume this contact is unused. |  |
| IN+ * / 27 | Power · J3/J4 |  |
| 5V * / 28 | Power · J3/J4 |  |
| IN+ * / 29 | Power · J3/J4 |  |
| BAT * / 30 | Power · J3/J4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d1aacba46f1a8c938854e6bfc4be928d67fec3f861260e031cbbc074c87a69d8.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and schematic J3/J4, v0.4 and M5Stack M141 on 2026-12-17. No electrical test.

## M5Stack Module Gateway H2 · M141 · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and schematic J3/J4, v0.4 and M5Stack M141 on 2026-12-17. No electrical test. · SVG

[![Module Gateway H2 reference preview](../../../../library/thumbs/d1aacba46f1a8c938854e6bfc4be928d67fec3f861260e031cbbc074c87a69d8.webp)](../../../../library/media/d1aacba46f1a8c938854e6bfc4be928d67fec3f861260e031cbbc074c87a69d8.svg)

[Open original reference](../../../../library/media/d1aacba46f1a8c938854e6bfc4be928d67fec3f861260e031cbbc074c87a69d8.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d1aacba46f1a8c938854e6bfc4be928d67fec3f861260e031cbbc074c87a69d8.svg) · [Source 2](https://docs.m5stack.com/en/module/Module%20Gateway%20H2) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. Check DIP routing. RXD/TXD use host directions. G9 is an H2 signal. BT/WL indicate radio coexistence. * J3/J4 in the v0.4 schematic show IN+, 5V and BAT. Check the revision before connecting power. A dash means no module label. Never assume a spare pin. Match GPIO numbers to the host PinMap.

Image revision: Module Gateway H2 · M141 · PCB revision unconfirmed

SHA-256: `d1aacba46f1a8c938854e6bfc4be928d67fec3f861260e031cbbc074c87a69d8`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Module Gateway H2 reference preview](../../../../library/thumbs/c38efe0889125ed86ec98d316920655f141facc936a50666c46aeb527092227c.webp)](../../../../library/media/c38efe0889125ed86ec98d316920655f141facc936a50666c46aeb527092227c.png)

[Open original reference](../../../../library/media/c38efe0889125ed86ec98d316920655f141facc936a50666c46aeb527092227c.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/464/gatewayh2_sch_01.png) · [Source 2](https://docs.m5stack.com/en/module/Module%20Gateway%20H2)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `c38efe0889125ed86ec98d316920655f141facc936a50666c46aeb527092227c`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
