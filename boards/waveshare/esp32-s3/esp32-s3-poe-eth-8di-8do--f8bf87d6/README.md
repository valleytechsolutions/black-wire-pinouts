# ESP32-S3-POE-ETH-8DI-8DO

**Waveshare** · ESP32-S3

Revision: 8DI-8DO • PCB revision unconfirmed

Coverage: Component face with antenna lower left. Count bottom (B) and top (T) rows from left to right. Drawing rotates the header clockwise. Preserve BOOT levels, USB and shared bus access. Check jumpers and power paths before connecting rails. PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end. Field terminals route through isolation stages. Confirm input mode, supply and common wiring in the manual. PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end. Match PCB orientation. Keep the CAN and RS485 pairs isolated from logic-level GPIO. Check VCC selection.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-s3-poe-eth-8di-8do)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO)

- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-S3-WROOM-1 datasheet](https://files.waveshare.com/wiki/common/Esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) · online
- **hardware-guide / board**: [ESP32-S3-POE-ETH-8DI-8DO connector location](https://www.waveshare.com/media/catalog/product/cache/1/image/800x800/9df78eab33525d08d6e5fb8d27136e95/e/s/esp32-s3-poe-eth-8di-8do-5.jpg) · online
- **hardware-guide / board**: [Waveshare 8DI-8DO • GPIO assignment table and PCB markings](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO) · online

Component face with antenna lower left. Count bottom (B) and top (T) rows from left to right. Drawing rotates the header clockwise. Preserve BOOT levels, USB and shared bus access. Check jumpers and power paths before connecting rails. PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end. Field terminals route through isolation stages. Confirm input mode, supply and common wiring in the manual. PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end. Match PCB orientation. Keep the CAN and RS485 pairs isolated from logic-level GPIO. Check VCC selection.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO)

## GPIO expansion • 26 contacts

Preserve BOOT levels, USB and shared bus access. Check jumpers and power paths before connecting rails.

Component face with antenna lower left. Count bottom (B) and top (T) rows from left to right. Drawing rotates the header clockwise.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VBUS / B1 | USB power |  |
| 5V / T1 | Supply rail |  |
| GND / B2 | Ground |  |
| 5V / T2 | Supply rail |  |
| DP / B3 | USB D+ · GPIO20 |  |
| GND / T3 | Ground |  |
| DM / B4 | USB D− · GPIO19 |  |
| GND / T4 | Ground |  |
| 3V3 / B5 | Supply rail |  |
| 3V3 / T5 | Supply rail |  |
| GND / B6 | Ground |  |
| GND / T6 | Ground |  |
| TX0 / B7 | UART TX · GPIO43 |  |
| GPIO41 / T7 | I²C SCL · RTC and expander |  |
| RX0 / B8 | UART RX · GPIO44 |  |
| GPIO42 / T8 | I²C SDA · RTC and expander |  |
| 3V3 / B9 | Supply rail |  |
| 3V3 / T9 | Supply rail |  |
| GND / B10 | Ground |  |
| GND / T10 | Ground |  |
| GPIO0 / B11 | BOOT strap |  |
| GPIO45 / T11 | Reserved · SD D0 · strap |  |
| GPIO1 / B12 | ADC1 CH0 |  |
| GPIO47 / T12 | Reserved · SD CMD |  |
| GPIO38 / B13 | Shared RGB |  |
| GPIO48 / T13 | Reserved · SD CLK |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/78dceff4ae1db7e1ca3fc261455113f295e057e55d9073bed75c9f7fedf64cfd.svg) · Waveshare 8DI-8DO • GPIO assignment table and PCB markings · Model and physical connector checked against Waveshare 8DI-8DO • GPIO assignment table and PCB markings. Match the printed board revision. No bench test.

## Upper edge • Isolated I/O

Field terminals route through isolation stages. Confirm input mode, supply and common wiring in the manual.

PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| DC− / 1 | DC return |  |
| DC+ / 2 | DC supply |  |
| DI1 / 3 | Isolated input · GPIO4 |  |
| DI2 / 4 | Isolated input · GPIO5 |  |
| DI3 / 5 | Isolated input · GPIO6 |  |
| DI4 / 6 | Isolated input · GPIO7 |  |
| DI5 / 7 | Isolated input · GPIO8 |  |
| DI6 / 8 | Isolated input · GPIO9 |  |
| DI7 / 9 | Isolated input · GPIO10 |  |
| DI8 / 10 | Isolated input · GPIO11 |  |
| DGND / 11 | Input ground |  |
| DICOM / 12 | Input common |  |
| DO1 / 13 | Isolated output · EXIO1 |  |
| DO2 / 14 | Isolated output · EXIO2 |  |
| DO3 / 15 | Isolated output · EXIO3 |  |
| DO4 / 16 | Isolated output · EXIO4 |  |
| DO5 / 17 | Isolated output · EXIO5 |  |
| DO6 / 18 | Isolated output · EXIO6 |  |
| DO7 / 19 | Isolated output · EXIO7 |  |
| DO8 / 20 | Isolated output · EXIO8 |  |
| DGND / 21 | Output ground |  |
| DOCOM / 22 | Output common |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0e3fa43505a8ec65d3a2fcea0fc00671ab234135dac0472c528ba7627a04868c.svg) · Waveshare 8DI-8DO • GPIO assignment table and PCB markings · Model and physical connector checked against Waveshare 8DI-8DO • GPIO assignment table and PCB markings. Match the printed board revision. No bench test.

## Lower edge • Serial and I/O

Match PCB orientation. Keep the CAN and RS485 pairs isolated from logic-level GPIO. Check VCC selection.

PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO1 / 1 | ADC1 CH0 |  |
| GPIO0 / 2 | BOOT strap |  |
| RXD / 3 | UART0 RX · GPIO44 |  |
| TXD / 4 | UART0 TX · GPIO43 |  |
| SDA / 5 | I²C · GPIO42 shared |  |
| SCL / 6 | I²C · GPIO41 shared |  |
| GND / 7 | Ground |  |
| VCC / 8 | Check 3.3V / 5V selector |  |
| CAN_H / 9 | CAN high · TX GPIO2, RX GPIO3 |  |
| CAN_L / 10 | CAN low |  |
| PE / 11 | Protective earth |  |
| RS485 A+ / 12 | TX GPIO17, RX GPIO18, RTS GPIO21 |  |
| RS485 B− / 13 | Differential pair |  |
| PE / 14 | Protective earth |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cc89f81873e12e8c63aaf64be2502d661f8991ca1aa652ce81cd29ae5b071c03.svg) · Waveshare 8DI-8DO • GPIO assignment table and PCB markings · Model and physical connector checked against Waveshare 8DI-8DO • GPIO assignment table and PCB markings. Match the printed board revision. No bench test.

## GPIO expansion • 26 contacts · 26 positions

**pinout image** · Model and physical connector checked against Waveshare 8DI-8DO • GPIO assignment table and PCB markings. Match the printed board revision. No bench test. · SVG

[![ESP32-S3-POE-ETH-8DI-8DO reference preview](../../../../library/thumbs/78dceff4ae1db7e1ca3fc261455113f295e057e55d9073bed75c9f7fedf64cfd.webp)](../../../../library/media/78dceff4ae1db7e1ca3fc261455113f295e057e55d9073bed75c9f7fedf64cfd.svg)

[Open original reference](../../../../library/media/78dceff4ae1db7e1ca3fc261455113f295e057e55d9073bed75c9f7fedf64cfd.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/78dceff4ae1db7e1ca3fc261455113f295e057e55d9073bed75c9f7fedf64cfd.svg) · [Source 2](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component face with antenna lower left. Count bottom (B) and top (T) rows from left to right. Drawing rotates the header clockwise. Preserve BOOT levels, USB and shared bus access. Check jumpers and power paths before connecting rails.

Image revision: 8DI-8DO • PCB revision unconfirmed

SHA-256: `78dceff4ae1db7e1ca3fc261455113f295e057e55d9073bed75c9f7fedf64cfd`

## Upper edge • Isolated I/O · 22 positions

**pinout image** · Model and physical connector checked against Waveshare 8DI-8DO • GPIO assignment table and PCB markings. Match the printed board revision. No bench test. · SVG

[![ESP32-S3-POE-ETH-8DI-8DO reference preview](../../../../library/thumbs/0e3fa43505a8ec65d3a2fcea0fc00671ab234135dac0472c528ba7627a04868c.webp)](../../../../library/media/0e3fa43505a8ec65d3a2fcea0fc00671ab234135dac0472c528ba7627a04868c.svg)

[Open original reference](../../../../library/media/0e3fa43505a8ec65d3a2fcea0fc00671ab234135dac0472c528ba7627a04868c.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0e3fa43505a8ec65d3a2fcea0fc00671ab234135dac0472c528ba7627a04868c.svg) · [Source 2](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end. Field terminals route through isolation stages. Confirm input mode, supply and common wiring in the manual.

Image revision: 8DI-8DO • PCB revision unconfirmed

SHA-256: `0e3fa43505a8ec65d3a2fcea0fc00671ab234135dac0472c528ba7627a04868c`

## Lower edge • Serial and I/O · 14 positions

**pinout image** · Model and physical connector checked against Waveshare 8DI-8DO • GPIO assignment table and PCB markings. Match the printed board revision. No bench test. · SVG

[![ESP32-S3-POE-ETH-8DI-8DO reference preview](../../../../library/thumbs/cc89f81873e12e8c63aaf64be2502d661f8991ca1aa652ce81cd29ae5b071c03.webp)](../../../../library/media/cc89f81873e12e8c63aaf64be2502d661f8991ca1aa652ce81cd29ae5b071c03.svg)

[Open original reference](../../../../library/media/cc89f81873e12e8c63aaf64be2502d661f8991ca1aa652ce81cd29ae5b071c03.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cc89f81873e12e8c63aaf64be2502d661f8991ca1aa652ce81cd29ae5b071c03.svg) · [Source 2](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

PCB FACE   •   ANTENNA LOWER LEFT   •   LEFT TO RIGHT. Positions count from the indicated end. Match PCB orientation. Keep the CAN and RS485 pairs isolated from logic-level GPIO. Check VCC selection.

Image revision: 8DI-8DO • PCB revision unconfirmed

SHA-256: `cc89f81873e12e8c63aaf64be2502d661f8991ca1aa652ce81cd29ae5b071c03`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
