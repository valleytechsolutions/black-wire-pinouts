# M5Stack FIRE IoT

**M5Stack** · ESP32 original

Revision: Fire v2.6 · K007-V26 · M5Stack manual 2026-12-04 · match your PCB revision

Coverage: Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-esp32-fire-iot)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/Fire_v2.6)

- **schematic / board**: [M5Core Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/480/M5-Core-Schematic_20171206.pdf) · [saved document](../../../../library/media/eee2755593110b6e7ce508b02a5af48b64e236b34ad0e150214cb6eee588271b.pdf)
- **hardware-guide / board**: [Fire v2.6 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Fire_v2.6.pdf) · [saved document](../../../../library/media/4b2d75ade65f90fe3948c52745e9808bd9a398142941714ed9b5410ef1f534ff.pdf)
- **datasheet / component**: [ESP32 silicon datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf) · online

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/Fire_v2.6)

## M5-Bus

Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G35 / 2 | ADC · Analog input |  |
| GND / 3 | Ground |  |
| G36 / 4 | ADC · Analog input |  |
| GND / 5 | Ground |  |
| RST / 6 | EN · Enable / reset |  |
| G23 / 7 | MOSI · SPI data out |  |
| G25 / 8 | DAC/SPK · Analog out / speaker |  |
| G19 / 9 | MISO · SPI data in |  |
| G26 / 10 | DAC · Analog output |  |
| G18 / 11 | SCK · SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G3 / 13 | RXD0 · UART0 receive |  |
| G1 / 14 | TXD0 · UART0 transmit |  |
| G16 / 15 | RXD2 · UART2 receive |  |
| G17 / 16 | TXD2 · UART2 transmit |  |
| G21 / 17 | Int SDA · Internal I²C data |  |
| G22 / 18 | Int SCL · Internal I²C clock |  |
| G2 / 19 | GPIO · Digital I/O |  |
| G5 / 20 | GPIO · Digital I/O |  |
| G12 / 21 | I2S_SK · Audio serial clock |  |
| G13 / 22 | I2S_WS · Audio word select |  |
| G15 / 23 | I2S_OUT · Audio data out |  |
| G0 / 24 | I2S_MK · Audio master clock |  |
| HPWR / 25 | Power contact |  |
| G34 / 26 | I2S_IN · Audio data in |  |
| HPWR / 27 | Power contact |  |
| 5V / 28 | 5 V rail |  |
| HPWR / 29 | Power contact |  |
| BAT / 30 | Battery connection |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/580e55e034cc2d99621b474e5a0df73a7b2bda06a063c59d4a7ca5d37d809fc9.svg) · Fire v2.6 - M5-Bus · M5-Bus · Matched to the manufacturer diagram and model. Confirm the viewing side before use.

## PORT.A / HY2.0-4P

Grove cable contacts only. Use only with the v2.6 assembly and matching bottom module.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G21 / Yellow | GPIO 21 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G22 / White | GPIO 22 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K007-V26 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Use only with the v2.6 assembly and matching bottom module.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G26 / Yellow | GPIO 26 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G36 / White | GPIO 36 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K007-V26 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Use only with the v2.6 assembly and matching bottom module.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G17 / Yellow | GPIO 17 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G16 / White | GPIO 16 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K007-V26 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## Fire v2.6 - M5-Bus

**pinout image** · Checked against M5Stack Fire v2.6 manual, pp. 10–11. Verify hardware revision before use. No bench testing. · SVG

[![M5Stack FIRE IoT reference preview](../../../../library/thumbs/580e55e034cc2d99621b474e5a0df73a7b2bda06a063c59d4a7ca5d37d809fc9.webp)](../../../../library/media/580e55e034cc2d99621b474e5a0df73a7b2bda06a063c59d4a7ca5d37d809fc9.svg)

[Open original reference](../../../../library/media/580e55e034cc2d99621b474e5a0df73a7b2bda06a063c59d4a7ca5d37d809fc9.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware labels credited to M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/580e55e034cc2d99621b474e5a0df73a7b2bda06a063c59d4a7ca5d37d809fc9.svg) · [Source 2](https://docs.m5stack.com/en/core/Fire_v2.6) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view. Bus at the left, pin 1 upper left. Odd pins on the left and even pins on the right. Check PSRAM and onboard peripherals before assigning GPIO. This is a contact map, not a list of free pins.

Image revision: Fire v2.6 · K007-V26 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `580e55e034cc2d99621b474e5a0df73a7b2bda06a063c59d4a7ca5d37d809fc9`

## Fire v2.6 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![M5Stack FIRE IoT reference preview](../../../../library/thumbs/4b2d75ade65f90fe3948c52745e9808bd9a398142941714ed9b5410ef1f534ff.webp)](../../../../library/media/4b2d75ade65f90fe3948c52745e9808bd9a398142941714ed9b5410ef1f534ff.pdf)

[Open original reference](../../../../library/media/4b2d75ade65f90fe3948c52745e9808bd9a398142941714ed9b5410ef1f534ff.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/Fire_v2.6.pdf) · [Source 2](https://docs.m5stack.com/en/core/fire_v2.6)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `4b2d75ade65f90fe3948c52745e9808bd9a398142941714ed9b5410ef1f534ff`

## M5Core Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![M5Stack FIRE IoT reference preview](../../../../library/thumbs/eee2755593110b6e7ce508b02a5af48b64e236b34ad0e150214cb6eee588271b.webp)](../../../../library/media/eee2755593110b6e7ce508b02a5af48b64e236b34ad0e150214cb6eee588271b.pdf)

[Open original reference](../../../../library/media/eee2755593110b6e7ce508b02a5af48b64e236b34ad0e150214cb6eee588271b.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/480/M5-Core-Schematic_20171206.pdf) · [Source 2](https://docs.m5stack.com/en/core/fire_v2.6)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `eee2755593110b6e7ce508b02a5af48b64e236b34ad0e150214cb6eee588271b`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K007-V26 manual p. 10 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![M5Stack FIRE IoT reference preview](../../../../library/thumbs/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.webp)](../../../../library/media/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.svg)

[Open original reference](../../../../library/media/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6.svg) · [Source 2](https://docs.m5stack.com/en/core/Fire_v2.6) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Use only with the v2.6 assembly and matching bottom module.

Image revision: Fire v2.6 · K007-V26 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `497fa3e1190c276bd240637df9fed852048e8589028ae866db523fa8faf52ce6`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
