# CardputerZero

**M5Stack** · Raspberry Pi CM0

Revision: C154-V1 / C154 / C154-B / C155 / C155-B · schematic v0.6.1 · confirm PCB revision

Coverage: Look into the top EXT socket with the keyboard above it and microSD to the right. G26 is upper left. Read both rows left to right. Use PinMap numbers for the socket. JP3 in schematic v0.6.1 uses a different numbering scheme. Switch off before fitting or removing a Cap. The 5 V pins have opposite roles.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-cardputerzero)

Device category: **Handhelds & pocket tools**

M5Stack marks packaging and software as work in progress; features and documentation may change.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/CardputerZero)

- **hardware-guide / board**: [M5Stack hardware and signal tables](https://docs.m5stack.com/en/CardputerZero) · online
- **schematic / board**: [CardputerZero · JP3 and HAT switching · v0.6.1 sheet 7](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1243/C154-CardputerZERO_SCH_V0.6.1_20260702.pdf) · online
- **hardware-guide / board**: [CardputerZero · expansion port and power switching](https://docs.m5stack.com/en/compute/cardputerzero/usage) · online
- **hardware-guide / board**: [M5Stack C154-V1/C154/C154-B/C155/C155-B · CardputerZero · Hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/CardputerZero.pdf) · online

Look into the top EXT socket with the keyboard above it and microSD to the right. G26 is upper left. Read both rows left to right. Use PinMap numbers for the socket. JP3 in schematic v0.6.1 uses a different numbering scheme. Switch off before fitting or removing a Cap. The 5 V pins have opposite roles.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/CardputerZero)

## GPIO · EXT 14-pin socket and JP3

Use PinMap numbers for the socket. JP3 in schematic v0.6.1 uses a different numbering scheme. Switch off before fitting or removing a Cap. The 5 V pins have opposite roles.

Look into the top EXT socket with the keyboard above it and microSD to the right. G26 is upper left. Read both rows left to right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G26 / HAT_P0 / USB4 D+ / 1 | GPIO26 by default. USB data positive with HAT_SW high. Schematic JP3 contact 1. |  |
| 5VIN / 5 V input / 2 | Power into the host. Keep separate from the switched output. Schematic JP3 contact 14. |  |
| G23 / HAT_P1 / USB4 D− / 3 | GPIO23 by default. USB data negative with HAT_SW high. Schematic JP3 contact 2. |  |
| GND / Ground / 4 | Common ground reference for signals and supply. Schematic JP3 contact 13. |  |
| G22 / Digital I/O / 5 | General-purpose digital input or output. Schematic JP3 contact 3. |  |
| 5VOUT / 5 V output / 6 | Off at startup. Enable in Settings > ExtPort. Schematic JP3 contact 12. |  |
| G11 / SPI0 SCLK / 7 | Clock from the host to the SPI peripheral. Shared with the display. Schematic JP3 contact 4. |  |
| G2 / I2C1 SDA / 8 | Two-wire bus data. Shared with devices on I2C1. Schematic JP3 contact 11. |  |
| G10 / SPI0 MOSI / 9 | Serial data from the host to the SPI peripheral. Shared with the display. Schematic JP3 contact 5. |  |
| G3 / I2C1 SCL / 10 | Two-wire bus clock. Shared with devices on I2C1. Schematic JP3 contact 10. |  |
| G9 / SPI0 MISO / 11 | Serial data from the SPI peripheral to the host. Schematic JP3 contact 6. |  |
| G14 / UART TXD / 12 | Host transmits. Connect to the peripheral RX. Schematic JP3 contact 9. |  |
| G7 / SPI0 CS1 / 13 | SPI0 chip select 1. Confirm peripheral selection before use. Schematic JP3 contact 7. |  |
| G15 / UART RXD / 14 | Host receives. Connect to the peripheral TX. Schematic JP3 contact 8. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a7b7ce4e2b13c2fcb9c5f98928b96b53cac8cd9d5192cfa49606ed2847cc3589.svg) · M5Stack PinMap, photo 11, usage §9 and schematic v0.6.1 p. 7 · GPIO · EXT 14-pin socket and JP3 · Cross-checked with M5Stack PinMap, photo 11, usage §9 and schematic v0.6.1 p. 7. Confirm hardware revision. No bench test.

## HY2.0-4P

Match the four labeled conductors by color. G4 selects UART (low, default) or I2C1 (high). PYG4 controls Grove power.

Cable color key. Match conductors by color before connecting.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground | Check the port and wire color. |
| 5V / Red | 5 V rail | Check the port and wire color. |
| G14 TX / G2 SDA / Yellow | UART TX / I2C1 data | G4 low selects UART. G4 high selects I2C1. |
| G15 RX / G3 SCL / White | UART RX / I2C1 clock | G4 low selects UART. G4 high selects I2C1. |

[Source evidence](https://docs.m5stack.com/en/CardputerZero) · PinMap / HY2.0-4P · Manufacturer table checked. Confirm hardware revision.

## CardputerZero · GPIO · EXT 14-pin socket and JP3

**pinout image** · Cross-checked with M5Stack PinMap, photo 11, usage §9 and schematic v0.6.1 p. 7. Confirm hardware revision. No bench test. · SVG

[![CardputerZero reference preview](../../../../library/thumbs/a7b7ce4e2b13c2fcb9c5f98928b96b53cac8cd9d5192cfa49606ed2847cc3589.webp)](../../../../library/media/a7b7ce4e2b13c2fcb9c5f98928b96b53cac8cd9d5192cfa49606ed2847cc3589.svg)

[Open original reference](../../../../library/media/a7b7ce4e2b13c2fcb9c5f98928b96b53cac8cd9d5192cfa49606ed2847cc3589.svg)

**Credit and rights:** Original Black Wire drawing by Kal / Valleytech Solutions, CC BY 4.0. Hardware facts from M5Stack.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a7b7ce4e2b13c2fcb9c5f98928b96b53cac8cd9d5192cfa49606ed2847cc3589.svg) · [Source 2](https://docs.m5stack.com/en/CardputerZero) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Look into the top EXT socket with the keyboard above it and microSD to the right. G26 is upper left. Read both rows left to right. Use PinMap numbers for the socket. JP3 in schematic v0.6.1 uses a different numbering scheme. Switch off before fitting or removing a Cap. The 5 V pins have opposite roles.

Image revision: C154-V1 / C154 / C154-B / C155 / C155-B · schematic v0.6.1 · confirm PCB revision

SHA-256: `a7b7ce4e2b13c2fcb9c5f98928b96b53cac8cd9d5192cfa49606ed2847cc3589`

## Rear GPIO and peripheral reference label

**pinout image** · Reviewed source · WEBP

[![CardputerZero reference preview](../../../../library/thumbs/985cab63c2d6dde209a952656f3577858e60e8a1263fc4cb0910f94e9751bce6.webp)](../../../../library/media/985cab63c2d6dde209a952656f3577858e60e8a1263fc4cb0910f94e9751bce6.webp)

[Open original reference](../../../../library/media/985cab63c2d6dde209a952656f3577858e60e8a1263fc4cb0910f94e9751bce6.webp)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1243/C154-CardputerZero-main-pictures_08.png) · [Source 2](https://docs.m5stack.com/en/CardputerZero)

Official source marks this product and documentation as work in progress; not assumed interchangeable with Cardputer-Adv.

Image revision: Not identified

SHA-256: `985cab63c2d6dde209a952656f3577858e60e8a1263fc4cb0910f94e9751bce6`

## EXT14P physical connector pin labels

**pinout image** · Reviewed source · WEBP

[![CardputerZero reference preview](../../../../library/thumbs/6aee9f746bd4b25c57dcb64e4337865e848b7dfc138bc2831a2e644c9f9c2259.webp)](../../../../library/media/6aee9f746bd4b25c57dcb64e4337865e848b7dfc138bc2831a2e644c9f9c2259.webp)

[Open original reference](../../../../library/media/6aee9f746bd4b25c57dcb64e4337865e848b7dfc138bc2831a2e644c9f9c2259.webp)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1243/C154-CardputerZero-main-pictures_11.png) · [Source 2](https://docs.m5stack.com/en/CardputerZero)

Official source marks this product and documentation as work in progress; not assumed interchangeable with Cardputer-Adv.

Image revision: Not identified

SHA-256: `6aee9f746bd4b25c57dcb64e4337865e848b7dfc138bc2831a2e644c9f9c2259`

## CardputerZero · 14-pin EXT and Grove pinout

**pinout image** · Pin labels compared with the M5Stack connector table. Partial connector scope. Independent electrical verification pending. · SVG

[![CardputerZero reference preview](../../../../library/thumbs/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.webp)](../../../../library/media/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.svg)

[Open original reference](../../../../library/media/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license covers this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.svg) · [Source 2](https://docs.m5stack.com/en/CardputerZero) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Match the four labeled conductors by color. G4 selects UART (low, default) or I2C1 (high). PYG4 controls Grove power. EXT contacts follow the manufacturer connector view, pin 1 at upper left. Align the pin 1 mark before wiring.

Image revision: C154-V1/C154/C154-B/C155/C155-B · M5Stack PinMap

SHA-256: `cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54`

## Pinout

**board labeling image** · Reviewed source · PNG

[![CardputerZero reference preview](../../../../library/thumbs/b9be09c6fc5c54e8c82547426fb56dd0233f6f23168b085c547a06f29589e43e.webp)](../../../../library/media/b9be09c6fc5c54e8c82547426fb56dd0233f6f23168b085c547a06f29589e43e.png)

[Open original reference](../../../../library/media/b9be09c6fc5c54e8c82547426fb56dd0233f6f23168b085c547a06f29589e43e.png)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1243/cardputerzero_usb_sch_01.png) · [Source 2](https://docs.m5stack.com/en/CardputerZero)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `b9be09c6fc5c54e8c82547426fb56dd0233f6f23168b085c547a06f29589e43e`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
