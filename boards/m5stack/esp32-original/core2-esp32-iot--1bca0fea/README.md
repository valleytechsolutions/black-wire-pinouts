# Core2 ESP32 IoT

**M5Stack** · ESP32 original

Revision: Core2 · K010 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-esp32-core2-esp32-iot)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2)

- **schematic / board**: [Core2 - Core Section Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [saved document](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)
- **hardware-guide / board**: [Core2 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2.pdf) · [saved document](../../../../library/media/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.pdf)
- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Core2)

## M5-Bus

Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | ADC · Analog input |  |
| GND / 3 | Ground |  |
| G36 / 4 | ADC · Analog input |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G23 / 7 | MOSI · SPI data out |  |
| G25 / 8 | DAC · Analog output |  |
| G38 / 9 | MISO · SPI data in |  |
| G26 / 10 | DAC · Analog output |  |
| G18 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | RXD0 · UART0 receive |  |
| G1 / 14 | TXD0 · UART0 transmit |  |
| G13 / 15 | RXD2 · UART2 receive |  |
| G14 / 16 | TXD2 · UART2 transmit |  |
| G21 / 17 | Int SDA · Internal I²C data |  |
| G22 / 18 | Int SCL · Internal I²C clock |  |
| G32 / 19 | PORT.A SDA · Port A data |  |
| G33 / 20 | PORT.A SCL · Port A clock |  |
| G27 / 21 | GPIO · Digital I/O |  |
| G19 / 22 | GPIO · Digital I/O |  |
| G2 / 23 | I2S_DOUT · Audio data out |  |
| G0 / 24 | I2S_LRCK · Audio word select |  |
| NC / 25 | No connection |  |
| G34 / 26 | I2S_DATA · Audio data |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ec5d16a28dd2d262e8d728b612106a834d8f68d820a0409e8148a8bc8cdb0c9.svg) · Core2 - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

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

## Core2 - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Core2 ESP32 IoT reference preview](../../../../library/thumbs/8ec5d16a28dd2d262e8d728b612106a834d8f68d820a0409e8148a8bc8cdb0c9.webp)](../../../../library/media/8ec5d16a28dd2d262e8d728b612106a834d8f68d820a0409e8148a8bc8cdb0c9.svg)

[Open original reference](../../../../library/media/8ec5d16a28dd2d262e8d728b612106a834d8f68d820a0409e8148a8bc8cdb0c9.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ec5d16a28dd2d262e8d728b612106a834d8f68d820a0409e8148a8bc8cdb0c9.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Core2 · K010 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `8ec5d16a28dd2d262e8d728b612106a834d8f68d820a0409e8148a8bc8cdb0c9`

## Core2 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Core2 ESP32 IoT reference preview](../../../../library/thumbs/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.webp)](../../../../library/media/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.pdf)

[Open original reference](../../../../library/media/5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Core2.pdf) · [Source 2](https://docs.m5stack.com/en/core/core2)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `5954e69fc57581ae0ca0318911ec326d20a4d191df9f45f06b87c3b6952a761b`

## Core2 - Core Section Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Core2 ESP32 IoT reference preview](../../../../library/thumbs/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.webp)](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

[Open original reference](../../../../library/media/4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/644/CORE2_V1.0_SCH.pdf) · [Source 2](https://docs.m5stack.com/en/core/core2)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `4a59d16291c7de9d9deda31fe154c8b5ac3c8f92209f6f8206d72f97afeea94f`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K010 manual p. 9 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Core2 ESP32 IoT reference preview](../../../../library/thumbs/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.webp)](../../../../library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg)

[Open original reference](../../../../library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b.svg) · [Source 2](https://docs.m5stack.com/en/core/Core2) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. K010 main unit only. Check the attached base separately for B and C.

Image revision: Core2 · K010 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `1b2e42d58a5fed2093abc4748e2f1a5e0c466d07196778f69e5d92966fcb160b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
