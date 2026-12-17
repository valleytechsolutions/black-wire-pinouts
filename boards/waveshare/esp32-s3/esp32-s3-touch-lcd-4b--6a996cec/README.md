# ESP32-S3-Touch-LCD-4B

**Waveshare** · ESP32-S3

Revision: ESP32-S3-Touch-LCD-4B · Revision not stated

Coverage: USB-C ports up, H3 at right. Pin 1 upper left. EXIO4 senses power key and must remain input. EXIO marks expander lines. Preserve display, power and audio states. Check UART, USB and I²C activity before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-s3-touch-lcd-4b)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://www.waveshare.com/esp32-s3-touch-lcd-4b.htm)

- **schematic / board**: [ESP32-S3-Touch-LCD-4B Schematic diagram](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4B/ESP32-S3-Touch-LCD-4B.pdf) · [saved document](../../../../library/media/171d4d3a0041abe183746519dec6f7fa430bb5ae9acea11e02dda10b06014879.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-4B) · online
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **datasheet / component**: [ES8311 datasheet](https://files.waveshare.com/wiki/common/ES8311.DS.pdf) · online
- **datasheet / component**: [QMI8658 datasheet](https://files.waveshare.com/wiki/common/QMI8658C.pdf) · online
- **hardware-guide / board**: [ESP32-S3-Touch-LCD-4B connector location](https://www.waveshare.com/img/devkit/ESP32-S3-Touch-LCD-4B/ESP32-S3-Touch-LCD-4B-details-intro.jpg) · online

USB-C ports up, H3 at right. Pin 1 upper left. EXIO4 senses power key and must remain input. EXIO marks expander lines. Preserve display, power and audio states. Check UART, USB and I²C activity before wiring.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://www.waveshare.com/esp32-s3-touch-lcd-4b.htm)

## H3 • 2 mm expansion

EXIO marks expander lines. Preserve display, power and audio states. Check UART, USB and I²C activity before wiring.

USB-C ports up, H3 at right. Pin 1 upper left. EXIO4 senses power key and must remain input.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO47 / 1 | I²C SDA · shared |  |
| VBUS / 2 | 5V_IN |  |
| GPIO48 / 3 | I²C SCL · shared |  |
| VCC_3V3 / 4 | 3V3_OUT |  |
| GPIO43 / 5 | UART0 TX · shared |  |
| EXIO0 / 6 | LCD chip select |  |
| GPIO44 / 7 | UART0 RX · shared |  |
| EXIO1 / 8 | LCD SDA |  |
| GPIO20 / 9 | USB D+ · ADC2 CH9 |  |
| EXIO2 / 10 | LCD SCL |  |
| GPIO19 / 11 | USB D− · ADC2 CH8 |  |
| EXIO3 / 12 | Audio control |  |
| GPIO0 / 13 | BOOT · shared |  |
| EXIO4 / 14 | PWR sense · input only |  |
| GPIO4 / 15 | Backlight · ADC1 CH3 |  |
| EXIO5 / 16 | Touch reset |  |
| EXIO7 / 17 | LCD reset |  |
| EXIO6 / 18 | Touch interrupt |  |
| GND / 19 | Ground |  |
| GND / 20 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3e5af88b403c94bdf01e0abba22e76782fb8c577746b3d28e24dee2de16eea15.svg) · Waveshare p. 1 • H3, U5, J2, IO matrix • ESP32-S3 datasheet §2 · Model and physical connector checked against Waveshare p. 1 • H3, U5, J2, IO matrix • ESP32-S3 datasheet §2. Match the printed board revision. No bench test.

## H3 • 2 mm expansion · 20 positions

**pinout image** · Model and physical connector checked against Waveshare p. 1 • H3, U5, J2, IO matrix • ESP32-S3 datasheet §2. Match the printed board revision. No bench test. · SVG

[![ESP32-S3-Touch-LCD-4B reference preview](../../../../library/thumbs/3e5af88b403c94bdf01e0abba22e76782fb8c577746b3d28e24dee2de16eea15.webp)](../../../../library/media/3e5af88b403c94bdf01e0abba22e76782fb8c577746b3d28e24dee2de16eea15.svg)

[Open original reference](../../../../library/media/3e5af88b403c94bdf01e0abba22e76782fb8c577746b3d28e24dee2de16eea15.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3e5af88b403c94bdf01e0abba22e76782fb8c577746b3d28e24dee2de16eea15.svg) · [Source 2](https://www.waveshare.com/esp32-s3-touch-lcd-4b.htm) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

USB-C ports up, H3 at right. Pin 1 upper left. EXIO4 senses power key and must remain input. EXIO marks expander lines. Preserve display, power and audio states. Check UART, USB and I²C activity before wiring.

Image revision: ESP32-S3-Touch-LCD-4B · Revision not stated

SHA-256: `3e5af88b403c94bdf01e0abba22e76782fb8c577746b3d28e24dee2de16eea15`

## Onboard Resources

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · JPG

[![ESP32-S3-Touch-LCD-4B reference preview](../../../../library/thumbs/c01ba3da4ea77d854b20b40e044d75410ac5159d2ec5dfdff04d65cd7bc6a441.webp)](../../../../library/media/c01ba3da4ea77d854b20b40e044d75410ac5159d2ec5dfdff04d65cd7bc6a441.jpg)

[Open original reference](../../../../library/media/c01ba3da4ea77d854b20b40e044d75410ac5159d2ec5dfdff04d65cd7bc6a441.jpg)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://www.waveshare.com/w/upload/5/53/ESP32-S3-Touch-LCD-4B-details-intro.jpg) · [Source 2](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-4B)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `c01ba3da4ea77d854b20b40e044d75410ac5159d2ec5dfdff04d65cd7bc6a441`

## ESP32-S3-Touch-LCD-4B Schematic diagram

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![ESP32-S3-Touch-LCD-4B reference preview](../../../../library/thumbs/171d4d3a0041abe183746519dec6f7fa430bb5ae9acea11e02dda10b06014879.webp)](../../../../library/media/171d4d3a0041abe183746519dec6f7fa430bb5ae9acea11e02dda10b06014879.pdf)

[Open original reference](../../../../library/media/171d4d3a0041abe183746519dec6f7fa430bb5ae9acea11e02dda10b06014879.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4B/ESP32-S3-Touch-LCD-4B.pdf) · [Source 2](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-4B)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `171d4d3a0041abe183746519dec6f7fa430bb5ae9acea11e02dda10b06014879`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
