# NanoPi Duo2 IoT-Box

**FriendlyELEC** · Expansion

Revision: NanoPi Duo2 IoT-Box · PCB revision unconfirmed

Coverage: IoT-Box module interface. Read pins 1–16 on the left, then 17–32 on the right, following the published groups. Match carrier markings first. UART and SPI share pads. Respect the Ethernet, USB, microphone and line-level connections.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-duo2-iot-box)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo2_IoT-Box)

- **hardware-guide / board**: [Manufacturer hardware manual and specifications](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo2_IoT-Box) · online
- **schematic / board**: [Schematic_NanoPi_Duo2_IoT_Box-1808.pdf](https://wiki.friendlyelec.com/wiki/images/d/d5/Schematic_NanoPi_Duo2_IoT_Box-1808.pdf) · online

IoT-Box module interface. Read pins 1–16 on the left, then 17–32 on the right, following the published groups. Match carrier markings first. UART and SPI share pads. Respect the Ethernet, USB, microphone and line-level connections.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer specifications & hardware guide](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo2_IoT-Box)

## Duo2 module header

Match carrier markings first. UART and SPI share pads. Respect the Ethernet, USB, microphone and line-level connections.

IoT-Box module interface. Read pins 1–16 on the left, then 17–32 on the right, following the published groups.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VDD_5V / 1 | Supply rail. Check direction. |  |
| VDD_5V / 2 | Supply rail. Check direction. |  |
| SYS_3.3V / 3 | Supply rail. Check direction. |  |
| GND / 4 | Ground return. |  |
| GPIOL11 / IR-RX / 5 | Digital I/O · Infrared receive. Documented signals share this contact. |  |
| GPIOG11 / 6 | Digital I/O. |  |
| USB-DM3 / 7 | USB interface. |  |
| USB-DP3 / 8 | USB interface. |  |
| USB-DM2 / 9 | USB interface. |  |
| USB-DP2 / 10 | USB interface. |  |
| EPHY-RXN / 11 | Ethernet interface. |  |
| EPHY-RXP / 12 | Ethernet interface. |  |
| EPHY-TXN / 13 | Ethernet interface. |  |
| EPHY-TXP / 14 | Ethernet interface. |  |
| EPHY-LED-LINK / 15 | Status indicator. Check sharing. |  |
| EPHY-LED-SPD / 16 | Status indicator. Check sharing. |  |
| DEBUG_RX(UART_RXD0) / GPIOA5 / PWM0 / 17 | Serial receive · Digital I/O · Pulse width modulation. Documented signals share this contact. |  |
| DEBUG_TX(UART_TXD0) / GPIOA4 / 18 | Serial transmit · Digital I/O. Documented signals share this contact. |  |
| GND / 19 | Ground return. |  |
| I2C0_SCL / GPIOA11 / 20 | Two-wire clock · Digital I/O. Documented signals share this contact. |  |
| I2C0_SDA / GPIOA12 / 21 | Two-wire data · Digital I/O. Documented signals share this contact. |  |
| UART3_TX / SPI1_CS / GPIOA13 / 22 | Serial transmit · Chip select · Digital I/O. Documented signals share this contact. |  |
| UART3_RX / SPI1_CLK / GPIOA14 / 23 | Serial receive · Serial clock · Digital I/O. Documented signals share this contact. |  |
| UART3_CTS / SPI1_MISO / GPIOA16 / 24 | Serial flow control · Controller data in · Digital I/O. Documented signals share this contact. |  |
| UART3_RTS / SPI1_MOSI / GPIOA15 / 25 | Serial flow control · Controller data out · Digital I/O. Documented signals share this contact. |  |
| UART1_RX / GPIOG7 / 26 | Serial receive · Digital I/O. Documented signals share this contact. |  |
| UART1_TX / GPIOG6 / 27 | Serial transmit · Digital I/O. Documented signals share this contact. |  |
| CVBS / 28 | Composite video. |  |
| LINEOUT_L / 29 | Audio output. |  |
| LINEOUT_R / 30 | Audio output. |  |
| MIC_P / 31 | Microphone input. |  |
| MIC_N / 32 | Microphone input. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fc9f33c4898aa2580203a9c694fd9536a1feaa2981b84bd98033c45c6edbed23.svg) · FriendlyELEC · NanoPi Duo header pin spec · Duo2 module header · Checked against FriendlyELEC · NanoPi Duo header pin spec. Confirm PCB and contact numbering. No electrical test.

## NanoPi Duo2 IoT-Box · Duo2 module header

**pinout image** · Checked against FriendlyELEC · NanoPi Duo header pin spec. Confirm PCB and contact numbering. No electrical test. · SVG

[![NanoPi Duo2 IoT-Box reference preview](../../../../library/thumbs/fc9f33c4898aa2580203a9c694fd9536a1feaa2981b84bd98033c45c6edbed23.webp)](../../../../library/media/fc9f33c4898aa2580203a9c694fd9536a1feaa2981b84bd98033c45c6edbed23.svg)

[Open original reference](../../../../library/media/fc9f33c4898aa2580203a9c694fd9536a1feaa2981b84bd98033c45c6edbed23.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin data from FriendlyELEC.. Source/manufacturer: FriendlyELEC.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/fc9f33c4898aa2580203a9c694fd9536a1feaa2981b84bd98033c45c6edbed23.svg) · [Source 2](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo2_IoT-Box) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

IoT-Box module interface. Read pins 1–16 on the left, then 17–32 on the right, following the published groups. Match carrier markings first. UART and SPI share pads. Respect the Ethernet, USB, microphone and line-level connections.

Image revision: NanoPi Duo2 IoT-Box · PCB revision unconfirmed

SHA-256: `fc9f33c4898aa2580203a9c694fd9536a1feaa2981b84bd98033c45c6edbed23`

## NanoPi_Duo2_IoT-Box-layout.jpg

**board labeling image** · Reviewed source · JPG

[![NanoPi Duo2 IoT-Box reference preview](../../../../library/thumbs/23e50d355f90aef5c47538e9f63e5935e2cfeec4d1dc34443f4ec3ef5d1c873d.webp)](../../../../library/media/23e50d355f90aef5c47538e9f63e5935e2cfeec4d1dc34443f4ec3ef5d1c873d.jpg)

[Open original reference](../../../../library/media/23e50d355f90aef5c47538e9f63e5935e2cfeec4d1dc34443f4ec3ef5d1c873d.jpg)

**Credit and rights:** FriendlyELEC / original reference contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by the Black Wire editorial license.. Source/manufacturer: FriendlyELEC.

[Source 1](https://wiki.friendlyelec.com/wiki/images/0/03/NanoPi_Duo2_IoT-Box-layout.jpg) · [Source 2](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo2_IoT-Box)

Labeled board and connector locations. This is not a per-pin signal map.

Image revision: NanoPi_Duo2_IoT-Box-layout.jpg

SHA-256: `23e50d355f90aef5c47538e9f63e5935e2cfeec4d1dc34443f4ec3ef5d1c873d`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
