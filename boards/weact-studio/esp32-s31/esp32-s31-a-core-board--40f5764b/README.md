# ESP32-S31-A Core Board

**WeAct Studio** · ESP32-S31

Revision: ESP32S31-A PCB V1.0; board datasheet Rev. 1.0

Coverage: Component side with both USB-C ports down. Read the 56 contacts in pairs. H1 is at left, H3 above H2 at right. The gold squares mark contact 1. GPIO61 is BOOT. Check IO42 and IO43 for onboard use.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32-s31-a-v1-0)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32S31-A/tree/0431c3e4568dec4fb3b4eac16848ffae2c2f4842)

- **connector-reference / connector**: [ESP32-S31-A V1.0 physical header map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Doc/images/board.png) · online

Component side with both USB-C ports at the bottom. V1.0 silkscreen identifies the 2×10 GPIO header H1, 2×15 expansion and power header H2, and 2×3 UART/download header H3. The board datasheet pairs this view with the connector tables in section 4.

WeAct Studio original board drawing. Links to the manufacturer copy. Redistribution and print rights are unconfirmed.

SHA-256 of manufacturer original: `f16af126911e672c4ee205d67930c528e13bba62d27315e367b4e24902d9af0f`

- **datasheet / board**: [ESP32-S31-A core board hardware datasheet Rev. 1.0](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Doc/ESP32S31-A%20Core%20Board%20Datasheet.pdf) · online
- **schematic / board**: [ESP32-S31-A schematic V1.0](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Hardware/SCH_ESP32S31-A.pdf) · online
- **datasheet / component**: [Espressif ESP32-S31-WROOM-3 module datasheet · pre-release v0.7](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Doc/Datasheets/en/ESP32-S31-WROOM-3%20Datasheet%20v0.7%20EN.pdf) · online
- **datasheet / component**: [ESP32-S31 silicon datasheet · preliminary](https://documentation.espressif.com/esp32-s31_datasheet_en.pdf) · online

Component side with both USB-C ports down. Read the 56 contacts in pairs. H1 is at left, H3 above H2 at right. The gold squares mark contact 1. GPIO61 is BOOT. Check IO42 and IO43 for onboard use.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/WeActStudio/WeActStudio.ESP32S31-A/tree/0431c3e4568dec4fb3b4eac16848ffae2c2f4842)

## H1 · GPIO

Left edge. GPIO numbers follow the printed labels. Selected module functions are alternatives.

Component side with both USB-C ports at the bottom. Odd contacts on the left, even on the right, counted in pairs from the top.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO3 / 1 | GPIO3 · LP_SPI_CS | Left column, row 1 from top. |
| IO2 / 2 | GPIO2 · LP_SPI_CK | Right column, row 1 from top. |
| IO1 / 3 | GPIO1 · XTAL_32K_P | Left column, row 2 from top. |
| IO0 / 4 | GPIO0 · XTAL_32K_N | Right column, row 2 from top. |
| IO5 / 5 | GPIO5 · LP_SPI_Q | Left column, row 3 from top. |
| IO4 / 6 | GPIO4 · LP_SPI_D | Right column, row 3 from top. |
| IO7 / 7 | GPIO7 · TOUCH_CH1 · LP_I2C_SDA | Left column, row 4 from top. |
| IO6 / 8 | GPIO6 · TOUCH_CH0 · LP_I2C_SCL | Right column, row 4 from top. |
| IO9 / 9 | GPIO9 · TOUCH_CH3 | Left column, row 5 from top. |
| IO8 / 10 | GPIO8 · TOUCH_CH2 | Right column, row 5 from top. |
| IO11 / 11 | GPIO11 · TOUCH_CH5 | Left column, row 6 from top. |
| IO10 / 12 | GPIO10 · TOUCH_CH4 | Right column, row 6 from top. |
| IO13 / 13 | GPIO13 · TOUCH_CH7 | Left column, row 7 from top. |
| IO12 / 14 | GPIO12 · TOUCH_CH6 | Right column, row 7 from top. |
| IO15 / 15 | GPIO15 · TOUCH_CH9 | Left column, row 8 from top. |
| IO14 / 16 | GPIO14 · TOUCH_CH8 | Right column, row 8 from top. |
| IO17 / 17 | GPIO17 · TOUCH_CH11 | Left column, row 9 from top. |
| IO16 / 18 | GPIO16 · TOUCH_CH10 | Right column, row 9 from top. |
| IO19 / 19 | GPIO19 · TOUCH_CH13 | Left column, row 10 from top. |
| IO18 / 20 | GPIO18 · TOUCH_CH12 | Right column, row 10 from top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Doc/ESP32S31-A%20Core%20Board%20Datasheet.pdf) · Section 4 · Table 4-1 · H1 pin definition · Matched to manufacturer table, drawing and schematic. Verify PCB revision.

## H2 · GPIO and power

Lower right. Check the shared RGB and KEY signals. ADC labels are module functions.

Component side with both USB-C ports at the bottom. Odd contacts on the left, even on the right, counted in pairs from the top.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| IO57 / 1 | GPIO57 · ADC2_CH3_P | Left column, row 1 from top. |
| IO56 / 2 | GPIO56 · ADC2_CH3_N | Right column, row 1 from top. |
| IO55 / 3 | GPIO55 · ADC2_CH2_P | Left column, row 2 from top. |
| IO54 / 4 | GPIO54 · ADC2_CH2_N | Right column, row 2 from top. |
| IO53 / 5 | GPIO53 · ADC2_CH1_P | Left column, row 3 from top. |
| IO52 / 6 | GPIO52 · ADC2_CH1_N | Right column, row 3 from top. |
| IO51 / 7 | GPIO51 · ADC2_CH0_P | Left column, row 4 from top. |
| IO50 / 8 | GPIO50 · ADC2_CH0_N | Right column, row 4 from top. |
| IO49 / 9 | GPIO49 · ADC1_CH3_P | Left column, row 5 from top. |
| IO48 / 10 | GPIO48 · ADC1_CH3_N | Right column, row 5 from top. |
| IO47 / 11 | GPIO47 · ADC1_CH2_P | Left column, row 6 from top. |
| IO46 / 12 | GPIO46 · ADC1_CH2_N | Right column, row 6 from top. |
| IO45 / 13 | GPIO45 · ADC1_CH1_P | Left column, row 7 from top. |
| IO44 / 14 | GPIO44 · ADC1_CH1_N | Right column, row 7 from top. |
| IO43 / 15 | GPIO43 · ADC1_CH0_P | Left column, row 8 from top. Shared with KEY button. |
| IO42 / 16 | GPIO42 · ADC1_CH0_N | Right column, row 8 from top. Shared with RGB driver. |
| IO40 / 17 | GPIO40 · SD2_CCMD | Left column, row 9 from top. |
| IO39 / 18 | GPIO39 · SD2_CCLK | Right column, row 9 from top. |
| IO38 / 19 | GPIO38 · SD2_CDATA3 | Left column, row 10 from top. |
| IO37 / 20 | GPIO37 · SD2_CDATA2 | Right column, row 10 from top. |
| IO36 / 21 | GPIO36 · SD2_CDATA1 | Left column, row 11 from top. |
| IO35 / 22 | GPIO35 · SD2_CDATA0 | Right column, row 11 from top. |
| 3V3 / 23 | 3.3 V rail | Left column, row 12 from top. Output rail. |
| GND / 24 | Ground | Right column, row 12 from top. |
| 3V3 / 25 | 3.3 V rail | Left column, row 13 from top. Output rail. |
| GND / 26 | Ground | Right column, row 13 from top. |
| 5V / 27 | 5 V rail | Left column, row 14 from top. |
| GND / 28 | Ground | Right column, row 14 from top. |
| 5V / 29 | 5 V rail | Left column, row 15 from top. |
| GND / 30 | Ground | Right column, row 15 from top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Doc/ESP32S31-A%20Core%20Board%20Datasheet.pdf) · Section 4 · Table 4-2 · H2 pin definition · Matched to manufacturer table, drawing and schematic. Verify PCB revision.

## H3 · UART0 and BOOT

Upper right. RX and TX refer to the module.

Component side with both USB-C ports at the bottom. Odd contacts on the left, even on the right, counted in pairs from the top.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 5V / 1 | 5 V rail | Left column, row 1 from top. |
| GND / 2 | Ground | Right column, row 1 from top. |
| EN / 3 | Reset, active low | Left column, row 2 from top. |
| IO61 / 4 | GPIO61 · BOOT | Right column, row 2 from top. BOOT button. |
| RX0 / 5 | UART0 receive · GPIO59 | Left column, row 3 from top. |
| TX0 / 6 | UART0 transmit · GPIO58 | Right column, row 3 from top. |

[Source evidence](https://raw.githubusercontent.com/WeActStudio/WeActStudio.ESP32S31-A/0431c3e4568dec4fb3b4eac16848ffae2c2f4842/Doc/ESP32S31-A%20Core%20Board%20Datasheet.pdf) · Section 4 · Table 4-3 · H3 pin definition · Matched to manufacturer table, drawing and schematic. Verify PCB revision.

## ESP32-S31-A V1.0 · H1, H2 and H3 pinout

**pinout image** · 56 header positions checked against the V1.0 drawing, Rev. 1.0 tables 4-1 to 4-4 and the schematic. Selected alternatives use the module datasheet v0.7. Electrical behavior has not been tested. · SVG

[![ESP32-S31-A Core Board reference preview](../../../../library/thumbs/00924dc9265f801764d627e6338120c1dfb53f0435b76bab646e7604aba90ca8.webp)](../../../../library/media/00924dc9265f801764d627e6338120c1dfb53f0435b76bab646e7604aba90ca8.svg)

[Open original reference](../../../../library/media/00924dc9265f801764d627e6338120c1dfb53f0435b76bab646e7604aba90ca8.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from WeAct Studio. The license covers this drawing only.. Source/manufacturer: WeAct Studio.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/00924dc9265f801764d627e6338120c1dfb53f0435b76bab646e7604aba90ca8.svg) · [Source 2](https://github.com/WeActStudio/WeActStudio.ESP32S31-A/tree/0431c3e4568dec4fb3b4eac16848ffae2c2f4842) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side with both USB-C ports down. Read the 56 contacts in pairs. H1 is at left, H3 above H2 at right. The gold squares mark contact 1. GPIO61 is BOOT. Check IO42 and IO43 for onboard use.

Image revision: ESP32S31-A PCB V1.0; board datasheet Rev. 1.0

SHA-256: `00924dc9265f801764d627e6338120c1dfb53f0435b76bab646e7604aba90ca8`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
