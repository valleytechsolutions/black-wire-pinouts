# Chain ToF

**M5Stack** · Source collection

Revision: Chain ToF · U209 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-f7a61346daa4a5d9d1)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_ToF)

- **schematic / board**: [Chain ToF Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1199/U209_Chain-ToF_SCH_Main_V1.0_20250515_2025_10_30_22_09_27.pdf) · [saved document](../../../../library/media/8b9ea8f2abdc5d71c17e1ebef425871a9a24835dc60015730ffeaefc80dcd8fc.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/chain/Chain_ToF) · online
- **hardware-guide / board**: [Chain ToF — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_ToF.pdf) · [saved document](../../../../library/media/a18789251ee18d6ab4bb6261a08d3f547a49a1227c75d06ddd3e331ef5180836.pdf)

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_ToF)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| RXD1 · PB7 / Yellow | Module receives |  |
| TXD1 · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U209 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| TXD2 · PA2 / Yellow | Module transmits |  |
| RXD2 · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U209 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Dimensions

**source reference** · Unreviewed source · PNG

[![Chain ToF reference preview](../../../../library/thumbs/88d755c25bfb0ffcf2244127df950374bdb6d276ea857e74412714bba377d5fa.webp)](../../../../library/media/88d755c25bfb0ffcf2244127df950374bdb6d276ea857e74412714bba377d5fa.png)

[Open original reference](../../../../library/media/88d755c25bfb0ffcf2244127df950374bdb6d276ea857e74412714bba377d5fa.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1199/U209-model-size-Chain-ToF_page_01.png) · [Source 2](https://docs.m5stack.com/en/chain/Chain_ToF)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `88d755c25bfb0ffcf2244127df950374bdb6d276ea857e74412714bba377d5fa`

## Chain ToF — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Chain ToF reference preview](../../../../library/thumbs/a18789251ee18d6ab4bb6261a08d3f547a49a1227c75d06ddd3e331ef5180836.webp)](../../../../library/media/a18789251ee18d6ab4bb6261a08d3f547a49a1227c75d06ddd3e331ef5180836.pdf)

[Open original reference](../../../../library/media/a18789251ee18d6ab4bb6261a08d3f547a49a1227c75d06ddd3e331ef5180836.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_ToF.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_ToF)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `a18789251ee18d6ab4bb6261a08d3f547a49a1227c75d06ddd3e331ef5180836`

## Chain ToF Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![Chain ToF reference preview](../../../../library/thumbs/8b9ea8f2abdc5d71c17e1ebef425871a9a24835dc60015730ffeaefc80dcd8fc.webp)](../../../../library/media/8b9ea8f2abdc5d71c17e1ebef425871a9a24835dc60015730ffeaefc80dcd8fc.pdf)

[Open original reference](../../../../library/media/8b9ea8f2abdc5d71c17e1ebef425871a9a24835dc60015730ffeaefc80dcd8fc.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1199/U209_Chain-ToF_SCH_Main_V1.0_20250515_2025_10_30_22_09_27.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_ToF)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `8b9ea8f2abdc5d71c17e1ebef425871a9a24835dc60015730ffeaefc80dcd8fc`

## M5Stack Chain ToF · U209 · HY2.0-4P pinout

**connector reference** · Checked U209 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain ToF reference preview](../../../../library/thumbs/be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f.webp)](../../../../library/media/be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f.svg)

[Open original reference](../../../../library/media/be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_ToF) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain ToF · U209 · match the referenced schematic and PCB revision

SHA-256: `be801b91906404b68e1d6b3b3901c7709aa4ba30968f1a6aa3eb258365d13c0f`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
