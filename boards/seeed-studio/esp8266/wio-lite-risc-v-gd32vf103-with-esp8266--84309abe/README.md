# Wio Lite RISC-V GD32VF103 with ESP8266

**Seeed Studio** · ESP8266

Revision: Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0

Coverage: Verify the connector ID, PCB revision, pin 1, and voltage first. Only named contacts are shown. The third group is a two-column header on the Wio Core. Numbering runs across each pair, then down. GD32 alternate functions require configuration. Check the SD card and debug wiring for conflicts. The print at lower position 3 is unclear. Leave it open.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-1829d3f600c1767de9)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/Wio_Lite_RISC_V_GD32VF103_with_ESP8266/)

- **datasheet / component**: [GD32VF103 datasheet](https://files.seeedstudio.com/wiki/Bazaar_Document/GD32VF103_Datasheet_Rev1.0.pdf) · online
- **datasheet / board**: [Seeed Studio · Wio Lite RISC-V GD32VF103 with ESP8266 · SKU 102991310 · product datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/102991310.pdf) · online

Verify the connector ID, PCB revision, pin 1, and voltage first. Only named contacts are shown. The third group is a two-column header on the Wio Core. Numbering runs across each pair, then down. GD32 alternate functions require configuration. Check the SD card and debug wiring for conflicts. The print at lower position 3 is unclear. Leave it open.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/Wio_Lite_RISC_V_GD32VF103_with_ESP8266/)

## GD32 / Upper

Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0. The third group is a two-column header on the Wio Core. Numbering runs across each pair, then down. GD32 alternate functions require configuration. Check the SD card and debug wiring for conflicts. The print at lower position 3 is unclear. Leave it open.

Rear view. Face the microSD socket toward you. For the long strips put USB down. For Wio Core turn USB to the right. Positions follow the drawing.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| PB11 / 1 | I²C1 SDA |  |
| PB10 / 2 | I²C1 SCL |  |
| PB7 / 3 | I²C0 SDA |  |
| PB6 / 4 | I²C0 SCL |  |
| PB5 / 5 | I²C0 SMBA |  |
| PB0 / 6 | ADC IN8 |  |
| PB12 / 7 | SPI1 NSS |  |
| PB3 / 8 | JTDO |  |
| PB9 / 9 | Timer3 CH3 |  |
| 5V / 10 | Power rail |  |
| GND / 11 | Ground |  |
| VBAT / 12 | Battery rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.svg) · GD32 / Upper · connector positions · Seeed Studio · Wio Lite RISC-V · rear silkscreen and GD32VF103 Rev. 1.0 pin definitions. Connector order and signals reviewed on 2026-12-17. No electrical tests.

## GD32 / Lower

Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0. The third group is a two-column header on the Wio Core. Numbering runs across each pair, then down. GD32 alternate functions require configuration. Check the SD card and debug wiring for conflicts. The print at lower position 3 is unclear. Leave it open.

Rear view. Face the microSD socket toward you. For the long strips put USB down. For Wio Core turn USB to the right. Positions follow the drawing.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| RST / 1 | Reset |  |
| 3V3 / 2 | Power rail |  |
| Unclear / 3 | Leave open |  |
| GND / 4 | Ground |  |
| PA0 / 5 | ADC IN0 |  |
| PA1 / 6 | ADC IN1 |  |
| PA4 / 7 | SPI0 NSS |  |
| PA5 / 8 | SPI0 SCK |  |
| PA6 / 9 | SPI0 MISO |  |
| PA7 / 10 | SPI0 MOSI |  |
| PB13 / 11 | SPI1 SCK |  |
| PB15 / 12 | SPI1 MOSI |  |
| PB14 / 13 | SPI1 MISO |  |
| PA10 / 14 | USART0 RX |  |
| PA9 / 15 | USART0 TX |  |
| GND / 16 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.svg) · GD32 / Lower · connector positions · Seeed Studio · Wio Lite RISC-V · rear silkscreen and GD32VF103 Rev. 1.0 pin definitions. Connector order and signals reviewed on 2026-12-17. No electrical tests.

## Wio Core / Paired

Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0. The third group is a two-column header on the Wio Core. Numbering runs across each pair, then down. GD32 alternate functions require configuration. Check the SD card and debug wiring for conflicts. The print at lower position 3 is unclear. Leave it open.

Rear view. Face the microSD socket toward you. For the long strips put USB down. For Wio Core turn USB to the right. Positions follow the drawing.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply |  |
| GND / 2 | Ground |  |
| EN / 3 | Enable |  |
| IO16 / 4 | GPIO16 |  |
| IO14 / 5 | GPIO14 |  |
| TOUT / 6 | Analog input |  |
| IO12 / 7 | GPIO12 |  |
| RST / 8 | Reset |  |
| IO13 / 9 | GPIO13 |  |
| IO5 / 10 | GPIO5 |  |
| IO15 / 11 | Boot strap |  |
| GND / 12 | Ground |  |
| IO2 / 13 | Boot strap |  |
| TXD / 14 | UART output |  |
| IO0 / 15 | Boot strap |  |
| RXD / 16 | UART input |  |
| GND / 17 | Ground |  |
| IO4 / 18 | GPIO4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.svg) · Wio Core / Paired · connector positions · Seeed Studio · Wio Lite RISC-V · rear silkscreen and GD32VF103 Rev. 1.0 pin definitions. Connector order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0

**pinout image** · Seeed Studio · Wio Lite RISC-V · rear silkscreen and GD32VF103 Rev. 1.0 pin definitions. Connector order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![Wio Lite RISC-V GD32VF103 with ESP8266 reference preview](../../../../library/thumbs/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.webp)](../../../../library/media/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.svg)

[Open original reference](../../../../library/media/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce.svg) · [Source 2](https://wiki.seeedstudio.com/Wio_Lite_RISC_V_GD32VF103_with_ESP8266/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0. The third group is a two-column header on the Wio Core. Numbering runs across each pair, then down. GD32 alternate functions require configuration. Check the SD card and debug wiring for conflicts. The print at lower position 3 is unclear. Leave it open.

Image revision: Wio Lite RISC-V   /   GD32VF103 + ESP8266 · V1.0

SHA-256: `f03bbdf435edd827c9da7ad05aa960be65a025f5f44dd390a44ca30b3cbd41ce`

## Hardware Overview

**source reference** · Unreviewed source · PNG

[![Wio Lite RISC-V GD32VF103 with ESP8266 reference preview](../../../../library/thumbs/a3e539cecfd2c3f0a57a8e99afb2a512c5ac3e07f32aeada99623e8426258c80.webp)](../../../../library/media/a3e539cecfd2c3f0a57a8e99afb2a512c5ac3e07f32aeada99623e8426258c80.png)

[Open original reference](../../../../library/media/a3e539cecfd2c3f0a57a8e99afb2a512c5ac3e07f32aeada99623e8426258c80.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/Wio-Lite-RISC-V-GD32VF103/img/hardware.png) · [Source 2](https://wiki.seeedstudio.com/Wio_Lite_RISC_V_GD32VF103_with_ESP8266/)

Original source index: Hardware Overview. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `a3e539cecfd2c3f0a57a8e99afb2a512c5ac3e07f32aeada99623e8426258c80`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
