# High Boy V2_03

**High Code** · ESP32-P4 / ESP32-C5

Revision: V2_03 (supplied filename); schematic dated 2026-09-29

Coverage: High Boy V2_03 only. J15 and J14 expose ESP32-P4 signals. GPIO labels here belong to the P4. Use 3.3 V-compatible logic. VSYS is variable. Supply current and physical order are unverified. Schematic numbers only. The manufacturer does not establish the physical direction or the pin 1 end. Confirm the connector on your revision before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=high-code-gpio-device-high-boy-production-version)

Device category: **Handhelds & pocket tools**

V2_03 schematic includes prototype annotations; final production status remains unverified. Keep separate from the older REV 2.2 MVP / ESP32-S3 record.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/HighCodeh/TentacleOS/blob/d52521c5c0ee61c44200503ec56a3fd70c8f9728/docs/pins/README.md)

- **schematic / board**: [V2_03 schematic - 2026-09-29 (8 pages) - user-supplied original](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/82f85064b778528c9c6d49d6b0fe84da8f2b4237/library/media/a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7.pdf) · [saved document](../../../../library/media/a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7.pdf)
- **datasheet / component**: [ESP32-P4 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) · online
- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online
- **hardware-guide / board**: [High Code • V2.03 external module header](https://github.com/HighCodeh/TentacleOS/blob/d52521c5c0ee61c44200503ec56a3fd70c8f9728/docs/pins/README.md) · online
- **hardware-guide / board**: [High Code • Highboy hardware documentation index](https://github.com/HighCodeh/TentacleOS/blob/d52521c5c0ee61c44200503ec56a3fd70c8f9728/docs/README.md) · online

User-supplied High Boy V2_03 schematic, dated September 29, 2026; eight PDF pages. The filename supplies the V2_03 revision; drawing revision boxes are blank. Original title blocks have inconsistent sheet counts, and the eighth PDF page is the USB/UART sheet. Prototype annotations remain in the source. Production readiness and electrical correctness have not been independently verified. This is a circuit schematic, not a complete physical connector-location pinout. The earlier ESP32-S3 REV 2.2 MVP labels describe different hardware. High Boy V2_03 only. J15 and J14 expose ESP32-P4 signals. GPIO labels here belong to the P4. Use 3.3 V-compatible logic. VSYS is variable. Supply current and physical order are unverified. Schematic numbers only. The manufacturer does not establish the physical direction or the pin 1 end. Confirm the connector on your revision before wiring.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## J15 / P4 schematic numbering

High Boy V2_03 only. J15 and J14 expose ESP32-P4 signals. GPIO labels here belong to the P4. Use 3.3 V-compatible logic. VSYS is variable. Supply current and physical order are unverified.

Schematic numbers only. The manufacturer does not establish the physical direction or the pin 1 end. Confirm the connector on your revision before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Schematic pin 1 | Ground | Ground reference. Connector orientation remains unverified. |
| GPIO19 / Schematic pin 2 | USB data path selection | Already controls an internal switch. Do not use as spare I/O. |
| GPIO31 / Schematic pin 3 | I2C data • SDA | Onboard devices share this I2C bus. Check addresses before use. |
| GPIO30 / Schematic pin 4 | I2C clock • SCL | Onboard devices share this I2C bus. Check addresses before use. |
| GPIO38 / Schematic pin 5 | Console TX • output from P4 | Shares the console bridge. Do not drive the P4 RX line against the CP2105. |
| GPIO37 / Schematic pin 6 | Console RX • input to P4 | Shares the console bridge. Do not drive the P4 RX line against the CP2105. |
| GPIO24 / Schematic pin 7 | Debug USB D− | Separate from the switched USB-C data path. |
| GND / Schematic pin 8 | Ground | Ground reference. Connector orientation remains unverified. |
| GPIO25 / Schematic pin 9 | Debug USB D+ | Separate from the switched USB-C data path. |
| 3.3V / Schematic pin 10 | 3.3 V rail | No accessory current rating is established. Do not use VSYS as a logic reference. |

[Source evidence](https://raw.githubusercontent.com/HighCodeh/TentacleOS/d52521c5c0ee61c44200503ec56a3fd70c8f9728/docs/pins/README.md) · V2.03 external module header • J15 · Compared all 18 schematic labels on the September 29, 2026 drawing, sheet 7, with High Code’s V2.03 header table based on the October 19 drawing. Functions follow the published board guide. The later drawing was unavailable for direct review. No electrical tests.

## J14 / P4 schematic numbering

High Boy V2_03 only. J15 and J14 expose ESP32-P4 signals. GPIO labels here belong to the P4. Use 3.3 V-compatible logic. VSYS is variable. Supply current and physical order are unverified.

Schematic numbers only. The manufacturer does not establish the physical direction or the pin 1 end. Confirm the connector on your revision before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Schematic pin 11 | Ground | Ground reference. Connector orientation remains unverified. |
| GPIO11 / Schematic pin 12 | Low-frequency RFID control | R79 is a 1 kΩ series resistor. This line has an internal function. |
| GPIO12 / Schematic pin 13 | GPS diagnostic RX | R80 is a 1 kΩ series resistor. The GPS diagnostic may claim this signal. |
| GPIO21 CLK / Schematic pin 14 | SPI clock | Shared with onboard peripherals. Coordinate bus access and chip selection. |
| GPIO33 / Schematic pin 15 | Charger OTG control | Used for internal power management. Do not use as spare I/O. |
| GPIO23 SO / Schematic pin 16 | SPI MISO • input to P4 | Shared with onboard peripherals. Coordinate bus access and chip selection. |
| GPIO22 SI / Schematic pin 17 | SPI MOSI • output from P4 | Shared with onboard peripherals. Coordinate bus access and chip selection. |
| VSYS / Schematic pin 18 | Variable system rail • never assume 5 V | No accessory current rating is established. Do not use VSYS as a logic reference. |

[Source evidence](https://raw.githubusercontent.com/HighCodeh/TentacleOS/d52521c5c0ee61c44200503ec56a3fd70c8f9728/docs/pins/README.md) · V2.03 external module header • J14 · Compared all 18 schematic labels on the September 29, 2026 drawing, sheet 7, with High Code’s V2.03 header table based on the October 19 drawing. Functions follow the published board guide. The later drawing was unavailable for direct review. No electrical tests.

## V2_03 schematic - 2026-09-29 (8 pages)

**original reference PDF** · Source identity and all 8 pages visually reviewed; electrical verification pending · PDF

[![High Boy V2_03 reference preview](../../../../library/thumbs/a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7.webp)](../../../../library/media/a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7.pdf)

[Open original reference](../../../../library/media/a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7.pdf)

**Credit and rights:** Not established; user supplied for guide inclusion. Original manufacturer artwork is not relicensed.. Source/manufacturer: High Code.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/82f85064b778528c9c6d49d6b0fe84da8f2b4237/library/media/a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7.pdf)

User-supplied High Boy V2_03 schematic, dated September 29, 2026; eight PDF pages. The filename supplies the V2_03 revision; drawing revision boxes are blank. Original title blocks have inconsistent sheet counts, and the eighth PDF page is the USB/UART sheet. Prototype annotations remain in the source. Production readiness and electrical correctness have not been independently verified. This is a circuit schematic, not a complete physical connector-location pinout. The earlier ESP32-S3 REV 2.2 MVP labels describe different hardware.

Image revision: V2_03 (supplied filename); schematic dated 2026-09-29

SHA-256: `a364083ece954a77af07d46658813af7794359b5c8aa44560bff01c05c90a7c7`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
