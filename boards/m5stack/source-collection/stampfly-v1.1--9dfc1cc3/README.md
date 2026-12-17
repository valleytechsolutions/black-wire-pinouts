# StampFly v1.1

**M5Stack** · Source collection

Revision: StampFly v1.1 · K138-V11 · v1.1 · Stamp-S3A · carrier drawing v1.0

Coverage: Look down on the Stamp label. USB-C at bottom. P1 is the long left strip, P2 starts lower. G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-00671040984b2260ab)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/app/StampFly_v1.1)

- **schematic / recorded-source**: [StampS3_Fly_Hat Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/StampS3_Fly_Hat.pdf) · [saved document](../../../../library/media/bdd7b6ae25cb69f92ffa86f407b0c9b4cf4886bb930bf7cc9312ee76bc113dea.pdf)
- **schematic / recorded-source**: [Stamp_Fly Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/Stamp_Fly_v1.0.pdf) · [saved document](../../../../library/media/cd723159b898d840743cbd470388d74a61ae57bc26bc336251670979214111f4.pdf)
- **schematic / recorded-source**: [PMW3901MB Schematic PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/Sch_PMW3901MB_SPI.pdf) · [saved document](../../../../library/media/f8a7d9e79c124a9ed680124977a285e10c406262756532b006e835fa925085a6.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/app/StampFly_v1.1) · online
- **hardware-guide / board**: [StampFly v1.1 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/app/StampFly_v1.1.pdf) · [saved document](../../../../library/media/2f43ca653b3f080dde4a869a4b3fbdaa65805e06663dcaab93804ea2958f85c9.pdf)

Look down on the Stamp label. USB-C at bottom. P1 is the long left strip, P2 starts lower. G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/app/StampFly_v1.1)

## P1

G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

Look down on the Stamp label. USB-C at bottom. P1 is the long left strip, P2 starts lower.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| G1 / 17 | Port input · ADC1_CH0 |  |
| G2 / 16 | Port output · ADC1_CH1 |  |
| G3 / 15 | INT_SDA · STRAP · ADC1_CH2 |  |
| G4 / 14 | INT_SCL · ADC1_CH3 |  |
| G5 / 13 | L-Up · motor · ADC1_CH4 |  |
| G6 / 12 | INT_G1 · ADC1_CH5 |  |
| G7 / 11 | INT_XSHUT · ADC1_CH6 |  |
| G8 / 10 | EXT_G1 · ADC1_CH7 |  |
| G9 / 9 | EXT_XSHUT · ADC1_CH8 |  |
| G10 / 8 | L-Down · motor · ADC1_CH9 |  |
| GND / 7 | Ground |  |
| G11 / 6 | BMI270 INT1 · ADC2_CH0 |  |
| 5V / 5 | M5V |  |
| G12 / 4 | Flow CS2 · ADC2_CH1 |  |
| G13 / 3 | Port SDA · ADC2_CH2 |  |
| G14 / 2 | MOSI · ADC2_CH3 |  |
| G15 / 1 | Port SCL · ADC2_CH4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f.svg) · P1 · contact numbers · Checked P1/P2 in the carrier v1.0 drawing and Stamp-S3A label and M5Stack K138-V11 on 2026-12-17. No electrical test.

## P2

G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

Look down on the Stamp label. USB-C at bottom. P1 is the long left strip, P2 starts lower.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| 3V3 / 11 | 3.3 V rail |  |
| G46 / 10 | BMI270 CS · STRAP |  |
| G43 / 9 | MISO · U0TX |  |
| G42 / 8 | R-Up · motor · MTMS |  |
| G44 / 7 | SCK · U0RX |  |
| G41 / 6 | R-Down · motor · MTDI |  |
| EN / 5 | RST |  |
| G40 / 4 | BEEP · MTDO |  |
| G0 / 3 | USER_A · STRAP |  |
| G39 / 2 | RGB · MTCK |  |
| GND / 1 | Ground |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f.svg) · P2 · contact numbers · Checked P1/P2 in the carrier v1.0 drawing and Stamp-S3A label and M5Stack K138-V11 on 2026-12-17. No electrical test.

## M5Stack StampFly v1.1 · K138-V11 · Flight controller headers

**pinout image** · Checked P1/P2 in the carrier v1.0 drawing and Stamp-S3A label and M5Stack K138-V11 on 2026-12-17. No electrical test. · SVG

[![StampFly v1.1 reference preview](../../../../library/thumbs/c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f.webp)](../../../../library/media/c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f.svg)

[Open original reference](../../../../library/media/c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f.svg) · [Source 2](https://docs.m5stack.com/en/app/StampFly_v1.1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

Image revision: StampFly v1.1 · K138-V11 · v1.1 · Stamp-S3A · carrier drawing v1.0

SHA-256: `c49239cd2c79c03be775346cfc669d76232fcc8f6e1b07805799b637ee0fc37f`

## Dimensions

**source reference** · Unreviewed source · PNG

[![StampFly v1.1 reference preview](../../../../library/thumbs/a269b1b0ca4102fedfd6694f21fd80680940de95ce6a5b72c5c73c5fad76ee8c.webp)](../../../../library/media/a269b1b0ca4102fedfd6694f21fd80680940de95ce6a5b72c5c73c5fad76ee8c.png)

[Open original reference](../../../../library/media/a269b1b0ca4102fedfd6694f21fd80680940de95ce6a5b72c5c73c5fad76ee8c.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1247/K138-V11_StampFly_v1.1_model_size_page_01.png) · [Source 2](https://docs.m5stack.com/en/app/StampFly_v1.1)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `a269b1b0ca4102fedfd6694f21fd80680940de95ce6a5b72c5c73c5fad76ee8c`

## StampS3_Fly_Hat Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![StampFly v1.1 reference preview](../../../../library/thumbs/bdd7b6ae25cb69f92ffa86f407b0c9b4cf4886bb930bf7cc9312ee76bc113dea.webp)](../../../../library/media/bdd7b6ae25cb69f92ffa86f407b0c9b4cf4886bb930bf7cc9312ee76bc113dea.pdf)

[Open original reference](../../../../library/media/bdd7b6ae25cb69f92ffa86f407b0c9b4cf4886bb930bf7cc9312ee76bc113dea.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/StampS3_Fly_Hat.pdf) · [Source 2](https://docs.m5stack.com/en/app/StampFly_v1.1)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `bdd7b6ae25cb69f92ffa86f407b0c9b4cf4886bb930bf7cc9312ee76bc113dea`

## Stamp_Fly Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending. · PDF

[![StampFly v1.1 reference preview](../../../../library/thumbs/cd723159b898d840743cbd470388d74a61ae57bc26bc336251670979214111f4.webp)](../../../../library/media/cd723159b898d840743cbd470388d74a61ae57bc26bc336251670979214111f4.pdf)

[Open original reference](../../../../library/media/cd723159b898d840743cbd470388d74a61ae57bc26bc336251670979214111f4.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/Stamp_Fly_v1.0.pdf) · [Source 2](https://docs.m5stack.com/en/app/StampFly_v1.1)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `cd723159b898d840743cbd470388d74a61ae57bc26bc336251670979214111f4`

## PMW3901MB Schematic PDF

**original reference PDF** · Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved. · PDF

[![StampFly v1.1 reference preview](../../../../library/thumbs/f8a7d9e79c124a9ed680124977a285e10c406262756532b006e835fa925085a6.webp)](../../../../library/media/f8a7d9e79c124a9ed680124977a285e10c406262756532b006e835fa925085a6.pdf)

[Open original reference](../../../../library/media/f8a7d9e79c124a9ed680124977a285e10c406262756532b006e835fa925085a6.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/Sch_PMW3901MB_SPI.pdf) · [Source 2](https://docs.m5stack.com/en/app/StampFly_v1.1)

Manufacturer source retained unchanged. Manufacturer source and first-page preview inspected; electrical correctness and all-connector completeness not independently approved.

Image revision: As supplied in the original; match exact board revision

SHA-256: `f8a7d9e79c124a9ed680124977a285e10c406262756532b006e835fa925085a6`

## StampFly v1.1 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![StampFly v1.1 reference preview](../../../../library/thumbs/2f43ca653b3f080dde4a869a4b3fbdaa65805e06663dcaab93804ea2958f85c9.webp)](../../../../library/media/2f43ca653b3f080dde4a869a4b3fbdaa65805e06663dcaab93804ea2958f85c9.pdf)

[Open original reference](../../../../library/media/2f43ca653b3f080dde4a869a4b3fbdaa65805e06663dcaab93804ea2958f85c9.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/app/StampFly_v1.1.pdf) · [Source 2](https://docs.m5stack.com/en/app/StampFly_v1.1)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `2f43ca653b3f080dde4a869a4b3fbdaa65805e06663dcaab93804ea2958f85c9`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
