# ESP32-C5-DevKitC-1-N8R8

**Espressif** · ESP32-C5

Revision: v1.2 only   /   8 MB PSRAM

Coverage: Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix. J3 pin 6 must stay unused. On N8R8, GPIO15 serves SPI PSRAM and cannot be used externally. The v1.2 header order differs from v1.1. Espressif identifies the change at PW-2025-04-0446.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp32-esp32-c5-devkitc-1-n8r8)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html)

- **schematic / board**: [DevKitC-1 v1.2 schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-C5-DevkitC-1_V1.2_20250211.pdf) · online
- **design-files / board**: [DevKitC-1 v1.2 PCB](https://dl.espressif.com/dl/schematics/PCB_ESP32-C5-DevKitC-1_V1.2_20250211.pdf) · online
- **datasheet / component**: [ESP32-C5-WROOM-1 module variants](https://www.espressif.com/sites/default/files/documentation/esp32-c5-wroom-1_wroom-1u_datasheet_en.pdf) · online
- **hardware-guide / board**: [ESP32-C5-DevKitC-1 v1.2 • J3 footnote 4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html) · online
- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online

Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix. J3 pin 6 must stay unused. On N8R8, GPIO15 serves SPI PSRAM and cannot be used externally. The v1.2 header order differs from v1.1. Espressif identifies the change at PW-2025-04-0446.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html)

## J1   /   LEFT

Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix. J3 pin 6 must stay unused. On N8R8, GPIO15 serves SPI PSRAM and cannot be used externally. The v1.2 header order differs from v1.1. Espressif identifies the change at PW-2025-04-0446.

Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | 3.3 V rail | Refer to the diagram for viewing direction. |
| RST / 2 | Reset | Refer to the diagram for viewing direction. |
| GPIO2 / 3 | Strap | Refer to the diagram for viewing direction. |
| GPIO3 / 4 | Strap | Refer to the diagram for viewing direction. |
| GPIO0 / 5 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO1 / 6 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO6 / 7 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO7 / 8 | Strap | Refer to the diagram for viewing direction. |
| GPIO8 / 9 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO9 / 10 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO10 / 11 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO26 / 12 | Strap | Refer to the diagram for viewing direction. |
| GPIO25 / 13 | Strap | Refer to the diagram for viewing direction. |
| 5V / 14 | 5 V rail | Refer to the diagram for viewing direction. |
| GND / 15 | Ground | Refer to the diagram for viewing direction. |
| NC / 16 | No connection | Refer to the diagram for viewing direction. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491.svg) · ESP32-C5-DevKitC-1-N8R8 · header map · Compared the 32 positions with Espressif’s v1.2 header tables, pin layout and PSRAM footnote. The N8R8 variant excludes external GPIO15. Diagrammatic layout. No electrical tests.

## J3   /   RIGHT

Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix. J3 pin 6 must stay unused. On N8R8, GPIO15 serves SPI PSRAM and cannot be used externally. The v1.2 header order differs from v1.1. Espressif identifies the change at PW-2025-04-0446.

Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground | Refer to the diagram for viewing direction. |
| GPIO11 / 2 | UART0 TX | Refer to the diagram for viewing direction. |
| GPIO12 / 3 | UART0 RX | Refer to the diagram for viewing direction. |
| GPIO24 / 4 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO23 / 5 | Digital I/O | Refer to the diagram for viewing direction. |
| DNU / 6 | Reserved · PSRAM | Refer to the diagram for viewing direction. |
| GPIO27 / 7 | RGB LED · strap | Refer to the diagram for viewing direction. |
| GPIO4 / 8 | Digital I/O | Refer to the diagram for viewing direction. |
| GPIO5 / 9 | Digital I/O | Refer to the diagram for viewing direction. |
| NC / 10 | No connection | Refer to the diagram for viewing direction. |
| GPIO28 / 11 | Boot · strap | Refer to the diagram for viewing direction. |
| GND / 12 | Ground | Refer to the diagram for viewing direction. |
| GPIO14 / 13 | USB D+ | Refer to the diagram for viewing direction. |
| GPIO13 / 14 | USB D− | Refer to the diagram for viewing direction. |
| GND / 15 | Ground | Refer to the diagram for viewing direction. |
| NC / 16 | No connection | Refer to the diagram for viewing direction. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491.svg) · ESP32-C5-DevKitC-1-N8R8 · header map · Compared the 32 positions with Espressif’s v1.2 header tables, pin layout and PSRAM footnote. The N8R8 variant excludes external GPIO15. Diagrammatic layout. No electrical tests.

## ESP32-C5-DevKitC-1-N8R8 · header map

**pinout image** · Compared the 32 positions with Espressif’s v1.2 header tables, pin layout and PSRAM footnote. The N8R8 variant excludes external GPIO15. Diagrammatic layout. No electrical tests. · SVG

[![ESP32-C5-DevKitC-1-N8R8 reference preview](../../../../library/thumbs/813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491.webp)](../../../../library/media/813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491.svg)

[Open original reference](../../../../library/media/813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Espressif. The license covers this drawing only.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side, antenna up. Read J1 and J3 from the top. Confirm the PCB revision separately from the memory suffix. J3 pin 6 must stay unused. On N8R8, GPIO15 serves SPI PSRAM and cannot be used externally. The v1.2 header order differs from v1.1. Espressif identifies the change at PW-2025-04-0446.

Image revision: v1.2 only   /   8 MB PSRAM

SHA-256: `813f038ab0c76cdb413fd27871740759ec9090012f058993de6490048e16a491`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
