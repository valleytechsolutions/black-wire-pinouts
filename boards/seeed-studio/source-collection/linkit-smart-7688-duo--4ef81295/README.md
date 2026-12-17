# LinkIt Smart 7688 Duo

**Seeed Studio** · MT7688AN + ATmega32U4

Revision: LinkIt Smart 7688 Duo   /   PVT · PCB rev. unspecified

Coverage: Check the connector, pin 1, PCB revision and voltage before wiring. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. D0 shares MT7688 UART0 TX and must be low at boot. D1 shares UART0 RX. D14–D17 share GPIO17–GPIO14 in that order. Keep MPU boot signals free at reset. The right header is on the ATmega32U4. Check both processors before driving shared lines.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-87d29f352fbd9321b8)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://wiki.seeedstudio.com/LinkIt_Smart_7688_Duo/)

- **design-files / board**: [Seeed Studio · LinkIt Smart 7688 Duo · PVT schematic, layout and edge pinouts (ZIP)](https://files.seeedstudio.com/wiki/LinkIt_Smart_7688_Duo/res/Hardware_Schematics.zip) · online
- **datasheet / board**: [Seeed Studio · LinkIt Smart 7688 Duo · SKU 102110017 · product datasheet (PDF)](https://files.seeedstudio.com/Bazaar/product_pdf/102110017.pdf) · online

Check the connector, pin 1, PCB revision and voltage before wiring. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. D0 shares MT7688 UART0 TX and must be low at boot. D1 shares UART0 RX. D14–D17 share GPIO17–GPIO14 in that order. Keep MPU boot signals free at reset. The right header is on the ATmega32U4. Check both processors before driving shared lines.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://wiki.seeedstudio.com/LinkIt_Smart_7688_Duo/)

## J2  /  LEFT

LinkIt Smart 7688 Duo   /   PVT · PCB rev. unspecified. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. D0 shares MT7688 UART0 TX and must be low at boot. D1 shares UART0 RX. D14–D17 share GPIO17–GPIO14 in that order. Keep MPU boot signals free at reset. The right header is on the ATmega32U4. Check both processors before driving shared lines.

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
| A0 · D18 / 15 | PF0 · ADC |  |
| A1 · D19 / 16 | PF1 · ADC |  |
| A2 · D20 / 17 | PF4 · ADC |  |
| A3 · D21 / 18 | PF5 · ADC |  |
| A4 · D22 / 19 | PF6 · ADC |  |
| A5 · D23 / 20 | PF7 · ADC |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6.svg) · J2  /  LEFT · connector positions · Seeed Studio · MediaTek / Seeed · Hardware Schematics ZIP · PVT sheet 3 and 1016 pin diagram. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## J1  /  RIGHT

LinkIt Smart 7688 Duo   /   PVT · PCB rev. unspecified. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. D0 shares MT7688 UART0 TX and must be low at boot. D1 shares UART0 RX. D14–D17 share GPIO17–GPIO14 in that order. Keep MPU boot signals free at reset. The right header is on the ATmega32U4. Check both processors before driving shared lines.

Component side. Antenna at top, USB ports at bottom. Use PVT schematic contact numbers, separate from the printed I/O names.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| S0 · D14 / 21 | PB3 · MISO |  |
| S1 · D15 / 22 | PB2 · MOSI |  |
| S2 · D16 / 23 | PB1 · SCLK |  |
| S3 · D17 / 24 | PB0 · SS |  |
| D0 · PD2 / 25 | RX · boot strap |  |
| D1 · PD3 / 26 | TX · shared |  |
| D2 · PD1 / 27 | I²C SDA |  |
| D3 · PD0 / 28 | SCL · PWM |  |
| D4 · PD4 / 29 | ADC |  |
| D5 · PC6 / 30 | PWM |  |
| D6 · PD7 / 31 | ADC · PWM |  |
| D7 · PE6 / 32 | MPU GPIO0 |  |
| D8 · PB4 / 33 | ADC |  |
| D9 · PB5 / 34 | ADC · PWM |  |
| D10 · PB6 / 35 | ADC · PWM |  |
| D11 · PB7 / 36 | PWM |  |
| D12 · PD6 / 37 | ADC |  |
| D13 · PC7 / 38 | LED · PWM |  |
| MCU RESET / 39 | MPU GPIO3 |  |
| AREF / 40 | ADC reference |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6.svg) · J1  /  RIGHT · connector positions · Seeed Studio · MediaTek / Seeed · Hardware Schematics ZIP · PVT sheet 3 and 1016 pin diagram. Contact order and signals reviewed on 2026-12-17. No electrical tests.

## Pinout · LinkIt Smart 7688 Duo   /   PVT · PCB rev. unspecified

**pinout image** · Seeed Studio · MediaTek / Seeed · Hardware Schematics ZIP · PVT sheet 3 and 1016 pin diagram. Contact order and signals reviewed on 2026-12-17. No electrical tests. · SVG

[![LinkIt Smart 7688 Duo reference preview](../../../../library/thumbs/f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6.webp)](../../../../library/media/f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6.svg)

[Open original reference](../../../../library/media/f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Seeed Studio. The license applies to this drawing only.. Source/manufacturer: Seeed Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6.svg) · [Source 2](https://wiki.seeedstudio.com/LinkIt_Smart_7688_Duo/) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

LinkIt Smart 7688 Duo   /   PVT · PCB rev. unspecified. Pin 13 is VCC on the pinout and VIN on the schematic. Use regulated 3.3 V only. D0 shares MT7688 UART0 TX and must be low at boot. D1 shares UART0 RX. D14–D17 share GPIO17–GPIO14 in that order. Keep MPU boot signals free at reset. The right header is on the ATmega32U4. Check both processors before driving shared lines.

Image revision: LinkIt Smart 7688 Duo   /   PVT · PCB rev. unspecified

SHA-256: `f4577e11e73f9392176b41d9e622de2cf911bf14d000a306268594d30fc23ac6`

## Hardware Overview (Back)

**source reference** · Unreviewed source · JPG

[![LinkIt Smart 7688 Duo reference preview](../../../../library/thumbs/013190782b419eeb5a7d5df1bec74e6d72c6df0bd33ec8ed23fb5bf9b86719fc.webp)](../../../../library/media/013190782b419eeb5a7d5df1bec74e6d72c6df0bd33ec8ed23fb5bf9b86719fc.jpg)

[Open original reference](../../../../library/media/013190782b419eeb5a7d5df1bec74e6d72c6df0bd33ec8ed23fb5bf9b86719fc.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Hardware Overview (Back). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `013190782b419eeb5a7d5df1bec74e6d72c6df0bd33ec8ed23fb5bf9b86719fc`

## Hardware Overview (Front)

**source reference** · Unreviewed source · JPG

[![LinkIt Smart 7688 Duo reference preview](../../../../library/thumbs/c426e3bd8af5759d47521b109e82d42c9e643f60f36f26da1ddf0165562fd72c.webp)](../../../../library/media/c426e3bd8af5759d47521b109e82d42c9e643f60f36f26da1ddf0165562fd72c.jpg)

[Open original reference](../../../../library/media/c426e3bd8af5759d47521b109e82d42c9e643f60f36f26da1ddf0165562fd72c.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: Seeed Studio.



Original source index: Hardware Overview (Front). This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `c426e3bd8af5759d47521b109e82d42c9e643f60f36f26da1ddf0165562fd72c`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
