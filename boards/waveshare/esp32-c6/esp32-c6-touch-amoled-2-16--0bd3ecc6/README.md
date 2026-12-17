# ESP32-C6-Touch-AMOLED-2.16

**Waveshare** · ESP32-C6

Revision: ESP32-C6-Touch-AMOLED-2.16 · Revision not stated

Coverage: USB-C at bottom, microSD at right. Read down the left notch. Keep GPIO8 at the required boot level. Check IMU interrupt routing before UART use. USB and I²C are shared.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-c6-touch-amoled-2-16)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16)

- **schematic / board**: [ESP32-C6-Touch-AMOLED-2.16 Schematic Diagram](https://files.waveshare.com/wiki/ESP32-C6-Touch-AMOLED-2.16/ESP32-C6-Touch-AMOLED-2.16-Schematic.pdf) · [saved document](../../../../library/media/6918d8e87cbf6b5bd7193957571992958f08e6a0621a5a5d78cec6049b88bd22.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16) · online
- **datasheet / component**: [ESP32-C6 silicon datasheet](https://documentation.espressif.com/esp32-c6_datasheet_en.pdf) · online

USB-C at bottom, microSD at right. Read down the left notch. Keep GPIO8 at the required boot level. Check IMU interrupt routing before UART use. USB and I²C are shared.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16)

## Left edge • nine pads

Keep GPIO8 at the required boot level. Check IMU interrupt routing before UART use. USB and I²C are shared.

USB-C at bottom, microSD at right. Read down the left notch.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VBUS / TP2 | USB power rail |  |
| 3V3 / TP10 | Regulated supply rail |  |
| GND / TP3 | Ground |  |
| GPIO12 / TP1 | USB D−  ·  shared with USB-C |  |
| GPIO13 / TP9 | USB D+  ·  shared with USB-C |  |
| GPIO7 / TP7 | I²C SCL  ·  shared  /  MTDO |  |
| GPIO8 / TP8 | I²C SDA  ·  shared  /  boot strap |  |
| GPIO16 / TP6 | UART0 TX  ·  IMU INT1 via R4 |  |
| GPIO17 / TP11 | UART0 RX  ·  IMU INT2 via R5 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/91a10176632c6d3d22dae0de7c857693be71fa191cf782d6d6b8ae0add81c961.svg) · Waveshare schematic p. 1 and PCB p. 2 + Espressif chip datasheet §2 · Model and physical connector checked against Waveshare schematic p. 1 and PCB p. 2 + Espressif chip datasheet §2. Match the printed board revision. No bench test.

## Left edge • nine pads · 9 positions

**pinout image** · Model and physical connector checked against Waveshare schematic p. 1 and PCB p. 2 + Espressif chip datasheet §2. Match the printed board revision. No bench test. · SVG

[![ESP32-C6-Touch-AMOLED-2.16 reference preview](../../../../library/thumbs/91a10176632c6d3d22dae0de7c857693be71fa191cf782d6d6b8ae0add81c961.webp)](../../../../library/media/91a10176632c6d3d22dae0de7c857693be71fa191cf782d6d6b8ae0add81c961.svg)

[Open original reference](../../../../library/media/91a10176632c6d3d22dae0de7c857693be71fa191cf782d6d6b8ae0add81c961.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/91a10176632c6d3d22dae0de7c857693be71fa191cf782d6d6b8ae0add81c961.svg) · [Source 2](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

USB-C at bottom, microSD at right. Read down the left notch. Keep GPIO8 at the required boot level. Check IMU interrupt routing before UART use. USB and I²C are shared.

Image revision: ESP32-C6-Touch-AMOLED-2.16 · Revision not stated

SHA-256: `91a10176632c6d3d22dae0de7c857693be71fa191cf782d6d6b8ae0add81c961`

## Onboard Resources ​

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · WEBP

[![ESP32-C6-Touch-AMOLED-2.16 reference preview](../../../../library/thumbs/24e945aa60b3157c1f3ad9df7ee8688dc820f3b9b6f9dfa3063319a74ed91a85.webp)](../../../../library/media/24e945aa60b3157c1f3ad9df7ee8688dc820f3b9b6f9dfa3063319a74ed91a85.webp)

[Open original reference](../../../../library/media/24e945aa60b3157c1f3ad9df7ee8688dc820f3b9b6f9dfa3063319a74ed91a85.webp)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://docs.waveshare.com/assets/images/ESP32-C6-Touch-AMOLED-2.16-HW-444fe961eec158f8546e5a3df9e4863a.webp) · [Source 2](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `24e945aa60b3157c1f3ad9df7ee8688dc820f3b9b6f9dfa3063319a74ed91a85`

## Interface Introduction ​

**pin function reference** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · WEBP

[![ESP32-C6-Touch-AMOLED-2.16 reference preview](../../../../library/thumbs/d040001675d0083014a31f1f88c894427ca7a4466b9ed9efcdfcc7b12927b665.webp)](../../../../library/media/d040001675d0083014a31f1f88c894427ca7a4466b9ed9efcdfcc7b12927b665.webp)

[Open original reference](../../../../library/media/d040001675d0083014a31f1f88c894427ca7a4466b9ed9efcdfcc7b12927b665.webp)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://docs.waveshare.com/assets/images/ESP32-C6-Touch-AMOLED-2.16-IntfIntro-6aa336a195c225bc3645e3909339f20f.webp) · [Source 2](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `d040001675d0083014a31f1f88c894427ca7a4466b9ed9efcdfcc7b12927b665`

## ESP32-C6-Touch-AMOLED-2.16 Schematic Diagram

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![ESP32-C6-Touch-AMOLED-2.16 reference preview](../../../../library/thumbs/6918d8e87cbf6b5bd7193957571992958f08e6a0621a5a5d78cec6049b88bd22.webp)](../../../../library/media/6918d8e87cbf6b5bd7193957571992958f08e6a0621a5a5d78cec6049b88bd22.pdf)

[Open original reference](../../../../library/media/6918d8e87cbf6b5bd7193957571992958f08e6a0621a5a5d78cec6049b88bd22.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://files.waveshare.com/wiki/ESP32-C6-Touch-AMOLED-2.16/ESP32-C6-Touch-AMOLED-2.16-Schematic.pdf) · [Source 2](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16/Resources-And-Documents)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `6918d8e87cbf6b5bd7193957571992958f08e6a0621a5a5d78cec6049b88bd22`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
