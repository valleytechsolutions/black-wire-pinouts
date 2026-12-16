# Chain PIR

**M5Stack** · Source collection

Revision: Chain PIR · U225 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-9a4821dd6b3132ad0e)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_PIR)

- **schematic / board**: [Chain PIR Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1261/ChainPIR_V01_2025_06_18_19_10_05.pdf) · [saved document](../../../../library/media/e7d7092b3614d1f95507c888ca657a521241f20b328a0cc307ddca94a06bf065.pdf)
- **hardware-guide / board**: [M5Stack U225 · Chain PIR](https://docs.m5stack.com/en/chain/Chain_PIR) · online

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_PIR)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| RXD1 · PB7 / Yellow | Module receives |  |
| TXD1 · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U225 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| TXD2 · PA2 / Yellow | Module transmits |  |
| RXD2 · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U225 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Dimensions

**source reference** · Unreviewed source · PNG

[![Chain PIR reference preview](../../../../library/thumbs/8d08723f0b3203906996e2b671edaee32c6ea2f43b7490a3d4214c20e5f1a1a3.webp)](../../../../library/media/8d08723f0b3203906996e2b671edaee32c6ea2f43b7490a3d4214c20e5f1a1a3.png)

[Open original reference](../../../../library/media/8d08723f0b3203906996e2b671edaee32c6ea2f43b7490a3d4214c20e5f1a1a3.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1261/U225-Chain_PIR_Model_Size.png) · [Source 2](https://docs.m5stack.com/en/chain/Chain_PIR)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8d08723f0b3203906996e2b671edaee32c6ea2f43b7490a3d4214c20e5f1a1a3`

## Chain PIR Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Chain PIR reference preview](../../../../library/thumbs/e7d7092b3614d1f95507c888ca657a521241f20b328a0cc307ddca94a06bf065.webp)](../../../../library/media/e7d7092b3614d1f95507c888ca657a521241f20b328a0cc307ddca94a06bf065.pdf)

[Open original reference](../../../../library/media/e7d7092b3614d1f95507c888ca657a521241f20b328a0cc307ddca94a06bf065.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1261/ChainPIR_V01_2025_06_18_19_10_05.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_PIR)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `e7d7092b3614d1f95507c888ca657a521241f20b328a0cc307ddca94a06bf065`

## M5Stack Chain PIR · U225 · HY2.0-4P pinout

**connector reference** · Checked U225 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain PIR reference preview](../../../../library/thumbs/aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99.webp)](../../../../library/media/aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99.svg)

[Open original reference](../../../../library/media/aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_PIR) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain PIR · U225 · match the referenced schematic and PCB revision

SHA-256: `aa772211e186ccab741f70ad1ed07be92103d083648ab584a5a30ff5d178bf99`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
