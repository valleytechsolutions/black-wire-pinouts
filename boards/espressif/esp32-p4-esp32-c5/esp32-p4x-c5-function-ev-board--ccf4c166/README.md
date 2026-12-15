# ESP32-P4X-C5-Function-EV-Board

**Espressif** · ESP32-P4 / ESP32-C5

Revision: V2.0

Coverage: V2.0 J1 P4 expansion and J2 C5 programming headers. Six optional J1 routes are disconnected by default.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-p4x-c5-function-ev-board)

Architecture: **RISC-V**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html)

- **hardware-guide / board**: [ESP32-P4X-C5-Function-EV-Board hardware guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html) · online
- **schematic / board**: [V2.0 mainboard schematic](https://dl.espressif.com/schematics/ESP32_P4X_C5_Function_EV_board-2.0-schematics.pdf) · [saved document](../../../../library/media/ceff97cf20e86b30480f8410d285f411108b4402beb2f63c1a0559f5119b9bd9.pdf)
- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **design-files / board**: [V2.0 PCB layout · top legend on page 4 and pads on page 6](https://dl.espressif.com/schematics/ESP32_P4X_C5_Function_EV_board-2.0-pcb-layout.pdf) · online
- **design-files / board**: [V2.0 dimension drawing](https://dl.espressif.com/schematics/ESP32_P4X_C5_Function_EV_board-2.0-dimensions.pdf) · online
- **datasheet / component**: [ESP32-C5-MINI-1 module datasheet](https://documentation.espressif.com/esp32-c5-mini-1_mini-1u_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-C5 chip datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online

V2.0 J1 P4 expansion and J2 C5 programming headers. Six optional J1 routes are disconnected by default.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer hardware documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html)

## J1 · P4 expansion

V2.0 J1 P4 expansion and J2 C5 programming headers. Six optional J1 routes are disconnected by default.

USB sockets down. Pin 1 lower left, odd numbers on the inner row. Count columns to the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / Pin 1 | 3.3 V rail |  |
| 5V / Pin 2 | 5 V rail |  |
| GPIO7 / Pin 3 | ESP32-P4 GPIO7 |  |
| 5V / Pin 4 | 5 V rail |  |
| GPIO8 / Pin 5 | ESP32-P4 GPIO8 |  |
| GND / Pin 6 | Ground |  |
| GPIO23 / Pin 7 | ESP32-P4 GPIO23 |  |
| GPIO37 / Pin 8 | ESP32-P4 GPIO37 · UART0 TX |  |
| GND / Pin 9 | Ground |  |
| GPIO38 / Pin 10 | ESP32-P4 GPIO38 · UART0 RX |  |
| GPIO21 / Pin 11 | ESP32-P4 GPIO21 |  |
| GPIO22 / Pin 12 | ESP32-P4 GPIO22 |  |
| GPIO20 / Pin 13 | ESP32-P4 GPIO20 |  |
| GND / Pin 14 | Ground |  |
| NC(6) / Pin 15 | Disconnected by default | GPIO6 · C5 wake. Check the fitted links before use. |
| GPIO5 / Pin 16 | ESP32-P4 GPIO5 |  |
| 3V3 / Pin 17 | 3.3 V rail |  |
| GPIO4 / Pin 18 | ESP32-P4 GPIO4 |  |
| GPIO3 / Pin 19 | ESP32-P4 GPIO3 |  |
| GND / Pin 20 | Ground |  |
| GPIO2 / Pin 21 | ESP32-P4 GPIO2 |  |
| NC(1) / Pin 22 | Disconnected by default | GPIO1 · 32 kHz crystal. Check the fitted links before use. |
| NC(0) / Pin 23 | Disconnected by default | GPIO0 · 32 kHz crystal. Check the fitted links before use. |
| GPIO36 / Pin 24 | ESP32-P4 GPIO36 |  |
| GND / Pin 25 | Ground |  |
| GPIO32 / Pin 26 | ESP32-P4 GPIO32 |  |
| NC / Pin 27 | No connection |  |
| NC / Pin 28 | No connection |  |
| GPIO33 / Pin 29 | ESP32-P4 GPIO33 |  |
| GND / Pin 30 | Ground |  |
| GPIO26 / Pin 31 | ESP32-P4 GPIO26 |  |
| NC(54) / Pin 32 | Disconnected by default | GPIO54 · C5 enable. Check the fitted links before use. |
| GPIO48 / Pin 33 | ESP32-P4 GPIO48 |  |
| GND / Pin 34 | Ground |  |
| NC(53) / Pin 35 | Disconnected by default | GPIO53 · amplifier enable. Check the fitted links before use. |
| GPIO46 / Pin 36 | ESP32-P4 GPIO46 |  |
| GPIO47 / Pin 37 | ESP32-P4 GPIO47 |  |
| GPIO27 / Pin 38 | ESP32-P4 GPIO27 |  |
| GND / Pin 39 | Ground |  |
| NC(45) / Pin 40 | Disconnected by default | GPIO45 · SD card enable. Check the fitted links before use. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0.svg) · V2.0 · J1 and J2 physical pinout · J1 · P4 expansion · J1 labels match the English and Chinese guide. Checked both headers against V2.0 schematic sheets 2, 3 and 5, PCB top legend and pad geometry.

## J2 · C5 programming

V2.0 J1 P4 expansion and J2 C5 programming headers. Six optional J1 routes are disconnected by default.

USB sockets down. Beside the C5 module, pin 1 upper left. Odd numbers left and even numbers right, counting down.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| EN / Pin 1 | ESP32-C5 enable |  |
| NC / Pin 2 | No connection |  |
| TX0 / Pin 3 | ESP32-C5 GPIO11 · UART0 TX |  |
| GND / Pin 4 | Ground |  |
| RX0 / Pin 5 | ESP32-C5 GPIO12 · UART0 RX |  |
| BOOT / Pin 6 | ESP32-C5 GPIO28 · BOOT |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0.svg) · V2.0 · J1 and J2 physical pinout · J2 · C5 programming · J1 labels match the English and Chinese guide. Checked both headers against V2.0 schematic sheets 2, 3 and 5, PCB top legend and pad geometry.

## V2.0 · J1 and J2 physical pinout

**pinout image** · J1 labels match the English and Chinese guide. Checked both headers against V2.0 schematic sheets 2, 3 and 5, PCB top legend and pad geometry. Connector scope only. No bench testing. · SVG

[![ESP32-P4X-C5-Function-EV-Board reference preview](../../../../library/thumbs/38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0.webp)](../../../../library/media/38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0.svg)

[Open original reference](../../../../library/media/38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Espressif. The license covers this drawing only.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

V2.0 J1 P4 expansion and J2 C5 programming headers. Six optional J1 routes are disconnected by default.

Image revision: V2.0

SHA-256: `38b50dbec216cc73052d6c4b6e3e514bcdc18ff8868192b84439e3a651da00e0`

## esp32-p4x-c5-function-ev-board-front

**board labeling image** · Reviewed source · PNG

[![ESP32-P4X-C5-Function-EV-Board reference preview](../../../../library/thumbs/765543fca85e224d5a4e69bdb3b0900e900bfb971cf5ce399b0a75c18d0fc9c5.webp)](../../../../library/media/765543fca85e224d5a4e69bdb3b0900e900bfb971cf5ce399b0a75c18d0fc9c5.png)

[Open original reference](../../../../library/media/765543fca85e224d5a4e69bdb3b0900e900bfb971cf5ce399b0a75c18d0fc9c5.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/_images/esp32-p4x-c5-function-ev-board-front.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html)

Component and connector locations. Header pin function tables are separate; this image is not classified as a complete physical pinout.

Image revision: V2.0

SHA-256: `765543fca85e224d5a4e69bdb3b0900e900bfb971cf5ce399b0a75c18d0fc9c5`

## esp32-p4x-c5-function-ev-board-back

**board labeling image** · Reviewed source · PNG

[![ESP32-P4X-C5-Function-EV-Board reference preview](../../../../library/thumbs/1fe444e3ff29586dd149a906bf72989d8ea8552f98e0d06c6c4f4533c8f75b24.webp)](../../../../library/media/1fe444e3ff29586dd149a906bf72989d8ea8552f98e0d06c6c4f4533c8f75b24.png)

[Open original reference](../../../../library/media/1fe444e3ff29586dd149a906bf72989d8ea8552f98e0d06c6c4f4533c8f75b24.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/_images/esp32-p4x-c5-function-ev-board-back.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html)

Component and connector locations. Header pin function tables are separate; this image is not classified as a complete physical pinout.

Image revision: V2.0

SHA-256: `1fe444e3ff29586dd149a906bf72989d8ea8552f98e0d06c6c4f4533c8f75b24`

## V2.0 mainboard schematic

**original reference PDF** · Reviewed source · PDF

[Open original reference](../../../../library/media/ceff97cf20e86b30480f8410d285f411108b4402beb2f63c1a0559f5119b9bd9.pdf)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://dl.espressif.com/schematics/ESP32_P4X_C5_Function_EV_board-2.0-schematics.pdf) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32p4/esp32-p4x-c5-function-ev-board/user_guide.html)

Source reviewed for model and reference type; pin assignments are not independently electrically validated.

Image revision: V2.0

SHA-256: `ceff97cf20e86b30480f8410d285f411108b4402beb2f63c1a0559f5119b9bd9`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
