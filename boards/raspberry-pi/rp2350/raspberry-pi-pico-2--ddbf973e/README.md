# Raspberry Pi Pico 2

**Raspberry Pi** · RP2350

Revision: Raspberry Pi Pico 2 · PCB revision unconfirmed

Coverage: Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP7 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. Leave TP7 open. The USB pair is not a UART. Positions are illustrative.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-rp2350-pico-2)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer source (recorded link)](https://www.raspberrypi.com/products/raspberry-pi-pico-2/)

- **connector-reference / connector**: [Pico 1 and Pico 2 printable pinout](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008301-DS-1-Pico-2-Pinout.pdf#page=1) · online

Official shared one-page diagram explicitly identifies its applicability to non-wireless Pico 1 and Pico 2. Compare the separate Pico 2 W drawing for wireless boards.

Publisher-hosted reference. Redistribution permission for this artwork has not been established.

SHA-256 of manufacturer original: `096c585ec87c0fe1473ffb110fdccd39ca5ca508f08bf26f842d99fdbc365c45`

- **datasheet / board**: [Pico 2 official board datasheet (release 5)](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf) · online
- **datasheet / component**: [RP2350 silicon datasheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) · online
- **schematic / board**: [Raspberry Pi Pico 2 · Appendix B · PDF p. 21](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf#page=21) · online

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP7 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. Leave TP7 open. The USB pair is not a UART. Positions are illustrative.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf)

## Rear test pads and SWD

TP1–TP7 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. Leave TP7 open. The USB pair is not a UART. Positions are illustrative.

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / TP1 | USB return. Ground for the USB pair. |  |
| USB D− / TP2 | USB data, negative line. Shared with the USB socket. |  |
| USB D+ / TP3 | USB data, positive line. Shared with the USB socket. |  |
| GPIO23 / TP4 | Regulator power-save control. Do not use externally. |  |
| GPIO25 / TP5 | Onboard LED. External use discouraged. |  |
| BOOTSEL / TP6 | Boot selection at power-up. Shared with the boot button. |  |
| 1V1 / TP7 | Internal core supply. Do not use externally. |  |
| SWDIO / SWD left | Bidirectional debug data viewed from the underside. |  |
| GND / SWD middle | Debug ground viewed from the underside. |  |
| SWCLK / SWD right | Debug clock viewed from the underside. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c3f4b67a2d38393b9ba6bb1b6c7b42676462d7b74ab4574c82ec18843ad5c078.svg) · Raspberry Pi Pico 2 · Rear test pads and SWD · Checked against Raspberry Pi datasheet release 5, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test.

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico 2 reference preview](../../../../library/thumbs/b282f7e15b6e54ee43d814dac646b3e06296e8278c43347902ed2b0bbcb84464.webp)](../../../../library/media/b282f7e15b6e54ee43d814dac646b3e06296e8278c43347902ed2b0bbcb84464.jpg)

[Open original reference](../../../../library/media/b282f7e15b6e54ee43d814dac646b3e06296e8278c43347902ed2b0bbcb84464.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/img/devkit/Raspberry-Pi-Pico-2/Raspberry-Pi-Pico-2-details-19.jpg) · [Source 2](https://www.waveshare.com/raspberry-pi-pico-2.htm)



Image revision: Not identified

SHA-256: `b282f7e15b6e54ee43d814dac646b3e06296e8278c43347902ed2b0bbcb84464`

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico 2 reference preview](../../../../library/thumbs/7a76a7c9233338ad3ba1ef07a65a778cb2b3d0bd2529468b963e6fad96e44ddb.webp)](../../../../library/media/7a76a7c9233338ad3ba1ef07a65a778cb2b3d0bd2529468b963e6fad96e44ddb.jpg)

[Open original reference](../../../../library/media/7a76a7c9233338ad3ba1ef07a65a778cb2b3d0bd2529468b963e6fad96e44ddb.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/w/upload/1/19/Raspberry-Pi-Pico-2-details-19.jpg) · [Source 2](https://www.waveshare.com/wiki/Raspberry_Pi_Pico_2)



Image revision: Not identified

SHA-256: `7a76a7c9233338ad3ba1ef07a65a778cb2b3d0bd2529468b963e6fad96e44ddb`

## Raspberry Pi Pico 2 datasheet with board pinout

**pinout image** · Original visually reviewed against the matching manufacturer documentation on 2026-12-03. No independent electrical test. · PDF

[![Raspberry Pi Pico 2 reference preview](../../../../library/thumbs/cbcfaf881018c686495a2e53c7bd281e7e0a8217d79447d73eda7c8f74b7f675-p5.webp)](../../../../library/media/cbcfaf881018c686495a2e53c7bd281e7e0a8217d79447d73eda7c8f74b7f675.pdf)

[Open original reference](../../../../library/media/cbcfaf881018c686495a2e53c7bd281e7e0a8217d79447d73eda7c8f74b7f675.pdf)

**Credit and rights:** Raspberry Pi Ltd. CC BY-ND 4.0. Complete original PDF unchanged; license in the document colophon. https://creativecommons.org/licenses/by-nd/4.0/. Source/manufacturer: Raspberry Pi.

[Source 1](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf) · [Source 2](https://pip.raspberrypi.com/categories/1005-raspberry-pi-pico-2) · [Source 3](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf#page=2)

PDF page 5, Figure 1, shows both header rows and the debug connector on the Pico 2. The original datasheet contains mechanical dimensions, schematics and board-level specifications.

Image revision: Pico 2; board datasheet release 5

SHA-256: `cbcfaf881018c686495a2e53c7bd281e7e0a8217d79447d73eda7c8f74b7f675`

## Raspberry Pi Pico 2 · Rear test pads and SWD

**pinout image** · Checked against Raspberry Pi datasheet release 5, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test. · SVG

[![Raspberry Pi Pico 2 reference preview](../../../../library/thumbs/c3f4b67a2d38393b9ba6bb1b6c7b42676462d7b74ab4574c82ec18843ad5c078.webp)](../../../../library/media/c3f4b67a2d38393b9ba6bb1b6c7b42676462d7b74ab4574c82ec18843ad5c078.svg)

[Open original reference](../../../../library/media/c3f4b67a2d38393b9ba6bb1b6c7b42676462d7b74ab4574c82ec18843ad5c078.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c3f4b67a2d38393b9ba6bb1b6c7b42676462d7b74ab4574c82ec18843ad5c078.svg) · [Source 2](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP7 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. Leave TP7 open. The USB pair is not a UART. Positions are illustrative.

Image revision: Raspberry Pi Pico 2 · PCB revision unconfirmed

SHA-256: `c3f4b67a2d38393b9ba6bb1b6c7b42676462d7b74ab4574c82ec18843ad5c078`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
