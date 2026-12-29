# Raspberry Pi Pico 2 W

**Raspberry Pi** · RP2350

Revision: Raspberry Pi Pico 2 W · PCB revision unconfirmed

Coverage: Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-rp2350-pico-2-w)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008304-DS-4-pico-2-w-datasheet.pdf)

- **datasheet / board**: [Pico 2 W official board datasheet (release 3)](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008304-DS-4-pico-2-w-datasheet.pdf) · online
- **datasheet / component**: [RP2350 silicon datasheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) · online
- **schematic / board**: [Raspberry Pi Pico 2 W · Board schematic](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008306-DS-1-pico-2-w-schematic.pdf) · online

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008304-DS-4-pico-2-w-datasheet.pdf)

## Rear test pads and SWD

TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / TP1 | USB return. Ground for the USB pair. |  |
| USB D− / TP2 | USB data, negative line. Shared with the USB socket. |  |
| USB D+ / TP3 | USB data, positive line. Shared with the USB socket. |  |
| WL_GPIO1 / TP4 | Regulator power-save control. Do not use externally. |  |
| WL_GPIO0 / TP5 | Onboard LED · radio GPIO. External use discouraged. |  |
| BOOTSEL / TP6 | Boot selection at power-up. Shared with the boot button. |  |
| SWDIO / SWD left | Bidirectional debug data viewed from the underside. |  |
| GND / SWD middle | Debug ground viewed from the underside. |  |
| SWCLK / SWD right | Debug clock viewed from the underside. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ae8cff82326404db4482eb2f76a1dd0da76fe72756194f3bf2bee8b9159b034a.svg) · Raspberry Pi Pico 2 W · Rear test pads and SWD · Checked against Raspberry Pi datasheet release 3, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test.

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico 2 W reference preview](../../../../library/thumbs/79751a46e2bc60104b69d74d804497092511b800542ec3ca47d8b721f0b7c664.webp)](../../../../library/media/79751a46e2bc60104b69d74d804497092511b800542ec3ca47d8b721f0b7c664.jpg)

[Open original reference](../../../../library/media/79751a46e2bc60104b69d74d804497092511b800542ec3ca47d8b721f0b7c664.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/img/devkit/Raspberry-Pi-Pico-2-W/Raspberry-Pi-Pico-2-W-details-19.jpg) · [Source 2](https://www.waveshare.com/raspberry-pi-pico-2-w.htm)



Image revision: Not identified

SHA-256: `79751a46e2bc60104b69d74d804497092511b800542ec3ca47d8b721f0b7c664`

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico 2 W reference preview](../../../../library/thumbs/685dac648f63d6eceb421e6325d190509270a7fae64bcdf1dc54f368abf54239.webp)](../../../../library/media/685dac648f63d6eceb421e6325d190509270a7fae64bcdf1dc54f368abf54239.jpg)

[Open original reference](../../../../library/media/685dac648f63d6eceb421e6325d190509270a7fae64bcdf1dc54f368abf54239.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/w/upload/a/ab/800px-Pico2w_pin_out.jpg) · [Source 2](https://www.waveshare.com/wiki/Raspberry_Pi_Pico_2_W)



Image revision: Not identified

SHA-256: `685dac648f63d6eceb421e6325d190509270a7fae64bcdf1dc54f368abf54239`

## Manufacturer board pinout

**pinout image** · Reviewed source · PNG

[![Raspberry Pi Pico 2 W reference preview](../../../../library/thumbs/5c9137245aa974c4ac3d0294b6e3ff697205bc874392a0ed739fc2ef99500c0c.webp)](../../../../library/media/5c9137245aa974c4ac3d0294b6e3ff697205bc874392a0ed739fc2ef99500c0c.png)

[Open original reference](../../../../library/media/5c9137245aa974c4ac3d0294b6e3ff697205bc874392a0ed739fc2ef99500c0c.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/raspberrypi/documentation/34dfb87309abda0c73e8cbc454f999fd8eaca73f/documentation/asciidoc/microcontrollers/pico-series/images/pico2w-pinout.png) · [Source 2](https://github.com/raspberrypi/documentation/blob/34dfb87309abda0c73e8cbc454f999fd8eaca73f/documentation/asciidoc/microcontrollers/pico-series/images/pico2w-pinout.png)

Original image from the manufacturer documentation repository; exact commit recorded in source URL.

Image revision: Not identified

SHA-256: `5c9137245aa974c4ac3d0294b6e3ff697205bc874392a0ed739fc2ef99500c0c`

## Raspberry Pi Pico 2 W datasheet with board pinout

**pinout image** · Original visually reviewed against the matching manufacturer documentation on 2026-12-03. No independent electrical test. · PDF

[![Raspberry Pi Pico 2 W reference preview](../../../../library/thumbs/f6e2108dff57547bc62664f164eaeb317878dc6164aa1e05f8081e6429b233aa-p5.webp)](../../../../library/media/f6e2108dff57547bc62664f164eaeb317878dc6164aa1e05f8081e6429b233aa.pdf)

[Open original reference](../../../../library/media/f6e2108dff57547bc62664f164eaeb317878dc6164aa1e05f8081e6429b233aa.pdf)

**Credit and rights:** Raspberry Pi Ltd. CC BY-ND 4.0. Complete original PDF unchanged; license in the document colophon. https://creativecommons.org/licenses/by-nd/4.0/. Source/manufacturer: Raspberry Pi.

[Source 1](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008304-DS-4-pico-2-w-datasheet.pdf) · [Source 2](https://pip.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w) · [Source 3](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008304-DS-4-pico-2-w-datasheet.pdf#page=2)

PDF page 5, Figure 1, shows both header rows and the debug connector on the Pico 2 W. The original datasheet contains mechanical dimensions, schematics and board-level specifications.

Image revision: Pico 2 W; board datasheet release 3

SHA-256: `f6e2108dff57547bc62664f164eaeb317878dc6164aa1e05f8081e6429b233aa`

## Raspberry Pi Pico 2 W · Rear test pads and SWD

**pinout image** · Checked against Raspberry Pi datasheet release 3, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test. · SVG

[![Raspberry Pi Pico 2 W reference preview](../../../../library/thumbs/ae8cff82326404db4482eb2f76a1dd0da76fe72756194f3bf2bee8b9159b034a.webp)](../../../../library/media/ae8cff82326404db4482eb2f76a1dd0da76fe72756194f3bf2bee8b9159b034a.svg)

[Open original reference](../../../../library/media/ae8cff82326404db4482eb2f76a1dd0da76fe72756194f3bf2bee8b9159b034a.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ae8cff82326404db4482eb2f76a1dd0da76fe72756194f3bf2bee8b9159b034a.svg) · [Source 2](https://pip-assets.raspberrypi.com/categories/1088-raspberry-pi-pico-2-w/documents/RP-008304-DS-4-pico-2-w-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

Image revision: Raspberry Pi Pico 2 W · PCB revision unconfirmed

SHA-256: `ae8cff82326404db4482eb2f76a1dd0da76fe72756194f3bf2bee8b9159b034a`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
