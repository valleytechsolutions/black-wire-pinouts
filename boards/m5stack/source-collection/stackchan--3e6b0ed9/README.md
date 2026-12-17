# StackChan

**M5Stack** · Source collection

Revision: StackChan · K151/K151-R · PCB revision unconfirmed

Coverage: Core underside, USB-C at right and bus at left. Pin 1 is top left by the edge. Core on body. G0 is a strap. SPI serves LCD and SD. G12 and G11 share the internal I²C bus. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-4cc4250cd910efda18)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/StackChan)

- **hardware-guide / board**: [M5Stack K151/K151-R · manual p. 15 · HY2.0-4P cable assignments](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/StackChan.pdf) · online
- **hardware-guide / board**: [M5Stack K151/K151-R · StackChan](https://docs.m5stack.com/en/StackChan) · online
- **schematic / board**: [M5Stack K151/K151-R · CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15, body Power BUS1 and StackChan PinMap](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/490/Sch_M5_CoreS3_v1.0.pdf) · online

Core underside, USB-C at right and bus at left. Pin 1 is top left by the edge. Core on body. G0 is a strap. SPI serves LCD and SD. G12 and G11 share the internal I²C bus. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/StackChan)

## BUS1

Core on body. G0 is a strap. SPI serves LCD and SD. G12 and G11 share the internal I²C bus. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

Core underside, USB-C at right and bus at left. Pin 1 is top left by the edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G10 / 2 | IR receive |  |
| GND / 3 | Ground |  |
| G8 / 4 | Port B in · ADC1_CH7 |  |
| GND / 5 | Ground |  |
| RST / 6 | Enable · AXP_PG |  |
| G37 / 7 | SPI MOSI |  |
| G5 / 8 | IR send · ADC1_CH4 |  |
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
| G6 / 21 | Servo TX · ADC1_CH5 |  |
| G7 / 22 | Servo RX · ADC1_CH6 |  |
| G13 / 23 | I²S data out |  |
| G0 / 24 | I²S MCLK · STRAP |  |
| HPWR / 25 | Body tie · reserve |  |
| G14 / 26 | I²S data in |  |
| HPWR / 27 | Body tie · reserve |  |
| HOLD / 28 | 5 V path · verify |  |
| HPWR / 29 | Body tie · reserve |  |
| HOLD / 30 | BAT path · verify |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/115f7006a7ae5f625b848c00bbbb6f8f72d77af136abfb35841a04a5fc441a2b.svg) · BUS1 · contact numbers · Checked CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15, body Power BUS1 and StackChan PinMap and M5Stack K151/K151-R on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. StackChan robot body with CoreS3. The separate remote controller is outside this map.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K151/K151-R manual p. 15 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. StackChan robot body with CoreS3. The separate remote controller is outside this map.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G9 / Yellow | GPIO 9 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G8 / White | GPIO 8 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K151/K151-R manual p. 15 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. StackChan robot body with CoreS3. The separate remote controller is outside this map.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G17 / Yellow | GPIO 17 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G18 / White | GPIO 18 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack K151/K151-R manual p. 15 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack StackChan · K151/K151-R · Core M5-Bus

**pinout image** · Checked CoreS3 U5 and BUS1, C156 underside label, CoreS3 manual p.15, body Power BUS1 and StackChan PinMap and M5Stack K151/K151-R on 2026-12-17. No electrical test. · SVG

[![StackChan reference preview](../../../../library/thumbs/115f7006a7ae5f625b848c00bbbb6f8f72d77af136abfb35841a04a5fc441a2b.webp)](../../../../library/media/115f7006a7ae5f625b848c00bbbb6f8f72d77af136abfb35841a04a5fc441a2b.svg)

[Open original reference](../../../../library/media/115f7006a7ae5f625b848c00bbbb6f8f72d77af136abfb35841a04a5fc441a2b.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/115f7006a7ae5f625b848c00bbbb6f8f72d77af136abfb35841a04a5fc441a2b.svg) · [Source 2](https://docs.m5stack.com/en/StackChan) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Core on body. G0 is a strap. SPI serves LCD and SD. G12 and G11 share the internal I²C bus. The body ties 25, 27 and 29 together. Reserve all three. The core leaves them unused. Do not feed 28 or 30. The body schematic marks both with crosses alongside BUS_5V and BAT+ labels.

Image revision: StackChan · K151/K151-R · PCB revision unconfirmed

SHA-256: `115f7006a7ae5f625b848c00bbbb6f8f72d77af136abfb35841a04a5fc441a2b`

## Dimensions

**source reference** · Unreviewed source · PNG

[![StackChan reference preview](../../../../library/thumbs/77c3f5a3f9c88310972051aa311fa71f7965c0f0fbc3c835ea209afb63199e4f.webp)](../../../../library/media/77c3f5a3f9c88310972051aa311fa71f7965c0f0fbc3c835ea209afb63199e4f.png)

[Open original reference](../../../../library/media/77c3f5a3f9c88310972051aa311fa71f7965c0f0fbc3c835ea209afb63199e4f.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/u156hatminijoyc_page_01.png) · [Source 2](https://docs.m5stack.com/en/StackChan)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `77c3f5a3f9c88310972051aa311fa71f7965c0f0fbc3c835ea209afb63199e4f`

## Dimensions

**source reference** · Unreviewed source · PNG

[![StackChan reference preview](../../../../library/thumbs/f28f607625cc17db8a50dba523369a9ab2142b964395c62c8f3ac5d4a934ee21.webp)](../../../../library/media/f28f607625cc17db8a50dba523369a9ab2142b964395c62c8f3ac5d4a934ee21.png)

[Open original reference](../../../../library/media/f28f607625cc17db8a50dba523369a9ab2142b964395c62c8f3ac5d4a934ee21.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/Model_Size.png) · [Source 2](https://docs.m5stack.com/en/StackChan)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `f28f607625cc17db8a50dba523369a9ab2142b964395c62c8f3ac5d4a934ee21`

## HY2.0-4P · PORT.A, PORT.B, PORT.C · cable view

**connector reference** · M5Stack K151/K151-R manual p. 15 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![StackChan reference preview](../../../../library/thumbs/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.webp)](../../../../library/media/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.svg)

[Open original reference](../../../../library/media/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7.svg) · [Source 2](https://docs.m5stack.com/en/StackChan) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. StackChan robot body with CoreS3. The separate remote controller is outside this map.

Image revision: StackChan · K151/K151-R · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `5017edae12489acb0369679de2a77d2a617989c04c422b3615c9fcfae4c3aba7`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
