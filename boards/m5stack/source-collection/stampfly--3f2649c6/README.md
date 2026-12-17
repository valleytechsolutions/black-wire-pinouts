# StampFly

**M5Stack** · Source collection

Revision: StampFly · K138 · Stamp-S3 · carrier drawing v1.0

Coverage: Look down on the Stamp label. USB-C at bottom. P1 is the long left strip, P2 starts lower. G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-5e4088c95cfe8d7990)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/app/Stamp%20Fly)

- **hardware-guide / board**: [M5Stack K138 · StampFly](https://docs.m5stack.com/en/app/Stamp%20Fly) · online
- **schematic / board**: [M5Stack K138 · P1/P2 in the carrier v1.0 drawing and Stamp-S3 label](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1069/Stamp_Fly_v1.0.pdf) · online
- **hardware-guide / board**: [M5Stack K138 · StampFly · Hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/app/StampFly.pdf) · online

Look down on the Stamp label. USB-C at bottom. P1 is the long left strip, P2 starts lower. G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/app/Stamp%20Fly)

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead.svg) · P1 · contact numbers · Checked P1/P2 in the carrier v1.0 drawing and Stamp-S3 label and M5Stack K138 on 2026-12-17. No electrical test.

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

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead.svg) · P2 · contact numbers · Checked P1/P2 in the carrier v1.0 drawing and Stamp-S3 label and M5Stack K138 on 2026-12-17. No electrical test.

## M5Stack StampFly · K138 · Flight controller headers

**pinout image** · Checked P1/P2 in the carrier v1.0 drawing and Stamp-S3 label and M5Stack K138 on 2026-12-17. No electrical test. · SVG

[![StampFly reference preview](../../../../library/thumbs/37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead.webp)](../../../../library/media/37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead.svg)

[Open original reference](../../../../library/media/37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead.svg) · [Source 2](https://docs.m5stack.com/en/app/Stamp%20Fly) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G6–G9 serve the two ranging paths. G3/G4 also carry the power monitor, magnetometer and barometer. Alternates share live nets. G0, G3 and G46 affect boot. Preserve motor, sensor, audio and LED assignments.

Image revision: StampFly · K138 · Stamp-S3 · carrier drawing v1.0

SHA-256: `37073fe1ab79e98e3ce60cdcc3460c8622c7806da0da3ba42c82fb74fe766ead`

## Dimensions

**source reference** · Unreviewed source · JPG

[![StampFly reference preview](../../../../library/thumbs/c8d4b36cddd454917b25e986925bf539515ac73b8d9a9ee9ab2ab810556b32c2.webp)](../../../../library/media/c8d4b36cddd454917b25e986925bf539515ac73b8d9a9ee9ab2ab810556b32c2.jpg)

[Open original reference](../../../../library/media/c8d4b36cddd454917b25e986925bf539515ac73b8d9a9ee9ab2ab810556b32c2.jpg)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/app/Stamp%20Fly/%E5%B0%BA%E5%AF%B8%E5%9B%BE.jpg) · [Source 2](https://docs.m5stack.com/en/app/Stamp%20Fly)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `c8d4b36cddd454917b25e986925bf539515ac73b8d9a9ee9ab2ab810556b32c2`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
