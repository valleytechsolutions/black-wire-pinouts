# BeagleBone Green Eco

**Seeed Studio** · AM3358

Revision: BeagleBone Green Eco   /   V1.0

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. P8, P9 and J1 each have a dedicated drawing. Check shared eMMC and LCD boot lines before driving GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-1b9fbe6e6c74c97b22)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

- **design-files / board**: [BeagleBone Green Eco mechanical drawing](https://files.seeedstudio.com/products/102111198/res/BBG_Eco_Structure_Reference_20251219.pdf) · online
- **schematic / board**: [BeagleBone Green Eco V1.0 schematic](https://files.seeedstudio.com/products/102111198/res/BeagleBone%20Green%20Eco_V1.0_SCH_250814.pdf) · online
- **datasheet / board**: [Seeed Studio · BeagleBone Green Eco · SKU 102111198 · product datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/102111198.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. P8, P9 and J1 each have a dedicated drawing. Check shared eMMC and LCD boot lines before driving GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

## P8   /   RIGHT EXPANSION

BeagleBone Green Eco   /   V1.0 · P8. P8.3–6 and P8.20–25 are shared with onboard eMMC. Keep those lines free. LCD data pins carry boot settings. Do not drive them at reset. P8.21 follows MMC1_CLK on schematic sheets 4 and 11, correcting a duplicated GPIO1_31 in the wiki.

Component side with Ethernet at the top. P9 is the left strip and P8 is the right strip. Each starts at the port end. Match pins 1 and 2.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| GND / 2 | Ground |  |
| GPIO1_6 / 3 | eMMC data 6 |  |
| GPIO1_7 / 4 | eMMC data 7 |  |
| GPIO1_2 / 5 | eMMC data 2 |  |
| GPIO1_3 / 6 | eMMC data 3 |  |
| GPIO2_2 / 7 | TIMER4 |  |
| GPIO2_3 / 8 | TIMER7 |  |
| GPIO2_5 / 9 | TIMER5 |  |
| GPIO2_4 / 10 | TIMER6 |  |
| GPIO1_13 / 11 | Digital |  |
| GPIO1_12 / 12 | Digital |  |
| GPIO0_23 / 13 | EHRPWM2B |  |
| GPIO0_26 / 14 | Digital |  |
| GPIO1_15 / 15 | Digital |  |
| GPIO1_14 / 16 | Digital |  |
| GPIO0_27 / 17 | Digital |  |
| GPIO2_1 / 18 | Digital |  |
| GPIO0_22 / 19 | EHRPWM2A |  |
| GPIO1_31 / 20 | eMMC CMD |  |
| GPIO1_30 / 21 | eMMC CLK |  |
| GPIO1_5 / 22 | eMMC data 5 |  |
| GPIO1_4 / 23 | eMMC data 4 |  |
| GPIO1_1 / 24 | eMMC data 1 |  |
| GPIO1_0 / 25 | eMMC data 0 |  |
| GPIO1_29 / 26 | Digital |  |
| GPIO2_22 / 27 | LCD VSYNC |  |
| GPIO2_24 / 28 | LCD PCLK |  |
| GPIO2_23 / 29 | LCD HSYNC |  |
| GPIO2_25 / 30 | LCD DE |  |
| GPIO0_10 / 31 | LCD data 14 · boot |  |
| GPIO0_11 / 32 | LCD data 15 · boot |  |
| GPIO0_9 / 33 | LCD data 13 · boot |  |
| GPIO2_17 / 34 | LCD data 11 · boot |  |
| GPIO0_8 / 35 | LCD data 12 · boot |  |
| GPIO2_16 / 36 | LCD data 10 · boot |  |
| GPIO2_14 / 37 | LCD data 8 · boot |  |
| GPIO2_15 / 38 | LCD data 9 · boot |  |
| GPIO2_12 / 39 | LCD data 6 · boot |  |
| GPIO2_13 / 40 | LCD data 7 · boot |  |
| GPIO2_10 / 41 | LCD data 4 · boot |  |
| GPIO2_11 / 42 | LCD data 5 · boot |  |
| GPIO2_8 / 43 | LCD data 2 · boot |  |
| GPIO2_9 / 44 | LCD data 3 · boot |  |
| GPIO2_6 / 45 | LCD data 0 · boot |  |
| GPIO2_7 / 46 | LCD data 1 · boot |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ec1cb00c885cc07b4f7ac9e887477ae719425d29305aa318cc5711278d17b5d2.svg) · P8   /   RIGHT EXPANSION · connector positions · Seeed Studio · Green Eco schematic pp. 4–5, 7, 9, 11 and Seeed header definition and GPIO tables. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## P9   /   LEFT EXPANSION

BeagleBone Green Eco   /   V1.0 · P9. P9.19–22 share onboard I²C and UART connections. Pins 15, 41 and 42 each reach two processor pads. Avoid conflicting outputs. Protect the ADC reference and analog inputs. The two 5 V nets serve different supply paths.

Component side with Ethernet at the top. P9 is the left strip and P8 is the right strip. Each starts at the port end. Match pins 1 and 2.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| GND / 2 | Ground |  |
| VDD_3V3 / 3 | 3.3 V rail |  |
| VDD_3V3 / 4 | 3.3 V rail |  |
| VDD_5V / 5 | 5 V supply |  |
| VDD_5V / 6 | 5 V supply |  |
| SYS_5V / 7 | System 5 V |  |
| SYS_5V / 8 | System 5 V |  |
| PWR_BUT / 9 | Power button |  |
| SYS_RESETn / 10 | Reset · active low |  |
| GPIO0_30 / 11 | UART4 RX |  |
| GPIO1_28 / 12 | Digital |  |
| GPIO0_31 / 13 | UART4 TX |  |
| GPIO1_18 / 14 | EHRPWM1A |  |
| GPIO1_16 / 15 | Also GPIO2_0 |  |
| GPIO1_19 / 16 | EHRPWM1B |  |
| GPIO0_5 / 17 | I²C1 SCL |  |
| GPIO0_4 / 18 | I²C1 SDA |  |
| GPIO0_13 / 19 | I²C2 SCL · shared |  |
| GPIO0_12 / 20 | I²C2 SDA · shared |  |
| GPIO0_3 / 21 | UART2 TX · shared |  |
| GPIO0_2 / 22 | UART2 RX · shared |  |
| GPIO1_17 / 23 | Digital |  |
| GPIO0_15 / 24 | UART1 TX |  |
| GPIO3_21 / 25 | Digital |  |
| GPIO0_14 / 26 | UART1 RX |  |
| GPIO3_19 / 27 | Digital |  |
| GPIO3_17 / 28 | SPI1 CS0 |  |
| GPIO3_15 / 29 | SPI1 D0 |  |
| GPIO3_16 / 30 | SPI1 D1 |  |
| GPIO3_14 / 31 | SPI1 SCLK |  |
| VDD_ADC / 32 | ADC supply |  |
| AIN4 / 33 | Analog 4 |  |
| GNDA_ADC / 34 | ADC ground |  |
| AIN6 / 35 | Analog 6 |  |
| AIN5 / 36 | Analog 5 |  |
| AIN2 / 37 | Analog 2 |  |
| AIN3 / 38 | Analog 3 |  |
| AIN0 / 39 | Analog 0 |  |
| AIN1 / 40 | Analog 1 |  |
| GPIO0_20 / 41 | CLKOUT2 · GPIO3_20 |  |
| GPIO0_7 / 42 | Also GPIO3_18 |  |
| GND / 43 | Ground |  |
| GND / 44 | Ground |  |
| GND / 45 | Ground |  |
| GND / 46 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9ab1e4a6305d1c8bd4c6b488e8fda27050cbbe2de76d1f949c68f84b5e59d19b.svg) · P9   /   LEFT EXPANSION · connector positions · Seeed Studio · Green Eco schematic pp. 4–5, 7, 9, 11 and Seeed header definition and GPIO tables. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## J1   /   DEBUG UART

BeagleBone Green Eco   /   V1.0 · J1. J1 provides buffered UART0 with no power terminal. Match the logic levels to the buffer supply. The serial header is distinct from the 46-pin sockets.

Face the six-pin row beside P9. Start at J1 pin 1, the ground end. Confirm the pin 1 mark before attaching a serial adapter.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| NC / 2 | Leave open |  |
| NC / 3 | Leave open |  |
| UART0_RX / 4 | Board receive |  |
| UART0_TX / 5 | Board transmit |  |
| NC / 6 | Leave open |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d8c45c2c0a32f51592f986f2fe6122b40a1c97dbceae70707b83a9888fc17b2d.svg) · J1   /   DEBUG UART · connector positions · Seeed Studio · Green Eco schematic sheet 5, J1 silk instructions and UART0 buffer. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · BeagleBone Green Eco   /   V1.0 · P8

**pinout image** · Seeed Studio · Green Eco schematic pp. 4–5, 7, 9, 11 and Seeed header definition and GPIO tables. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/ec1cb00c885cc07b4f7ac9e887477ae719425d29305aa318cc5711278d17b5d2.webp)](../../../../library/media/ec1cb00c885cc07b4f7ac9e887477ae719425d29305aa318cc5711278d17b5d2.svg)

[Open original reference](../../../../library/media/ec1cb00c885cc07b4f7ac9e887477ae719425d29305aa318cc5711278d17b5d2.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ec1cb00c885cc07b4f7ac9e887477ae719425d29305aa318cc5711278d17b5d2.svg) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

BeagleBone Green Eco   /   V1.0 · P8. P8.3–6 and P8.20–25 are shared with onboard eMMC. Keep those lines free. LCD data pins carry boot settings. Do not drive them at reset. P8.21 follows MMC1_CLK on schematic sheets 4 and 11, correcting a duplicated GPIO1_31 in the wiki.

Image revision: BeagleBone Green Eco   /   V1.0 · P8

SHA-256: `ec1cb00c885cc07b4f7ac9e887477ae719425d29305aa318cc5711278d17b5d2`

## Pinout · BeagleBone Green Eco   /   V1.0 · P9

**pinout image** · Seeed Studio · Green Eco schematic pp. 4–5, 7, 9, 11 and Seeed header definition and GPIO tables. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/9ab1e4a6305d1c8bd4c6b488e8fda27050cbbe2de76d1f949c68f84b5e59d19b.webp)](../../../../library/media/9ab1e4a6305d1c8bd4c6b488e8fda27050cbbe2de76d1f949c68f84b5e59d19b.svg)

[Open original reference](../../../../library/media/9ab1e4a6305d1c8bd4c6b488e8fda27050cbbe2de76d1f949c68f84b5e59d19b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9ab1e4a6305d1c8bd4c6b488e8fda27050cbbe2de76d1f949c68f84b5e59d19b.svg) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

BeagleBone Green Eco   /   V1.0 · P9. P9.19–22 share onboard I²C and UART connections. Pins 15, 41 and 42 each reach two processor pads. Avoid conflicting outputs. Protect the ADC reference and analog inputs. The two 5 V nets serve different supply paths.

Image revision: BeagleBone Green Eco   /   V1.0 · P9

SHA-256: `9ab1e4a6305d1c8bd4c6b488e8fda27050cbbe2de76d1f949c68f84b5e59d19b`

## Pinout · BeagleBone Green Eco   /   V1.0 · J1

**pinout image** · Seeed Studio · Green Eco schematic sheet 5, J1 silk instructions and UART0 buffer. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/d8c45c2c0a32f51592f986f2fe6122b40a1c97dbceae70707b83a9888fc17b2d.webp)](../../../../library/media/d8c45c2c0a32f51592f986f2fe6122b40a1c97dbceae70707b83a9888fc17b2d.svg)

[Open original reference](../../../../library/media/d8c45c2c0a32f51592f986f2fe6122b40a1c97dbceae70707b83a9888fc17b2d.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d8c45c2c0a32f51592f986f2fe6122b40a1c97dbceae70707b83a9888fc17b2d.svg) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

BeagleBone Green Eco   /   V1.0 · J1. J1 provides buffered UART0 with no power terminal. Match the logic levels to the buffer supply. The serial header is distinct from the 46-pin sockets.

Image revision: BeagleBone Green Eco   /   V1.0 · J1

SHA-256: `d8c45c2c0a32f51592f986f2fe6122b40a1c97dbceae70707b83a9888fc17b2d`

## Block Diagram

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/066a174e0874393699f4f1c57f25f7cff65568219546156d52e7e801cf7e47a9.webp)](../../../../library/media/066a174e0874393699f4f1c57f25f7cff65568219546156d52e7e801cf7e47a9.png)

[Open original reference](../../../../library/media/066a174e0874393699f4f1c57f25f7cff65568219546156d52e7e801cf7e47a9.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/Functional-Block-Diagram.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Block Diagram. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `066a174e0874393699f4f1c57f25f7cff65568219546156d52e7e801cf7e47a9`

## Dimensions

**source reference** · Unreviewed source · PDF

[Open original reference](../../../../library/media/a78ee2f448e2394780b52278bf0d08482105556a662e4b74f26f067fd24b671e.pdf)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/products/102111198/res/BBG_Eco_Structure_Reference_20251219.pdf) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `a78ee2f448e2394780b52278bf0d08482105556a662e4b74f26f067fd24b671e`

## Hardware Overview

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/784fc6ca04504fa2eaf963e60ba9d10b099107658edf41a197e8583c0865d11b.webp)](../../../../library/media/784fc6ca04504fa2eaf963e60ba9d10b099107658edf41a197e8583c0865d11b.png)

[Open original reference](../../../../library/media/784fc6ca04504fa2eaf963e60ba9d10b099107658edf41a197e8583c0865d11b.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/Hardware-Overview.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `784fc6ca04504fa2eaf963e60ba9d10b099107658edf41a197e8583c0865d11b`

## Pin Definition Table

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/f13c2a46a20ef0ddfa81232079c53deb5f152eaf8dc54007fe51b762e1d07aea.webp)](../../../../library/media/f13c2a46a20ef0ddfa81232079c53deb5f152eaf8dc54007fe51b762e1d07aea.png)

[Open original reference](../../../../library/media/f13c2a46a20ef0ddfa81232079c53deb5f152eaf8dc54007fe51b762e1d07aea.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/1.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Definition Table. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `f13c2a46a20ef0ddfa81232079c53deb5f152eaf8dc54007fe51b762e1d07aea`

## Pin Multiplexing (Analog)

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/08d478d793e833f5da282072bcd6c009d91719c1e9a3f116e49d28edb71057bd.webp)](../../../../library/media/08d478d793e833f5da282072bcd6c009d91719c1e9a3f116e49d28edb71057bd.png)

[Open original reference](../../../../library/media/08d478d793e833f5da282072bcd6c009d91719c1e9a3f116e49d28edb71057bd.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/4.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Multiplexing (Analog). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `08d478d793e833f5da282072bcd6c009d91719c1e9a3f116e49d28edb71057bd`

## Pin Multiplexing (GPIO)

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/310a2b3e8db5ee09b987cace755858f60fa891e3011c5726b4c18846f039361f.webp)](../../../../library/media/310a2b3e8db5ee09b987cace755858f60fa891e3011c5726b4c18846f039361f.png)

[Open original reference](../../../../library/media/310a2b3e8db5ee09b987cace755858f60fa891e3011c5726b4c18846f039361f.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/2.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Multiplexing (GPIO). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `310a2b3e8db5ee09b987cace755858f60fa891e3011c5726b4c18846f039361f`

## Pin Multiplexing (I2C)

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/8d78c85887d25119bbcf44b1c87557a723c91cf980ac27e1fb79a222d9540290.webp)](../../../../library/media/8d78c85887d25119bbcf44b1c87557a723c91cf980ac27e1fb79a222d9540290.png)

[Open original reference](../../../../library/media/8d78c85887d25119bbcf44b1c87557a723c91cf980ac27e1fb79a222d9540290.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/6.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Multiplexing (I2C). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8d78c85887d25119bbcf44b1c87557a723c91cf980ac27e1fb79a222d9540290`

## Pin Multiplexing (PWM-Timer)

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/63cc2042efaecb8e62cfdd27a0283d9c04530b07406f2c8f5d0720fe1404948a.webp)](../../../../library/media/63cc2042efaecb8e62cfdd27a0283d9c04530b07406f2c8f5d0720fe1404948a.png)

[Open original reference](../../../../library/media/63cc2042efaecb8e62cfdd27a0283d9c04530b07406f2c8f5d0720fe1404948a.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/3.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Multiplexing (PWM-Timer). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `63cc2042efaecb8e62cfdd27a0283d9c04530b07406f2c8f5d0720fe1404948a`

## Pin Multiplexing (SPI)

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/d1fb6f010ba9476e66ce3086aa3ed5adcaa638537b3c80f48d725d0ae6e3ad7a.webp)](../../../../library/media/d1fb6f010ba9476e66ce3086aa3ed5adcaa638537b3c80f48d725d0ae6e3ad7a.png)

[Open original reference](../../../../library/media/d1fb6f010ba9476e66ce3086aa3ed5adcaa638537b3c80f48d725d0ae6e3ad7a.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/7.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Multiplexing (SPI). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `d1fb6f010ba9476e66ce3086aa3ed5adcaa638537b3c80f48d725d0ae6e3ad7a`

## Pin Multiplexing (UART)

**source reference** · Unreviewed source · PNG

[![BeagleBone Green Eco reference preview](../../../../library/thumbs/0f434e4ae965280062f72ee903ac46fa97b29ee662af4c8ebfc2d501c954cbbe.webp)](../../../../library/media/0f434e4ae965280062f72ee903ac46fa97b29ee662af4c8ebfc2d501c954cbbe.png)

[Open original reference](../../../../library/media/0f434e4ae965280062f72ee903ac46fa97b29ee662af4c8ebfc2d501c954cbbe.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/BeagleBone_Green_Eco/img/5.png) · [Source 2](https://wiki.seeedstudio.com/getting_started_with_seeedstudio_beaglebone_green_eco/)

Original source index: Pin Multiplexing (UART). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `0f434e4ae965280062f72ee903ac46fa97b29ee662af4c8ebfc2d501c954cbbe`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
