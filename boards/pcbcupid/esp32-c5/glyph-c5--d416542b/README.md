# GLYPH C5

**PCBCupid** · ESP32-C5

Revision: GD005 · 28 edge contacts · PCB revision unspecified

Coverage: Component side with USB-C down. Read pins 1 to 12 down the left and 28 to 13 down the right. Position 2 is SDA on GPIO4. Position 18 is D0 on GPIO0. The secondary LP_GPIO5 and EN badges next to these contacts on the manufacturer drawing conflict with the board labels and pin guide.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=pcbcupid-esp32-glyph-c5)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://learn.pcbcupid.com/documentation/modules/glyph/glyph-c5/pinouts)

- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online
- **hardware-guide / board**: [GD005 pin guide · see the corrections for positions 2 and 18](https://learn.pcbcupid.com/documentation/modules/glyph/glyph-c5/pinouts) · online
- **hardware-guide / board**: [GLYPH C5 specifications and board illustrations](https://learn.pcbcupid.com/documentation/modules/glyph/glyph-c5/overview-glyph-c5) · online
- **design-files / board**: [GLYPH C5 board labels · front and back](https://spell-files.pcbcupid.com/pc-module/images/GD005-Glyph-C5/GD005-Glyph-C5-FB-o.avif) · online
- **design-files / board**: [Arduino variant · Glink, SPI and digital aliases](https://github.com/espressif/arduino-esp32/blob/master/variants/pcbcupid_glyph_c5/pins_arduino.h) · online

Component side with USB-C down. Read pins 1 to 12 down the left and 28 to 13 down the right. Position 2 is SDA on GPIO4. Position 18 is D0 on GPIO0. The secondary LP_GPIO5 and EN badges next to these contacts on the manufacturer drawing conflict with the board labels and pin guide.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://learn.pcbcupid.com/documentation/modules/glyph/glyph-c5/pinouts)

## Left header

GD005 edge contacts only. Labels follow the front silkscreen. Nets follow the rear silkscreen and the manufacturer pin guide.

Component side. USB-C down. Read from 1 at the top to 12 at the bottom.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| SCL / 1 | GPIO5 · I²C clock · ADC1_CH4 | Left header. |
| SDA / 2 | GPIO4 · I²C data · ADC1_CH3 | The guide and rear silkscreen identify IO4. Ignore the LP_GPIO5 badge. |
| A1 / 3 | GPIO1 · ADC1_CH0 | Left header. |
| A2 / 4 | GPIO2 · ADC1_CH1 | Strapping pin. |
| A3 / 5 | GPIO3 · ADC1_CH2 | Strapping pin. |
| A6 / 6 | GPIO6 · ADC1_CH5 | Left header. |
| D7 / 7 | GPIO7 · Digital I/O | Strapping pin. |
| D8 / 8 | GPIO8 · Digital I/O | Left header. |
| D9 / 9 | GPIO9 · Digital I/O | Left header. |
| USB / 10 | 5V · USB supply rail | Left header. |
| EN / 11 | Chip enable / reset | Left header. |
| BAT / 12 | B+ · Battery positive | Left header. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af.svg) · GD005 · Left header · Matched to PCB Cupid GD005 front and rear drawings, pin guide and the Arduino variant. No electrical test.

## Right header

GD005 edge contacts only. Labels follow the front silkscreen. Nets follow the rear silkscreen and the manufacturer pin guide.

Component side. USB-C down. Read from 28 at the top to 13 at the bottom.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 28 | Ground | Right header. |
| TX / 27 | GPIO11 · UART0 transmit | Right header. |
| RX / 26 | GPIO12 · UART0 receive | Right header. |
| MI / 25 | GPIO25 · SPI MISO | Strapping pin. |
| MO / 24 | GPIO24 · SPI MOSI | Right header. |
| SCK / 23 | GPIO23 · SPI clock | Right header. |
| D27 / 22 | GPIO27 · Digital I/O | Strapping pin. |
| D26 / 21 | GPIO26 · Digital I/O | Strapping pin. |
| D15 / 20 | GPIO15 · Digital I/O | Right header. |
| D10 / 19 | GPIO10 · Digital I/O · SPI CS alias | Right header. |
| D0 / 18 | GPIO0 · Status LED / MSR | The rear silkscreen identifies IO0. The EN badge is inconsistent. Check the MSR configuration. |
| D28 / 17 | GPIO28 · BOOT button | Strapping pin. |
| GND / 16 | Ground | Right header. |
| 3V3 / 15 | 3.3 V rail | Right header. |
| 3V3 / 14 | 3.3 V rail | Right header. |
| RST / 13 | EN · Reset / chip enable | Right header. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af.svg) · GD005 · Right header · Matched to PCB Cupid GD005 front and rear drawings, pin guide and the Arduino variant. No electrical test.

## GLYPH C5 · 28-pin header map

**pinout image** · Checked all 28 contact labels against the front and rear board illustrations, manufacturer pin guide and Espressif Arduino variant definitions. Secondary badges for positions 2 and 18 conflict with the printed labels. No electrical tests. · SVG

[![GLYPH C5 reference preview](../../../../library/thumbs/6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af.webp)](../../../../library/media/6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af.svg)

[Open original reference](../../../../library/media/6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Underlying hardware documentation belongs to PCB Cupid.. Source/manufacturer: PCBCupid.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af.svg) · [Source 2](https://learn.pcbcupid.com/documentation/modules/glyph/glyph-c5/pinouts) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side with USB-C down. Read pins 1 to 12 down the left and 28 to 13 down the right. Position 2 is SDA on GPIO4. Position 18 is D0 on GPIO0. The secondary LP_GPIO5 and EN badges next to these contacts on the manufacturer drawing conflict with the board labels and pin guide.

Image revision: GD005 · 28 edge contacts · PCB revision unspecified

SHA-256: `6c634e81d4e4bf37bcb6510b8153b274f6de9175f440136e5d42514570b337af`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
