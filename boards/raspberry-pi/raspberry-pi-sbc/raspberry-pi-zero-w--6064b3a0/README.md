# Raspberry Pi Zero W

**Raspberry Pi** · Raspberry Pi SBC

Revision: Raspberry Pi Zero W · match the board revision and header markings

Coverage: J8 only. Match the microSD end and square pin 1. Swap columns when viewing the solder side. Reserve pins 27 and 28 for the HAT ID EEPROM. Use 3.3 V logic.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-zero-w)

Architecture: **ARM**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer source (recorded link)](https://www.raspberrypi.com/products/raspberry-pi-zero-w/)

- **hardware-guide / board**: [Raspberry Pi · GPIO header and orientation](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc) · online
- **hardware-guide / board**: [Raspberry Pi · standard GPIO reference](https://raw.githubusercontent.com/raspberrypi/documentation/34dfb87309abda0c73e8cbc454f999fd8eaca73f/documentation/asciidoc/computers/raspberry-pi/images/GPIO-Pinout-Diagram-2.png) · online
- **hardware-guide / board**: [Raspberry Pi · model guide](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/zero/zero-models.adoc) · online
- **schematic / board**: [Raspberry Pi · reduced schematics](https://datasheets.raspberrypi.com/rpizero/raspberry-pi-zero-w-reduced-schematics.pdf) · online
- **mechanical-drawing / board**: [Raspberry Pi Zero W · mechanical drawing · RP-008367](https://pip-assets.raspberrypi.com/categories/592-raspberry-pi-zero-w/documents/RP-008367-DS-1-raspberry-pi-zero-w-mechanical-drawing.pdf) · online
- **specifications / board**: [Raspberry Pi Zero W · BerryBase RPIZ-W · technical data p. 1](https://www.berrybase.de/en/product-datasheet/019234a3ebd870cbb16bdce1329f8757/create) · online

Connector view rotated to put pin 1 at upper left and 2 at upper right. Align both pin markers before wiring. BCM GPIO numbers. Functions are examples. Actual routing depends on configuration. Pins 27 and 28 are reserved for HAT ID.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/zero/zero-models.adoc)

## GPIO header

BCM GPIO numbers. Functions are examples. Actual routing depends on configuration. Pins 27 and 28 are reserved for HAT ID.

Connector view rotated to put pin 1 at upper left and 2 at upper right. Align both pin markers before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 1 | Power rail |  |
| 5V / 2 | Power rail |  |
| GPIO2 SDA / 3 | Configurable GPIO |  |
| 5V / 4 | Power rail |  |
| GPIO3 SCL / 5 | Configurable GPIO |  |
| GND / 6 | Ground |  |
| GPIO4 GPCLK0 / 7 | Configurable GPIO |  |
| GPIO14 TXD / 8 | Configurable GPIO |  |
| GND / 9 | Ground |  |
| GPIO15 RXD / 10 | Configurable GPIO |  |
| GPIO17 / 11 | Configurable GPIO |  |
| GPIO18 PCM_CLK / 12 | Configurable GPIO |  |
| GPIO27 / 13 | Configurable GPIO |  |
| GND / 14 | Ground |  |
| GPIO22 / 15 | Configurable GPIO |  |
| GPIO23 / 16 | Configurable GPIO |  |
| 3V3 / 17 | Power rail |  |
| GPIO24 / 18 | Configurable GPIO |  |
| GPIO10 MOSI / 19 | Configurable GPIO |  |
| GND / 20 | Ground |  |
| GPIO9 MISO / 21 | Configurable GPIO |  |
| GPIO25 / 22 | Configurable GPIO |  |
| GPIO11 SCLK / 23 | Configurable GPIO |  |
| GPIO8 CE0 / 24 | Configurable GPIO |  |
| GND / 25 | Ground |  |
| GPIO7 CE1 / 26 | Configurable GPIO |  |
| GPIO0 ID_SD / 27 | HAT ID · reserved |  |
| GPIO1 ID_SC / 28 | HAT ID · reserved |  |
| GPIO5 / 29 | Configurable GPIO |  |
| GND / 30 | Ground |  |
| GPIO6 / 31 | Configurable GPIO |  |
| GPIO12 PWM0 / 32 | Configurable GPIO |  |
| GPIO13 PWM1 / 33 | Configurable GPIO |  |
| GND / 34 | Ground |  |
| GPIO19 PCM_FS / 35 | Configurable GPIO |  |
| GPIO16 / 36 | Configurable GPIO |  |
| GPIO26 / 37 | Configurable GPIO |  |
| GPIO20 PCM_DIN / 38 | Configurable GPIO |  |
| GND / 39 | Ground |  |
| GPIO21 PCM_DOUT / 40 | Configurable GPIO |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a22121ec8acc3a9003cca5101ab4dbe2ec3c558779989e00bb1a49623e8144e9.svg) · Raspberry Pi   /   physical GPIO numbering   ·   Raspberry Pi Zero W · Raspberry Pi model documentation and official 40-pin layout checked. No electrical test.

## Raspberry Pi Zero W · J8 · 1–40

**pinout image** · Checked J8 against the model schematic, all 40 header positions against the GPIO table and eleven SPI aliases against the SPI tables. Front and mirrored solder views. No bench test. · PNG

[![Raspberry Pi Zero W reference preview](../../../../library/thumbs/5f10739385f92b3494845e063233b6272d6a6cc2025cdf73b130e6ba5073b446.webp)](../../../../library/media/5f10739385f92b3494845e063233b6272d6a6cc2025cdf73b130e6ba5073b446.png)

[Open original reference](../../../../library/media/5f10739385f92b3494845e063233b6272d6a6cc2025cdf73b130e6ba5073b446.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Raspberry Pi.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5f10739385f92b3494845e063233b6272d6a6cc2025cdf73b130e6ba5073b446.png) · [Source 2](https://pip-assets.raspberrypi.com/categories/592-raspberry-pi-zero-w/documents/RP-008368-DS-1-raspberry-pi-zero-w-reduced-schematics.pdf) · [Source 3](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc) · [Source 4](https://raw.githubusercontent.com/raspberrypi/documentation/34dfb87309abda0c73e8cbc454f999fd8eaca73f/documentation/asciidoc/computers/raspberry-pi/images/GPIO-Pinout-Diagram-2.png) · [Source 5](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/zero/zero-models.adoc) · [Source 6](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/raspberry-pi/spi-bus-on-raspberry-pi.adoc) · [Source 7](https://pip-assets.raspberrypi.com/categories/592-raspberry-pi-zero-w/documents/RP-008367-DS-1-raspberry-pi-zero-w-mechanical-drawing.pdf) · [Source 8](https://creativecommons.org/licenses/by/4.0/)

Match the microSD end and square pin 1. Swap columns when viewing the solder side. Reserve pins 27 and 28 for the HAT ID EEPROM. Use 3.3 V logic.

Image revision: J8  /  Rev 1.1  /  RP-008368-DS-1

SHA-256: `5f10739385f92b3494845e063233b6272d6a6cc2025cdf73b130e6ba5073b446`

## GPIO header · 40 positions

**pinout image** · Raspberry Pi model documentation and official 40-pin layout checked. No electrical test. · SVG

[![Raspberry Pi Zero W reference preview](../../../../library/thumbs/a22121ec8acc3a9003cca5101ab4dbe2ec3c558779989e00bb1a49623e8144e9.webp)](../../../../library/media/a22121ec8acc3a9003cca5101ab4dbe2ec3c558779989e00bb1a49623e8144e9.svg)

[Open original reference](../../../../library/media/a22121ec8acc3a9003cca5101ab4dbe2ec3c558779989e00bb1a49623e8144e9.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Raspberry Pi. Applies only to this drawing.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a22121ec8acc3a9003cca5101ab4dbe2ec3c558779989e00bb1a49623e8144e9.svg) · [Source 2](https://raw.githubusercontent.com/raspberrypi/documentation/691dd2728542b8fe9942d92e195616a04547ee27/documentation/asciidoc/computers/zero/zero-models.adoc) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Connector view rotated to put pin 1 at upper left and 2 at upper right. Align both pin markers before wiring. BCM GPIO numbers. Functions are examples. Actual routing depends on configuration. Pins 27 and 28 are reserved for HAT ID.

Image revision: Raspberry Pi Zero W · match the board revision and header markings

SHA-256: `a22121ec8acc3a9003cca5101ab4dbe2ec3c558779989e00bb1a49623e8144e9`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
