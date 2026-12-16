# Chain Encoder

**M5Stack** · Source collection

Revision: Chain Encoder · U207 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-afc62a0b699d555d6b)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Encoder)

- **schematic / board**: [M5Stack U207 · Schematic p. 1 · J1 + J2](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1200/U207_Chain-Encoder_SCH_Main_V1.0_20250704_2025_10_16_10_44_19.pdf) · online
- **hardware-guide / board**: [M5Stack U207 · Chain Encoder](https://docs.m5stack.com/en/chain/Chain_Encoder) · online

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Encoder)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| RXD1 · PB7 / Yellow | Module receives |  |
| TXD1 · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U207 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| TXD2 · PA2 / Yellow | Module transmits |  |
| RXD2 · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U207 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Dimensions

**source reference** · Unreviewed source · PNG

[![Chain Encoder reference preview](../../../../library/thumbs/41d57cc314139bf1ae872329eb3cc4899d350b4b73620d00bb887889d53a4314.webp)](../../../../library/media/41d57cc314139bf1ae872329eb3cc4899d350b4b73620d00bb887889d53a4314.png)

[Open original reference](../../../../library/media/41d57cc314139bf1ae872329eb3cc4899d350b4b73620d00bb887889d53a4314.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1200/U207-chain-encoder_page_01.png) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Encoder)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `41d57cc314139bf1ae872329eb3cc4899d350b4b73620d00bb887889d53a4314`

## M5Stack Chain Encoder · U207 · HY2.0-4P pinout

**connector reference** · Checked U207 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain Encoder reference preview](../../../../library/thumbs/68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d.webp)](../../../../library/media/68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d.svg)

[Open original reference](../../../../library/media/68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Encoder) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain Encoder · U207 · match the referenced schematic and PCB revision

SHA-256: `68f9069d8e087203093f2af84dded93390a9bb73deea8dac12f6f1925ab8214d`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
