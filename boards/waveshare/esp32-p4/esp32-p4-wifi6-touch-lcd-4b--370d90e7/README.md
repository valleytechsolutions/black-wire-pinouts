# ESP32-P4-WIFI6-Touch-LCD-4B

**Waveshare** · ESP32-P4

Revision: ESP32-P4-WIFI6-Touch-LCD-4B · Revision not stated

Coverage: USB-C ports at top. P3 is the seven pairs nearest the USB edge. Pin 1 at upper right. Hold 10 and 14. Wiki and PCB source differ on C6 sharing. Shared I²C serves touch, camera and audio. Preserve straps.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-p4-wifi6-touch-lcd-4b)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4b.htm)

- **schematic / board**: [ESP32-P4-WIFI6-Touch-LCD-4B Schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B/ESP32-P4-WIFI6-Touch-LCD-4B.pdf) · [saved document](../../../../library/media/24b9b96d06256dfc613d9a555ae34cb4290b119a3830ac40a07846f81b1e70a1.pdf)
- **schematic / recorded-source**: [86 Panel Bottom Board Schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B/86_Panel_Bottom_Board.pdf) · [saved document](../../../../library/media/167957dbba2b13f782cbf8319dc491a0228d0f509d35a6a28152035afb08a44f.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://www.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B) · online
- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **hardware-guide / board**: [ESP32-P4-WIFI6-Touch-LCD-4B connector location](https://www.waveshare.com/img/devkit/ESP32-P4-WIFI6-Touch-LCD-4B/ESP32-P4-86-Panel-ETH-2RO-details-intro-1.jpg) · online

USB-C ports at top. P3 is the seven pairs nearest the USB edge. Pin 1 at upper right. Hold 10 and 14. Wiki and PCB source differ on C6 sharing. Shared I²C serves touch, camera and audio. Preserve straps.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4b.htm)

## P3 • 2 mm expansion

Hold 10 and 14. Wiki and PCB source differ on C6 sharing. Shared I²C serves touch, camera and audio. Preserve straps.

USB-C ports at top. P3 is the seven pairs nearest the USB edge. Pin 1 at upper right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VCC_5V / 2 | Supply rail |  |
| ESP_3V3 / 1 | Supply rail |  |
| GND / 4 | Ground |  |
| GPIO7 / 3 | I²C SDA shared · Touch 6 |  |
| GPIO37 / 6 | UART0 TX · CH343P · strap |  |
| GPIO8 / 5 | I²C SCL shared · Touch 7 |  |
| GPIO38 / 8 | UART0 RX · CH343P · strap |  |
| GPIO2 / 7 | JTAG MTCK · Touch 1 |  |
| GPIO20 / 10 | Hold · C6 sharing disputed |  |
| GPIO3 / 9 | JTAG MTDI · Touch 2 |  |
| GPIO21 / 12 | ADC1 CH5 |  |
| GPIO4 / 11 | JTAG MTMS · Touch 3 |  |
| GPIO22 / 14 | Hold · C6 sharing disputed |  |
| GPIO5 / 13 | JTAG MTDO · Touch 4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/925a23641cdff9633eaca7fc2ce5dec687d3e73f18669d5877aa61132cc94d56.svg) · Waveshare 4B p. 1 • Interface P3 and U8 • ESP32-P4 datasheet §2 · Model and physical connector checked against Waveshare 4B p. 1 • Interface P3 and U8 • ESP32-P4 datasheet §2. Match the printed board revision. No bench test.

## P3 • 2 mm expansion · 14 positions

**pinout image** · Model and physical connector checked against Waveshare 4B p. 1 • Interface P3 and U8 • ESP32-P4 datasheet §2. Match the printed board revision. No bench test. · SVG

[![ESP32-P4-WIFI6-Touch-LCD-4B reference preview](../../../../library/thumbs/925a23641cdff9633eaca7fc2ce5dec687d3e73f18669d5877aa61132cc94d56.webp)](../../../../library/media/925a23641cdff9633eaca7fc2ce5dec687d3e73f18669d5877aa61132cc94d56.svg)

[Open original reference](../../../../library/media/925a23641cdff9633eaca7fc2ce5dec687d3e73f18669d5877aa61132cc94d56.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/925a23641cdff9633eaca7fc2ce5dec687d3e73f18669d5877aa61132cc94d56.svg) · [Source 2](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4b.htm) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

USB-C ports at top. P3 is the seven pairs nearest the USB edge. Pin 1 at upper right. Hold 10 and 14. Wiki and PCB source differ on C6 sharing. Shared I²C serves touch, camera and audio. Preserve straps.

Image revision: ESP32-P4-WIFI6-Touch-LCD-4B · Revision not stated

SHA-256: `925a23641cdff9633eaca7fc2ce5dec687d3e73f18669d5877aa61132cc94d56`

## Hardware Description

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · JPG

[![ESP32-P4-WIFI6-Touch-LCD-4B reference preview](../../../../library/thumbs/a43d7a5bafe36775be01a5c5775f7a25bf412248e969875d8235d50d6ae5e168.webp)](../../../../library/media/a43d7a5bafe36775be01a5c5775f7a25bf412248e969875d8235d50d6ae5e168.jpg)

[Open original reference](../../../../library/media/a43d7a5bafe36775be01a5c5775f7a25bf412248e969875d8235d50d6ae5e168.jpg)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://www.waveshare.com/w/upload/f/fc/600px-ESP32-P4-86-Panel-ETH-2RO-details-intro-1.jpg) · [Source 2](https://www.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `a43d7a5bafe36775be01a5c5775f7a25bf412248e969875d8235d50d6ae5e168`

## Hardware Description

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · JPG

[![ESP32-P4-WIFI6-Touch-LCD-4B reference preview](../../../../library/thumbs/1d55fe3988eece6466a3b95e178a84d7f653be89e7f47a5e636bfe37981a3d10.webp)](../../../../library/media/1d55fe3988eece6466a3b95e178a84d7f653be89e7f47a5e636bfe37981a3d10.jpg)

[Open original reference](../../../../library/media/1d55fe3988eece6466a3b95e178a84d7f653be89e7f47a5e636bfe37981a3d10.jpg)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://www.waveshare.com/w/upload/f/fc/600px-ESP32-P4-86-Panel-ETH-2RO-details-intro-2.jpg) · [Source 2](https://www.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `1d55fe3988eece6466a3b95e178a84d7f653be89e7f47a5e636bfe37981a3d10`

## ESP32-P4-WIFI6-Touch-LCD-4B Schematic

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![ESP32-P4-WIFI6-Touch-LCD-4B reference preview](../../../../library/thumbs/24b9b96d06256dfc613d9a555ae34cb4290b119a3830ac40a07846f81b1e70a1.webp)](../../../../library/media/24b9b96d06256dfc613d9a555ae34cb4290b119a3830ac40a07846f81b1e70a1.pdf)

[Open original reference](../../../../library/media/24b9b96d06256dfc613d9a555ae34cb4290b119a3830ac40a07846f81b1e70a1.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B/ESP32-P4-WIFI6-Touch-LCD-4B.pdf) · [Source 2](https://www.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `24b9b96d06256dfc613d9a555ae34cb4290b119a3830ac40a07846f81b1e70a1`

## 86 Panel Bottom Board Schematic

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![ESP32-P4-WIFI6-Touch-LCD-4B reference preview](../../../../library/thumbs/167957dbba2b13f782cbf8319dc491a0228d0f509d35a6a28152035afb08a44f.webp)](../../../../library/media/167957dbba2b13f782cbf8319dc491a0228d0f509d35a6a28152035afb08a44f.pdf)

[Open original reference](../../../../library/media/167957dbba2b13f782cbf8319dc491a0228d0f509d35a6a28152035afb08a44f.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B/86_Panel_Bottom_Board.pdf) · [Source 2](https://www.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4B)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `167957dbba2b13f782cbf8319dc491a0228d0f509d35a6a28152035afb08a44f`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
