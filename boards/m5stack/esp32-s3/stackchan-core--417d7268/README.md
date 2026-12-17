# StackChan Core

**M5Stack** · ESP32-S3

Revision: StackChan Core · C156 · PCB revision unconfirmed

Coverage: Core underside, USB-C at right and bus at left. Pin 1 is top left by the edge. G0 selects boot mode and also serves as the audio clock. G43 and G44 share UART0 with the console. G35 is LCD DC and microSD MISO. G36 and G37 share SPI. G11 and G12 serve onboard I²C. C156 only. The core marks 25, 27 and 29 NC. Fitted bases can bridge those contacts.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-stackchan-core)

Device category: **Controllers & instruments**

Manufacturer documentation recorded; confirm the exact hardware revision before use.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/StackChan_Core)

- **schematic / board**: [StackChan Core Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/490/Sch_M5_CoreS3_v1.0.pdf) · [saved document](../../../../library/media/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/StackChan_Core) · online
- **datasheet / component**: [ESP32-S3 silicon datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) · online

Core underside, USB-C at right and bus at left. Pin 1 is top left by the edge. G0 selects boot mode and also serves as the audio clock. G43 and G44 share UART0 with the console. G35 is LCD DC and microSD MISO. G36 and G37 share SPI. G11 and G12 serve onboard I²C. C156 only. The core marks 25, 27 and 29 NC. Fitted bases can bridge those contacts.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/StackChan_Core)

## BUS1

G0 selects boot mode and also serves as the audio clock. G43 and G44 share UART0 with the console. G35 is LCD DC and microSD MISO. G36 and G37 share SPI. G11 and G12 serve onboard I²C. C156 only. The core marks 25, 27 and 29 NC. Fitted bases can bridge those contacts.

Core underside, USB-C at right and bus at left. Pin 1 is top left by the edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G10 / 2 | ADC1_CH9 |  |
| GND / 3 | Ground |  |
| G8 / 4 | Port B in · ADC1_CH7 |  |
| GND / 5 | Ground |  |
| RST / 6 | Enable · AXP_PG |  |
| G37 / 7 | SPI MOSI |  |
| G5 / 8 | General I/O · ADC1_CH4 |  |
| G35 / 9 | MISO + LCD DC |  |
| G9 / 10 | Port B out · ADC1_CH8 |  |
| G36 / 11 | SPI clock |  |
| 3V3 / 12 | 3.3 V rail |  |
| G44 / 13 | UART0 RX |  |
| G43 / 14 | UART0 TX |  |
| G18 / 15 | Port C RX · ADC2_CH7 |  |
| G17 / 16 | Port C TX · ADC2_CH6 |  |
| G12 / 17 | Internal SDA |  |
| G11 / 18 | Internal SCL |  |
| G2 / 19 | Port A SDA · ADC1_CH1 |  |
| G1 / 20 | Port A SCL · ADC1_CH0 |  |
| G6 / 21 | General I/O · ADC1_CH5 |  |
| G7 / 22 | General I/O · ADC1_CH6 |  |
| G13 / 23 | I²S data out |  |
| G0 / 24 | I²S MCLK · STRAP |  |
| NC / 25 | No core connection |  |
| G14 / 26 | I²S data in |  |
| NC / 27 | No core connection |  |
| 5V / 28 | BUS_OUT · 5 V |  |
| NC / 29 | No core connection |  |
| BAT / 30 | Battery rail |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/742f1693c883e6a78c9ca8d3f556dd6b0bf4932626361fd9062c533d4376aa6b.svg) · BUS1 · contact numbers · Checked CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15 and M5Stack C156 on 2026-12-17. No electrical test.

## M5Stack StackChan Core · C156 · Core M5-Bus

**pinout image** · Checked CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15 and M5Stack C156 on 2026-12-17. No electrical test. · SVG

[![StackChan Core reference preview](../../../../library/thumbs/742f1693c883e6a78c9ca8d3f556dd6b0bf4932626361fd9062c533d4376aa6b.webp)](../../../../library/media/742f1693c883e6a78c9ca8d3f556dd6b0bf4932626361fd9062c533d4376aa6b.svg)

[Open original reference](../../../../library/media/742f1693c883e6a78c9ca8d3f556dd6b0bf4932626361fd9062c533d4376aa6b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/742f1693c883e6a78c9ca8d3f556dd6b0bf4932626361fd9062c533d4376aa6b.svg) · [Source 2](https://docs.m5stack.com/en/core/StackChan_Core) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G0 selects boot mode and also serves as the audio clock. G43 and G44 share UART0 with the console. G35 is LCD DC and microSD MISO. G36 and G37 share SPI. G11 and G12 serve onboard I²C. C156 only. The core marks 25, 27 and 29 NC. Fitted bases can bridge those contacts.

Image revision: StackChan Core · C156 · PCB revision unconfirmed

SHA-256: `742f1693c883e6a78c9ca8d3f556dd6b0bf4932626361fd9062c533d4376aa6b`

## StackChan Core Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![StackChan Core reference preview](../../../../library/thumbs/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.webp)](../../../../library/media/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.pdf)

[Open original reference](../../../../library/media/58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/490/Sch_M5_CoreS3_v1.0.pdf) · [Source 2](https://docs.m5stack.com/en/core/StackChan_Core)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `58a15454eccb11d2668e1a9a3ad85943b9a58b104c5f1ed137b790192ec27c04`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
