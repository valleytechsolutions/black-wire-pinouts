# CoreS3

**M5Stack** · ESP32-S3

Revision: CoreS3 · K128 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. 25, 27 and 29 are marked HVIN for Base DIN. Check the fitted base before connecting power. Do not use them as GPIO.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-esp32-cores3)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3.pdf)

- **schematic / board**: [Base DIN Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/559/SCH_DinBase_V1.1.pdf) · [saved document](../../../../library/media/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.pdf)
- **schematic / board**: [CoreS3 Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/490/Sch_M5_CoreS3_v1.0.pdf) · [saved document](../../../../library/media/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.pdf)
- **hardware-guide / board**: [CoreS3 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3.pdf) · [saved document](../../../../library/media/a8c62ec1e4ce230898ca44ef3fdeeee6d2870198eaead647dc9f9d44ef4529ac.pdf)
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. 25, 27 and 29 are marked HVIN for Base DIN. Check the fitted base before connecting power. Do not use them as GPIO.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3.pdf)

## M5-Bus

25, 27 and 29 are marked HVIN for Base DIN. Check the fitted base before connecting power. Do not use them as GPIO.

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
| HVIN(Base DIN) / 25 | Base DIN only |  |
| G14 / 26 | I2S_DIN · Audio data in |  |
| HVIN(Base DIN) / 27 | Base DIN only |  |
| 5V / 28 | 5 V rail |  |
| HVIN(Base DIN) / 29 | Base DIN only |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/595ea7d6f7bf9f844fde91a100330386711191e9ba7d4849f52e83b26ab0b7b2.svg) · CoreS3 - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Ports B and C require the matching CoreS3 base. Check which base is fitted.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K128 manual p. 15. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Ports B and C require the matching CoreS3 base. Check which base is fitted.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G9 / Yellow | GPIO 9 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G8 / White | GPIO 8 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K128 manual p. 15. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Ports B and C require the matching CoreS3 base. Check which base is fitted.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G17 / Yellow | GPIO 17 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G18 / White | GPIO 18 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K128 manual p. 15. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## CoreS3 - M5-Bus

**pinout image** · Checked against M5Stack M5-Bus pin map, bottom view. Verify hardware revision before use. No bench testing. · SVG

[![CoreS3 reference preview](../../../../library/thumbs/595ea7d6f7bf9f844fde91a100330386711191e9ba7d4849f52e83b26ab0b7b2.webp)](../../../../library/media/595ea7d6f7bf9f844fde91a100330386711191e9ba7d4849f52e83b26ab0b7b2.svg)

[Open original reference](../../../../library/media/595ea7d6f7bf9f844fde91a100330386711191e9ba7d4849f52e83b26ab0b7b2.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/595ea7d6f7bf9f844fde91a100330386711191e9ba7d4849f52e83b26ab0b7b2.svg) · [Source 2](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. 25, 27 and 29 are marked HVIN for Base DIN. Check the fitted base before connecting power. Do not use them as GPIO.

Image revision: CoreS3 · K128 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `595ea7d6f7bf9f844fde91a100330386711191e9ba7d4849f52e83b26ab0b7b2`

## Pinout

**GPIO reference image** · Reviewed source · PNG

[![CoreS3 reference preview](../../../../library/thumbs/a54886479bb8056bc4f1d3cbff5434f4c70656d7ea41212139513a92a46d4fbd.webp)](../../../../library/media/a54886479bb8056bc4f1d3cbff5434f4c70656d7ea41212139513a92a46d4fbd.png)

[Open original reference](../../../../library/media/a54886479bb8056bc4f1d3cbff5434f4c70656d7ea41212139513a92a46d4fbd.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/M5CORES3%20SE/c9024cfa50b8d7c31ca7505668770ee.png) · [Source 2](https://docs.m5stack.com/en/core/CoreS3)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `a54886479bb8056bc4f1d3cbff5434f4c70656d7ea41212139513a92a46d4fbd`

## Dimensions

**source reference** · Unreviewed source · PNG

[![CoreS3 reference preview](../../../../library/thumbs/72972ff58cc25164fb538e0383e198176f7ddcc548f3d9173c6077e5870a0d1a.webp)](../../../../library/media/72972ff58cc25164fb538e0383e198176f7ddcc548f3d9173c6077e5870a0d1a.png)

[Open original reference](../../../../library/media/72972ff58cc25164fb538e0383e198176f7ddcc548f3d9173c6077e5870a0d1a.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/CoreS3/%E5%B0%BA%E5%AF%B8%E5%9B%BE.png) · [Source 2](https://docs.m5stack.com/en/core/CoreS3)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `72972ff58cc25164fb538e0383e198176f7ddcc548f3d9173c6077e5870a0d1a`

## CoreS3 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![CoreS3 reference preview](../../../../library/thumbs/a8c62ec1e4ce230898ca44ef3fdeeee6d2870198eaead647dc9f9d44ef4529ac.webp)](../../../../library/media/a8c62ec1e4ce230898ca44ef3fdeeee6d2870198eaead647dc9f9d44ef4529ac.pdf)

[Open original reference](../../../../library/media/a8c62ec1e4ce230898ca44ef3fdeeee6d2870198eaead647dc9f9d44ef4529ac.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3.pdf) · [Source 2](https://docs.m5stack.com/en/core/cores3)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `a8c62ec1e4ce230898ca44ef3fdeeee6d2870198eaead647dc9f9d44ef4529ac`

## Base DIN Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![CoreS3 reference preview](../../../../library/thumbs/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.webp)](../../../../library/media/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.pdf)

[Open original reference](../../../../library/media/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/559/SCH_DinBase_V1.1.pdf) · [Source 2](https://docs.m5stack.com/en/base/DIN%20BASE)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2`

## CoreS3 Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![CoreS3 reference preview](../../../../library/thumbs/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.webp)](../../../../library/media/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.pdf)

[Open original reference](../../../../library/media/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/490/Sch_M5_CoreS3_v1.0.pdf) · [Source 2](https://docs.m5stack.com/en/core/cores3)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K128 manual p. 15. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![CoreS3 reference preview](../../../../library/thumbs/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.webp)](../../../../library/media/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.svg)

[Open original reference](../../../../library/media/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3.svg) · [Source 2](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/CoreS3.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Ports B and C require the matching CoreS3 base. Check which base is fitted.

Image revision: CoreS3 · K128 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `9f78fb97a3b724b17d56176a9a8b5227aa9297f857c685e939096144fa307bc3`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
