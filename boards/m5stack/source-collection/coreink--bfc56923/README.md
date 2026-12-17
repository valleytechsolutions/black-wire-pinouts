# CoreInk

**M5Stack** · Source collection

Revision: CoreInk · K048 · PCB revision unconfirmed

Coverage: Read the rear sticker upright, USB-C down. Ground is at the lower right. G18 and G23 also drive the e-paper display. G21 and G22 service the BM8563 clock. The top HAT shares G25, G26 and G36. This map covers the rear M-Bus only.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-96cbaa9b0a7a27839f)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/coreink)

- **hardware-guide / board**: [M5Stack K048 · manual p. 8 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreInk.pdf) · online
- **hardware-guide / board**: [M5Stack K048 · CoreInk](https://docs.m5stack.com/en/core/coreink) · online
- **schematic / board**: [M5Stack K048 · rear label and BUS1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/schematic/Core/coreink/coreink_sch.pdf) · online

Read the rear sticker upright, USB-C down. Ground is at the lower right. G18 and G23 also drive the e-paper display. G21 and G22 service the BM8563 clock. The top HAT shares G25, G26 and G36. This map covers the rear M-Bus only.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/coreink)

## M-Bus

G18 and G23 also drive the e-paper display. G21 and G22 service the BM8563 clock. The top HAT shares G25, G26 and G36. This map covers the rear M-Bus only.

Read the rear sticker upright, USB-C down. Ground is at the lower right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| BAT / 2 | Battery connection |  |
| 5VIN / 3 | 5 V input |  |
| 5VOUT / 4 | 5 V output |  |
| RST / 5 | Reset |  |
| 3V3 / 6 | 3.3 V rail |  |
| G13 / 7 | UART RX · ADC2_CH4 |  |
| G14 / 8 | UART TX · ADC2_CH6 |  |
| G21 / 9 | I²C SDA |  |
| G22 / 10 | I²C SCL |  |
| G18 / 11 | SPI SCK |  |
| G36 / 12 | ADC · IN ONLY · ADC1_CH0 |  |
| G34 / 13 | SPI MISO · IN ONLY · ADC1_CH6 |  |
| G26 / 14 | GPIO · ADC2_CH9 |  |
| G23 / 15 | SPI MOSI |  |
| G25 / 16 | GPIO · ADC2_CH8 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5a8528f4b6df343e082b93995bd8d42d6d611a4c6863def67a091464c2d730b6.svg) · M-Bus · contact numbers · Checked rear label and BUS1 and M5Stack K048 on 2026-12-17. No electrical test.

## PORT.CUSTOM / HY2.0-4P

Grove cable contacts only. Only the named Grove connector is shown. Check the exact SKU before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4b116e43fd0e408500b3ec894a75dd40fed23934a3aa9a75e03f9f7d931d3b23.svg) · PORT.CUSTOM / HY2.0-4P · cable colors · M5Stack K048 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack CoreInk · K048 · M-Bus

**pinout image** · Checked rear label and BUS1 and M5Stack K048 on 2026-12-17. No electrical test. · SVG

[![CoreInk reference preview](../../../../library/thumbs/5a8528f4b6df343e082b93995bd8d42d6d611a4c6863def67a091464c2d730b6.webp)](../../../../library/media/5a8528f4b6df343e082b93995bd8d42d6d611a4c6863def67a091464c2d730b6.svg)

[Open original reference](../../../../library/media/5a8528f4b6df343e082b93995bd8d42d6d611a4c6863def67a091464c2d730b6.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5a8528f4b6df343e082b93995bd8d42d6d611a4c6863def67a091464c2d730b6.svg) · [Source 2](https://docs.m5stack.com/en/core/coreink) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G18 and G23 also drive the e-paper display. G21 and G22 service the BM8563 clock. The top HAT shares G25, G26 and G36. This map covers the rear M-Bus only.

Image revision: CoreInk · K048 · PCB revision unconfirmed

SHA-256: `5a8528f4b6df343e082b93995bd8d42d6d611a4c6863def67a091464c2d730b6`

## Dimensions

**source reference** · Unreviewed source · PNG

[![CoreInk reference preview](../../../../library/thumbs/b09392f14324e848570e43c971a27ed4dd48f9aeac065f955d77351a4af53280.webp)](../../../../library/media/b09392f14324e848570e43c971a27ed4dd48f9aeac065f955d77351a4af53280.png)

[Open original reference](../../../../library/media/b09392f14324e848570e43c971a27ed4dd48f9aeac065f955d77351a4af53280.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/coreink/%E5%B0%BA%E5%AF%B8%E5%9B%BE.png) · [Source 2](https://docs.m5stack.com/en/core/coreink)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `b09392f14324e848570e43c971a27ed4dd48f9aeac065f955d77351a4af53280`

## HY2.0-4P · PORT.CUSTOM · cable view

**connector reference** · M5Stack K048 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![CoreInk reference preview](../../../../library/thumbs/4b116e43fd0e408500b3ec894a75dd40fed23934a3aa9a75e03f9f7d931d3b23.webp)](../../../../library/media/4b116e43fd0e408500b3ec894a75dd40fed23934a3aa9a75e03f9f7d931d3b23.svg)

[Open original reference](../../../../library/media/4b116e43fd0e408500b3ec894a75dd40fed23934a3aa9a75e03f9f7d931d3b23.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4b116e43fd0e408500b3ec894a75dd40fed23934a3aa9a75e03f9f7d931d3b23.svg) · [Source 2](https://docs.m5stack.com/en/core/coreink) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the named Grove connector is shown. Check the exact SKU before use.

Image revision: CoreInk · K048 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `4b116e43fd0e408500b3ec894a75dd40fed23934a3aa9a75e03f9f7d931d3b23`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
