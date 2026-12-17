# LinkIt Smart 7688

**Seeed Studio** · MT7688AN

Revision: LinkIt Smart 7688   /   PVT · PCB rev. unspecified

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. UART2 TX and RX also support PWM2 and PWM3. GPIO12 is a boot strap. Pins 27–29 are shared with the onboard flash. Leave them free. Avoid loading boot configuration signals at reset. SPIS denotes the peripheral SPI port.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-14a0e935d969a8ead0)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/LinkIt_Smart_7688/)

- **design-files / board**: [Seeed Studio · LinkIt Smart 7688 · PVT schematic, layout and edge pinouts (ZIP)](https://files.seeedstudio.com/wiki/LinkIt_Smart_7688/res/Hardware_Schematics.zip) · online

Check the connector, pin 1, PCB revision and voltage before wiring. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. UART2 TX and RX also support PWM2 and PWM3. GPIO12 is a boot strap. Pins 27–29 are shared with the onboard flash. Leave them free. Avoid loading boot configuration signals at reset. SPIS denotes the peripheral SPI port.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/LinkIt_Smart_7688/)

## J1  /  LEFT

LinkIt Smart 7688   /   PVT · PCB rev. unspecified. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. UART2 TX and RX also support PWM2 and PWM3. GPIO12 is a boot strap. Pins 27–29 are shared with the onboard flash. Leave them free. Avoid loading boot configuration signals at reset. SPIS denotes the peripheral SPI port.

Component side. Antenna at top, USB ports at bottom. Use PVT schematic contact numbers, separate from the printed I/O names.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| PORST_N / 1 | MPU reset · low |  |
| GPIO43 / 2 | EPHY LED |  |
| MDI_RP_P0 / 3 | Ethernet RX+ |  |
| MDI_RN_P0 / 4 | Ethernet RX− |  |
| MDI_TP_P0 / 5 | Ethernet TX+ |  |
| MDI_TN_P0 / 6 | Ethernet TX− |  |
| USB_DP / 7 | USB D+ |  |
| USB_DM / 8 | USB D− |  |
| GPIO20 / 9 | UART2 TX |  |
| GPIO21 / 10 | UART2 RX |  |
| GND / 11 | Ground |  |
| 3V3 / 12 | 3.3 V rail |  |
| VCC · VIN / 13 | 3.3 V input |  |
| 5V / 14 | 5V_OUT rail |  |
| GPIO2 / 15 | I²S WS |  |
| GPIO3 / 16 | I²S clock |  |
| GPIO0 / 17 | I²S data in |  |
| GPIO1 / 18 | I²S data out |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf.svg) · J1  /  LEFT · connector positions · Seeed Studio · MediaTek / Seeed · Hardware Schematics ZIP · PVT sheet 3 and 1016 pin diagram. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## J2  /  RIGHT

LinkIt Smart 7688   /   PVT · PCB rev. unspecified. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. UART2 TX and RX also support PWM2 and PWM3. GPIO12 is a boot strap. Pins 27–29 are shared with the onboard flash. Leave them free. Avoid loading boot configuration signals at reset. SPIS denotes the peripheral SPI port.

Component side. Antenna at top, USB ports at bottom. Use PVT schematic contact numbers, separate from the printed I/O names.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GPIO37 / 19 | REF_CLK |  |
| GPIO44 / 20 | Wi-Fi LED |  |
| GPIO46 / 21 | UART1 RX |  |
| GPIO45 / 22 | UART1 TX |  |
| GPIO13 / 23 | UART0 RX |  |
| GPIO12 / 24 | UART0 TX |  |
| GPIO5 / 25 | I²C SDA |  |
| GPIO4 / 26 | I²C SCL |  |
| SPI_MOSI / 27 | Flash shared |  |
| SPI_MISO / 28 | Flash shared |  |
| SPI_CLK / 29 | Flash shared |  |
| GPIO6 / 30 | SPI CS1 |  |
| GPIO18 / 31 | PWM0 |  |
| GPIO19 / 32 | PWM1 |  |
| GPIO17 / 33 | SPIS MOSI |  |
| GPIO16 / 34 | SPIS MISO |  |
| GPIO15 / 35 | SPIS clock |  |
| GPIO14 / 36 | SPIS CS |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf.svg) · J2  /  RIGHT · connector positions · Seeed Studio · MediaTek / Seeed · Hardware Schematics ZIP · PVT sheet 3 and 1016 pin diagram. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · LinkIt Smart 7688   /   PVT · PCB rev. unspecified

**pinout image** · Seeed Studio · MediaTek / Seeed · Hardware Schematics ZIP · PVT sheet 3 and 1016 pin diagram. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![LinkIt Smart 7688 reference preview](../../../../library/thumbs/3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf.webp)](../../../../library/media/3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf.svg)

[Open original reference](../../../../library/media/3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf.svg) · [Source 2](https://wiki.seeedstudio.com/LinkIt_Smart_7688/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

LinkIt Smart 7688   /   PVT · PCB rev. unspecified. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. UART2 TX and RX also support PWM2 and PWM3. GPIO12 is a boot strap. Pins 27–29 are shared with the onboard flash. Leave them free. Avoid loading boot configuration signals at reset. SPIS denotes the peripheral SPI port.

Image revision: LinkIt Smart 7688   /   PVT · PCB rev. unspecified

SHA-256: `3655f767a7ae3fdd40e0d00db0b10c7c6cc1de967a7527d85921ca3f71ddccdf`

## Hardware Overview (Back)

**source reference** · Unreviewed source · JPG

[![LinkIt Smart 7688 reference preview](../../../../library/thumbs/b7369c6ac53140285d4d43b533e195f2faf516e51c314e726cf3ac512ce1539a.webp)](../../../../library/media/b7369c6ac53140285d4d43b533e195f2faf516e51c314e726cf3ac512ce1539a.jpg)

[Open original reference](../../../../library/media/b7369c6ac53140285d4d43b533e195f2faf516e51c314e726cf3ac512ce1539a.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Hardware Overview (Back). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `b7369c6ac53140285d4d43b533e195f2faf516e51c314e726cf3ac512ce1539a`

## Hardware Overview (Front)

**source reference** · Unreviewed source · JPG

[![LinkIt Smart 7688 reference preview](../../../../library/thumbs/ded551d983ef3cb99dfc7c0bb5586887f63895da6907fc0eb039ef36a7091e66.webp)](../../../../library/media/ded551d983ef3cb99dfc7c0bb5586887f63895da6907fc0eb039ef36a7091e66.jpg)

[Open original reference](../../../../library/media/ded551d983ef3cb99dfc7c0bb5586887f63895da6907fc0eb039ef36a7091e66.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Hardware Overview (Front). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `ded551d983ef3cb99dfc7c0bb5586887f63895da6907fc0eb039ef36a7091e66`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
