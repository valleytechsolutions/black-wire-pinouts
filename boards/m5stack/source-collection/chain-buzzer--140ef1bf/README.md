# Chain Buzzer

**M5Stack** · Source collection

Revision: Chain Buzzer · U224 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-018197c2ee57fb1b2f)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Buzzer)

- **schematic / board**: [Chain Buzzer Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1260/ChainBuzzer_SCH_V0.2_20250829_2025_08_29_16_56_12.pdf) · [saved document](../../../../library/media/7402208ed3a1e0b6e3e344a3c65d739c38ffcddcd0124e828348493d492f8722.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/chain/Chain_Buzzer) · online
- **hardware-guide / board**: [Chain Buzzer — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_Buzzer.pdf) · [saved document](../../../../library/media/f6d663098ef8652a6f48d360161bff8d60ff583ff25ff774f30803a78d40f9ad.pdf)

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Buzzer)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| RXD1 · PB7 / Yellow | Module receives |  |
| TXD1 · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U224 Schematic p. 2 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| TXD2 · PA2 / Yellow | Module transmits |  |
| RXD2 · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U224 Schematic p. 2 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Dimensions

**source reference** · Unreviewed source · PNG

[![Chain Buzzer reference preview](../../../../library/thumbs/bfcc1dd689e3cf744a732b34f6b56cfe9a88bde03211e49f6209d3850d2f113a.webp)](../../../../library/media/bfcc1dd689e3cf744a732b34f6b56cfe9a88bde03211e49f6209d3850d2f113a.png)

[Open original reference](../../../../library/media/bfcc1dd689e3cf744a732b34f6b56cfe9a88bde03211e49f6209d3850d2f113a.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1260/U224_Chain_Buzzer_model_size_page_01.png) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Buzzer)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `bfcc1dd689e3cf744a732b34f6b56cfe9a88bde03211e49f6209d3850d2f113a`

## Chain Buzzer — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Chain Buzzer reference preview](../../../../library/thumbs/f6d663098ef8652a6f48d360161bff8d60ff583ff25ff774f30803a78d40f9ad.webp)](../../../../library/media/f6d663098ef8652a6f48d360161bff8d60ff583ff25ff774f30803a78d40f9ad.pdf)

[Open original reference](../../../../library/media/f6d663098ef8652a6f48d360161bff8d60ff583ff25ff774f30803a78d40f9ad.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_Buzzer.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Buzzer)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `f6d663098ef8652a6f48d360161bff8d60ff583ff25ff774f30803a78d40f9ad`

## Chain Buzzer Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Chain Buzzer reference preview](../../../../library/thumbs/7402208ed3a1e0b6e3e344a3c65d739c38ffcddcd0124e828348493d492f8722.webp)](../../../../library/media/7402208ed3a1e0b6e3e344a3c65d739c38ffcddcd0124e828348493d492f8722.pdf)

[Open original reference](../../../../library/media/7402208ed3a1e0b6e3e344a3c65d739c38ffcddcd0124e828348493d492f8722.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1260/ChainBuzzer_SCH_V0.2_20250829_2025_08_29_16_56_12.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Buzzer)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `7402208ed3a1e0b6e3e344a3c65d739c38ffcddcd0124e828348493d492f8722`

## M5Stack Chain Buzzer · U224 · HY2.0-4P pinout

**connector reference** · Checked U224 Schematic p. 2 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain Buzzer reference preview](../../../../library/thumbs/47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194.webp)](../../../../library/media/47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194.svg)

[Open original reference](../../../../library/media/47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Buzzer) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain Buzzer · U224 · match the referenced schematic and PCB revision

SHA-256: `47e67015d515a5de8907cb675101d7937131e830e3c93a51082ee6f6cdce4194`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
