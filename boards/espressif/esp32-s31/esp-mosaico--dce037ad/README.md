# ESP-Mosaico V1.0

**Espressif** · ESP32-S31

Revision: CoreBoard V1.0 · BaseBoard-A V1.0

Coverage: Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use shared onboard I2C. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=espressif-esp-mosaico)

Device category: **Displays & HMI**

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use shared onboard I2C. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

Architecture: **RISC-V**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

- **schematic / board**: [CoreBoard V1.0 schematic (2026-08-18)](https://dl.espressif.com/AE/SCH_SCH_ESP-Mosaico_CoreBoard_V1_0_2026-08-18.pdf) · [saved document](../../../../library/media/587853ee8493be2fc52b2cba347386febefe33fac51bb6b5a9a47f0067d6e213.pdf)
- **schematic / board**: [BaseBoard-A schematic V1.0](https://dl.espressif.com/AE/Mosaico/SCH_SCH_ESP-Mosaico_BaseBoard_A_V1_0_2026-09-20.pdf) · online
- **hardware-guide / board**: [BaseBoard-A rear silkscreen V1.0](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/_images/esp-mosaico-baseboard-back.png) · online
- **datasheet / component**: [ESP32-S31 chip datasheet](https://documentation.espressif.com/esp32-s31_datasheet_en.pdf) · online
- **hardware-guide / board**: [ESP-Mosaico user guide V1.0](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html) · online

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use shared onboard I2C. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer hardware documentation](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

## H1 · rear left

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use shared onboard I2C. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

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
| GPIO1 / Pin 14 | I2C clock · shared onboard I2C | Pin 1 at lower right on H1. |
| GPIO58 / Pin 15 | UART0 TX · GPIO58 | Pin 1 at lower right on H1. |
| GPIO0 / Pin 16 | I2C data · shared onboard I2C | Pin 1 at lower right on H1. |
| 5V_IN / Pin 17 | 5 V input | Pin 1 at lower right on H1. |
| 5V_OUT / Pin 18 | Switched 5 V output | Pin 1 at lower right on H1. |
| 3V3 / Pin 19 | Switched 3.3 V output | Pin 1 at lower right on H1. |
| GND / Pin 20 | Ground | Pin 1 at lower right on H1. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143.svg) · H1 and H2 · V1.0 rear pad map · H1 · rear left · Both 20-contact banks checked against the V1.0 rear silkscreen, slot tables and BaseBoard-A schematic. H2 pin 3 is GPIO19. The guide says ADC while the connector schematic labels it TOUCH. Neither alternate function is asserted.

## H2 · rear right

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use shared onboard I2C. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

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
| GPIO1 / Pin 14 | I2C clock · shared onboard I2C | Pin 1 at upper left on H2. |
| GPIO34 / Pin 15 | USB Serial/JTAG D+ · GPIO34 | Pin 1 at upper left on H2. |
| GPIO0 / Pin 16 | I2C data · shared onboard I2C | Pin 1 at upper left on H2. |
| 5V_IN / Pin 17 | 5 V input | Pin 1 at upper left on H2. |
| 5V_OUT / Pin 18 | Switched 5 V output | Pin 1 at upper left on H2. |
| 3V3 / Pin 19 | Switched 3.3 V output | Pin 1 at upper left on H2. |
| GND / Pin 20 | Ground | Pin 1 at upper left on H2. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143.svg) · H1 and H2 · V1.0 rear pad map · H2 · rear right · Both 20-contact banks checked against the V1.0 rear silkscreen, slot tables and BaseBoard-A schematic. H2 pin 3 is GPIO19. The guide says ADC while the connector schematic labels it TOUCH. Neither alternate function is asserted.

## H1 and H2 · V1.0 rear pad map

**pinout image** · Both 20-contact banks checked against the V1.0 rear silkscreen, slot tables and BaseBoard-A schematic. H2 pin 3 is GPIO19. The guide says ADC while the connector schematic labels it TOUCH. Neither alternate function is asserted. Connector scope only. No bench testing. · SVG

[![ESP-Mosaico V1.0 reference preview](../../../../library/thumbs/ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143.webp)](../../../../library/media/ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143.svg)

[Open original reference](../../../../library/media/ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Espressif. The license covers this drawing only.. Source/manufacturer: Espressif.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143.svg) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Rear view, BaseBoard-A text upright. H1 is on the left in this view and H2 is on the right. H1 is rotated 180° relative to H2. GPIO0 and GPIO1 use shared onboard I2C. The function on H2 pin 3 is disputed. Only its GPIO19 assignment is mapped.

Image revision: CoreBoard V1.0 · BaseBoard-A V1.0

SHA-256: `ee1444744a9dff2500cf7c40fc5b55686b242dad8d8049e55861ed36ef2ed143`

## CoreBoard front components

**board labeling image** · Reviewed source · PNG

[![ESP-Mosaico V1.0 reference preview](../../../../library/thumbs/3d71c355ebc20d7343b85609ab2a1309f9bc0500268ba7e9716f055501471389.webp)](../../../../library/media/3d71c355ebc20d7343b85609ab2a1309f9bc0500268ba7e9716f055501471389.png)

[Open original reference](../../../../library/media/3d71c355ebc20d7343b85609ab2a1309f9bc0500268ba7e9716f055501471389.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/_images/esp-mosaico-coreboard-front.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

Component-location callouts, not a complete physical GPIO map.

Image revision: CoreBoard V1.0; schematic 2026-08-18

SHA-256: `3d71c355ebc20d7343b85609ab2a1309f9bc0500268ba7e9716f055501471389`

## BaseBoard back components

**board labeling image** · Reviewed source · PNG

[![ESP-Mosaico V1.0 reference preview](../../../../library/thumbs/bcbe86c867103f076f8e53279164123562c1b0dc03c6c4e68bfa4c9f80938ede.webp)](../../../../library/media/bcbe86c867103f076f8e53279164123562c1b0dc03c6c4e68bfa4c9f80938ede.png)

[Open original reference](../../../../library/media/bcbe86c867103f076f8e53279164123562c1b0dc03c6c4e68bfa4c9f80938ede.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/_images/esp-mosaico-baseboard-back.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

Component-location callouts, not a complete physical GPIO map.

Image revision: CoreBoard V1.0; schematic 2026-08-18

SHA-256: `bcbe86c867103f076f8e53279164123562c1b0dc03c6c4e68bfa4c9f80938ede`

## H2 left expansion connector schematic

**pin function reference** · Reviewed source · PNG

[![ESP-Mosaico V1.0 reference preview](../../../../library/thumbs/52a10d7b2e3557960a63f6f31a50265059e57f934609b8e0e7d311cb9cf8eab4.webp)](../../../../library/media/52a10d7b2e3557960a63f6f31a50265059e57f934609b8e0e7d311cb9cf8eab4.png)

[Open original reference](../../../../library/media/52a10d7b2e3557960a63f6f31a50265059e57f934609b8e0e7d311cb9cf8eab4.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/_images/esp-mosaico-expansion-interface-left.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

Manufacturer connector schematic; physical viewing side must be established from the hardware guide. H2 GPIO19 analog capability differs between the source table and schematic.

Image revision: CoreBoard V1.0; schematic 2026-08-18

SHA-256: `52a10d7b2e3557960a63f6f31a50265059e57f934609b8e0e7d311cb9cf8eab4`

## H1 right expansion connector schematic

**pin function reference** · Reviewed source · PNG

[![ESP-Mosaico V1.0 reference preview](../../../../library/thumbs/bb293d46410c59e72de92d44964841fa9c185648068e6d7c0efc2770e348388c.webp)](../../../../library/media/bb293d46410c59e72de92d44964841fa9c185648068e6d7c0efc2770e348388c.png)

[Open original reference](../../../../library/media/bb293d46410c59e72de92d44964841fa9c185648068e6d7c0efc2770e348388c.png)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/_images/esp-mosaico-expansion-interface-right.png) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

Manufacturer connector schematic; physical viewing side must be established from the hardware guide. H2 GPIO19 analog capability differs between the source table and schematic.

Image revision: CoreBoard V1.0; schematic 2026-08-18

SHA-256: `bb293d46410c59e72de92d44964841fa9c185648068e6d7c0efc2770e348388c`

## CoreBoard V1.0 schematic (2026-08-18)

**original reference PDF** · Reviewed source · PDF

[Open original reference](../../../../library/media/587853ee8493be2fc52b2cba347386febefe33fac51bb6b5a9a47f0067d6e213.pdf)

**Credit and rights:** Espressif / original contributors. Asset-specific redistribution and print rights have not been established. Original artwork is not relicensed by Black Wire's editorial license.. Source/manufacturer: Espressif.

[Source 1](https://dl.espressif.com/AE/SCH_SCH_ESP-Mosaico_CoreBoard_V1_0_2026-08-18.pdf) · [Source 2](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp-mosaico/user_guide_v1.0.html)

Source reviewed for model and reference type; pin assignments are not independently electrically validated.

Image revision: CoreBoard V1.0; schematic 2026-08-18

SHA-256: `587853ee8493be2fc52b2cba347386febefe33fac51bb6b5a9a47f0067d6e213`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
