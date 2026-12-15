# Wio-LR2021

**Seeed Studio** · Expansion

Revision: Not identified

Coverage: Partial connector source collected; full-device review pending

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=seeed-studio-expansion-wio-lr2021)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/wio_lr2021_introduction/)

- **datasheet / board**: [Wio-LR2021 module datasheet](https://files.seeedstudio.com/wiki/Wio-LR2021/res/Wio-LR2021%20Module%20Datasheet.pdf) · online

A chip datasheet, schematic and board datasheet have different scopes. Match the exact hardware revision.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## 3.2. Pinout ​ / manufacturer pin table

Documented signals and functions only. This table is not a spatial pinout or proof of full connector coverage.

Match the labels to the exact manufacturer hardware view; no viewing side is inferred from table order.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VCC_IN / Source callout 1 | 1.8V - 3.7V supply input | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO5 / Source callout 2 | IRQ, RF switch control, clock output, Internal weak pull-up to VCC_IN at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| RESET / Source callout 3 | Active LOW | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| SPI_MISO / Source callout 4 | 3.3V logic, Hi-Z when NSS de-asserted (HIGH) | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| SPI_MOSI / Source callout 5 | 3.3V logic, Hi-Z when NSS de-asserted (HIGH) | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| SPI_SCK / Source callout 6 | Max 16MHz, Mode 0 (CPOL=0, CPHA=0). | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| SPI_NSS / Source callout 7 | Active LOW | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| BUSY / Source callout 8 | Open-drain output, external pull-up required on host PCB. LOW = ready; HIGH = processing. Auto-pulled HIGH on NSS falling edge. | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| GND / Source callout 9 | Common ground reference | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| SubG_RF / Source callout 10 | Sub-GHz RF Pinout | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| GND / Source callout 11 | Common ground reference | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| GND / Source callout 12 | Common ground reference | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| 2.4G_RF / Source callout 13 | 2.4GHz RF Pinout | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| GND / Source callout 14 | Common ground reference | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| GND / Source callout 15 | Common ground reference | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO11 / Source callout 16 | High-impedance at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO10 / Source callout 17 | High-impedance at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO9 / Source callout 18 | High-impedance at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO8 / Source callout 19 | High-impedance at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| GND / Source callout 20 | Common ground reference | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO6 / Source callout 21 | Internal weak pull-up to VCC_IN at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |
| DIO7 / Source callout 22 | High-impedance at reset | Physical placement must be matched to the manufacturer diagram. Table sequence is not connector order. |

[Source evidence](https://wiki.seeedstudio.com/wio_lr2021_introduction/) · 3.2. Pinout ​, HTML table 2; rows and columns retained per pin · Source table transcribed; independent technical review pending

## Pinout

**pinout image** · Connector diagram visually inspected; independent electrical review pending · JPG

[![Wio-LR2021 reference preview](../../../../library/thumbs/63ac27467f9c9f8e9286f7a0056ee75f26892d92a0d06b02690aa3f763273215.webp)](../../../../library/media/63ac27467f9c9f8e9286f7a0056ee75f26892d92a0d06b02690aa3f763273215.jpg)

[Open original reference](../../../../library/media/63ac27467f9c9f8e9286f7a0056ee75f26892d92a0d06b02690aa3f763273215.jpg)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/Wio-LR2021/img/Wio-LR2021-pinout-5-mask.jpg) · [Source 2](https://wiki.seeedstudio.com/wio_lr2021_introduction/)

Physical connector/pad source reference. Only the connections shown are covered; source conflicts and exact revision still require technical review.

Image revision: Not identified

SHA-256: `63ac27467f9c9f8e9286f7a0056ee75f26892d92a0d06b02690aa3f763273215`

## Pinout (Symbol)

**pinout image** · Connector diagram visually inspected; independent electrical review pending · PNG

[![Wio-LR2021 reference preview](../../../../library/thumbs/c4d148a83fb5af5e86c9b15a1f8b5acfa53f206def1a10677b683c34dbe4d02b.webp)](../../../../library/media/c4d148a83fb5af5e86c9b15a1f8b5acfa53f206def1a10677b683c34dbe4d02b.png)

[Open original reference](../../../../library/media/c4d148a83fb5af5e86c9b15a1f8b5acfa53f206def1a10677b683c34dbe4d02b.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.

[Source 1](https://files.seeedstudio.com/wiki/Wio-LR2021/img/WIO-LR2021_Pinout-3.png) · [Source 2](https://wiki.seeedstudio.com/wio_lr2021_introduction/)

Physical connector/pad source reference. Only the connections shown are covered; source conflicts and exact revision still require technical review.

Image revision: Not identified

SHA-256: `c4d148a83fb5af5e86c9b15a1f8b5acfa53f206def1a10677b683c34dbe4d02b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
