# Core2 v1.1

**M5Stack** · ESP32 original

Revision: Core2 v1.1 · K010-V11 · v1.1

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against M5 Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-core2-v1-1)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2_v1.1)

- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K010-V11 · manual p. 12 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2_v1.1.pdf) · online
- **hardware-guide / board**: [M5Stack K010-V11 · Core2 v1.1](https://docs.m5stack.com/en/core/Core2_v1.1) · online

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against M5 Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2_v1.1)

## M5-Bus

M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against M5 Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | ADC · Analog input · IN ONLY · ADC1_CH7 |  |
| GND / 3 | Ground |  |
| G36 / 4 | ADC · Analog input · IN ONLY · ADC1_CH0 |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G23 / 7 | MOSI · SPI data out |  |
| G25 / 8 | DAC · Analog output · ADC2_CH8 |  |
| G38 / 9 | MISO · SPI data in · IN ONLY · ADC1_CH2 |  |
| G26 / 10 | DAC · Analog output · ADC2_CH9 |  |
| G18 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | RXD0 · UART0 receive |  |
| G1 / 14 | TXD0 · UART0 transmit |  |
| G13 / 15 | RXD2 · UART2 receive · ADC2_CH4 |  |
| G14 / 16 | TXD2 · UART2 transmit · ADC2_CH6 |  |
| G21 / 17 | Int SDA · Internal I²C data |  |
| G22 / 18 | Int SCL · Internal I²C clock |  |
| G32 / 19 | PORT.A SDA · Port A data · ADC1_CH4 |  |
| G33 / 20 | PORT.A SCL · Port A clock · ADC1_CH5 |  |
| G27 / 21 | GPIO · Digital I/O · ADC2_CH7 |  |
| G19 / 22 | GPIO · Digital I/O |  |
| G2 / 23 | I2S_DOUT · Audio data out · STRAP · ADC2_CH2 |  |
| G0 / 24 | I2S_LRCK · Audio word select · STRAP · ADC2_CH1 |  |
| NC / 25 | No connection |  |
| G34 / 26 | I2S_DATA · Audio data · IN ONLY · ADC1_CH6 |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/483aa463051eea2b5e955063c3a8a77637cb033f0ed36d4b94a494c0de38b156.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K010-V11 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Main unit only. Check the attached base separately for B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b24538924f2f7534060b4b5d9fb9554ad52def8258756610881dd1e4ee33caef.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K010-V11 manual p. 12 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Core2 v1.1 · K010-V11 · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K010-V11 on 2026-12-17. No electrical test. · SVG

[![Core2 v1.1 reference preview](../../../../library/thumbs/483aa463051eea2b5e955063c3a8a77637cb033f0ed36d4b94a494c0de38b156.webp)](../../../../library/media/483aa463051eea2b5e955063c3a8a77637cb033f0ed36d4b94a494c0de38b156.svg)

[Open original reference](../../../../library/media/483aa463051eea2b5e955063c3a8a77637cb033f0ed36d4b94a494c0de38b156.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/483aa463051eea2b5e955063c3a8a77637cb033f0ed36d4b94a494c0de38b156.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against M5 Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

Image revision: Core2 v1.1 · K010-V11 · v1.1

SHA-256: `483aa463051eea2b5e955063c3a8a77637cb033f0ed36d4b94a494c0de38b156`

## Pinout

**GPIO reference image** · Reviewed source · PNG

[![Core2 v1.1 reference preview](../../../../library/thumbs/31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f.webp)](../../../../library/media/31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f.png)

[Open original reference](../../../../library/media/31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://www.gwendesign.com/kb/m5stack/img/M5StackM5Core2GPIO.png) · [Source 2](https://docs.m5stack.com/en/core/Core2%20v1.1)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K010-V11 manual p. 12 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core2 v1.1 reference preview](../../../../library/thumbs/b24538924f2f7534060b4b5d9fb9554ad52def8258756610881dd1e4ee33caef.webp)](../../../../library/media/b24538924f2f7534060b4b5d9fb9554ad52def8258756610881dd1e4ee33caef.svg)

[Open original reference](../../../../library/media/b24538924f2f7534060b4b5d9fb9554ad52def8258756610881dd1e4ee33caef.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b24538924f2f7534060b4b5d9fb9554ad52def8258756610881dd1e4ee33caef.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Main unit only. Check the attached base separately for B and C.

Image revision: Core2 v1.1 · K010-V11 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `b24538924f2f7534060b4b5d9fb9554ad52def8258756610881dd1e4ee33caef`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
