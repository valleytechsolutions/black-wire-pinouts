# Cap CC1101

**M5Stack** · Source collection

Revision: Cap CC1101 · U219 · P1 V0.3 · EXT.14 guide 2026-12-12

Coverage: M5Stack PinMap view. Align the bevel below the two rows with EXT 1 at the upper right. EXT 2 is NC in the current PinMap. P1.7 shows +5VIN. Leave this contact open. G6 selects NFC and G5 selects CC1101. If the case reverses them, stop and confirm the revision. Power down before fitting. SPI also serves microSD. G39 and G40 overlap JTAG. G3 is a boot strap.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-c9149fec7e585fb545)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/products/sku/U219)

- **schematic / board**: [Cap CC1101 Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1250/SCH_Cap_CC1101_SCH_V0.3_20260528.pdf) · [saved document](../../../../library/media/2c24e78ff5fff44ca2ddb274ad4a514fb736caefb5c8969dacf57f481a965e0b.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/cap/Cap_CC1101) · online
- **hardware-guide / board**: [Cap CC1101 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/cap/Cap_CC1101.pdf) · [saved document](../../../../library/media/9d8043ae19d623be2eef9ca0ba92c058b2a128348b8a1f7be001742c40d46ad6.pdf)
- **hardware-guide / board**: [M5Stack U219 · Cap CC1101](https://docs.m5stack.com/en/products/sku/U219) · online

M5Stack PinMap view. Align the bevel below the two rows with EXT 1 at the upper right. EXT 2 is NC in the current PinMap. P1.7 shows +5VIN. Leave this contact open. G6 selects NFC and G5 selects CC1101. If the case reverses them, stop and confirm the revision. Power down before fitting. SPI also serves microSD. G39 and G40 overlap JTAG. G3 is a boot strap.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/cap/Cap_CC1101.pdf)
- [Manufacturer model documentation](https://docs.m5stack.com/en/products/sku/U219)

## EXT.14

EXT 2 is NC in the current PinMap. P1.7 shows +5VIN. Leave this contact open. G6 selects NFC and G5 selects CC1101. If the case reverses them, stop and confirm the revision. Power down before fitting. SPI also serves microSD. G39 and G40 overlap JTAG. G3 is a boot strap.

M5Stack PinMap view. Align the bevel below the two rows with EXT 1 at the upper right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| POWER_EN / 1 | G3 · Power enable · strap · P1.8 |  |
| LEAVE OPEN / 2 | HOLD · Leave open · P1.7 · NC in PinMap, +5VIN in schematic |  |
| NFC_IRQ / 3 | G4 · NFC interrupt · P1.9 |  |
| GND / 4 | GND · Ground · P1.6 |  |
| NFC_CS / 5 | G6 · NFC select · P1.10 |  |
| 5V_OUT / 6 | 5VOUT · Host 5 V out · P1.5 |  |
| SPI_SCLK / 7 | G40 · SPI clock · JTAG · P1.11 |  |
| SDA / 8 | G8 · I²C data · P1.4 |  |
| SPI_MOSI / 9 | G14 · SPI data out · P1.12 |  |
| SCL / 10 | G9 · I²C clock · P1.3 |  |
| SPI_MISO / 11 | G39 · SPI data in · JTAG · P1.13 |  |
| CC1101_RF_SW0 / 12 | G13 · RF switch · P1.2 |  |
| CC1101_CS / 13 | G5 · Radio select · P1.14 |  |
| CC1101_G0 / 14 | G15 · Radio GDO0 · P1.1 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f390d4aa799a060077cfc68193bb87b6b7aabe3d9b77c43bd7a0b3bf95bcc85b.svg) · EXT.14 · contact numbers · Checked U219 manual 2026-12-12 p.6, V0.3 P1 and Cardputer-Adv EXT.14 and M5Stack U219 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Grove interface only. This sheet excludes the separate Cap-Bus header.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| SDA / Yellow | I2C data |  |
| SCL / White | I2C clock |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5164e9c973051de2f28ae800d85d4b2bce7f1785606bcb2ff38cdc44939eed64.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack U219 manual p. 6. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Cap CC1101 · U219 · EXT.14 · Cardputer-Adv

**pinout image** · Checked U219 manual 2026-12-12 p.6, V0.3 P1 and Cardputer-Adv EXT.14 and M5Stack U219 on 2026-12-17. No electrical test. · SVG

[![Cap CC1101 reference preview](../../../../library/thumbs/f390d4aa799a060077cfc68193bb87b6b7aabe3d9b77c43bd7a0b3bf95bcc85b.webp)](../../../../library/media/f390d4aa799a060077cfc68193bb87b6b7aabe3d9b77c43bd7a0b3bf95bcc85b.svg)

[Open original reference](../../../../library/media/f390d4aa799a060077cfc68193bb87b6b7aabe3d9b77c43bd7a0b3bf95bcc85b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f390d4aa799a060077cfc68193bb87b6b7aabe3d9b77c43bd7a0b3bf95bcc85b.svg) · [Source 2](https://docs.m5stack.com/en/products/sku/U219) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

EXT 2 is NC in the current PinMap. P1.7 shows +5VIN. Leave this contact open. G6 selects NFC and G5 selects CC1101. If the case reverses them, stop and confirm the revision. Power down before fitting. SPI also serves microSD. G39 and G40 overlap JTAG. G3 is a boot strap.

Image revision: Cap CC1101 · U219 · P1 V0.3 · EXT.14 guide 2026-12-12

SHA-256: `f390d4aa799a060077cfc68193bb87b6b7aabe3d9b77c43bd7a0b3bf95bcc85b`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Cap CC1101 reference preview](../../../../library/thumbs/33843bd35a2f4dde58440c345fc1fa45f100963000a6ae6c5ae9560692d5a060.webp)](../../../../library/media/33843bd35a2f4dde58440c345fc1fa45f100963000a6ae6c5ae9560692d5a060.png)

[Open original reference](../../../../library/media/33843bd35a2f4dde58440c345fc1fa45f100963000a6ae6c5ae9560692d5a060.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1250/U219_Cap_CC1101_model_size_page_01.png) · [Source 2](https://docs.m5stack.com/en/cap/Cap_CC1101)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `33843bd35a2f4dde58440c345fc1fa45f100963000a6ae6c5ae9560692d5a060`

## Archived Cap CC1101 guide · earlier G5/G6 case labels conflict · use the corrected EXT map

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Cap CC1101 reference preview](../../../../library/thumbs/9d8043ae19d623be2eef9ca0ba92c058b2a128348b8a1f7be001742c40d46ad6.webp)](../../../../library/media/9d8043ae19d623be2eef9ca0ba92c058b2a128348b8a1f7be001742c40d46ad6.pdf)

[Open original reference](../../../../library/media/9d8043ae19d623be2eef9ca0ba92c058b2a128348b8a1f7be001742c40d46ad6.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/cap/Cap_CC1101.pdf) · [Source 2](https://docs.m5stack.com/en/cap/Cap_CC1101)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `9d8043ae19d623be2eef9ca0ba92c058b2a128348b8a1f7be001742c40d46ad6`

## Cap CC1101 Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Cap CC1101 reference preview](../../../../library/thumbs/2c24e78ff5fff44ca2ddb274ad4a514fb736caefb5c8969dacf57f481a965e0b.webp)](../../../../library/media/2c24e78ff5fff44ca2ddb274ad4a514fb736caefb5c8969dacf57f481a965e0b.pdf)

[Open original reference](../../../../library/media/2c24e78ff5fff44ca2ddb274ad4a514fb736caefb5c8969dacf57f481a965e0b.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1250/SCH_Cap_CC1101_SCH_V0.3_20260528.pdf) · [Source 2](https://docs.m5stack.com/en/cap/Cap_CC1101)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `2c24e78ff5fff44ca2ddb274ad4a514fb736caefb5c8969dacf57f481a965e0b`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack U219 manual p. 6. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Cap CC1101 reference preview](../../../../library/thumbs/5164e9c973051de2f28ae800d85d4b2bce7f1785606bcb2ff38cdc44939eed64.webp)](../../../../library/media/5164e9c973051de2f28ae800d85d4b2bce7f1785606bcb2ff38cdc44939eed64.svg)

[Open original reference](../../../../library/media/5164e9c973051de2f28ae800d85d4b2bce7f1785606bcb2ff38cdc44939eed64.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5164e9c973051de2f28ae800d85d4b2bce7f1785606bcb2ff38cdc44939eed64.svg) · [Source 2](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/cap/Cap_CC1101.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Grove interface only. This sheet excludes the separate Cap-Bus header.

Image revision: Cap CC1101 · U219 · M5Stack manual 2026-12-12 · match your PCB revision

SHA-256: `5164e9c973051de2f28ae800d85d4b2bce7f1785606bcb2ff38cdc44939eed64`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
