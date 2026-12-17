# Faces Kit

**M5Stack** · ESP32 original

Revision: Faces Kit · K005 · PCB revision unconfirmed

Coverage: M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G21/G22 also serve Port A. G26/G36 serve Port B. G17/G16 serve Port C. G25 drives the speaker. This is the kit controller socket. Check memory wiring and fitted keyboard before assigning GPIO. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-faces-kit)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Faces_Kit)

- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online
- **hardware-guide / board**: [M5Stack K005 · manual p. 9 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Faces_Kit.pdf) · online
- **hardware-guide / board**: [M5Stack K005 · Faces Kit](https://docs.m5stack.com/en/core/Faces_Kit) · online

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column. M5-Bus header only. G21/G22 also serve Port A. G26/G36 serve Port B. G17/G16 serve Port C. G25 drives the speaker. This is the kit controller socket. Check memory wiring and fitted keyboard before assigning GPIO. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Faces_Kit)

## M5-Bus

M5-Bus header only. G21/G22 also serve Port A. G26/G36 serve Port B. G17/G16 serve Port C. G25 drives the speaker. This is the kit controller socket. Check memory wiring and fitted keyboard before assigning GPIO. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

M5Stack bottom view. Face the underside with the bus on the left edge. Pin 1 is upper left. Odd contacts run down the left column.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | ADC · Analog input · IN ONLY · ADC1_CH7 |  |
| GND / 3 | Ground |  |
| G36 / 4 | ADC · Analog input · IN ONLY · ADC1_CH0 |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G23 / 7 | MOSI · SPI data out |  |
| G25 / 8 | DAC/SPK · Analog out / speaker · ADC2_CH8 |  |
| G19 / 9 | MISO · SPI data in |  |
| G26 / 10 | DAC · Analog output · ADC2_CH9 |  |
| G18 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | RXD0 · UART0 receive |  |
| G1 / 14 | TXD0 · UART0 transmit |  |
| G16 / 15 | RXD2 · UART2 receive |  |
| G17 / 16 | TXD2 · UART2 transmit |  |
| G21 / 17 | Int SDA · Internal I²C data |  |
| G22 / 18 | Int SCL · Internal I²C clock |  |
| G2 / 19 | GPIO · Digital I/O · STRAP · ADC2_CH2 |  |
| G5 / 20 | GPIO · Digital I/O · STRAP |  |
| G12 / 21 | I2S_SK · Audio serial clock · STRAP · ADC2_CH5 |  |
| G13 / 22 | I2S_WS · Audio word select · ADC2_CH4 |  |
| G15 / 23 | I2S_OUT · Audio data out · STRAP · ADC2_CH3 |  |
| G0 / 24 | I2S_MK · Audio master clock · STRAP · ADC2_CH1 |  |
| HPWR / 25 | Power contact |  |
| G34 / 26 | I2S_IN · Audio data in · IN ONLY · ADC1_CH6 |  |
| HPWR / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HPWR / 29 | Power contact |  |
| BAT / 30 | Battery rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/15878fa6887d5e1fc9c7240d1dca63f5a191131dded80d5d9c60b00021191dac.svg) · M5-Bus · contact numbers · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K005 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Only the main controller’s Port A is shown. Other ports depend on the fitted base.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/414b137068b2893053b181770d0c268d3c3dfdec3373242385a0c07b475d5bd2.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K005 manual p. 9 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack Faces Kit · K005 · M5-Bus header

**pinout image** · Checked PinMap • M5-Bus, bottom view and Espressif GPIO table, Boot Configurations §3 and M5Stack K005 on 2026-12-17. No electrical test. · SVG

[![Faces Kit reference preview](../../../../library/thumbs/15878fa6887d5e1fc9c7240d1dca63f5a191131dded80d5d9c60b00021191dac.webp)](../../../../library/media/15878fa6887d5e1fc9c7240d1dca63f5a191131dded80d5d9c60b00021191dac.svg)

[Open original reference](../../../../library/media/15878fa6887d5e1fc9c7240d1dca63f5a191131dded80d5d9c60b00021191dac.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/15878fa6887d5e1fc9c7240d1dca63f5a191131dded80d5d9c60b00021191dac.svg) · [Source 2](https://docs.m5stack.com/en/core/Faces_Kit) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

M5-Bus header only. G21/G22 also serve Port A. G26/G36 serve Port B. G17/G16 serve Port C. G25 drives the speaker. This is the kit controller socket. Check memory wiring and fitted keyboard before assigning GPIO. STRAP affects reset. IN ONLY has no internal pull resistors. Check shared nets before assigning secondary functions.

Image revision: Faces Kit · K005 · PCB revision unconfirmed

SHA-256: `15878fa6887d5e1fc9c7240d1dca63f5a191131dded80d5d9c60b00021191dac`

## Pinout (ISP Header)

**GPIO reference image** · Reviewed source · PNG

[![Faces Kit reference preview](../../../../library/thumbs/b4d54e2c19d4d31bd8dd28671a8b5ca6540502456486ad74358e884c4906a8c4.webp)](../../../../library/media/b4d54e2c19d4d31bd8dd28671a8b5ca6540502456486ad74358e884c4906a8c4.png)

[Open original reference](../../../../library/media/b4d54e2c19d4d31bd8dd28671a8b5ca6540502456486ad74358e884c4906a8c4.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://static-cdn.m5stack.com/resource/docs/products/hat/hat-cardkb/mega328_isp_sch_01.webp) · [Source 2](https://docs.m5stack.com/en/core/face_kit)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `b4d54e2c19d4d31bd8dd28671a8b5ca6540502456486ad74358e884c4906a8c4`

## HY2.0-4P · PORT.A · cable view

**connector reference** · M5Stack K005 manual p. 9 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![Faces Kit reference preview](../../../../library/thumbs/414b137068b2893053b181770d0c268d3c3dfdec3373242385a0c07b475d5bd2.webp)](../../../../library/media/414b137068b2893053b181770d0c268d3c3dfdec3373242385a0c07b475d5bd2.svg)

[Open original reference](../../../../library/media/414b137068b2893053b181770d0c268d3c3dfdec3373242385a0c07b475d5bd2.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/414b137068b2893053b181770d0c268d3c3dfdec3373242385a0c07b475d5bd2.svg) · [Source 2](https://docs.m5stack.com/en/core/Faces_Kit) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Only the main controller’s Port A is shown. Other ports depend on the fitted base.

Image revision: Faces Kit · K005 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `414b137068b2893053b181770d0c268d3c3dfdec3373242385a0c07b475d5bd2`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
