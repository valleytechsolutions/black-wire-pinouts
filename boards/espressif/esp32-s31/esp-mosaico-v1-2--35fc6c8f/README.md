# ESP-Mosaico V1.2

**Espressif** · ESP32-S31

Revision: CoreBoard V1.2 · BaseBoard-A V1.2

Coverage: Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use external I2C1. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp-mosaico-v1-2)

Device category: **Displays & HMI**

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use external I2C1. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide.html)

- **schematic / board**: [BaseBoard-A schematic V1.2](https://dl.espressif.com/AE/Mosaico/SCH_SCH_ESP-Mosaico_BaseBoard_A_V1_2_1_2026-09-24.pdf) · online
- **schematic / board**: [CoreBoard schematic V1.2](https://dl.espressif.com/AE/Mosaico/SCH_SCH_ESP-Mosaico_CoreBoard_V1_2_1_2026-09-24.pdf) · online
- **hardware-guide / board**: [BaseBoard-A rear silkscreen V1.2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/_images/esp-mosaico-v1.2-baseboard-back.png) · online
- **datasheet / component**: [ESP32-S31 chip datasheet](https://documentation.espressif.com/esp32-s31_datasheet_en.pdf) · online
- **hardware-guide / board**: [ESP-Mosaico V1.2 user guide V1.2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide.html) · online

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use external I2C1. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide.html)

## H1 · rear left

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use external I2C1. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO49 / Pin 1 | GPIO shared with audio codec | Pin 1 at lower right on H1. |
| GPIO46 / Pin 2 | GPIO | Pin 1 at lower right on H1. |
| GPIO52 / Pin 3 | GPIO shared with audio codec | Pin 1 at lower right on H1. |
| GPIO47 / Pin 4 | GPIO | Pin 1 at lower right on H1. |
| GPIO54 / Pin 5 | GPIO shared with audio codec | Pin 1 at lower right on H1. |
| GPIO11 / Pin 6 | GPIO | Pin 1 at lower right on H1. |
| GPIO37 / Pin 7 | GPIO shared with audio codec | Pin 1 at lower right on H1. |
| GPIO10 / Pin 8 | GPIO | Pin 1 at lower right on H1. |
| GPIO40 / Pin 9 | GPIO shared with audio codec | Pin 1 at lower right on H1. |
| GPIO39 / Pin 10 | Module EEPROM address select | Pin 1 at lower right on H1. |
| GPIO38 / Pin 11 | GPIO | Pin 1 at lower right on H1. |
| GPIO5 / Pin 12 | GPIO | Pin 1 at lower right on H1. |
| GPIO59 / Pin 13 | UART0 RX · GPIO59 | Pin 1 at lower right on H1. |
| GPIO1 / Pin 14 | I2C clock · external I2C1 | Pin 1 at lower right on H1. |
| GPIO58 / Pin 15 | UART0 TX · GPIO58 | Pin 1 at lower right on H1. |
| GPIO0 / Pin 16 | I2C data · external I2C1 | Pin 1 at lower right on H1. |
| 5V_IN / Pin 17 | 5 V input | Pin 1 at lower right on H1. |
| 5V_OUT / Pin 18 | Switched 5 V output | Pin 1 at lower right on H1. |
| 3V3 / Pin 19 | Switched 3.3 V output | Pin 1 at lower right on H1. |
| GND / Pin 20 | Ground | Pin 1 at lower right on H1. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f.svg) · H1 and H2 · V1.2 rear pad map · H1 · rear left · Both 20-contact banks checked against the V1.2 rear silkscreen, slot tables and BaseBoard-A schematic. H2 pin 3 is GPIO19. The guide says ADC while the connector schematic labels it TOUCH. Neither alternate function is asserted.

## H2 · rear right

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use external I2C1. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO55 / Pin 1 | GPIO | Pin 1 at upper left on H2. |
| GPIO53 / Pin 2 | GPIO | Pin 1 at upper left on H2. |
| GPIO19 / Pin 3 | GPIO19 only · alternate function disputed | Pin 1 at upper left on H2. |
| GPIO48 / Pin 4 | GPIO | Pin 1 at upper left on H2. |
| GPIO18 / Pin 5 | GPIO | Pin 1 at upper left on H2. |
| GPIO13 / Pin 6 | GPIO | Pin 1 at upper left on H2. |
| GPIO17 / Pin 7 | GPIO | Pin 1 at upper left on H2. |
| GPIO12 / Pin 8 | GPIO | Pin 1 at upper left on H2. |
| GPIO16 / Pin 9 | GPIO | Pin 1 at upper left on H2. |
| GPIO14 / Pin 10 | Module EEPROM address select | Pin 1 at upper left on H2. |
| GPIO15 / Pin 11 | GPIO | Pin 1 at upper left on H2. |
| GPIO4 / Pin 12 | GPIO | Pin 1 at upper left on H2. |
| GPIO33 / Pin 13 | USB Serial/JTAG D− · GPIO33 | Pin 1 at upper left on H2. |
| GPIO1 / Pin 14 | I2C clock · external I2C1 | Pin 1 at upper left on H2. |
| GPIO34 / Pin 15 | USB Serial/JTAG D+ · GPIO34 | Pin 1 at upper left on H2. |
| GPIO0 / Pin 16 | I2C data · external I2C1 | Pin 1 at upper left on H2. |
| 5V_IN / Pin 17 | 5 V input | Pin 1 at upper left on H2. |
| 5V_OUT / Pin 18 | Switched 5 V output | Pin 1 at upper left on H2. |
| 3V3 / Pin 19 | Switched 3.3 V output | Pin 1 at upper left on H2. |
| GND / Pin 20 | Ground | Pin 1 at upper left on H2. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f.svg) · H1 and H2 · V1.2 rear pad map · H2 · rear right · Both 20-contact banks checked against the V1.2 rear silkscreen, slot tables and BaseBoard-A schematic. H2 pin 3 is GPIO19. The guide says ADC while the connector schematic labels it TOUCH. Neither alternate function is asserted.

## H1 and H2 · V1.2 rear pad map

**pinout image** · Both 20-contact banks checked against the V1.2 rear silkscreen, slot tables and BaseBoard-A schematic. H2 pin 3 is GPIO19. The guide says ADC while the connector schematic labels it TOUCH. Neither alternate function is asserted. Connector scope only. No bench testing. · SVG

[![ESP-Mosaico V1.2 reference preview](../../../../library/thumbs/a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f.webp)](../../../../library/media/a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f.svg)

[Open original reference](../../../../library/media/a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Espressif. The license covers this drawing only.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use external I2C1. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

Image revision: CoreBoard V1.2 · BaseBoard-A V1.2

SHA-256: `a4a8f58366b3cf345469f5ca89db770d7885539a769cbcbbfd6923bcba78980f`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
