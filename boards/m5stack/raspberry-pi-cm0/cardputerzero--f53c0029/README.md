# CardputerZero

**M5Stack** · Raspberry Pi CM0

Revision: C154-V1/C154/C154-B/C155/C155-B · M5Stack PinMap

Coverage: Match the four labeled conductors by color. G4 selects UART (low, default) or I2C1 (high). PYG4 controls Grove power. EXT contacts follow the manufacturer connector view, pin 1 at upper left. Align the pin 1 mark before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-gpio-device-cardputerzero)

Device category: **Handhelds & pocket tools**

M5Stack marks packaging and software as work in progress; features and documentation may change.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer source (recorded link)](https://docs.m5stack.com/en/CardputerZero)

- **hardware-guide / board**: [M5Stack hardware and signal tables](https://docs.m5stack.com/en/CardputerZero) · online

Match the four labeled conductors by color. G4 selects UART (low, default) or I2C1 (high). PYG4 controls Grove power. EXT contacts follow the manufacturer connector view, pin 1 at upper left. Align the pin 1 mark before wiring.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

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

## EXT 2.54-14P · host side

Numbered connector view. Match the pin 1 marker.

Pin 1 at top left. Odd contacts on the left, even contacts on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| HAT_P0 / 1 | G26 / USB4 D+ | PYG1 low selects GPIO. High selects USB4. |
| 5VIN / 2 | 5 V input | Confirm mode and shared signals on the connected hardware. |
| HAT_P1 / 3 | G23 / USB4 D− | PYG1 low selects GPIO. High selects USB4. |
| GND / 4 | Ground | Confirm mode and shared signals on the connected hardware. |
| G22 / 5 | GPIO 22 | Confirm mode and shared signals on the connected hardware. |
| 5VOUT / 6 | 5 V output | Confirm mode and shared signals on the connected hardware. |
| G11 / 7 | SPI0 CLK | Confirm mode and shared signals on the connected hardware. |
| G2 / 8 | I2C1 SDA | Confirm mode and shared signals on the connected hardware. |
| G10 / 9 | SPI0 MOSI | Confirm mode and shared signals on the connected hardware. |
| G3 / 10 | I2C1 SCL | Confirm mode and shared signals on the connected hardware. |
| G9 / 11 | SPI0 MISO | Confirm mode and shared signals on the connected hardware. |
| G14 / 12 | UART TXD | Confirm mode and shared signals on the connected hardware. |
| G7 / 13 | SPI0 CS1 | Confirm mode and shared signals on the connected hardware. |
| G15 / 14 | UART RXD | Confirm mode and shared signals on the connected hardware. |

[Source evidence](https://docs.m5stack.com/en/CardputerZero) · PinMap / EXT 2.54-14P · Manufacturer table checked. Confirm hardware revision.

## CardputerZero · 14-pin EXT and Grove pinout

**pinout image** · Pin labels compared with the M5Stack connector table. Partial connector scope. Independent electrical verification pending. · SVG

[![CardputerZero reference preview](../../../../library/thumbs/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.webp)](../../../../library/media/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.svg)

[Open original reference](../../../../library/media/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license covers this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54.svg) · [Source 2](https://docs.m5stack.com/en/CardputerZero) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Match the four labeled conductors by color. G4 selects UART (low, default) or I2C1 (high). PYG4 controls Grove power. EXT contacts follow the manufacturer connector view, pin 1 at upper left. Align the pin 1 mark before wiring.

Image revision: C154-V1/C154/C154-B/C155/C155-B · M5Stack PinMap

SHA-256: `cf05e655ef10d60abcf7af1e88caa433eee12147cbf7de2779f54ab1be15ea54`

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
