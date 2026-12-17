# DinMeter

**M5Stack** · Source collection

Revision: DinMeter · K134 · Stamp-S3 · DIN Meter v1.0

Coverage: Rear, USB-C down. Map of the Stamp-S3 solder pads beneath the rear cover. Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-78312b711a6be4a8c3)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/DinMeter)

- **schematic / board**: [DinMeter Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/500/DIN_Meter_v1.0.pdf) · [saved document](../../../../library/media/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.pdf)
- **hardware-guide / board**: [DinMeter — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/DinMeter.pdf) · [saved document](../../../../library/media/57d9667d5be19534ef492062f6dfa2c49a89dc6222645239b79503536e3e70bf.pdf)
- **hardware-guide / board**: [M5Stack K134 · DinMeter](https://docs.m5stack.com/en/core/DinMeter) · online

Rear, USB-C down. Map of the Stamp-S3 solder pads beneath the rear cover. Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/DinMeter)

## M1 side pads

Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Rear, USB-C down. Map of the Stamp-S3 solder pads beneath the rear cover.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/63f6e0b214cf499cb7b330e8bdae0542a4c97e7574493c80e6618c499d2bb2d0.svg) · M1 side pads · contact numbers · Checked M1 and R9/R10, Stamp-S3 pin map and product PinMap and M5Stack K134 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G13 / Yellow | GPIO 13 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G15 / White | GPIO 15 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack K134 manual p. 6 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.B / HY2.0-4P

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G2 / Yellow | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G1 / White | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098.svg) · PORT.B / HY2.0-4P · cable colors · M5Stack K134 manual p. 6 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack DinMeter · K134 · Carrier M1 side pads

**pinout image** · Checked M1 and R9/R10, Stamp-S3 pin map and product PinMap and M5Stack K134 on 2026-12-17. No electrical test. · SVG

[![DinMeter reference preview](../../../../library/thumbs/63f6e0b214cf499cb7b330e8bdae0542a4c97e7574493c80e6618c499d2bb2d0.webp)](../../../../library/media/63f6e0b214cf499cb7b330e8bdae0542a4c97e7574493c80e6618c499d2bb2d0.svg)

[Open original reference](../../../../library/media/63f6e0b214cf499cb7b330e8bdae0542a4c97e7574493c80e6618c499d2bb2d0.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/63f6e0b214cf499cb7b330e8bdae0542a4c97e7574493c80e6618c499d2bb2d0.svg) · [Source 2](https://docs.m5stack.com/en/core/DinMeter) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Side pads only. M1 pads 29–31 are outside this view. G14 and G39 have 10 kΩ pulldowns. G0, G3 and G46 are straps. G40–G42 share JTAG. ADC labels describe chip functions on occupied nets. Power off before access. These contacts serve the fitted module. Do not drive active board signals.

Image revision: DinMeter · K134 · Stamp-S3 · DIN Meter v1.0

SHA-256: `63f6e0b214cf499cb7b330e8bdae0542a4c97e7574493c80e6618c499d2bb2d0`

## Dimensions

**source reference** · Unreviewed source · PNG

[![DinMeter reference preview](../../../../library/thumbs/7b1cfa0fbbb034e8e062cb2667348b03a2032ae8dac1e7fa5294c8b52e10e0af.webp)](../../../../library/media/7b1cfa0fbbb034e8e062cb2667348b03a2032ae8dac1e7fa5294c8b52e10e0af.png)

[Open original reference](../../../../library/media/7b1cfa0fbbb034e8e062cb2667348b03a2032ae8dac1e7fa5294c8b52e10e0af.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1211/K134-din_meter_asm_v1_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/M5DinMeter)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `7b1cfa0fbbb034e8e062cb2667348b03a2032ae8dac1e7fa5294c8b52e10e0af`

## DinMeter — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![DinMeter reference preview](../../../../library/thumbs/57d9667d5be19534ef492062f6dfa2c49a89dc6222645239b79503536e3e70bf.webp)](../../../../library/media/57d9667d5be19534ef492062f6dfa2c49a89dc6222645239b79503536e3e70bf.pdf)

[Open original reference](../../../../library/media/57d9667d5be19534ef492062f6dfa2c49a89dc6222645239b79503536e3e70bf.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/DinMeter.pdf) · [Source 2](https://docs.m5stack.com/en/core/M5DinMeter)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `57d9667d5be19534ef492062f6dfa2c49a89dc6222645239b79503536e3e70bf`

## DinMeter Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![DinMeter reference preview](../../../../library/thumbs/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.webp)](../../../../library/media/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.pdf)

[Open original reference](../../../../library/media/03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/500/DIN_Meter_v1.0.pdf) · [Source 2](https://docs.m5stack.com/en/core/M5DinMeter)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `03ec335396e4f527119f89f697fca9887505dc1b28077871b2fb361ba6e4c070`

## HY2.0-4P · PORT.A, PORT.B · cable view

**connector reference** · M5Stack K134 manual p. 6 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![DinMeter reference preview](../../../../library/thumbs/a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098.webp)](../../../../library/media/a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098.svg)

[Open original reference](../../../../library/media/a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098.svg) · [Source 2](https://docs.m5stack.com/en/core/DinMeter) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Match each row to the corresponding connector label on the device.

Image revision: DinMeter · K134 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `a6f7b9853e83bce3dd2f36d24abb78881836b646dd3429df5271766036976098`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
