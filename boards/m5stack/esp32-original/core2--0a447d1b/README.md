# Core2

**M5Stack** · ESP32 original

Revision: Core2 · K010 · PCB revision unconfirmed

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-core2)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2)

- **schematic / board**: [Core2 - Core Section Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [saved document](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)
- **hardware-guide / board**: [Core2 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2.pdf) · [saved document](../../../../library/media/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.pdf)
- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K010 · Core2](https://docs.m5stack.com/en/core/Core2) · online

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2)

## M5-Bus

M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a1d3c5d677dadd873dbab600801de7df2e7e971e839cea708fcd5a10a7227c3c.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K010 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. K010 main unit only. Check the attached base separately for B and C.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K010 manual p. 9 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Core2 · K010 · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K010 on 2026-12-17. No electrical test. · SVG

[![Core2 reference preview](../../../../library/thumbs/a1d3c5d677dadd873dbab600801de7df2e7e971e839cea708fcd5a10a7227c3c.webp)](../../../../library/media/a1d3c5d677dadd873dbab600801de7df2e7e971e839cea708fcd5a10a7227c3c.svg)

[Open original reference](../../../../library/media/a1d3c5d677dadd873dbab600801de7df2e7e971e839cea708fcd5a10a7227c3c.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a1d3c5d677dadd873dbab600801de7df2e7e971e839cea708fcd5a10a7227c3c.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. G23, G38 and G18 serve the display and card. G21/G22 serve internal I²C. G1/G3 share the serial bridge. Remove the battery bottom before stacking modules. M5Stack warns against Base series bases. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

Image revision: Core2 · K010 · PCB revision unconfirmed

SHA-256: `a1d3c5d677dadd873dbab600801de7df2e7e971e839cea708fcd5a10a7227c3c`

## Pinout

**GPIO reference image** · Reviewed source · PNG

[![Core2 reference preview](../../../../library/thumbs/31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f.webp)](../../../../library/media/31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f.png)

[Open original reference](../../../../library/media/31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://www.gwendesign.com/kb/m5stack/img/M5StackM5Core2GPIO.png) · [Source 2](https://docs.m5stack.com/en/core/core2)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `31abfdb0fd464a87fd03e0cd0c713fec83d3b550f3b4958eccbc3123a3b8de6f`

## Dimensions

**source reference** · Unreviewed source · JPG

[![Core2 reference preview](../../../../library/thumbs/3e20685bc8d203c5380e4ce97c72475059d89a89c6785ebd77af87c1ef546b1b.webp)](../../../../library/media/3e20685bc8d203c5380e4ce97c72475059d89a89c6785ebd77af87c1ef546b1b.jpg)

[Open original reference](../../../../library/media/3e20685bc8d203c5380e4ce97c72475059d89a89c6785ebd77af87c1ef546b1b.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/core2/%E5%B0%BA%E5%AF%B8%E5%9B%BE.jpg) · [Source 2](https://docs.m5stack.com/en/core/core2)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `3e20685bc8d203c5380e4ce97c72475059d89a89c6785ebd77af87c1ef546b1b`

## Core2 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Core2 reference preview](../../../../library/thumbs/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.webp)](../../../../library/media/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.pdf)

[Open original reference](../../../../library/media/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2.pdf) · [Source 2](https://docs.m5stack.com/en/core/core2)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b`

## Core2 - Core Section Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Core2 reference preview](../../../../library/thumbs/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.webp)](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

[Open original reference](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [Source 2](https://docs.m5stack.com/en/core/core2)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K010 manual p. 9 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core2 reference preview](../../../../library/thumbs/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.webp)](../../../../library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg)

[Open original reference](../../../../library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. K010 main unit only. Check the attached base separately for B and C.

Image revision: Core2 · K010 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
