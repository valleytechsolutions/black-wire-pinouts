# ESP32-S3-RS485-WLED

**Waveshare** · ESP32-S3

Revision: 9 + 9 yellow header variant • PCB rev unconfirmed

Coverage: COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end. Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting. COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end. Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-s3-rs485-wled)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.waveshare.com/ESP32-S3-RS485-WLED)

- **hardware-guide / board**: [Manufacturer specifications and hardware documentation](https://docs.waveshare.com/ESP32-S3-RS485-WLED) · online
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online
- **hardware-guide / board**: [Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions](https://docs.waveshare.com/assets/images/ESP32-S3-RS485-WLED-details-intro-dde34fb81e801d1913533588e6b695f5.webp) · online
- **hardware-guide / board**: [ESP32-S3-RS485-WLED connector location](https://www.waveshare.com/media/catalog/product/cache/1/image/800x800/9df78eab33525d08d6e5fb8d27136e95/e/s/esp32-s3-rs485-wled-2.jpg) · online

COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end. Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting. COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end. Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.waveshare.com/ESP32-S3-RS485-WLED)

## Upper yellow header

Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting.

COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VOUT / 1 | Supply output · verify voltage |  |
| GND / 2 | Ground |  |
| GPIO1 / 3 | ADC1 CH0 |  |
| GPIO43 / 4 | UART0 TX |  |
| GPIO44 / 5 | UART0 RX |  |
| GPIO42 / 6 | JTAG MTMS |  |
| GPIO41 / 7 | JTAG MTDI |  |
| GPIO40 / 8 | JTAG MTDO |  |
| GPIO39 / 9 | JTAG MTCK |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5ef42bf706b625aa1afd81c98089b4cddc0d562dd2ec16da05c1553cdc47085a.svg) · Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions · Model and physical connector checked against Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions. Match the printed board revision. No bench test.

## Lower yellow header

Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting.

COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply rail |  |
| GND / 2 | Ground |  |
| GPIO38 / 3 | I/O line |  |
| GPIO48 / 4 | I/O line |  |
| GPIO47 / 5 | I/O line |  |
| GPIO13 / 6 | ADC2 CH2 |  |
| GPIO12 / 7 | ADC2 CH1 |  |
| GPIO11 / 8 | ADC2 CH0 |  |
| GPIO5 / 9 | ADC1 CH4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/af5121e14d1ce0030e564b1f0223088ebde68c84cdfb0a8164d348bfedc734ab.svg) · Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions · Model and physical connector checked against Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions. Match the printed board revision. No bench test.

## External terminals (signal labels only)

Only named external terminals; physical order is not inferred.

Use the manufacturer hardware overview, terminal silkscreen and exact board revision.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO2' / GPIO2' | LED channel 1; level-shifted 5 V output | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| GPIO16' / GPIO16' | LED channel 2; level-shifted 5 V output | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| GPIO3 / GPIO3 | Expansion GPIO; 3.3 V logic | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| GPIO4 / GPIO4 | Expansion GPIO; 3.3 V logic | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| 3V3 / 3V3 | 3.3 V power rail | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| GND / GND | Ground reference | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| A+ / A+ | Isolated RS485 differential bus A | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| B- / B- | Isolated RS485 differential bus B | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| VIN+ / VIN+ | 5–24 V terminal input; match the connected LED strip voltage | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |
| VOUT+ / VOUT- / VOUT+ / VOUT- | LED power output follows the external input voltage; not regulated to 5 V | GPIO2 prime and GPIO16 prime are 5 V outputs; GPIO3/GPIO4 are 3.3 V. Confirm supply polarity, shared power paths, wire rating and heat dissipation in the source. |

[Source evidence](https://docs.waveshare.com/ESP32-S3-RS485-WLED) · Interface Quick Reference; WLED and LED Strip Output; Precautions · Transcribed manufacturer signal labels; independent electrical validation pending

## Upper yellow header · 9 positions

**pinout image** · Model and physical connector checked against Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions. Match the printed board revision. No bench test. · SVG

[![ESP32-S3-RS485-WLED reference preview](../../../../library/thumbs/5ef42bf706b625aa1afd81c98089b4cddc0d562dd2ec16da05c1553cdc47085a.webp)](../../../../library/media/5ef42bf706b625aa1afd81c98089b4cddc0d562dd2ec16da05c1553cdc47085a.svg)

[Open original reference](../../../../library/media/5ef42bf706b625aa1afd81c98089b4cddc0d562dd2ec16da05c1553cdc47085a.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5ef42bf706b625aa1afd81c98089b4cddc0d562dd2ec16da05c1553cdc47085a.svg) · [Source 2](https://docs.waveshare.com/ESP32-S3-RS485-WLED) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end. Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting.

Image revision: 9 + 9 yellow header variant • PCB rev unconfirmed

SHA-256: `5ef42bf706b625aa1afd81c98089b4cddc0d562dd2ec16da05c1553cdc47085a`

## Lower yellow header · 9 positions

**pinout image** · Model and physical connector checked against Waveshare WLED PCB markings • Espressif ESP32-S3 pin functions. Match the printed board revision. No bench test. · SVG

[![ESP32-S3-RS485-WLED reference preview](../../../../library/thumbs/af5121e14d1ce0030e564b1f0223088ebde68c84cdfb0a8164d348bfedc734ab.webp)](../../../../library/media/af5121e14d1ce0030e564b1f0223088ebde68c84cdfb0a8164d348bfedc734ab.svg)

[Open original reference](../../../../library/media/af5121e14d1ce0030e564b1f0223088ebde68c84cdfb0a8164d348bfedc734ab.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/af5121e14d1ce0030e564b1f0223088ebde68c84cdfb0a8164d348bfedc734ab.svg) · [Source 2](https://docs.waveshare.com/ESP32-S3-RS485-WLED) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

COMPONENT SIDE   •   USB DOWN   •   LEFT TO RIGHT. Positions count from the indicated end. Match yellow rows. GPIO3/4 table conflicts with photo. Check firmware use and VOUT before connecting.

Image revision: 9 + 9 yellow header variant • PCB rev unconfirmed

SHA-256: `af5121e14d1ce0030e564b1f0223088ebde68c84cdfb0a8164d348bfedc734ab`

## Hardware and terminal locations

**board labeling image** · Visually reviewed for identity and reference scope; independent electrical and all-connector review pending · WEBP

[![ESP32-S3-RS485-WLED reference preview](../../../../library/thumbs/0ce75fa2bf525e202152241dfab213e579226b9ba1e5c98db2b86a009c560b0a.webp)](../../../../library/media/0ce75fa2bf525e202152241dfab213e579226b9ba1e5c98db2b86a009c560b0a.webp)

[Open original reference](../../../../library/media/0ce75fa2bf525e202152241dfab213e579226b9ba1e5c98db2b86a009c560b0a.webp)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://docs.waveshare.com/assets/images/ESP32-S3-RS485-WLED-details-intro-dde34fb81e801d1913533588e6b695f5.webp) · [Source 2](https://docs.waveshare.com/ESP32-S3-RS485-WLED)

Numbered hardware overview; use the manufacturer legend and terminal silkscreen. Not a complete pinout.

Image revision: Match the original board revision

SHA-256: `0ce75fa2bf525e202152241dfab213e579226b9ba1e5c98db2b86a009c560b0a`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
