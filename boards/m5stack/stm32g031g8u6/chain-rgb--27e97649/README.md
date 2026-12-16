# Chain RGB

**M5Stack** · STM32G031G8U6

Revision: Chain RGB · U218 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-chain-rgb)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_RGB)

- **schematic / board**: [Chain RGB Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1252/SCH_Chain_RGB_2026_04_02_10_35_51.pdf) · [saved document](../../../../library/media/35dc35183747dc7da279f05defcac93d7bef282c9df6c3a0cde19c4184cd43fc.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/chain/Chain_RGB) · online
- **hardware-guide / board**: [Chain RGB — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_RGB.pdf) · [saved document](../../../../library/media/f993d1fac5bb095a672b705a5159d14b2870ba48774430c691b4a02ce8e96f60.pdf)

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_RGB)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VDD / Red | Supply net. Check direction and limits separately. |  |
| U1_RX · PB7 / Yellow | Module receives |  |
| U1_TX · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U218 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VDD / Red | Supply net. Check direction and limits separately. |  |
| U2_TX · PA2 / Yellow | Module transmits |  |
| U2_RX · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U218 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Chain RGB — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Chain RGB reference preview](../../../../library/thumbs/f993d1fac5bb095a672b705a5159d14b2870ba48774430c691b4a02ce8e96f60.webp)](../../../../library/media/f993d1fac5bb095a672b705a5159d14b2870ba48774430c691b4a02ce8e96f60.pdf)

[Open original reference](../../../../library/media/f993d1fac5bb095a672b705a5159d14b2870ba48774430c691b4a02ce8e96f60.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/chain/Chain_RGB.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_RGB)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `f993d1fac5bb095a672b705a5159d14b2870ba48774430c691b4a02ce8e96f60`

## Chain RGB Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Chain RGB reference preview](../../../../library/thumbs/35dc35183747dc7da279f05defcac93d7bef282c9df6c3a0cde19c4184cd43fc.webp)](../../../../library/media/35dc35183747dc7da279f05defcac93d7bef282c9df6c3a0cde19c4184cd43fc.pdf)

[Open original reference](../../../../library/media/35dc35183747dc7da279f05defcac93d7bef282c9df6c3a0cde19c4184cd43fc.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1252/SCH_Chain_RGB_2026_04_02_10_35_51.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_RGB)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `35dc35183747dc7da279f05defcac93d7bef282c9df6c3a0cde19c4184cd43fc`

## M5Stack Chain RGB · U218 · HY2.0-4P pinout

**connector reference** · Checked U218 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain RGB reference preview](../../../../library/thumbs/d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b.webp)](../../../../library/media/d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b.svg)

[Open original reference](../../../../library/media/d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_RGB) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain RGB · U218 · match the referenced schematic and PCB revision

SHA-256: `d480fd06317b6c944d2b787f9186b4c7b8b595dbb6ed2aa3d5c643854747908b`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
