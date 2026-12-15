# Thing Plus ESP32-C5

**SparkFun** · ESP32-C5

Revision: Schematic v10   /   2026-01-22

Coverage: Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic. DO is the optional LED output pad. JP11 is open by default. Pads 3 and 13 are unconnected. SD and I2C signals are shared with onboard hardware. Check jumper settings before using optional functions.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=sparkfun-esp32-thing-plus-esp32-c5)

Architecture: **RISC-V**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://www.sparkfun.com/sparkfun-thing-plus-esp32-c5.html)

- **hardware-guide / board**: [Thing Plus hardware overview](https://docs.sparkfun.com/SparkFun_Thing_Plus_ESP32-C5/hardware/hardware_overview) · online
- **schematic / board**: [SparkFun_Thing_Plus_ESP32_C5 schematic](https://raw.githubusercontent.com/sparkfun/SparkFun_Thing_Plus_ESP32-C5/54d6828b4ddf66997be65d3cfeeec9deda37174d/docs/static/ref/SparkFun_Thing_Plus_ESP32_C5.pdf) · online
- **design-files / board**: [SparkFun_Thing_Plus_ESP32_C5 PCB layout](https://raw.githubusercontent.com/sparkfun/SparkFun_Thing_Plus_ESP32-C5/54d6828b4ddf66997be65d3cfeeec9deda37174d/Hardware/SparkFun_Thing_Plus_ESP32_C5.kicad_pcb) · online
- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online

Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic. DO is the optional LED output pad. JP11 is open by default. Pads 3 and 13 are unconnected. SD and I2C signals are shared with onboard hardware. Check jumper settings before using optional functions.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Specifications & hardware guide](https://docs.sparkfun.com/SparkFun_Thing_Plus_ESP32-C5/hardware/hardware_overview)
- [Manufacturer model documentation](https://www.sparkfun.com/sparkfun-thing-plus-esp32-c5.html)

## U3   /   LEFT

Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic. DO is the optional LED output pad. JP11 is open by default. Pads 3 and 13 are unconnected. SD and I2C signals are shared with onboard hardware. Check jumper settings before using optional functions.

Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO23 / 1 | SDA | Refer to the diagram for viewing direction. |
| GPIO24 / 2 | SCL | Refer to the diagram for viewing direction. |
| NC / 3 | No connection | Refer to the diagram for viewing direction. |
| GPIO28 / 4 | Boot | Refer to the diagram for viewing direction. |
| GPIO27 / 5 | RGB LED | Refer to the diagram for viewing direction. |
| GPIO26 / 6 | LP | Refer to the diagram for viewing direction. |
| GPIO25 / 7 | SD CS | Refer to the diagram for viewing direction. |
| GPIO7 / 8 | SD DET · JP10 | Refer to the diagram for viewing direction. |
| GPIO0 / 9 | ALRT · JP9 | Refer to the diagram for viewing direction. |
| VU / 10 | USB rail | Refer to the diagram for viewing direction. |
| EN / 11 | Regulator enable | Refer to the diagram for viewing direction. |
| VB / 12 | Battery rail | Refer to the diagram for viewing direction. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7.svg) · Thing Plus ESP32-C5 · header map · All 28 edge positions agree with U3 pad coordinates and nets, the v10 schematic and board photos. GPIO numbers follow U1 nets, not generic U3 symbols. Diagrammatic layout. No electrical tests.

## U3   /   RIGHT

Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic. DO is the optional LED output pad. JP11 is open by default. Pads 3 and 13 are unconnected. SD and I2C signals are shared with onboard hardware. Check jumper settings before using optional functions.

Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| NC / 13 | No connection | Refer to the diagram for viewing direction. |
| GPIO11 / 14 | TX | Refer to the diagram for viewing direction. |
| GPIO12 / 15 | RX | Refer to the diagram for viewing direction. |
| GPIO9 / 16 | POCI · MISO | Refer to the diagram for viewing direction. |
| GPIO8 / 17 | PICO · MOSI | Refer to the diagram for viewing direction. |
| GPIO10 / 18 | SCK | Refer to the diagram for viewing direction. |
| GPIO6 / 19 | A5 · ST via JP13 | Refer to the diagram for viewing direction. |
| GPIO5 / 20 | A4 | Refer to the diagram for viewing direction. |
| GPIO4 / 21 | A3 | Refer to the diagram for viewing direction. |
| GPIO3 / 22 | A2 | Refer to the diagram for viewing direction. |
| GPIO2 / 23 | A1 | Refer to the diagram for viewing direction. |
| GPIO1 / 24 | A0 | Refer to the diagram for viewing direction. |
| GND / 25 | Ground | Refer to the diagram for viewing direction. |
| DO / 26 | JP11 · open | Refer to the diagram for viewing direction. |
| 3V3 / 27 | 3.3 V rail | Refer to the diagram for viewing direction. |
| RST / 28 | Reset | Refer to the diagram for viewing direction. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7.svg) · Thing Plus ESP32-C5 · header map · All 28 edge positions agree with U3 pad coordinates and nets, the v10 schematic and board photos. GPIO numbers follow U1 nets, not generic U3 symbols. Diagrammatic layout. No electrical tests.

## Thing Plus ESP32-C5 · header map

**pinout image** · All 28 edge positions agree with U3 pad coordinates and nets, the v10 schematic and board photos. GPIO numbers follow U1 nets, not generic U3 symbols. Diagrammatic layout. No electrical tests. · SVG

[![Thing Plus ESP32-C5 reference preview](../../../../library/thumbs/b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7.webp)](../../../../library/media/b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7.svg)

[Open original reference](../../../../library/media/b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from SparkFun. The license covers this drawing only.. Source/manufacturer: SparkFun.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7.svg) · [Source 2](https://www.sparkfun.com/sparkfun-thing-plus-esp32-c5.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side, antenna up and USB-C down. Numbers follow U3 in the SparkFun schematic. DO is the optional LED output pad. JP11 is open by default. Pads 3 and 13 are unconnected. SD and I2C signals are shared with onboard hardware. Check jumper settings before using optional functions.

Image revision: Schematic v10   /   2026-01-22

SHA-256: `b8f63a697c32150ecb7bd3b5aa27f21be276a80198e403b17257b7a7ee7a0ed7`

## Manufacturer C5 board schematic (PDF)

**original reference PDF** · Reviewed source · PDF

[Open original reference](../../../../library/media/dff54436ac4e2467f8970f83f854d6f46d22d27fde028ac93fc1c4acc6b23c41.pdf)

**Credit and rights:** SparkFun / original diagram contributors. Rights not established for this asset; attribution retained. Original artwork is not covered by Black Wire's editorial license.. Source/manufacturer: SparkFun.

[Source 1](https://raw.githubusercontent.com/sparkfun/SparkFun_Thing_Plus_ESP32-C5/54d6828b4ddf66997be65d3cfeeec9deda37174d/docs/static/ref/SparkFun_Thing_Plus_ESP32_C5.pdf) · [Source 2](https://docs.sparkfun.com/SparkFun_Thing_Plus_ESP32-C5/hardware/hardware_overview) · [Source 3](https://github.com/sparkfun/SparkFun_Thing_Plus_ESP32-C5/tree/54d6828b4ddf66997be65d3cfeeec9deda37174d)

Original publisher reference. Exact board/revision and electrical limits still require confirmation. Supporting schematic, not a physical board pinout image. The C5 hardware-overview page contains an ESP32-C6 wording mismatch; use the matching C5 schematic and confirm the PCB revision. Supporting schematic, not a physical board pinout image. The C5 hardware-overview page contains an ESP32-C6 wording mismatch; use the matching C5 schematic and confirm the PCB revision.

Image revision: Not identified

SHA-256: `dff54436ac4e2467f8970f83f854d6f46d22d27fde028ac93fc1c4acc6b23c41`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
