# Raspberry Pi Pico W

**Raspberry Pi** · RP2040

Revision: Raspberry Pi Pico W · PCB revision unconfirmed

Coverage: Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-rp2040-pico-w)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf)

- **datasheet / board**: [Raspberry Pi Pico W datasheet](https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf) · online
- **datasheet / component**: [RP2040 silicon datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) · online
- **schematic / board**: [Raspberry Pi Pico W · Appendix B · pp. 21–22 · PDF p. 21](https://pip-assets.raspberrypi.com/categories/686-raspberry-pi-pico-w/documents/RP-008312-DS-3-pico-w-datasheet.pdf#page=21) · online

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf)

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b77ae486c57c5052b4febcc66f698dc3350111b522650de245f1c5352bf53bd2.svg) · Raspberry Pi Pico W · Rear test pads and SWD · Checked against Raspberry Pi datasheet release 8, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test.

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico W reference preview](../../../../library/thumbs/f88ae793dd5e70b79c39cf0d5bad1805d930fec19ae222c413c962ed5c60bf9e.webp)](../../../../library/media/f88ae793dd5e70b79c39cf0d5bad1805d930fec19ae222c413c962ed5c60bf9e.jpg)

[Open original reference](../../../../library/media/f88ae793dd5e70b79c39cf0d5bad1805d930fec19ae222c413c962ed5c60bf9e.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/img/devkit/Raspberry-Pi-Pico-W/Raspberry-Pi-Pico-W-details-17.jpg) · [Source 2](https://www.waveshare.com/raspberry-pi-pico-w.htm)



Image revision: Not identified

SHA-256: `f88ae793dd5e70b79c39cf0d5bad1805d930fec19ae222c413c962ed5c60bf9e`

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico W reference preview](../../../../library/thumbs/37e347b23f157e8a61ff4aa66dfed703af62b8522994a75458efe26b3517059d.webp)](../../../../library/media/37e347b23f157e8a61ff4aa66dfed703af62b8522994a75458efe26b3517059d.jpg)

[Open original reference](../../../../library/media/37e347b23f157e8a61ff4aa66dfed703af62b8522994a75458efe26b3517059d.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/w/upload/9/95/Raspberry_Pi_Pico_W_Manual01.jpg) · [Source 2](https://www.waveshare.com/wiki/Raspberry_Pi_Pico_W)



Image revision: Not identified

SHA-256: `37e347b23f157e8a61ff4aa66dfed703af62b8522994a75458efe26b3517059d`

## Pinout reference - PDF page 1

**pinout image** · Reviewed source · PNG

[![Raspberry Pi Pico W reference preview](../../../../library/thumbs/69686a95e274921f9efa1f83eff9e587e86673d3dc1fad5f0912d9df9bed719d.webp)](../../../../library/media/69686a95e274921f9efa1f83eff9e587e86673d3dc1fad5f0912d9df9bed719d.png)

[Open original reference](../../../../library/media/69686a95e274921f9efa1f83eff9e587e86673d3dc1fad5f0912d9df9bed719d.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Raspberry Pi.

[Source 1](https://cdn-shop.adafruit.com/product-files/5526/PicoW-A4-Pinout.pdf) · [Source 2](https://www.adafruit.com/product/5526)

Discovered from CircuitPython board metadata and the linked product/documentation page. Exact hardware revision requires matching to the diagram. Original PDF page 1 rendered at 220 dpi; no labels changed.

Image revision: Not identified

SHA-256: `69686a95e274921f9efa1f83eff9e587e86673d3dc1fad5f0912d9df9bed719d`

## Raspberry Pi Pico W · Rear test pads and SWD

**pinout image** · Checked against Raspberry Pi datasheet release 8, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test. · SVG

[![Raspberry Pi Pico W reference preview](../../../../library/thumbs/b77ae486c57c5052b4febcc66f698dc3350111b522650de245f1c5352bf53bd2.webp)](../../../../library/media/b77ae486c57c5052b4febcc66f698dc3350111b522650de245f1c5352bf53bd2.svg)

[Open original reference](../../../../library/media/b77ae486c57c5052b4febcc66f698dc3350111b522650de245f1c5352bf53bd2.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b77ae486c57c5052b4febcc66f698dc3350111b522650de245f1c5352bf53bd2.svg) · [Source 2](https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. The wireless chip controls the LED and regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

Image revision: Raspberry Pi Pico W · PCB revision unconfirmed

SHA-256: `b77ae486c57c5052b4febcc66f698dc3350111b522650de245f1c5352bf53bd2`

## Physical board pinout

**original reference PDF** · Reviewed source · PDF

[Open original reference](../../../../library/media/690e54a73e9b7bfe3c98a338a9e959ca2bb6fdda9ffc39727544c75b9d1c42a8.pdf)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Raspberry Pi.

[Source 1](https://cdn-shop.adafruit.com/product-files/5526/PicoW-A4-Pinout.pdf) · [Source 2](https://www.adafruit.com/product/5526)

Discovered from CircuitPython board metadata and the linked product/documentation page. Exact hardware revision requires matching to the diagram.

Image revision: Not identified

SHA-256: `690e54a73e9b7bfe3c98a338a9e959ca2bb6fdda9ffc39727544c75b9d1c42a8`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
