# NPi i.MX6ULL Dev Board

**Seeed Studio** · i.MX6ULL

Revision: NPi i.MX6ULL   /   Breakout V1.0 · CN4

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. CN4 is the extra GPIO bank. Check Ethernet, SD and shift register use. Leave reset, boot and PMIC lines undisturbed. CN3 is omitted because the overview and schematic differ. Alternate functions require pin configuration.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-e899956e609c824cdd)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/NPi-i.MX6ULL-Dev-Board-Linux-SBC/)

- **schematic / board**: [NPi i.MX6ULL breakout board schematic](https://files.seeedstudio.com/wiki/NPi-i-MX6ULL-Dev-Board/REG/NPi-i.MX6ULL-Breakout-Board-Schematic-V1.0.pdf) · online
- **schematic / board**: [NPi i.MX6ULL core module schematic](https://files.seeedstudio.com/wiki/NPi-i-MX6ULL-Dev-Board/REG/NPi-i.MX6ULL-Core-Module-Schematic-V1.0.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. CN4 is the extra GPIO bank. Check Ethernet, SD and shift register use. Leave reset, boot and PMIC lines undisturbed. CN3 is omitted because the overview and schematic differ. Alternate functions require pin configuration.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/NPi-i.MX6ULL-Dev-Board-Linux-SBC/)

## CN4   /   Extra GPIO

NPi i.MX6ULL   /   Breakout V1.0 · CN4. CN4 is the extra GPIO bank. Check Ethernet, SD and shift register use. Leave reset, boot and PMIC lines undisturbed. CN3 is omitted because the overview and schematic differ. Alternate functions require pin configuration.

Numbered header key. Find the marked pin 1 and verify the pin 2 side. Read odd numbers down the left and even numbers down the right. Do not count from an unmarked edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| UART1_TXD / 1 | TX |  |
| UART1_RXD / 2 | RX |  |
| GPIO_5 / 3 | SD1 VSELECT |  |
| GPIO_4 / 4 | PWM3 · GPIO |  |
| GPIO_9 / 5 | SD1 reset |  |
| SPDIF_TX / 6 | Audio out |  |
| UART1_RTS / 7 | SD1 card detect |  |
| GND / 8 | Ground |  |
| GPIO_1 / 9 | GPIO |  |
| POR_B / 10 | Reset |  |
| ONOFF / 11 | Power control |  |
| PMIC_STBY_REQ / 12 | Standby |  |
| PMIC_ON_REQ / 13 | Power control |  |
| BOOT_MODE0 / 14 | Strap · shift SDI |  |
| BOOT_MODE1 / 15 | Strap · SHCP |  |
| SNVS_TAMPER0 / 16 | Tamper 0 |  |
| SNVS_TAMPER1 / 17 | Tamper 1 |  |
| SNVS_TAMPER2 / 18 | Key |  |
| SNVS_TAMPER3 / 19 | User LED |  |
| SNVS_TAMPER4 / 20 | Tamper 4 |  |
| SNVS_TAMPER5 / 21 | ENET1 interrupt |  |
| SNVS_TAMPER6 / 22 | ENET2 interrupt |  |
| SNVS_TAMPER7 / 23 | Shift STCP |  |
| SNVS_TAMPER8 / 24 | Shift enable |  |
| CLK1_N / 25 | Clock − |  |
| GND / 26 | Ground |  |
| CLK1_P / 27 | Clock + |  |
| SAI2_MCLK / 28 | Master clock |  |
| SAI2_RXD / 29 | Audio in |  |
| SAI2_SYNC / 30 | Sync |  |
| SAI2_BCLK / 31 | Bit clock |  |
| SAI2_TXD / 32 | Audio out |  |
| ENET2_RXD0 / 33 | UART6 TX |  |
| ENET2_CRS_DV / 34 | UART7 TX |  |
| ENET2_RXD1 / 35 | UART6 RX |  |
| ENET2_TXD0 / 36 | UART7 RX |  |
| ENET2_RXER / 37 | Ethernet |  |
| ENET2_TXD1 / 38 | UART8 TX |  |
| ENET2_TX_CLK / 39 | Ethernet |  |
| ENET2_TXEN / 40 | UART8 RX |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7ef663ff4af37f8990b0f912351740fa4afe0046f0030656addea504987f3857.svg) · CN4   /   Extra GPIO · connector positions · Seeed Studio · NPi i.MX6ULL Breakout Board V1.0 · sheet 5 · CN4. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · NPi i.MX6ULL   /   Breakout V1.0 · CN4

**pinout image** · Seeed Studio · NPi i.MX6ULL Breakout Board V1.0 · sheet 5 · CN4. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![NPi i.MX6ULL Dev Board reference preview](../../../../library/thumbs/7ef663ff4af37f8990b0f912351740fa4afe0046f0030656addea504987f3857.webp)](../../../../library/media/7ef663ff4af37f8990b0f912351740fa4afe0046f0030656addea504987f3857.svg)

[Open original reference](../../../../library/media/7ef663ff4af37f8990b0f912351740fa4afe0046f0030656addea504987f3857.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7ef663ff4af37f8990b0f912351740fa4afe0046f0030656addea504987f3857.svg) · [Source 2](https://wiki.seeedstudio.com/NPi-i.MX6ULL-Dev-Board-Linux-SBC/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

NPi i.MX6ULL   /   Breakout V1.0 · CN4. CN4 is the extra GPIO bank. Check Ethernet, SD and shift register use. Leave reset, boot and PMIC lines undisturbed. CN3 is omitted because the overview and schematic differ. Alternate functions require pin configuration.

Image revision: NPi i.MX6ULL   /   Breakout V1.0 · CN4

SHA-256: `7ef663ff4af37f8990b0f912351740fa4afe0046f0030656addea504987f3857`

## Hardware Overview

**source reference** · Unreviewed source · JPG

[![NPi i.MX6ULL Dev Board reference preview](../../../../library/thumbs/6acf55ddd68e96eda7ed167e41614abdea6c9f99926f50da4d84644850166b24.webp)](../../../../library/media/6acf55ddd68e96eda7ed167e41614abdea6c9f99926f50da4d84644850166b24.jpg)

[Open original reference](../../../../library/media/6acf55ddd68e96eda7ed167e41614abdea6c9f99926f50da4d84644850166b24.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/NPi-i-MX6ULL-Dev-Board/IMG/NAND-over.jpg) · [Source 2](https://wiki.seeedstudio.com/NPi-i.MX6ULL-Dev-Board-Linux-SBC/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `6acf55ddd68e96eda7ed167e41614abdea6c9f99926f50da4d84644850166b24`

## Pin Definition Table (ADC)

**source reference** · Unreviewed source · PNG

[![NPi i.MX6ULL Dev Board reference preview](../../../../library/thumbs/e459263ca210536196b59125a04f039f5f7dad84aeb70d843da76034ef6e1e8b.webp)](../../../../library/media/e459263ca210536196b59125a04f039f5f7dad84aeb70d843da76034ef6e1e8b.png)

[Open original reference](../../../../library/media/e459263ca210536196b59125a04f039f5f7dad84aeb70d843da76034ef6e1e8b.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/NPi-i-MX6ULL-Dev-Board/IMG/adc-pin-map.png) · [Source 2](https://wiki.seeedstudio.com/NPi-i.MX6ULL-Dev-Board-Linux-SBC/)

Original source index: Pin Definition Table (ADC). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `e459263ca210536196b59125a04f039f5f7dad84aeb70d843da76034ef6e1e8b`

## Pin Definition Table

**source reference** · Unreviewed source · JPG

[![NPi i.MX6ULL Dev Board reference preview](../../../../library/thumbs/4b0dc5a05313cf2dfb62b63c16bcdd4f90a1512c2f5a1d1af555dc4e07b111f1.webp)](../../../../library/media/4b0dc5a05313cf2dfb62b63c16bcdd4f90a1512c2f5a1d1af555dc4e07b111f1.jpg)

[Open original reference](../../../../library/media/4b0dc5a05313cf2dfb62b63c16bcdd4f90a1512c2f5a1d1af555dc4e07b111f1.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/NPi-i-MX6ULL-Dev-Board/IMG/eMMC-c.jpg) · [Source 2](https://wiki.seeedstudio.com/NPi-i.MX6ULL-Dev-Board-Linux-SBC/)

Original source index: Pin Definition Table. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `4b0dc5a05313cf2dfb62b63c16bcdd4f90a1512c2f5a1d1af555dc4e07b111f1`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
