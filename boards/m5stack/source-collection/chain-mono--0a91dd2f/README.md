# Chain Mono

**M5Stack** · Source collection

Revision: Chain Mono · U217 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-f3beadd48f89c7cd3e)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Mono)

- **schematic / board**: [Chain Mono Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1245/SCH_Chain_MONO_SCH_V0.1_2026_01_04_09_51_33.pdf) · [saved document](../../../../library/media/7f7290bc9c8ffc9731fd9fd5e3fbc8e7683938d073b6bcff0812172b9a00a2e7.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/chain/Chain_Mono) · online

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Mono)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| U1_RX · PB7 / Yellow | Module receives |  |
| U1_TX · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U217 Schematic p. 1 · J1 + J3 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J3 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| U2_TX · PA2 / Yellow | Module transmits |  |
| U2_RX · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83.svg) · J3 / OUT / HY2.0-4P · cable colors · Checked U217 Schematic p. 1 · J1 + J3 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Dimensions

**source reference** · Unreviewed source · PNG

[![Chain Mono reference preview](../../../../library/thumbs/572830d896360e79b9f05999aaee9ef6396ca53f4b6dce02b18af7381ee54e94.webp)](../../../../library/media/572830d896360e79b9f05999aaee9ef6396ca53f4b6dce02b18af7381ee54e94.png)

[Open original reference](../../../../library/media/572830d896360e79b9f05999aaee9ef6396ca53f4b6dce02b18af7381ee54e94.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1245/U217_Chain_Mono_model_size_page_01.png) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Mono)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `572830d896360e79b9f05999aaee9ef6396ca53f4b6dce02b18af7381ee54e94`

## Chain Mono Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![Chain Mono reference preview](../../../../library/thumbs/7f7290bc9c8ffc9731fd9fd5e3fbc8e7683938d073b6bcff0812172b9a00a2e7.webp)](../../../../library/media/7f7290bc9c8ffc9731fd9fd5e3fbc8e7683938d073b6bcff0812172b9a00a2e7.pdf)

[Open original reference](../../../../library/media/7f7290bc9c8ffc9731fd9fd5e3fbc8e7683938d073b6bcff0812172b9a00a2e7.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1245/SCH_Chain_MONO_SCH_V0.1_2026_01_04_09_51_33.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Mono)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `7f7290bc9c8ffc9731fd9fd5e3fbc8e7683938d073b6bcff0812172b9a00a2e7`

## M5Stack Chain Mono · U217 · HY2.0-4P pinout

**connector reference** · Checked U217 Schematic p. 1 · J1 + J3 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain Mono reference preview](../../../../library/thumbs/9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83.webp)](../../../../library/media/9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83.svg)

[Open original reference](../../../../library/media/9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Mono) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain Mono · U217 · match the referenced schematic and PCB revision

SHA-256: `9aba810147d5c299bfccd014d1e9fd5aabe5a2cca0222ee94334bffd82affe83`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
