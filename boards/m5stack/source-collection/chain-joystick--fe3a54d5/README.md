# Chain Joystick

**M5Stack** · Source collection

Revision: Chain Joystick · U205 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-b75894da7240bc0597)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Joystick)

- **schematic / board**: [Chain Joystick Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1191/U205-SCH_Chain-Joystick_SCH_Main_V1.0_2025_09_29_23_34_52.pdf) · [saved document](../../../../library/media/69e96e7392b65527f81a4054725e198e4b12d0e2ffe509ed113cf76d07126183.pdf)
- **hardware-guide / board**: [Chain Joystick — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_Joystick.pdf) · [saved document](../../../../library/media/a8445f40693140a5e045c17b7c25f6c749ab60f5f24e1e73bcdf348c95f66705.pdf)
- **hardware-guide / board**: [M5Stack U205 · Chain Joystick](https://docs.m5stack.com/en/chain/Chain_Joystick) · online

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Joystick)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| RXD1 · PB7 / Yellow | Module receives |  |
| TXD1 · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U205 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| TXD2 · PA2 / Yellow | Module transmits |  |
| RXD2 · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U205 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Dimensions

**source reference** · Unreviewed source · PNG

[![Chain Joystick reference preview](../../../../library/thumbs/1ae718c7271a71596320c74116ecfde4923e41f930ee4895b8ac481492294ed5.webp)](../../../../library/media/1ae718c7271a71596320c74116ecfde4923e41f930ee4895b8ac481492294ed5.png)

[Open original reference](../../../../library/media/1ae718c7271a71596320c74116ecfde4923e41f930ee4895b8ac481492294ed5.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1191/U205-Model-size-chain-joystick_page_01.png) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Joystick)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `1ae718c7271a71596320c74116ecfde4923e41f930ee4895b8ac481492294ed5`

## Chain Joystick — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Chain Joystick reference preview](../../../../library/thumbs/a8445f40693140a5e045c17b7c25f6c749ab60f5f24e1e73bcdf348c95f66705.webp)](../../../../library/media/a8445f40693140a5e045c17b7c25f6c749ab60f5f24e1e73bcdf348c95f66705.pdf)

[Open original reference](../../../../library/media/a8445f40693140a5e045c17b7c25f6c749ab60f5f24e1e73bcdf348c95f66705.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_Joystick.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Joystick)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `a8445f40693140a5e045c17b7c25f6c749ab60f5f24e1e73bcdf348c95f66705`

## Chain Joystick Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Chain Joystick reference preview](../../../../library/thumbs/69e96e7392b65527f81a4054725e198e4b12d0e2ffe509ed113cf76d07126183.webp)](../../../../library/media/69e96e7392b65527f81a4054725e198e4b12d0e2ffe509ed113cf76d07126183.pdf)

[Open original reference](../../../../library/media/69e96e7392b65527f81a4054725e198e4b12d0e2ffe509ed113cf76d07126183.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1191/U205-SCH_Chain-Joystick_SCH_Main_V1.0_2025_09_29_23_34_52.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Joystick)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `69e96e7392b65527f81a4054725e198e4b12d0e2ffe509ed113cf76d07126183`

## M5Stack Chain Joystick · U205 · HY2.0-4P pinout

**connector reference** · Checked U205 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain Joystick reference preview](../../../../library/thumbs/249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07.webp)](../../../../library/media/249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07.svg)

[Open original reference](../../../../library/media/249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Joystick) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain Joystick · U205 · match the referenced schematic and PCB revision

SHA-256: `249fbbf9de79907d1bdb3d1426e229f14637b3ce65e4aa716978711529f2ad07`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
