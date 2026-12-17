# Base DIN

**M5Stack** · Source collection

Revision: Base DIN · M132 · J3 drawing v1.1

Coverage: Face the host underside. Align the bus left and the three GND contacts at top left. Core2 instead uses G13 RX and G14 TX. CoreS3 uses G8 input, G9 output, G18 RX and G17 TX. The module pins face this socket. J3 numbers each pair in the opposite order. Follow the PinMap here.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-776cf248a085c91f5b)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/base/DIN%20BASE)

- **schematic / board**: [Base DIN Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/559/SCH_DinBase_V1.1.pdf) · [saved document](../../../../library/media/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.pdf)
- **hardware-guide / board**: [M5Stack M132 · manual p. 3 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/base/Base_DIN.pdf) · online
- **hardware-guide / board**: [M5Stack M132 · Base DIN](https://docs.m5stack.com/en/base/DIN%20BASE) · online

Face the host underside. Align the bus left and the three GND contacts at top left. Core2 instead uses G13 RX and G14 TX. CoreS3 uses G8 input, G9 output, G18 RX and G17 TX. The module pins face this socket. J3 numbers each pair in the opposite order. Follow the PinMap here.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/base/DIN%20BASE)

## M5-Bus

Core2 instead uses G13 RX and G14 TX. CoreS3 uses G8 input, G9 output, G18 RX and G17 TX. The module pins face this socket. J3 numbers each pair in the opposite order. Follow the PinMap here.

Face the host underside. Align the bus left and the three GND contacts at top left.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| NC / 2 | No connection |  |
| GND / 3 | Ground |  |
| PORT.B / 4 | G36 · input only |  |
| GND / 5 | Ground |  |
| NC / 6 | No connection |  |
| NC / 7 | No connection |  |
| NC / 8 | No connection |  |
| NC / 9 | No connection |  |
| PORT.B / 10 | G26 · output |  |
| NC / 11 | No connection |  |
| NC / 12 | No connection |  |
| NC / 13 | No connection |  |
| NC / 14 | No connection |  |
| PORT.C / 15 | G16 · UART RX |  |
| PORT.C / 16 | G17 · UART TX |  |
| NC / 17 | No connection |  |
| NC / 18 | No connection |  |
| NC / 19 | No connection |  |
| NC / 20 | No connection |  |
| NC / 21 | No connection |  |
| NC / 22 | No connection |  |
| NC / 23 | No connection |  |
| NC / 24 | No connection |  |
| HPWR / 25 | Power contact |  |
| NC / 26 | No connection |  |
| HPWR / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HPWR / 29 | Power contact |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/83ab5a835966342387ab7f0a43ded2341df8a8bc54f7511829c0abe5c034ce7f.svg) · M5-Bus · contact numbers · Checked M5-Bus table and DIN J3 and M5Stack M132 on 2026-12-17. No electrical test.

## Core  /  B / HY2.0-4P

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · Core  /  B / HY2.0-4P · cable colors · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core  /  C / HY2.0-4P

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| UART_TX / G17 / Yellow | Signal as marked by M5Stack. Check the selected interface or host. |  |
| UART_RX / G16 / White | Signal as marked by M5Stack. Check the selected interface or host. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · Core  /  C / HY2.0-4P · cable colors · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core2  /  B / HY2.0-4P

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · Core2  /  B / HY2.0-4P · cable colors · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Core2  /  C / HY2.0-4P

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| UART_TX / G14 / Yellow | Signal as marked by M5Stack. Check the selected interface or host. |  |
| UART_RX / G13 / White | Signal as marked by M5Stack. Check the selected interface or host. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · Core2  /  C / HY2.0-4P · cable colors · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## CoreS3  /  B / HY2.0-4P

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G9 / Yellow | GPIO 9 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G8 / White | GPIO 8 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · CoreS3  /  B / HY2.0-4P · cable colors · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## CoreS3  /  C / HY2.0-4P

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| UART_TX / G17 / Yellow | Signal as marked by M5Stack. Check the selected interface or host. |  |
| UART_RX / G18 / White | Signal as marked by M5Stack. Check the selected interface or host. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · CoreS3  /  C / HY2.0-4P · cable colors · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Base DIN · M132 · M5-Bus

**pinout image** · Checked M5-Bus table and DIN J3 and M5Stack M132 on 2026-12-17. No electrical test. · SVG

[![Base DIN reference preview](../../../../library/thumbs/83ab5a835966342387ab7f0a43ded2341df8a8bc54f7511829c0abe5c034ce7f.webp)](../../../../library/media/83ab5a835966342387ab7f0a43ded2341df8a8bc54f7511829c0abe5c034ce7f.svg)

[Open original reference](../../../../library/media/83ab5a835966342387ab7f0a43ded2341df8a8bc54f7511829c0abe5c034ce7f.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/83ab5a835966342387ab7f0a43ded2341df8a8bc54f7511829c0abe5c034ce7f.svg) · [Source 2](https://docs.m5stack.com/en/base/DIN%20BASE) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Core2 instead uses G13 RX and G14 TX. CoreS3 uses G8 input, G9 output, G18 RX and G17 TX. The module pins face this socket. J3 numbers each pair in the opposite order. Follow the PinMap here.

Image revision: Base DIN · M132 · J3 drawing v1.1

SHA-256: `83ab5a835966342387ab7f0a43ded2341df8a8bc54f7511829c0abe5c034ce7f`

## Dimensions

**source reference** · Unreviewed source · PNG

[![Base DIN reference preview](../../../../library/thumbs/17c5839192b7e36cbe63a51321ecf4c191a439ce6d6ddc7c1cf182bf756f87d7.webp)](../../../../library/media/17c5839192b7e36cbe63a51321ecf4c191a439ce6d6ddc7c1cf182bf756f87d7.png)

[Open original reference](../../../../library/media/17c5839192b7e36cbe63a51321ecf4c191a439ce6d6ddc7c1cf182bf756f87d7.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/base/DinBase/%E5%B0%BA%E5%AF%B8%E5%9B%BE.png) · [Source 2](https://docs.m5stack.com/en/base/DIN%20BASE)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `17c5839192b7e36cbe63a51321ecf4c191a439ce6d6ddc7c1cf182bf756f87d7`

## Base DIN Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![Base DIN reference preview](../../../../library/thumbs/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.webp)](../../../../library/media/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.pdf)

[Open original reference](../../../../library/media/91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/559/SCH_DinBase_V1.1.pdf) · [Source 2](https://docs.m5stack.com/en/base/DIN%20BASE)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `91298e0fbfb2b73b92f8d53a6f24dd68f543e40adba93f3be1b686b515515af2`

## HY2.0-4P · Port B and C by host · cable view

**connector reference** · M5Stack M132 manual p. 3 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Base DIN reference preview](../../../../library/thumbs/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.webp)](../../../../library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg)

[Open original reference](../../../../library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc.svg) · [Source 2](https://docs.m5stack.com/en/base/DIN%20BASE) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Select one pair of rows for the fitted Core, Core2 or CoreS3 host.

Image revision: Base DIN · M132 · M5Stack manual 2026-11-12 · match your PCB revision

SHA-256: `8ce94b3473891342aabe3426a965d28a130a6707b4ad80a68773c0c3ef6e0ecc`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
