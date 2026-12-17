# Tab5

**M5Stack** · Source collection

Revision: Tab5 · C145/K145 · PCB revision unconfirmed

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G31/G32 share the camera, touch, sensors and audio I²C bus. EXT5V_EN controls the common 5 V output. HVIN, 5V and BAT have distinct roles. Follow the Tab5 power guide. This view covers the rear bus only. STRAP affects reset. Check shared nets before assigning secondary functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-f638cdc063642c1013)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Tab5)

- **schematic / board**: [Tab5 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1132/Tab5_Schematics_PDF.pdf) · [saved document](../../../../library/media/13cf3fd9954d39aa198e57b1bb94ec56af7d49107c80a245acc5bd90ac8ea329.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/Tab5) · online
- **hardware-guide / board**: [Tab5 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tab5.pdf) · [saved document](../../../../library/media/2a88b67625415045207cf6dc9be29728686a51831a4d718ccf4e2e519f3b0f44.pdf)

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G31/G32 share the camera, touch, sensors and audio I²C bus. EXT5V_EN controls the common 5 V output. HVIN, 5V and BAT have distinct roles. Follow the Tab5 power guide. This view covers the rear bus only. STRAP affects reset. Check shared nets before assigning secondary functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Tab5)

## M5-Bus

M5-Bus header only. G31/G32 share the camera, touch, sensors and audio I²C bus. EXT5V_EN controls the common 5 V output. HVIN, 5V and BAT have distinct roles. Follow the Tab5 power guide. This view covers the rear bus only. STRAP affects reset. Check shared nets before assigning secondary functions.

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G16 / 2 | GPIO · Digital I/O · ADC1_CH0 |  |
| GND / 3 | Ground |  |
| G17 / 4 | PB_IN · Port B input · ADC1_CH1 |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G18 / 7 | MOSI · SPI data out · ADC1_CH2 |  |
| G45 / 8 | GPIO · Digital I/O |  |
| G19 / 9 | MISO · SPI data in · ADC1_CH3 |  |
| G52 / 10 | PB_OUT · Port B output · ADC2_CH3 |  |
| G5 / 11 | SCK · SPI clock · TOUCH3 |  |
| 3V3 / 12 | 3.3 V rail |  |
| G38 / 13 | RXD0 · UART0 receive · STRAP |  |
| G37 / 14 | TXD0 · UART0 transmit · STRAP |  |
| G7 / 15 | PC_RX · Port C receive · TOUCH5 |  |
| G6 / 16 | PC_TX · Port C transmit · TOUCH4 |  |
| G31 / 17 | Int SDA · Internal I²C data |  |
| G32 / 18 | Int SCL · Internal I²C clock |  |
| G3 / 19 | GPIO · Digital I/O · TOUCH1 |  |
| G4 / 20 | GPIO · Digital I/O · TOUCH2 |  |
| G2 / 21 | GPIO · Digital I/O · TOUCH0 |  |
| G48 / 22 | GPIO · Digital I/O |  |
| G47 / 23 | GPIO · Digital I/O |  |
| G35 / 24 | GPIO · Digital I/O · STRAP |  |
| HVIN / 25 | Power contact |  |
| G51 / 26 | GPIO · Digital I/O · ADC2_CH2 |  |
| HVIN / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HVIN / 29 | Power contact |  |
| BAT / 30 | Battery rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a12121c73928dcf08b9c627ef2ab15bb3bcc373bccffcd570c614b8817546cac.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack C145/K145 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| 5V / Red | 5 V power rail | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G53 / Yellow | Configurable GPIO 53 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G54 / White | Configurable GPIO 54 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |

[Source evidence](https://docs.m5stack.com/en/core/Tab5) · HY2.0-4P / PORT.A · Transcribed from manufacturer table; independent electrical validation pending

## M5Stack Tab5 · C145/K145 · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack C145/K145 on 2026-12-17. No electrical test. · SVG

[![Tab5 reference preview](../../../../library/thumbs/a12121c73928dcf08b9c627ef2ab15bb3bcc373bccffcd570c614b8817546cac.webp)](../../../../library/media/a12121c73928dcf08b9c627ef2ab15bb3bcc373bccffcd570c614b8817546cac.svg)

[Open original reference](../../../../library/media/a12121c73928dcf08b9c627ef2ab15bb3bcc373bccffcd570c614b8817546cac.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a12121c73928dcf08b9c627ef2ab15bb3bcc373bccffcd570c614b8817546cac.svg) · [Source 2](https://docs.m5stack.com/en/core/Tab5) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. G31/G32 share the camera, touch, sensors and audio I²C bus. EXT5V_EN controls the common 5 V output. HVIN, 5V and BAT have distinct roles. Follow the Tab5 power guide. This view covers the rear bus only. STRAP affects reset. Check shared nets before assigning secondary functions.

Image revision: Tab5 · C145/K145 · PCB revision unconfirmed

SHA-256: `a12121c73928dcf08b9c627ef2ab15bb3bcc373bccffcd570c614b8817546cac`

## Tab5 Board PinMap Overview

**GPIO reference image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PNG

[![Tab5 reference preview](../../../../library/thumbs/82ef49b176e53bf2cbd062cde416684d358e038f2486824c1d31618df197ea85.webp)](../../../../library/media/82ef49b176e53bf2cbd062cde416684d358e038f2486824c1d31618df197ea85.png)

[Open original reference](../../../../library/media/82ef49b176e53bf2cbd062cde416684d358e038f2486824c1d31618df197ea85.png)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1132/C145_Pinmap_Overview.png) · [Source 2](https://docs.m5stack.com/en/core/Tab5)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `82ef49b176e53bf2cbd062cde416684d358e038f2486824c1d31618df197ea85`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Tab5 reference preview](../../../../library/thumbs/07f88cce34945190d8cddcab4b3adcb8ac415c83c20ac6a8f7ecf3d70c7032e6.webp)](../../../../library/media/07f88cce34945190d8cddcab4b3adcb8ac415c83c20ac6a8f7ecf3d70c7032e6.png)

[Open original reference](../../../../library/media/07f88cce34945190d8cddcab4b3adcb8ac415c83c20ac6a8f7ecf3d70c7032e6.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1132/C145_Model_Size_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/Tab5)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `07f88cce34945190d8cddcab4b3adcb8ac415c83c20ac6a8f7ecf3d70c7032e6`

## Tab5 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Tab5 reference preview](../../../../library/thumbs/2a88b67625415045207cf6dc9be29728686a51831a4d718ccf4e2e519f3b0f44.webp)](../../../../library/media/2a88b67625415045207cf6dc9be29728686a51831a4d718ccf4e2e519f3b0f44.pdf)

[Open original reference](../../../../library/media/2a88b67625415045207cf6dc9be29728686a51831a4d718ccf4e2e519f3b0f44.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Tab5.pdf) · [Source 2](https://docs.m5stack.com/en/core/Tab5)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `2a88b67625415045207cf6dc9be29728686a51831a4d718ccf4e2e519f3b0f44`

## Tab5 Schematics PDF

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![Tab5 reference preview](../../../../library/thumbs/13cf3fd9954d39aa198e57b1bb94ec56af7d49107c80a245acc5bd90ac8ea329.webp)](../../../../library/media/13cf3fd9954d39aa198e57b1bb94ec56af7d49107c80a245acc5bd90ac8ea329.pdf)

[Open original reference](../../../../library/media/13cf3fd9954d39aa198e57b1bb94ec56af7d49107c80a245acc5bd90ac8ea329.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1132/Tab5_Schematics_PDF.pdf) · [Source 2](https://docs.m5stack.com/en/core/Tab5)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `13cf3fd9954d39aa198e57b1bb94ec56af7d49107c80a245acc5bd90ac8ea329`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack C145/K145 manual p. 15 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Tab5 reference preview](../../../../library/thumbs/3ecf75b332fad901dc5165fa44b6b8deff718554f5538a8bfe0e76dd901b7a2e.webp)](../../../../library/media/3ecf75b332fad901dc5165fa44b6b8deff718554f5538a8bfe0e76dd901b7a2e.svg)

[Open original reference](../../../../library/media/3ecf75b332fad901dc5165fa44b6b8deff718554f5538a8bfe0e76dd901b7a2e.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3ecf75b332fad901dc5165fa44b6b8deff718554f5538a8bfe0e76dd901b7a2e.svg) · [Source 2](https://docs.m5stack.com/en/core/Tab5) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. The external 5 V rail is switched. Verify the Tab5 power and port settings.

Image revision: Tab5 · C145/K145 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `3ecf75b332fad901dc5165fa44b6b8deff718554f5538a8bfe0e76dd901b7a2e`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
