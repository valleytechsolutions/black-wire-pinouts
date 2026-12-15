# ToughC5

**M5Stack** · ESP32-C5HR8

Revision: K162 / JP3 main board / PCB revision unspecified

Coverage: Bottom view of the main board. Hold the microSD edge up and the socket on the left. Pin 1 is at the upper left. Only the main-board JP3 socket is covered. The removable TOUGH EXT board carries different printed legends. Pins 13/15, 14/16, 17/19 and 18/20 are shared pairs. Pins 17–20 go through U12. Pins 23 and 24 go through U13. Pin 24 shares BOOT. Pins 21 and 22 are logic signals. Do not connect an RS485 A/B pair directly to JP3.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-toughc5)

Device category: **Controllers & instruments**

Manufacturer documentation recorded; confirm the exact hardware revision before use.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/ToughC5)

- **schematic / board**: [ToughC5 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1275/K162_ToughC5_sche.pdf) · [saved document](../../../../library/media/c01592b61b0f4bec13957c23589536b1140e42666c42379324087d0e8fa0b37b.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/ToughC5) · online
- **hardware-guide / board**: [ToughC5 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/ToughC5.pdf) · [saved document](../../../../library/media/75db2cc7a83633333a9611582dbe84d867217a210824c25c94c55efb34036a86.pdf)
- **datasheet / component**: [ESP32-C5 component datasheet V1.5](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · [saved document](../../../../library/media/e3cb7ad57b6fdf165ded30bdb75b4972c92fbe0a9159666eb553999032f1dc22.pdf)
- **hardware-guide / board**: [ToughC5 K162 • enclosure dimensions](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1275/K162_ToughC5_model_size.pdf) · online
- **design-files / board**: [ToughC5 K162 • enclosure model](https://github.com/m5stack/M5_Hardware/tree/master/Products/K162_ToughC5/Structures) · online
- **hardware-guide / board**: [ToughC5 K162 • open main board](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1275/K162_ToughC5_main_pictures_05.webp) · online

Bottom view of the main board. Hold the microSD edge up and the socket on the left. Pin 1 is at the upper left. Only the main-board JP3 socket is covered. The removable TOUGH EXT board carries different printed legends. Pins 13/15, 14/16, 17/19 and 18/20 are shared pairs. Pins 17–20 go through U12. Pins 23 and 24 go through U13. Pin 24 shares BOOT. Pins 21 and 22 are logic signals. Do not connect an RS485 A/B pair directly to JP3. Only the main-board JP3 socket is covered. The removable TOUGH EXT board carries different printed legends. Pins 13/15, 14/16, 17/19 and 18/20 are shared pairs. Pins 17–20 go through U12. Pins 23 and 24 go through U13. Pin 24 shares BOOT. Pins 21 and 22 are logic signals. Do not connect an RS485 A/B pair directly to JP3.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/ToughC5)

## PORT.A / HY2.0-4P

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| 5V / Red | 5 V power rail | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G2 / Yellow | Configurable GPIO 2 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G3 / White | Configurable GPIO 3 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |

[Source evidence](https://docs.m5stack.com/en/core/ToughC5) · HY2.0-4P / PORT.A · Transcribed from manufacturer table; independent electrical validation pending

## PORT.B / HY2.0-4P

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| 5V / Red | 5 V power rail | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G6 / Yellow | Configurable GPIO 6 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G1 / White | Configurable GPIO 1 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |

[Source evidence](https://docs.m5stack.com/en/core/ToughC5) · HY2.0-4P / PORT.B · Transcribed from manufacturer table; independent electrical validation pending

## PORT.C / HY2.0-4P

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| 5V / Red | 5 V power rail | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G12 / Yellow | Configurable GPIO 12 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G11 / White | Configurable GPIO 11 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |

[Source evidence](https://docs.m5stack.com/en/core/ToughC5) · HY2.0-4P / PORT.C · Transcribed from manufacturer table; independent electrical validation pending

## PORT.RS485 / HY2.0-4P

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| DC 6 ~ 24V INPUT / Red | DC power input, 6 to 24 V (manufacturer label) | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| A / Yellow | RS-485 line A | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| B / White | RS-485 line B | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |

[Source evidence](https://docs.m5stack.com/en/core/ToughC5) · HY2.0-4P / PORT.RS485 · Transcribed from manufacturer table; independent electrical validation pending

## JP3 / M5-Bus

Bottom view of the main board. Hold the microSD edge up and the socket on the left. Pin 1 is at the upper left. Only the main-board JP3 socket is covered. The removable TOUGH EXT board carries different printed legends. Pins 13/15, 14/16, 17/19 and 18/20 are shared pairs. Pins 17–20 go through U12. Pins 23 and 24 go through U13. Pin 24 shares BOOT. Pins 21 and 22 are logic signals. Do not connect an RS485 A/B pair directly to JP3.

Bottom view of the main board. Hold the microSD edge up and the socket on the left. Pin 1 is at the upper left.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground | Use JP3 on the main board. |
| GPIO0 / 2 | Digital I/O | The K162 guide gives a functional legend. Check the ESP32-C5 datasheet before assuming an analog function. |
| GND / 3 | Ground | Use JP3 on the main board. |
| GPIO1 / 4 | G1 · Port B | Check both the installed expansion board and its connected equipment before use. |
| GND / 5 | Ground | Use JP3 on the main board. |
| RST / 6 | CHIP_EN | Reset / enable. |
| GPIO7 / 7 | MOSI · LCD and SD | Shared with the display and microSD socket. Check bus use before connecting another device. |
| GPIO4 / 8 | Digital I/O | The K162 guide gives a functional legend. Check the ESP32-C5 datasheet before assuming an analog function. |
| GPIO8 / 9 | MISO · LCD and SD | Shared with the display and microSD socket. Check bus use before connecting another device. |
| GPIO6 / 10 | G6 · Port B | The K162 guide gives a functional legend. Check the ESP32-C5 datasheet before assuming an analog function. Check both the installed expansion board and its connected equipment before use. |
| GPIO9 / 11 | SCK · LCD and SD | Shared with the display and microSD socket. Check bus use before connecting another device. |
| 3V3 / 12 | M5-Bus 3.3 V | Rail label only. Confirm the power path and limits separately. |
| GPIO12 / 13 | RX · also pin 15 | G12_PC_RX. Port C. Same net as pin 15. |
| GPIO11 / 14 | TX · also pin 16 | G11_PC_TX. Port C. Same net as pin 16. |
| GPIO12 / 15 | RX · also pin 13 | G12_PC_RX. Port C. Same net as pin 13. |
| GPIO11 / 16 | TX · also pin 14 | G11_PC_TX. Port C. Same net as pin 14. |
| GPIO2 / 17 | SDA · also pin 19 | U12 translates the I2C bus. The touch and power management devices share it. |
| GPIO3 / 18 | SCL · also pin 20 | U12 translates the I2C bus. The touch and power management devices share it. |
| GPIO2 / 19 | Port A SDA · also pin 17 | U12 translates the I2C bus. The touch and power management devices share it. |
| GPIO3 / 20 | Port A SCL · also pin 18 | U12 translates the I2C bus. The touch and power management devices share it. |
| GPIO23 / 21 | UART RX · logic only | Logic side of the RS485 expansion interface. Do not connect RS485 A or B to this pin. |
| GPIO24 / 22 | UART TX · logic only | Logic side of the RS485 expansion interface. Do not connect RS485 A or B to this pin. |
| GPIO27 / 23 | G27 via U13 | Level translator U13. |
| GPIO28 / 24 | BOOT via U13 | Boot signal via U13. Avoid driving the line during startup. |
| NC / 25 | No connection | Open on the main-board schematic. Leave this position unused. |
| GPIO5 / 26 | Digital I/O | Use JP3 on the main board. |
| NC / 27 | No connection | Open on the main-board schematic. Leave this position unused. |
| 5V / 28 | 5V_INOUT | Rail label only. Confirm the power path and limits separately. |
| NC / 29 | No connection | Open on the main-board schematic. Leave this position unused. |
| BAT / 30 | VBAT | Rail label only. Confirm the power path and limits separately. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a237e05beba21a69f88f9478901d55822b50048fa56cfb5ddfa6e749abf9e83b.svg) · ToughC5 · main board M5-Bus · Verified 30 positions against the K162 bottom view and pin table dated December 1, 2026, the open-case photograph, and JP3 on schematic sheet 2. The drawing avoids unconfirmed ADC, DAC and UART controller labels. No electrical tests.

## ToughC5 · main board M5-Bus

**pinout image** · Verified 30 positions against the K162 bottom view and pin table dated December 1, 2026, the open-case photograph, and JP3 on schematic sheet 2. The drawing avoids unconfirmed ADC, DAC and UART controller labels. No electrical tests. · SVG

[![ToughC5 reference preview](../../../../library/thumbs/a237e05beba21a69f88f9478901d55822b50048fa56cfb5ddfa6e749abf9e83b.webp)](../../../../library/media/a237e05beba21a69f88f9478901d55822b50048fa56cfb5ddfa6e749abf9e83b.svg)

[Open original reference](../../../../library/media/a237e05beba21a69f88f9478901d55822b50048fa56cfb5ddfa6e749abf9e83b.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license covers this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a237e05beba21a69f88f9478901d55822b50048fa56cfb5ddfa6e749abf9e83b.svg) · [Source 2](https://docs.m5stack.com/en/core/ToughC5) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Bottom view of the main board. Hold the microSD edge up and the socket on the left. Pin 1 is at the upper left. Only the main-board JP3 socket is covered. The removable TOUGH EXT board carries different printed legends. Pins 13/15, 14/16, 17/19 and 18/20 are shared pairs. Pins 17–20 go through U12. Pins 23 and 24 go through U13. Pin 24 shares BOOT. Pins 21 and 22 are logic signals. Do not connect an RS485 A/B pair directly to JP3.

Image revision: K162 / JP3 main board / PCB revision unspecified

SHA-256: `a237e05beba21a69f88f9478901d55822b50048fa56cfb5ddfa6e749abf9e83b`

## ToughC5 Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![ToughC5 reference preview](../../../../library/thumbs/c01592b61b0f4bec13957c23589536b1140e42666c42379324087d0e8fa0b37b.webp)](../../../../library/media/c01592b61b0f4bec13957c23589536b1140e42666c42379324087d0e8fa0b37b.pdf)

[Open original reference](../../../../library/media/c01592b61b0f4bec13957c23589536b1140e42666c42379324087d0e8fa0b37b.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1275/K162_ToughC5_sche.pdf) · [Source 2](https://docs.m5stack.com/en/core/ToughC5)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `c01592b61b0f4bec13957c23589536b1140e42666c42379324087d0e8fa0b37b`

## ToughC5 hardware and interface overview

**board labeling image** · Visually reviewed for identity and reference scope; independent electrical and all-connector review pending · WEBP

[![ToughC5 reference preview](../../../../library/thumbs/28c1a816f19893433f87e13d91ca7a1c75aca348e7b3e3fab8537d3e3037a328.webp)](../../../../library/media/28c1a816f19893433f87e13d91ca7a1c75aca348e7b3e3fab8537d3e3037a328.webp)

[Open original reference](../../../../library/media/28c1a816f19893433f87e13d91ca7a1c75aca348e7b3e3fab8537d3e3037a328.webp)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1275/K162_ToughC5_main_pictures_01.webp) · [Source 2](https://docs.m5stack.com/en/core/ToughC5)

Labeled interface overview only; not a physical pinout. Use the existing source connector tables and schematic for assignments.

Image revision: Match revision in each original source

SHA-256: `28c1a816f19893433f87e13d91ca7a1c75aca348e7b3e3fab8537d3e3037a328`

## ToughC5 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![ToughC5 reference preview](../../../../library/thumbs/75db2cc7a83633333a9611582dbe84d867217a210824c25c94c55efb34036a86.webp)](../../../../library/media/75db2cc7a83633333a9611582dbe84d867217a210824c25c94c55efb34036a86.pdf)

[Open original reference](../../../../library/media/75db2cc7a83633333a9611582dbe84d867217a210824c25c94c55efb34036a86.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/ToughC5.pdf) · [Source 2](https://docs.m5stack.com/en/core/ToughC5)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `75db2cc7a83633333a9611582dbe84d867217a210824c25c94c55efb34036a86`

## ESP32-C5 component datasheet V1.5

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![ToughC5 reference preview](../../../../library/thumbs/e3cb7ad57b6fdf165ded30bdb75b4972c92fbe0a9159666eb553999032f1dc22.webp)](../../../../library/media/e3cb7ad57b6fdf165ded30bdb75b4972c92fbe0a9159666eb553999032f1dc22.pdf)

[Open original reference](../../../../library/media/e3cb7ad57b6fdf165ded30bdb75b4972c92fbe0a9159666eb553999032f1dc22.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · [Source 2](https://documentation.espressif.com/esp32-c5_datasheet_en.html)

Chip electrical/peripheral data only. Board supply limits and connector routing must come from the exact board documentation.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `e3cb7ad57b6fdf165ded30bdb75b4972c92fbe0a9159666eb553999032f1dc22`

## ToughC5 connector functions — manual page 8

**pin function reference** · Visually reviewed for identity and reference scope; independent electrical review pending · PNG

[![ToughC5 reference preview](../../../../library/thumbs/4d6968f8075e63b5b51d228a59395acebebf592e8dc5e4e5c13aa97c82fb3faf.webp)](../../../../library/media/4d6968f8075e63b5b51d228a59395acebebf592e8dc5e4e5c13aa97c82fb3faf.png)

[Open original reference](../../../../library/media/4d6968f8075e63b5b51d228a59395acebebf592e8dc5e4e5c13aa97c82fb3faf.png)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/ToughC5.pdf) · [Source 2](https://docs.m5stack.com/en/core/ToughC5)

Uncropped manufacturer manual page. Function table, not a physical whole-device map. Retained source labels have not been independently electrically validated. Cross-check ESP32-C5 peripheral capabilities before relying on alternative-function labels.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `4d6968f8075e63b5b51d228a59395acebebf592e8dc5e4e5c13aa97c82fb3faf`

## ToughC5 connector functions — manual page 9

**pin function reference** · Visually reviewed for identity and reference scope; independent electrical review pending · PNG

[![ToughC5 reference preview](../../../../library/thumbs/a5a703190535d57e8c541b87e19efdc2ced833c9133fa12af2a8b594f61cc6e3.webp)](../../../../library/media/a5a703190535d57e8c541b87e19efdc2ced833c9133fa12af2a8b594f61cc6e3.png)

[Open original reference](../../../../library/media/a5a703190535d57e8c541b87e19efdc2ced833c9133fa12af2a8b594f61cc6e3.png)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/ToughC5.pdf) · [Source 2](https://docs.m5stack.com/en/core/ToughC5)

Uncropped manufacturer manual page. Function table, not a physical whole-device map. Retained source labels have not been independently electrically validated. Cross-check ESP32-C5 peripheral capabilities before relying on alternative-function labels.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `a5a703190535d57e8c541b87e19efdc2ced833c9133fa12af2a8b594f61cc6e3`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
