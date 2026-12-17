# Module ExtPort For Core2

**M5Stack** · Source collection

Revision: Module ExtPort For Core2 · M123 · PCB revision unconfirmed

Coverage: White face, ports C and B at top. Bus on right. Pin 1 is top right at the edge. SW1–SW4 select D1, D2, E1 and E2 respectively. Keep only one route active per switch bank. G2 can reach E1 or E2. Avoid linking both. G0 and G2 are straps. G34, G35 and G36 are input only. Switch off power before routing. Check for shared UART0, internal I²C and audio lines on the host.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-c560ffe2964a48351a)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/module/extport_for_core2)

- **schematic / board**: [Module ExtPort For Core2 Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/550/module_ext_port_for_core2_sch.pdf) · [saved document](../../../../library/media/e8105f9bfa2b4b4281cd1622e423a79bc50d8055127eff9af7bad2846d6dd93d.pdf)
- **hardware-guide / board**: [Module ExtPort For Core2 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/module/Module_ExtPort_For_Core2.pdf) · [saved document](../../../../library/media/7abc1a3221bf1b861d9ec4fec46d81ffe7c75141cda539781b7273a2c7c9c8dd.pdf)
- **hardware-guide / board**: [M5Stack M123 · Module ExtPort For Core2](https://docs.m5stack.com/en/module/extport_for_core2) · online

White face, ports C and B at top. Bus on right. Pin 1 is top right at the edge. SW1–SW4 select D1, D2, E1 and E2 respectively. Keep only one route active per switch bank. G2 can reach E1 or E2. Avoid linking both. G0 and G2 are straps. G34, G35 and G36 are input only. Switch off power before routing. Check for shared UART0, internal I²C and audio lines on the host.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/module/Module_ExtPort_For_Core2.pdf)
- [Manufacturer model documentation](https://docs.m5stack.com/en/module/extport_for_core2)

## CN6

SW1–SW4 select D1, D2, E1 and E2 respectively. Keep only one route active per switch bank. G2 can reach E1 or E2. Avoid linking both. G0 and G2 are straps. G34, G35 and G36 are input only. Switch off power before routing. Check for shared UART0, internal I²C and audio lines on the host.

White face, ports C and B at top. Bus on right. Pin 1 is top right at the edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | D2 · SW2.1 · IN ONLY |  |
| GND / 3 | Ground |  |
| G36 / 4 | B input · J1 · IN ONLY |  |
| GND / 5 | Ground |  |
| NC / 6 | No ExtPort net |  |
| NC / 7 | No ExtPort net |  |
| G25 / 8 | E2 · SW4.2 · DAC1 |  |
| NC / 9 | No ExtPort net |  |
| G26 / 10 | B out · J1 · DAC2 |  |
| NC / 11 | No ExtPort net |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | D1 · SW1.3 · RXD0 |  |
| G1 / 14 | D2 · SW2.3 · TXD0 |  |
| G13 / 15 | Port C RX |  |
| G14 / 16 | Port C TX |  |
| G21 / 17 | D2 · SW2.2 · SYS SDA |  |
| G22 / 18 | D1 · SW1.2 · SYS SCL |  |
| G32 / 19 | Port A SDA |  |
| G33 / 20 | Port A SCL |  |
| G27 / 21 | E1 · SW3.1 |  |
| G19 / 22 | E2 · SW4.1 |  |
| G2 / 23 | SW3.2 + SW4.3 options |  |
| G0 / 24 | E1 · SW3.3 · STRAP |  |
| NC / 25 | No ExtPort net |  |
| G34 / 26 | D1 · SW1.1 · IN ONLY |  |
| NC / 27 | No ExtPort net |  |
| 5V / 28 | 5 V rail |  |
| NC / 29 | No ExtPort net |  |
| NC / 30 | No ExtPort net |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6b769e8fc86353f560e4503ed374a5468196572d3d175503b50d67257b19e017.svg) · CN6 · contact numbers · Checked CN6, SW1–SW4, J1 and Core2 M5-Bus chart and M5Stack M123 on 2026-12-17. No electrical test.

## PORT.B / HY2.0-4P

Grove cable contacts only. The D and E rows show default routes. Check all four selector switches before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack M123 manual p. 4. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. The D and E rows show default routes. Check all four selector switches before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G14 / Yellow | GPIO 14 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G13 / White | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack M123 manual p. 4. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.D / HY2.0-4P

Grove cable contacts only. The D and E rows show default routes. Check all four selector switches before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G35 / Yellow | GPIO 35 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G34 / White | GPIO 34 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg) · PORT.D / HY2.0-4P · cable colors · M5Stack M123 manual p. 4. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.E / HY2.0-4P

Grove cable contacts only. The D and E rows show default routes. Check all four selector switches before use.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G19 / Yellow | GPIO 19 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G27 / White | GPIO 27 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg) · PORT.E / HY2.0-4P · cable colors · M5Stack M123 manual p. 4. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Module ExtPort For Core2 · M123 · M5-Bus

**pinout image** · Checked CN6, SW1–SW4, J1 and Core2 M5-Bus chart and M5Stack M123 on 2026-12-17. No electrical test. · SVG

[![Module ExtPort For Core2 reference preview](../../../../library/thumbs/6b769e8fc86353f560e4503ed374a5468196572d3d175503b50d67257b19e017.webp)](../../../../library/media/6b769e8fc86353f560e4503ed374a5468196572d3d175503b50d67257b19e017.svg)

[Open original reference](../../../../library/media/6b769e8fc86353f560e4503ed374a5468196572d3d175503b50d67257b19e017.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6b769e8fc86353f560e4503ed374a5468196572d3d175503b50d67257b19e017.svg) · [Source 2](https://docs.m5stack.com/en/module/extport_for_core2) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

SW1–SW4 select D1, D2, E1 and E2 respectively. Keep only one route active per switch bank. G2 can reach E1 or E2. Avoid linking both. G0 and G2 are straps. G34, G35 and G36 are input only. Switch off power before routing. Check for shared UART0, internal I²C and audio lines on the host.

Image revision: Module ExtPort For Core2 · M123 · PCB revision unconfirmed

SHA-256: `6b769e8fc86353f560e4503ed374a5468196572d3d175503b50d67257b19e017`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Module ExtPort For Core2 reference preview](../../../../library/thumbs/2000b89ef22490cd65ad9d50a87c9c6b36b78c7f25b741aefa63c48d986cb38d.webp)](../../../../library/media/2000b89ef22490cd65ad9d50a87c9c6b36b78c7f25b741aefa63c48d986cb38d.png)

[Open original reference](../../../../library/media/2000b89ef22490cd65ad9d50a87c9c6b36b78c7f25b741aefa63c48d986cb38d.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/976/extportforcore2_page_01.png) · [Source 2](https://docs.m5stack.com/en/module/extport_for_core2)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `2000b89ef22490cd65ad9d50a87c9c6b36b78c7f25b741aefa63c48d986cb38d`

## Pinout

**source reference** · Unreviewed source · PNG

[![Module ExtPort For Core2 reference preview](../../../../library/thumbs/8280de26a1e2e8f2dbb2bb43dee45a3dc5d2f80d6c122a5ca6fa71fe15121385.webp)](../../../../library/media/8280de26a1e2e8f2dbb2bb43dee45a3dc5d2f80d6c122a5ca6fa71fe15121385.png)

[Open original reference](../../../../library/media/8280de26a1e2e8f2dbb2bb43dee45a3dc5d2f80d6c122a5ca6fa71fe15121385.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://static-cdn.m5stack.com/resource/docs/products/module/extport_for_core2/extport_for_core2_grove_01.webp) · [Source 2](https://docs.m5stack.com/en/module/extport_for_core2)

Original source index: Pinout. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `8280de26a1e2e8f2dbb2bb43dee45a3dc5d2f80d6c122a5ca6fa71fe15121385`

## Module ExtPort For Core2 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Module ExtPort For Core2 reference preview](../../../../library/thumbs/7abc1a3221bf1b861d9ec4fec46d81ffe7c75141cda539781b7273a2c7c9c8dd.webp)](../../../../library/media/7abc1a3221bf1b861d9ec4fec46d81ffe7c75141cda539781b7273a2c7c9c8dd.pdf)

[Open original reference](../../../../library/media/7abc1a3221bf1b861d9ec4fec46d81ffe7c75141cda539781b7273a2c7c9c8dd.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/module/Module_ExtPort_For_Core2.pdf) · [Source 2](https://docs.m5stack.com/en/module/extport_for_core2)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `7abc1a3221bf1b861d9ec4fec46d81ffe7c75141cda539781b7273a2c7c9c8dd`

## Module ExtPort For Core2 Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Module ExtPort For Core2 reference preview](../../../../library/thumbs/e8105f9bfa2b4b4281cd1622e423a79bc50d8055127eff9af7bad2846d6dd93d.webp)](../../../../library/media/e8105f9bfa2b4b4281cd1622e423a79bc50d8055127eff9af7bad2846d6dd93d.pdf)

[Open original reference](../../../../library/media/e8105f9bfa2b4b4281cd1622e423a79bc50d8055127eff9af7bad2846d6dd93d.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/550/module_ext_port_for_core2_sch.pdf) · [Source 2](https://docs.m5stack.com/en/module/extport_for_core2)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `e8105f9bfa2b4b4281cd1622e423a79bc50d8055127eff9af7bad2846d6dd93d`

## HY2.0-4P · PORT.B, PORT.C, PORT.D, PORT.E · cable view

**connector reference** · M5Stack M123 manual p. 4. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Module ExtPort For Core2 reference preview](../../../../library/thumbs/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.webp)](../../../../library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg)

[Open original reference](../../../../library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1.svg) · [Source 2](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/module/Module_ExtPort_For_Core2.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. The D and E rows show default routes. Check all four selector switches before use.

Image revision: Module ExtPort For Core2 · M123 · M5Stack manual 2026-12-02 · match your PCB revision

SHA-256: `f7435995a22cf2c3fde0bca8d0809cd5530b2e8549526135d497943163f55ad1`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
