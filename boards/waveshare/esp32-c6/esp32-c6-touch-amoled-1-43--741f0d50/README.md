# ESP32-C6-Touch-AMOLED-1.43

**Waveshare** · ESP32-C6

Revision: Rev1.3 schematic

Coverage: Rear face, USB-C down. LEFT header. Pin 1 at upper left. Do not drive the PWR key or expander IRQ. Check USB and battery sensing. Keep VBAT and VBUS separate. Rear face, USB-C down. RIGHT header. Pin 1 at upper left. I²C serves onboard sensors and clock. Preserve boot levels. Check console activity and SD use before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-c6-touch-amoled-1-43)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-1.43)

- **datasheet / component**: [ESP32-C6 silicon datasheet](https://documentation.espressif.com/esp32-c6_datasheet_en.pdf) · online
- **schematic / board**: [ESP32-C6-Touch-AMOLED-1.43 schematic](https://files.waveshare.com/wiki/ESP32-C6-Touch-AMOLED-1.43/ESP32-C6-Touch-AMOLED-1.43_Rev1.3.pdf) · online
- **hardware-guide / board**: [ESP32-C6-Touch-AMOLED-1.43 connector location](https://docs.waveshare.com/assets/images/ESP32-C6-Touch-AMOLED-1.43-ProductSize-1-4de9c5f476b4c62d4f00ed0fe76201f6.webp) · online
- **hardware-guide / board**: [Manufacturer hardware guide and specifications](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-1.43) · online

Rear face, USB-C down. LEFT header. Pin 1 at upper left. Do not drive the PWR key or expander IRQ. Check USB and battery sensing. Keep VBAT and VBUS separate. Rear face, USB-C down. RIGHT header. Pin 1 at upper left. I²C serves onboard sensors and clock. Preserve boot levels. Check console activity and SD use before wiring.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-1.43)

## J16 • Left header

Do not drive the PWR key or expander IRQ. Check USB and battery sensing. Keep VBAT and VBUS separate.

Rear face, USB-C down. LEFT header. Pin 1 at upper left.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO13 / 1 | USB D+ |  |
| VBUS / 2 | USB 5 V rail |  |
| GPIO12 / 3 | USB D− |  |
| GND / 4 | Ground |  |
| GPIO0 / 5 | ADC1 CH0 · battery sense |  |
| VBAT / 6 | Battery rail |  |
| GPIO2 / 7 | ADC1 CH2 · PWR key |  |
| GPIO1 / 8 | ADC1 CH1 · expander IRQ |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/74f1f99ad7b4b81243b8f92ed413501817aacb73e2db48480268a1a5039cd8c5.svg) · Waveshare Rev1.3 • J16 and dimensions drawing • ESP32-C6 datasheet §2 · Model and physical connector checked against Waveshare Rev1.3 • J16 and dimensions drawing • ESP32-C6 datasheet §2. Match the printed board revision. No bench test.

## J15 • Right header

I²C serves onboard sensors and clock. Preserve boot levels. Check console activity and SD use before wiring.

Rear face, USB-C down. RIGHT header. Pin 1 at upper left.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Supply rail |  |
| GPIO9 / 2 | BOOT strap |  |
| GND / 3 | Ground |  |
| GPIO15 / 4 | SD CS · strap |  |
| GPIO18 / 5 | I²C SDA · shared |  |
| GPIO16 / 6 | UART0 TX |  |
| GPIO8 / 7 | I²C SCL · strap |  |
| GPIO17 / 8 | UART0 RX |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4f25a8a41bca3f271380b55485b4cbca46aa25a69900c96f5ad630dd50345ff7.svg) · Waveshare Rev1.3 • J15 and dimensions drawing • ESP32-C6 datasheet §2 · Model and physical connector checked against Waveshare Rev1.3 • J15 and dimensions drawing • ESP32-C6 datasheet §2. Match the printed board revision. No bench test.

## J16 • Left header · 8 positions

**pinout image** · Model and physical connector checked against Waveshare Rev1.3 • J16 and dimensions drawing • ESP32-C6 datasheet §2. Match the printed board revision. No bench test. · SVG

[![ESP32-C6-Touch-AMOLED-1.43 reference preview](../../../../library/thumbs/74f1f99ad7b4b81243b8f92ed413501817aacb73e2db48480268a1a5039cd8c5.webp)](../../../../library/media/74f1f99ad7b4b81243b8f92ed413501817aacb73e2db48480268a1a5039cd8c5.svg)

[Open original reference](../../../../library/media/74f1f99ad7b4b81243b8f92ed413501817aacb73e2db48480268a1a5039cd8c5.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/74f1f99ad7b4b81243b8f92ed413501817aacb73e2db48480268a1a5039cd8c5.svg) · [Source 2](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-1.43) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Rear face, USB-C down. LEFT header. Pin 1 at upper left. Do not drive the PWR key or expander IRQ. Check USB and battery sensing. Keep VBAT and VBUS separate.

Image revision: Rev1.3 schematic

SHA-256: `74f1f99ad7b4b81243b8f92ed413501817aacb73e2db48480268a1a5039cd8c5`

## J15 • Right header · 8 positions

**pinout image** · Model and physical connector checked against Waveshare Rev1.3 • J15 and dimensions drawing • ESP32-C6 datasheet §2. Match the printed board revision. No bench test. · SVG

[![ESP32-C6-Touch-AMOLED-1.43 reference preview](../../../../library/thumbs/4f25a8a41bca3f271380b55485b4cbca46aa25a69900c96f5ad630dd50345ff7.webp)](../../../../library/media/4f25a8a41bca3f271380b55485b4cbca46aa25a69900c96f5ad630dd50345ff7.svg)

[Open original reference](../../../../library/media/4f25a8a41bca3f271380b55485b4cbca46aa25a69900c96f5ad630dd50345ff7.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Waveshare. Applies only to this drawing.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4f25a8a41bca3f271380b55485b4cbca46aa25a69900c96f5ad630dd50345ff7.svg) · [Source 2](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-1.43) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Rear face, USB-C down. RIGHT header. Pin 1 at upper left. I²C serves onboard sensors and clock. Preserve boot levels. Check console activity and SD use before wiring.

Image revision: Rev1.3 schematic

SHA-256: `4f25a8a41bca3f271380b55485b4cbca46aa25a69900c96f5ad630dd50345ff7`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
