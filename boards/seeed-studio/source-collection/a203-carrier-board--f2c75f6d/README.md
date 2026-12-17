# A203 Carrier Board

**Seeed Studio** · Jetson

Revision: A203 original and A203 V2 · separate diagrams

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. The two A203 versions differ at pins 3, 5, 27 and 28. Check whether the board has the original eight-pin control header or V2 W7 with 14 contacts.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-8a6ca60b3f21712d8a)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

- **datasheet / board**: [Seeed Studio · A203 carrier board · original version only · SKU 114110047 · product datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/114110047.pdf) · online
- **hardware-guide / board**: [Seeed Studio · A203   /   Original 40-pin I/O · pin description (PDF)](https://files.seeedstudio.com/products/114110047/A203_Pin_Description.pdf) · online
- **hardware-guide / board**: [Seeed Studio · A203 V2   /   W8 · pin description (PDF)](https://files.seeedstudio.com/products/103110043/A203%20V2%20pin%20description.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. The two A203 versions differ at pins 3, 5, 27 and 28. Check whether the board has the original eight-pin control header or V2 W7 with 14 contacts.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

## 40-pin I/O   /   original A203

A203   /   Original 40-pin I/O · PCB rev. unspecified. Use this map only on the original version with the eight-pin control header. The two A203 versions differ at pins 3, 5, 27 and 28. Match the board first. Hardware signal names do not identify Linux bus numbers.

Numbered header key. Find the marked pin 1 and verify the pin 2 side. Read odd numbers down the left and even numbers down the right. Do not count from an unmarked edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail |  |
| 5V / 2 | 5 V rail |  |
| I2C2_SDA / 3 | Data |  |
| 5V / 4 | 5 V rail |  |
| I2C2_SCL / 5 | Clock |  |
| GND / 6 | Ground |  |
| GPIO9 / 7 | 3.3 V GPIO |  |
| UART1_TXD / 8 | TX |  |
| GND / 9 | Ground |  |
| UART1_RXD / 10 | RX |  |
| UART1_RTS / 11 | RTS |  |
| I2S0_SCLK / 12 | Bit clock |  |
| SPI1_SCLK / 13 | Clock |  |
| GND / 14 | Ground |  |
| GPIO12 / 15 | 3.3 V GPIO |  |
| SPI1_CS1 / 16 | Select 1 |  |
| 3V3 / 17 | 3.3 V rail |  |
| SPI1_CS0 / 18 | Select 0 |  |
| SPI0_MOSI / 19 | Data out |  |
| GND / 20 | Ground |  |
| SPI0_MISO / 21 | Data in |  |
| SPI1_MISO / 22 | Data in |  |
| SPI0_SCK / 23 | Clock |  |
| SPI0_CS0 / 24 | Select 0 |  |
| GND / 25 | Ground |  |
| SPI0_CS1 / 26 | Select 1 |  |
| I2C1_SDA / 27 | Data |  |
| I2C1_SCL / 28 | Clock |  |
| GPIO1 / 29 | 3.3 V GPIO |  |
| GND / 30 | Ground |  |
| GPIO11 / 31 | 3.3 V GPIO |  |
| GPIO7 / 32 | 3.3 V GPIO |  |
| GPIO13 / 33 | 3.3 V GPIO |  |
| GND / 34 | Ground |  |
| I2S0_LRCK / 35 | Channel clock |  |
| UART1_CTS / 36 | CTS |  |
| SPI1_MOSI / 37 | Data out |  |
| I2S0_SDIN / 38 | Audio in |  |
| GND / 39 | Ground |  |
| I2S0_SDOUT / 40 | Audio out |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6889dd0fe9e18c1b89858a99e4c3e661615331ff27cd1f672155723bcff08fe5.svg) · 40-pin I/O   /   original A203 · connector positions · Seeed Studio · A203 pin description pp. 6–7. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## W8   /   40-pin I/O

A203 V2   /   W8 · PCB rev. unspecified. W8 sits beside the smaller W7 control header. Positions 27 and 28 are ID lines. The two A203 versions differ at pins 3, 5, 27 and 28. Match the board first. Hardware signal names do not identify Linux bus numbers.

Numbered header key. Find the marked pin 1 and verify the pin 2 side. Read odd numbers down the left and even numbers down the right. Do not count from an unmarked edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail |  |
| 5V / 2 | 5 V rail |  |
| I2C1_SDA / 3 | Data |  |
| 5V / 4 | 5 V rail |  |
| I2C1_SCL / 5 | Clock |  |
| GND / 6 | Ground |  |
| GPIO9 / 7 | 3.3 V GPIO |  |
| UART1_TXD / 8 | TX |  |
| GND / 9 | Ground |  |
| UART1_RXD / 10 | RX |  |
| UART1_RTS / 11 | RTS |  |
| I2S0_SCLK / 12 | Bit clock |  |
| SPI1_SCLK / 13 | Clock |  |
| GND / 14 | Ground |  |
| GPIO12 / 15 | 3.3 V GPIO |  |
| SPI1_CS1 / 16 | Select 1 |  |
| 3V3 / 17 | 3.3 V rail |  |
| SPI1_CS0 / 18 | Select 0 |  |
| SPI0_MOSI / 19 | Data out |  |
| GND / 20 | Ground |  |
| SPI0_MISO / 21 | Data in |  |
| SPI1_MISO / 22 | Data in |  |
| SPI0_SCK / 23 | Clock |  |
| SPI0_CS0 / 24 | Select 0 |  |
| GND / 25 | Ground |  |
| SPI0_CS1 / 26 | Select 1 |  |
| ID_I2C_SDA / 27 | Data |  |
| ID_I2C_SCL / 28 | Clock |  |
| GPIO1 / 29 | 3.3 V GPIO |  |
| GND / 30 | Ground |  |
| GPIO11 / 31 | 3.3 V GPIO |  |
| GPIO7 / 32 | 3.3 V GPIO |  |
| GPIO13 / 33 | 3.3 V GPIO |  |
| GND / 34 | Ground |  |
| I2S0_LRCK / 35 | Channel clock |  |
| UART1_CTS / 36 | CTS |  |
| SPI1_MOSI / 37 | Data out |  |
| I2S0_SDIN / 38 | Audio in |  |
| GND / 39 | Ground |  |
| I2S0_SDOUT / 40 | Audio out |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7c8442b558ce44262ef5b017a056b98738f27b6359c2fad9368a25b40ddd3b86.svg) · W8   /   40-pin I/O · connector positions · Seeed Studio · A203 V2 pin description pp. 2, 5–6. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · A203   /   Original 40-pin I/O · PCB rev. unspecified

**pinout image** · Seeed Studio · A203 pin description pp. 6–7. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![A203 Carrier Board reference preview](../../../../library/thumbs/6889dd0fe9e18c1b89858a99e4c3e661615331ff27cd1f672155723bcff08fe5.webp)](../../../../library/media/6889dd0fe9e18c1b89858a99e4c3e661615331ff27cd1f672155723bcff08fe5.svg)

[Open original reference](../../../../library/media/6889dd0fe9e18c1b89858a99e4c3e661615331ff27cd1f672155723bcff08fe5.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6889dd0fe9e18c1b89858a99e4c3e661615331ff27cd1f672155723bcff08fe5.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

A203   /   Original 40-pin I/O · PCB rev. unspecified. Use this map only on the original version with the eight-pin control header. The two A203 versions differ at pins 3, 5, 27 and 28. Match the board first. Hardware signal names do not identify Linux bus numbers.

Image revision: A203   /   Original 40-pin I/O · PCB rev. unspecified

SHA-256: `6889dd0fe9e18c1b89858a99e4c3e661615331ff27cd1f672155723bcff08fe5`

## Pinout · A203 V2   /   W8 · PCB rev. unspecified

**pinout image** · Seeed Studio · A203 V2 pin description pp. 2, 5–6. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![A203 Carrier Board reference preview](../../../../library/thumbs/7c8442b558ce44262ef5b017a056b98738f27b6359c2fad9368a25b40ddd3b86.webp)](../../../../library/media/7c8442b558ce44262ef5b017a056b98738f27b6359c2fad9368a25b40ddd3b86.svg)

[Open original reference](../../../../library/media/7c8442b558ce44262ef5b017a056b98738f27b6359c2fad9368a25b40ddd3b86.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/7c8442b558ce44262ef5b017a056b98738f27b6359c2fad9368a25b40ddd3b86.svg) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

A203 V2   /   W8 · PCB rev. unspecified. W8 sits beside the smaller W7 control header. Positions 27 and 28 are ID lines. The two A203 versions differ at pins 3, 5, 27 and 28. Match the board first. Hardware signal names do not identify Linux bus numbers.

Image revision: A203 V2   /   W8 · PCB rev. unspecified

SHA-256: `7c8442b558ce44262ef5b017a056b98738f27b6359c2fad9368a25b40ddd3b86`

## Hardware Overview 2

**source reference** · Unreviewed source · JPG

[![A203 Carrier Board reference preview](../../../../library/thumbs/4abdbfe52e68c7b9a8f7a4c2b91b9bbb765cf595b191adc6b87a87354890cc5e.webp)](../../../../library/media/4abdbfe52e68c7b9a8f7a4c2b91b9bbb765cf595b191adc6b87a87354890cc5e.jpg)

[Open original reference](../../../../library/media/4abdbfe52e68c7b9a8f7a4c2b91b9bbb765cf595b191adc6b87a87354890cc5e.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer_Carrier_Board/A203/Flash_A2033.jpg) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

Original source index: Hardware Overview 2. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `4abdbfe52e68c7b9a8f7a4c2b91b9bbb765cf595b191adc6b87a87354890cc5e`

## Hardware Overview 2

**source reference** · Unreviewed source · PNG

[![A203 Carrier Board reference preview](../../../../library/thumbs/8d983e0d721dddb42d6823b9e3a1bd09c230e3848b2858c699191db82efc197d.webp)](../../../../library/media/8d983e0d721dddb42d6823b9e3a1bd09c230e3848b2858c699191db82efc197d.png)

[Open original reference](../../../../library/media/8d983e0d721dddb42d6823b9e3a1bd09c230e3848b2858c699191db82efc197d.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/A20X/A203V2.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

Original source index: Hardware Overview 2. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8d983e0d721dddb42d6823b9e3a1bd09c230e3848b2858c699191db82efc197d`

## Hardware Overview

**source reference** · Unreviewed source · JPG

[![A203 Carrier Board reference preview](../../../../library/thumbs/beec7755dfa13789bf520c6b9dd06f72235512c4e761bbb0c97cd836c38814c9.webp)](../../../../library/media/beec7755dfa13789bf520c6b9dd06f72235512c4e761bbb0c97cd836c38814c9.jpg)

[Open original reference](../../../../library/media/beec7755dfa13789bf520c6b9dd06f72235512c4e761bbb0c97cd836c38814c9.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/reComputer_Carrier_Board/A203/Flash_A2032.jpg) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `beec7755dfa13789bf520c6b9dd06f72235512c4e761bbb0c97cd836c38814c9`

## Hardware Overview

**source reference** · Unreviewed source · PNG

[![A203 Carrier Board reference preview](../../../../library/thumbs/be727e4547105547e492d1a4c7d0a35ca19ed979a07691fe6c25f6a905b4d4c2.webp)](../../../../library/media/be727e4547105547e492d1a4c7d0a35ca19ed979a07691fe6c25f6a905b4d4c2.png)

[Open original reference](../../../../library/media/be727e4547105547e492d1a4c7d0a35ca19ed979a07691fe6c25f6a905b4d4c2.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/A20X/A203.png) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `be727e4547105547e492d1a4c7d0a35ca19ed979a07691fe6c25f6a905b4d4c2`

## Pin Definition 2

**source reference** · Unreviewed source · PDF

[Open original reference](../../../../library/media/b25c42c01a188eeafeaf91a08d3aa9ebef9e0377d5bf2f0f15baecae6c6f69b9.pdf)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/products/103110043/A203%20V2%20pin%20description.pdf) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

Original source index: Pin Definition 2. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `b25c42c01a188eeafeaf91a08d3aa9ebef9e0377d5bf2f0f15baecae6c6f69b9`

## Pin Definition

**source reference** · Unreviewed source · PDF

[Open original reference](../../../../library/media/9ed1b1a67d887684e1a8e678d0726f5df647372425d79a7f00fe2e2c2dd36a74.pdf)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/products/114110047/A203_Pin_Description.pdf) · [Source 2](https://wiki.seeedstudio.com/reComputer_A203_Flash_System/)

Original source index: Pin Definition. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `9ed1b1a67d887684e1a8e678d0726f5df647372425d79a7f00fe2e2c2dd36a74`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
