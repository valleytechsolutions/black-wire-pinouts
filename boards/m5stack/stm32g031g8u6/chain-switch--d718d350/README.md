# Chain Switch

**M5Stack** · STM32G031G8U6

Revision: Chain Switch · U227 · match the referenced schematic and PCB revision

Coverage: Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-chain-switch)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Switch)

- **schematic / board**: [Chain Switch Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1283/U227_Chain_Switch_SCH_Main_V1.0_20260608.pdf) · [saved document](../../../../library/media/dea7b25a264543279d12ee7c7f2e79d310a0e525439d6f723e5c7a7627d983a4.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/chain/Chain_Switch) · online

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face. HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/chain/Chain_Switch)

## J1 / IN / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| RXD1 · PB7 / Yellow | Module receives |  |
| TXD1 · PB6 / White | Module transmits |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0.svg) · J1 / IN / HY2.0-4P · cable colors · Checked U227 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## J2 / OUT / HY2.0-4P

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Cable view. Plug above the leads, black at left and white at right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| VCC_5V / Red | Supply net. Check direction and limits separately. |  |
| TXD2 · PA2 / Yellow | Module transmits |  |
| RXD2 · PA3 / White | Module receives |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0.svg) · J2 / OUT / HY2.0-4P · cable colors · Checked U227 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test.

## Chain Switch Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![Chain Switch reference preview](../../../../library/thumbs/dea7b25a264543279d12ee7c7f2e79d310a0e525439d6f723e5c7a7627d983a4.webp)](../../../../library/media/dea7b25a264543279d12ee7c7f2e79d310a0e525439d6f723e5c7a7627d983a4.pdf)

[Open original reference](../../../../library/media/dea7b25a264543279d12ee7c7f2e79d310a0e525439d6f723e5c7a7627d983a4.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1283/U227_Chain_Switch_SCH_Main_V1.0_20260608.pdf) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Switch)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `dea7b25a264543279d12ee7c7f2e79d310a0e525439d6f723e5c7a7627d983a4`

## M5Stack Chain Switch · U227 · HY2.0-4P pinout

**connector reference** · Checked U227 Schematic p. 1 · J1 + J2 against Chain Bridge A155 IO labels and Grove Port p. 2 on 2026-12-15. No bench test. · SVG

[![Chain Switch reference preview](../../../../library/thumbs/e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0.webp)](../../../../library/media/e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0.svg)

[Open original reference](../../../../library/media/e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0.svg) · [Source 2](https://docs.m5stack.com/en/chain/Chain_Switch) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

HY2.0-4P cable contacts only. IN and OUT mark the chain direction. Read RX and TX from the module’s perspective. Yellow carries IO1 and white carries IO2. STM32 pin names follow each UART signal.

Image revision: Chain Switch · U227 · match the referenced schematic and PCB revision

SHA-256: `e6eb8c869a333e9aa0636b66b40477fd80fb155b9a695ea2d76a48b1551b78e0`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
