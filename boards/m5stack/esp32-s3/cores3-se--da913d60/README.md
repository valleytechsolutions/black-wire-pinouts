# CoreS3-SE

**M5Stack** · ESP32-S3

Revision: CoreS3-SE · K128-SE · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. 25, 27 and 29 are NC on the SE. Do not reuse the CoreS3 Base DIN power map here. Check shared signals before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-cores3-se)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/CoreS3-SE)

- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K128-SE · manual p. 11 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3-SE.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. 25, 27 and 29 are NC on the SE. Do not reuse the CoreS3 Base DIN power map here. Check shared signals before wiring.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/CoreS3-SE)

## M5-Bus

25, 27 and 29 are NC on the SE. Do not reuse the CoreS3 Base DIN power map here. Check shared signals before wiring.

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G10 / 2 | ADC · Analog input |  |
| GND / 3 | Ground |  |
| G8 / 4 | PB_IN · Port B input |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G37 / 7 | MOSI · SPI data out |  |
| G5 / 8 | GPIO · Digital I/O |  |
| G35 / 9 | MISO · SPI data in |  |
| G9 / 10 | PB_OUT · Port B output |  |
| G36 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G44 / 13 | RXD0 · UART0 receive |  |
| G43 / 14 | TXD0 · UART0 transmit |  |
| G18 / 15 | PC_RX · Port C receive |  |
| G17 / 16 | PC_TX · Port C transmit |  |
| G12 / 17 | Int SDA · Internal I²C data |  |
| G11 / 18 | Int SCL · Internal I²C clock |  |
| G2 / 19 | PORT.A SDA · Port A data |  |
| G1 / 20 | PORT.A SCL · Port A clock |  |
| G6 / 21 | GPIO · Digital I/O |  |
| G7 / 22 | GPIO · Digital I/O |  |
| G13 / 23 | I2S_DOUT · Audio data out |  |
| G0 / 24 | I2S_MCLK · Audio master clock |  |
| NC / 25 | No connection |  |
| G14 / 26 | I2S_DIN · Audio data in |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/33256327b6e654a2afb6f369ae9b3f99ef85aaba9697d34049a8438e5ce2e4c9.svg) · CoreS3-SE - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only the named Grove connector is shown. Check the exact SKU before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b6fef5b19544e15d4bff35345ca943319ce415b4bc931a343185434a07db1c39.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K128-SE manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## CoreS3-SE - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![CoreS3-SE reference preview](../../../../library/thumbs/33256327b6e654a2afb6f369ae9b3f99ef85aaba9697d34049a8438e5ce2e4c9.webp)](../../../../library/media/33256327b6e654a2afb6f369ae9b3f99ef85aaba9697d34049a8438e5ce2e4c9.svg)

[Open original reference](../../../../library/media/33256327b6e654a2afb6f369ae9b3f99ef85aaba9697d34049a8438e5ce2e4c9.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/33256327b6e654a2afb6f369ae9b3f99ef85aaba9697d34049a8438e5ce2e4c9.svg) · [Source 2](https://docs.m5stack.com/en/core/CoreS3-SE) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. 25, 27 and 29 are NC on the SE. Do not reuse the CoreS3 Base DIN power map here. Check shared signals before wiring.

Image revision: CoreS3-SE · K128-SE · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `33256327b6e654a2afb6f369ae9b3f99ef85aaba9697d34049a8438e5ce2e4c9`

## Pinout

**GPIO reference image** · Reviewed source · PNG

[![CoreS3-SE reference preview](../../../../library/thumbs/d093a356f67b1d8ecaf5280d35d40c5dba31625ae3297cdf74fd769af72b8ecf.webp)](../../../../library/media/d093a356f67b1d8ecaf5280d35d40c5dba31625ae3297cdf74fd769af72b8ecf.png)

[Open original reference](../../../../library/media/d093a356f67b1d8ecaf5280d35d40c5dba31625ae3297cdf74fd769af72b8ecf.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/M5CORES3%20SE/7d8564d8e14a62cbb1f6b8a718ceb9c.png) · [Source 2](https://docs.m5stack.com/en/core/M5CoreS3%20SE)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `d093a356f67b1d8ecaf5280d35d40c5dba31625ae3297cdf74fd769af72b8ecf`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K128-SE manual p. 11 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![CoreS3-SE reference preview](../../../../library/thumbs/b6fef5b19544e15d4bff35345ca943319ce415b4bc931a343185434a07db1c39.webp)](../../../../library/media/b6fef5b19544e15d4bff35345ca943319ce415b4bc931a343185434a07db1c39.svg)

[Open original reference](../../../../library/media/b6fef5b19544e15d4bff35345ca943319ce415b4bc931a343185434a07db1c39.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b6fef5b19544e15d4bff35345ca943319ce415b4bc931a343185434a07db1c39.svg) · [Source 2](https://docs.m5stack.com/en/core/CoreS3-SE) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the named Grove connector is shown. Check the exact SKU before use.

Image revision: CoreS3-SE · K128-SE · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `b6fef5b19544e15d4bff35345ca943319ce415b4bc931a343185434a07db1c39`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
