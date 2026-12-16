# Tough

**M5Stack** · Source collection

Revision: Tough · K034 · M5Stack manual 2026-12-01 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-16add3f5d8350cb185)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tough.pdf)

- **schematic / board**: [Tough Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/647/Tough-Schematics-PDF.pdf) · [saved document](../../../../library/media/0ca43ae786abc18a20b3cf9292e444a311a8f8acd661a56bfdcea8e631e2c3ab.pdf)
- **hardware-guide / board**: [M5Stack K034 · manual p. 8 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tough.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tough.pdf)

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
| G21 / 17 | SYS_SDA · System I²C data |  |
| G22 / 18 | SYS_SCL · System I²C clock |  |
| G32 / 19 | EXT_SDA · External I²C data |  |
| G33 / 20 | EXT_SCL · External I²C clock |  |
| G27 / 21 | GPIO · Digital I/O |  |
| G19 / 22 | GPIO · Digital I/O |  |
| G2 / 23 | GPIO · Digital I/O |  |
| G0 / 24 | GPIO · Digital I/O |  |
| NC / 25 | No connection |  |
| G34 / 26 | ADC · Analog input |  |
| NC / 27 | No connection |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No connection |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8f10eebaa0eb8cf176a4602cbff0d9dfe6cd40b1316806233bdbf6b49a538db8.svg) · Tough - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Original Tough K034 only. ToughC5 uses a different controller and connector map.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G32 / Yellow | GPIO 32 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G33 / White | GPIO 33 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K034 manual p. 8. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Original Tough K034 only. ToughC5 uses a different controller and connector map.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K034 manual p. 8. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Original Tough K034 only. ToughC5 uses a different controller and connector map.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G14 / Yellow | GPIO 14 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G13 / White | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K034 manual p. 8. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Tough - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![Tough reference preview](../../../../library/thumbs/8f10eebaa0eb8cf176a4602cbff0d9dfe6cd40b1316806233bdbf6b49a538db8.webp)](../../../../library/media/8f10eebaa0eb8cf176a4602cbff0d9dfe6cd40b1316806233bdbf6b49a538db8.svg)

[Open original reference](../../../../library/media/8f10eebaa0eb8cf176a4602cbff0d9dfe6cd40b1316806233bdbf6b49a538db8.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8f10eebaa0eb8cf176a4602cbff0d9dfe6cd40b1316806233bdbf6b49a538db8.svg) · [Source 2](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tough.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Use this model only. Check shared signals, boot pins and power limits before wiring. Power contacts are not GPIO.

Image revision: Tough · K034 · M5Stack manual 2026-12-01 · match your PCB revision

SHA-256: `8f10eebaa0eb8cf176a4602cbff0d9dfe6cd40b1316806233bdbf6b49a538db8`

## Dimensions

**source reference** · Unreviewed source · JPG

[![Tough reference preview](../../../../library/thumbs/691df72ad5bcd4ecf994b3a48cc1775277fce0697fd115045622e9fab1644b6e.webp)](../../../../library/media/691df72ad5bcd4ecf994b3a48cc1775277fce0697fd115045622e9fab1644b6e.jpg)

[Open original reference](../../../../library/media/691df72ad5bcd4ecf994b3a48cc1775277fce0697fd115045622e9fab1644b6e.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/tough/img-212b414b-6980-4460-92a2-9c680620cb58.jpg) · [Source 2](https://docs.m5stack.com/en/core/tough)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `691df72ad5bcd4ecf994b3a48cc1775277fce0697fd115045622e9fab1644b6e`

## Tough Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Tough reference preview](../../../../library/thumbs/0ca43ae786abc18a20b3cf9292e444a311a8f8acd661a56bfdcea8e631e2c3ab.webp)](../../../../library/media/0ca43ae786abc18a20b3cf9292e444a311a8f8acd661a56bfdcea8e631e2c3ab.pdf)

[Open original reference](../../../../library/media/0ca43ae786abc18a20b3cf9292e444a311a8f8acd661a56bfdcea8e631e2c3ab.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/647/Tough-Schematics-PDF.pdf) · [Source 2](https://docs.m5stack.com/en/core/tough)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `0ca43ae786abc18a20b3cf9292e444a311a8f8acd661a56bfdcea8e631e2c3ab`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K034 manual p. 8. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Tough reference preview](../../../../library/thumbs/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.webp)](../../../../library/media/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.svg)

[Open original reference](../../../../library/media/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3.svg) · [Source 2](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tough.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Original Tough K034 only. ToughC5 uses a different controller and connector map.

Image revision: Tough · K034 · M5Stack manual 2026-12-01 · match your PCB revision

SHA-256: `c4d9231c5ffed277dcd88211397c3edd0545cd03723174219e5388ca3922abe3`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
