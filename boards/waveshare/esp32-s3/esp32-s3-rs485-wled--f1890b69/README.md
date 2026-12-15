# ESP32-S3-RS485-WLED

**Waveshare** · ESP32-S3

Revision: Match the original board revision

Coverage: Partial manufacturer references; all-connector review pending

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-s3-rs485-wled)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer hardware documentation](https://docs.waveshare.com/ESP32-S3-RS485-WLED)

- **hardware-guide / board**: [Manufacturer specifications and hardware documentation](https://docs.waveshare.com/ESP32-S3-RS485-WLED) · online
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online

A chip datasheet, schematic and board datasheet have different scopes. Match the exact hardware revision.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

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
