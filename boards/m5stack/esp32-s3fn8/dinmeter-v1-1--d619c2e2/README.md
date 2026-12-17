# DinMeter v1.1

**M5Stack** · ESP32-S3FN8

Revision: DinMeter v1.1 · K134-V11 · Stamp-S3A · carrier v1.1

Coverage: Rear, USB-C down. Map of the Stamp-S3A solder pads beneath the rear cover. Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-dinmeter-v1-1)

Device category: **Controllers & instruments**

Manufacturer documentation recorded; confirm the exact hardware revision before use.

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/DinMeter_v1.1)

- **schematic / board**: [DinMeter v1.1 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1211/K134-V11_DIN_Meter_v1.0_2025_11_25_17_15_58.pdf) · [saved document](../../../../library/media/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/DinMeter_v1.1) · online
- **hardware-guide / board**: [M5Stack K134-V11 · DinMeter v1.1 · Hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/DinMeter_v1.1.pdf) · online

Rear, USB-C down. Map of the Stamp-S3A solder pads beneath the rear cover. Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/DinMeter_v1.1)

## M1 side pads

Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Rear, USB-C down. Map of the Stamp-S3A solder pads beneath the rear cover.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G1 / 1 | Port B · GI · ADC1_CH0 |  |
| G2 / 2 | Port B · GO · ADC1_CH1 |  |
| G3 / 3 | Buzzer · ADC1_CH2 |  |
| G4 / 4 | LCD RS · ADC1_CH3 |  |
| G5 / 5 | LCD MOSI · ADC1_CH4 |  |
| G6 / 6 | LCD clock · ADC1_CH5 |  |
| G7 / 7 | LCD select · ADC1_CH6 |  |
| G8 / 8 | LCD reset · ADC1_CH7 |  |
| G9 / 9 | Backlight · ADC1_CH8 |  |
| G10 / 10 | Battery ADC · ADC1_CH9 |  |
| GND / 11 | Ground |  |
| G11 / 12 | Internal SDA · ADC2_CH0 |  |
| 5V / 13 | +5VIN rail |  |
| G12 / 14 | Internal SCL · ADC2_CH1 |  |
| G13 / 15 | Port A SDA · ADC2_CH2 |  |
| G14 / 16 | R9 · 10 kΩ · ADC2_CH3 |  |
| G15 / 17 | Port A SCL · ADC2_CH4 |  |
| 3V3 / 28 | 3.3 V rail |  |
| G46 / 27 | HOLD · STRAP |  |
| G43 / 26 | UART0 TX |  |
| G42 / 25 | WAKE · MTMS |  |
| G44 / 24 | UART0 RX |  |
| G41 / 23 | Encoder A · MTDI |  |
| EN / 22 | Reset enable |  |
| G40 / 21 | Encoder B · MTDO |  |
| G0 / 20 | BOOT · STRAP |  |
| G39 / 19 | R10 · 10 kΩ · MTCK |  |
| GND / 18 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c5502cf0fd2c2bad5f0a8469e54f7610ccc29e7a89b9a6916f21e6c43b25ddfa.svg) · M1 side pads · contact numbers · Checked M1 and R9/R10, Stamp-S3A pin map and product PinMap and M5Stack K134-V11 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G13 / Yellow | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G15 / White | GPIO 15 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K134-V11 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K134-V11 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack DinMeter v1.1 · K134-V11 · Carrier M1 side pads

**pinout image** · Checked M1 and R9/R10, Stamp-S3A pin map and product PinMap and M5Stack K134-V11 on 2026-12-17. No electrical test. · SVG

[![DinMeter v1.1 reference preview](../../../../library/thumbs/c5502cf0fd2c2bad5f0a8469e54f7610ccc29e7a89b9a6916f21e6c43b25ddfa.webp)](../../../../library/media/c5502cf0fd2c2bad5f0a8469e54f7610ccc29e7a89b9a6916f21e6c43b25ddfa.svg)

[Open original reference](../../../../library/media/c5502cf0fd2c2bad5f0a8469e54f7610ccc29e7a89b9a6916f21e6c43b25ddfa.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c5502cf0fd2c2bad5f0a8469e54f7610ccc29e7a89b9a6916f21e6c43b25ddfa.svg) · [Source 2](https://docs.m5stack.com/en/core/DinMeter_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Image revision: DinMeter v1.1 · K134-V11 · Stamp-S3A · carrier v1.1

SHA-256: `c5502cf0fd2c2bad5f0a8469e54f7610ccc29e7a89b9a6916f21e6c43b25ddfa`

## DinMeter v1.1 Schematics PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![DinMeter v1.1 reference preview](../../../../library/thumbs/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.webp)](../../../../library/media/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.pdf)

[Open original reference](../../../../library/media/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1211/K134-V11_DIN_Meter_v1.0_2025_11_25_17_15_58.pdf) · [Source 2](https://docs.m5stack.com/en/core/DinMeter_v1.1)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070`

## HY2.0-4P · PORT.A, PORT.B · cable view

**connector reference** · M5Stack K134-V11 online PinMap. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![DinMeter v1.1 reference preview](../../../../library/thumbs/102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb.webp)](../../../../library/media/102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb.svg)

[Open original reference](../../../../library/media/102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb.svg) · [Source 2](https://docs.m5stack.com/en/core/DinMeter_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Image revision: DinMeter v1.1 · K134-V11 · M5Stack PinMap · match your PCB revision

SHA-256: `102ce3b5035a0696406cd236efbec21f42676402eb83f418788dfb471b2756fb`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
