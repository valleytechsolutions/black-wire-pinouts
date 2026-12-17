# M5GO-Lite

**M5Stack** · ESP32 original

Revision: M5GO-Lite · K022 · PCB revision unconfirmed

Coverage: Face the host underside. Align the bus left and the three GND contacts at top left. G21/G22 serve the IMU and power chip. G23/G18 share display and card SPI. G19 carries card MISO. The fitted base uses G15 for LEDs and G34 for the microphone. Audio labels are alternate functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-m5go-lite)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/m5go_lite)

- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K022 · manual p. 8 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/M5GO-Lite.pdf) · online
- **hardware-guide / board**: [M5Stack K022 · M5GO-Lite](https://docs.m5stack.com/en/core/m5go_lite) · online

Face the host underside. Align the bus left and the three GND contacts at top left. G21/G22 serve the IMU and power chip. G23/G18 share display and card SPI. G19 carries card MISO. The fitted base uses G15 for LEDs and G34 for the microphone. Audio labels are alternate functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/m5go_lite)

## M5-Bus

G21/G22 serve the IMU and power chip. G23/G18 share display and card SPI. G19 carries card MISO. The fitted base uses G15 for LEDs and G34 for the microphone. Audio labels are alternate functions.

Face the host underside. Align the bus left and the three GND contacts at top left.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | ADC · IN ONLY · ADC1_CH7 |  |
| GND / 3 | Ground |  |
| G36 / 4 | ADC · Port B · IN ONLY · ADC1_CH0 |  |
| GND / 5 | Ground |  |
| EN / 6 | Enable / reset |  |
| G23 / 7 | MOSI |  |
| G25 / 8 | DAC / speaker · ADC2_CH8 |  |
| G19 / 9 | MISO |  |
| G26 / 10 | DAC · Port B · ADC2_CH9 |  |
| G18 / 11 | SCK |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | UART RX |  |
| G1 / 14 | UART TX |  |
| G16 / 15 | UART RX · Port C |  |
| G17 / 16 | UART TX · Port C |  |
| G21 / 17 | I²C SDA |  |
| G22 / 18 | I²C SCL |  |
| G2 / 19 | GPIO · STRAP · ADC2_CH2 |  |
| G5 / 20 | GPIO · STRAP |  |
| G12 / 21 | IIS_SK · STRAP · ADC2_CH5 |  |
| G13 / 22 | IIS_WS · ADC2_CH4 |  |
| G15 / 23 | IIS_OUT · LEDs · STRAP · ADC2_CH3 |  |
| G0 / 24 | IIS_MK · STRAP · ADC2_CH1 |  |
| HPWR / 25 | Power contact |  |
| G34 / 26 | IIS_IN · mic · IN ONLY · ADC1_CH6 |  |
| HPWR / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HPWR / 29 | Power contact |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/51000a1a1dcbefce2d9c8cc7d04e3d0b2f1d5139acb8d83f244854f4dc5f2730.svg) · M5-Bus · contact numbers · Checked M-BUS Line 0/1 and peripheral tables and M5Stack K022 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Port C is omitted. Its conductor order requires confirmation against the base.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K022 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Port C is omitted. Its conductor order requires confirmation against the base.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K022 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack M5GO-Lite · K022 · M5-Bus

**pinout image** · Checked M-BUS Line 0/1 and peripheral tables and M5Stack K022 on 2026-12-17. No electrical test. · SVG

[![M5GO-Lite reference preview](../../../../library/thumbs/51000a1a1dcbefce2d9c8cc7d04e3d0b2f1d5139acb8d83f244854f4dc5f2730.webp)](../../../../library/media/51000a1a1dcbefce2d9c8cc7d04e3d0b2f1d5139acb8d83f244854f4dc5f2730.svg)

[Open original reference](../../../../library/media/51000a1a1dcbefce2d9c8cc7d04e3d0b2f1d5139acb8d83f244854f4dc5f2730.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/51000a1a1dcbefce2d9c8cc7d04e3d0b2f1d5139acb8d83f244854f4dc5f2730.svg) · [Source 2](https://docs.m5stack.com/en/core/m5go_lite) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G21/G22 serve the IMU and power chip. G23/G18 share display and card SPI. G19 carries card MISO. The fitted base uses G15 for LEDs and G34 for the microphone. Audio labels are alternate functions.

Image revision: M5GO-Lite · K022 · PCB revision unconfirmed

SHA-256: `51000a1a1dcbefce2d9c8cc7d04e3d0b2f1d5139acb8d83f244854f4dc5f2730`

## Pinout

**GPIO reference image** · Reviewed source · PNG

[![M5GO-Lite reference preview](../../../../library/thumbs/1d56ae18bba4846fa50bdbeb8e114e57de55f0adedf32fc68b32176828283ec0.webp)](../../../../library/media/1d56ae18bba4846fa50bdbeb8e114e57de55f0adedf32fc68b32176828283ec0.png)

[Open original reference](../../../../library/media/1d56ae18bba4846fa50bdbeb8e114e57de55f0adedf32fc68b32176828283ec0.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://static-cdn.m5stack.com/resource/docs/products/core/common/core1_mbus.webp) · [Source 2](https://docs.m5stack.com/en/core/m5go_lite)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `1d56ae18bba4846fa50bdbeb8e114e57de55f0adedf32fc68b32176828283ec0`

## HY2.0-4P · PORT.A, PORT.B · cable view

**connector reference** · M5Stack K022 manual p. 8 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![M5GO-Lite reference preview](../../../../library/thumbs/52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395.webp)](../../../../library/media/52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395.svg)

[Open original reference](../../../../library/media/52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395.svg) · [Source 2](https://docs.m5stack.com/en/core/m5go_lite) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Port C is omitted. Its conductor order requires confirmation against the base.

Image revision: M5GO-Lite · K022 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `52c3a0e06b6e37067258d4783261aed2047790cdf9d57858f718bc5c59c7d395`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
