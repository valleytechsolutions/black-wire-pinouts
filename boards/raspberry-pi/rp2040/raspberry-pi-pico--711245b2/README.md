# Raspberry Pi Pico

**Raspberry Pi** · RP2040

Revision: Raspberry Pi Pico · PCB revision unconfirmed

Coverage: Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-rp2040-pico)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf)

- **datasheet / board**: [Raspberry Pi Pico board datasheet (release 22)](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf) · online
- **datasheet / component**: [RP2040 silicon datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) · online
- **schematic / board**: [Raspberry Pi Pico · Appendix B · PDF p. 26](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf#page=26) · online

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf)

## Rear test pads and SWD

TP1–TP6 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / TP1 | USB return. Ground for the USB pair. |  |
| USB D− / TP2 | USB data, negative line. Shared with the USB socket. |  |
| USB D+ / TP3 | USB data, positive line. Shared with the USB socket. |  |
| GPIO23 / TP4 | Regulator power-save control. Do not use externally. |  |
| GPIO25 / TP5 | Onboard LED. External use discouraged. |  |
| BOOTSEL / TP6 | Boot selection at power-up. Shared with the boot button. |  |
| SWDIO / SWD left | Bidirectional debug data viewed from the underside. |  |
| GND / SWD middle | Debug ground viewed from the underside. |  |
| SWCLK / SWD right | Debug clock viewed from the underside. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e1567711d55e7c6ed0f7cc4c44ea3429b32b9002dec640ef529320f373be525c.svg) · Raspberry Pi Pico · Rear test pads and SWD · Checked against Raspberry Pi datasheet release 22, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test.

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico reference preview](../../../../library/thumbs/60c2ed518dc771533a0c1d048eb7462d82c00ecb61fec89dbd037986613f9c7f.webp)](../../../../library/media/60c2ed518dc771533a0c1d048eb7462d82c00ecb61fec89dbd037986613f9c7f.jpg)

[Open original reference](../../../../library/media/60c2ed518dc771533a0c1d048eb7462d82c00ecb61fec89dbd037986613f9c7f.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/img/devkit/Raspberry-Pi-Pico/Raspberry-Pi-Pico-details-5.jpg) · [Source 2](https://www.waveshare.com/raspberry-pi-pico.htm)



Image revision: Not identified

SHA-256: `60c2ed518dc771533a0c1d048eb7462d82c00ecb61fec89dbd037986613f9c7f`

## Pinout

**pinout image** · Reviewed source · JPG

[![Raspberry Pi Pico reference preview](../../../../library/thumbs/5a7e47bc5e3251bb40900508e44f56a523efe21b4180230a740eae6d986c01ea.webp)](../../../../library/media/5a7e47bc5e3251bb40900508e44f56a523efe21b4180230a740eae6d986c01ea.jpg)

[Open original reference](../../../../library/media/5a7e47bc5e3251bb40900508e44f56a523efe21b4180230a740eae6d986c01ea.jpg)

**Credit and rights:** Not recorded; retain original attribution. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.waveshare.com/w/upload/0/00/Pico-R3-Pinout02.jpg) · [Source 2](https://www.waveshare.com/wiki/Raspberry_Pi_Pico)



Image revision: Not identified

SHA-256: `5a7e47bc5e3251bb40900508e44f56a523efe21b4180230a740eae6d986c01ea`

## Pinout reference - PDF page 1

**pinout image** · Reviewed source · PNG

[![Raspberry Pi Pico reference preview](../../../../library/thumbs/93ff72b0a60a69da63bb0b27ae4a2112fa38064e69f3c5d9436d6640306ace45.webp)](../../../../library/media/93ff72b0a60a69da63bb0b27ae4a2112fa38064e69f3c5d9436d6640306ace45.png)

[Open original reference](../../../../library/media/93ff72b0a60a69da63bb0b27ae4a2112fa38064e69f3c5d9436d6640306ace45.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Raspberry Pi.

[Source 1](https://cdn-shop.adafruit.com/product-files/4864/4864_Pico-R3-A4-Pinout.pdf) · [Source 2](https://www.adafruit.com/product/4864) · [Source 3](https://www.adafruit.com/product/4883)

Discovered from CircuitPython board metadata and the linked product/documentation page. Exact hardware revision requires matching to the diagram. Original PDF page 1 rendered at 220 dpi; no labels changed.

Image revision: Not identified

SHA-256: `93ff72b0a60a69da63bb0b27ae4a2112fa38064e69f3c5d9436d6640306ace45`

## Pinout - Nologo documentation

**pinout image** · Reviewed source · PNG

[![Raspberry Pi Pico reference preview](../../../../library/thumbs/96396793c1e6bc3a95f323c315229c9c7a4700fe73affda89fc1f6711e529d26.webp)](../../../../library/media/96396793c1e6bc3a95f323c315229c9c7a4700fe73affda89fc1f6711e529d26.png)

[Open original reference](../../../../library/media/96396793c1e6bc3a95f323c315229c9c7a4700fe73affda89fc1f6711e529d26.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Raspberry Pi.

[Source 1](https://www.nologo.tech/assets/img/raspberrypie/RP2040Pico/rp2040foot.png) · [Source 2](https://www.nologo.tech/product/raspberrypie/RP2040/RP2040Pico.html)

Nologo documentation explicitly identifies the official Raspberry Pi Pico. Source image is kept unchanged. This is not attributed to Nologo as board manufacturer.

Image revision: Not identified

SHA-256: `96396793c1e6bc3a95f323c315229c9c7a4700fe73affda89fc1f6711e529d26`

## Raspberry Pi Pico · Rear test pads and SWD

**pinout image** · Checked against Raspberry Pi datasheet release 22, figures 2 and 4 and test-point list. Verify the board version and viewing side before use. No bench test. · SVG

[![Raspberry Pi Pico reference preview](../../../../library/thumbs/e1567711d55e7c6ed0f7cc4c44ea3429b32b9002dec640ef529320f373be525c.webp)](../../../../library/media/e1567711d55e7c6ed0f7cc4c44ea3429b32b9002dec640ef529320f373be525c.svg)

[Open original reference](../../../../library/media/e1567711d55e7c6ed0f7cc4c44ea3429b32b9002dec640ef529320f373be525c.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/e1567711d55e7c6ed0f7cc4c44ea3429b32b9002dec640ef529320f373be525c.svg) · [Source 2](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Underside facing you. Keep the USB connector at the top. Header pin 40 is on the left and pin 1 on the right. TP1–TP6 and debug contacts. GPIO25 serves the LED. GPIO23 controls the regulator mode. Leave TP4 open. Avoid using TP5 externally. The USB pair is not a UART. Positions are illustrative.

Image revision: Raspberry Pi Pico · PCB revision unconfirmed

SHA-256: `e1567711d55e7c6ed0f7cc4c44ea3429b32b9002dec640ef529320f373be525c`

## Physical board pinout

**original reference PDF** · Reviewed source · PDF

[Open original reference](../../../../library/media/a2722b88bd6ed36ee6225890fd35c220648530312eb516ba44cba1112f839a28.pdf)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: Raspberry Pi.

[Source 1](https://cdn-shop.adafruit.com/product-files/4864/4864_Pico-R3-A4-Pinout.pdf) · [Source 2](https://www.adafruit.com/product/4864) · [Source 3](https://www.adafruit.com/product/4883)

Discovered from CircuitPython board metadata and the linked product/documentation page. Exact hardware revision requires matching to the diagram.

Image revision: Not identified

SHA-256: `a2722b88bd6ed36ee6225890fd35c220648530312eb516ba44cba1112f839a28`

## Raspberry Pi Pico board datasheet (release 22)

**datasheet** · Manufacturer PDF with 31 pages. Page 2 identifies document version and license. Figure 2 on PDF page 5 shows the Rev3 board. See section 2 and Appendix B for board-level mechanical and electrical references. · PDF

[![Raspberry Pi Pico reference preview](../../../../library/thumbs/bc6c12c43cba947c61e76331fc6c0a9f979545ff50699b8934adcbc39d4410eb.webp)](../../../../library/media/bc6c12c43cba947c61e76331fc6c0a9f979545ff50699b8934adcbc39d4410eb.pdf)

[Open original reference](../../../../library/media/bc6c12c43cba947c61e76331fc6c0a9f979545ff50699b8934adcbc39d4410eb.pdf)

**Credit and rights:** © 2022–2026 Raspberry Pi Ltd. Creative Commons Attribution-NoDerivatives 4.0 International, as stated on PDF page 2. Redistribute this entire original PDF unchanged.. Source/manufacturer: Raspberry Pi.

[Source 1](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf) · [Source 2](https://pip.raspberrypi.com/categories/610-raspberry-pi-pico) · [Source 3](https://creativecommons.org/licenses/by-nd/4.0/)

Complete board datasheet for the original RP2040 Raspberry Pi Pico. Figure 2 specifically depicts the Pico Rev3 board. Do not transfer to wireless or Pico 2 variants.

Image revision: Datasheet release 22, build d9d02bdfeecd, November 19, 2026

SHA-256: `bc6c12c43cba947c61e76331fc6c0a9f979545ff50699b8934adcbc39d4410eb`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
