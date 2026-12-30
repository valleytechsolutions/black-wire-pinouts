# BPI-AIM7

**Banana Pi** · Other SBC

Revision: BPI-AIM7 · Development carrier only

Coverage: CON2 on the AIM7 V1.2 module has 260 contacts. The 40-pin map is for the carrier. Confirm contacts 96 and 235 and fitted options at 98 and 100.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-aim7)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.banana-pi.org/en/BPI-AIM7/BananaPi_BPI-AIM7)

- **hardware-guide / board**: [Banana Pi   /   BPI-AIM7   ·   GPIO assignment table](https://docs.banana-pi.org/en/BPI-AIM7/BananaPi_BPI-AIM7) · online
- **hardware-guide / board**: [Connector position and board layout](https://docs.banana-pi.org/bpi-aim7/banana_pi_bpi-aim7_kit_interface.jpg) · online
- **schematic / board**: [BPI-AIM7 · schematic · V1.2 · ArmSoM-AIM7-1V2_Sch.pdf](https://drive.google.com/file/d/1TZir8OXdDJs9wKw_kCtAw0Jek2Q6os24/view?usp=sharing) · online
- **connector-reference / connector**: [ArmSoM AIM7 V1.2 · CON2 · 260-pin module interface · 2026-11-10](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing) · online
- **specifications / board**: [BPI-AIM7 · RK3588 · LPDDR4X · Hardware table](https://docs.banana-pi.org/en/BPI-AIM7/BananaPi_BPI-AIM7#_hardware_spec) · online

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. AIM7 development carrier only. This map excludes the module edge connector. Pin 22 is analog.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.banana-pi.org/en/BPI-AIM7/BananaPi_BPI-AIM7)

## Carrier  /  40-pin GPIO

AIM7 development carrier only. This map excludes the module edge connector. Pin 22 is analog.

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| +3.3V / 1 | Supply rail |  |
| +5.0V / 2 | Supply rail |  |
| GPIO4_B3 / 3 | I2S1_SDO2_M0 / I2C7_SDA_M3 / UART8_CTSN_M0 / PWM15_IR_M1 / CAN1_TX_M1 |  |
| +5.0V / 4 | Supply rail |  |
| GPIO4_B2 / 5 | I2S1_SDO1_M0 / I2C7_SCL_M3 / UART8_RTSN_M0 / PWM14_M1 / CAN1_RX_M1 |  |
| GND / 6 | Ground |  |
| GPIO3_C3 / 7 | SPI1_CS1_M1 / I2C8_SDA_M4 / UART7_CTSN_M1 / PWM15_IR_M0 |  |
| GPIO0_B5 / 8 | UART2_TX_M0 / I2C1_SCL_M0 / I2S1_MCLK_M1 / JTAG_TCK_M2 |  |
| GND / 9 | Ground |  |
| GPIO0_B6 / 10 | UART2_RX_M0 / I2C1_SDA_M0 / I2S1_SCLK_M1 / JTAG_TMS_M2 |  |
| GPIO3_C1 / 11 | SPI1_CLK_M1 / UART7_RX_M1 |  |
| GPIO3_B5 / 12 | CAN1_RX_M0 / PWM12_M0 / UART3_TX_M1 / I2S2_SCLK_M1 |  |
| GPIO3_B7 / 13 | SPI1_MOSI_M1 / I2C3_SCL_M1 |  |
| GND / 14 | Ground |  |
| GPIO3_C0 / 15 | SPI1_MISO_M1 / I2C3_SDA_M1 / UART7_TX_M1 |  |
| GPIO3_A4 / 16 | SPI4_CS1_M1 / I2S3_SDI / UART8_RTSN_M1 |  |
| +3.3V / 17 | Supply rail |  |
| GPIO4_C4 / 18 | PWM5_M2 / SPI3_MISO_M0 |  |
| GPIO1_B2 / 19 | SPI0_MOSI_M2 / UART4_RX_M2 |  |
| GND / 20 | Ground |  |
| GPIO1_B1 / 21 | SPI0_MISO_M2 |  |
| SARADC_IN4 / 22 | Signal |  |
| GPIO1_B3 / 23 | SPI0_CLK_M2 / UART4_TX_M2 |  |
| GPIO1_B4 / 24 | UART7_RX_M2 / SPI0_CS0_M2 |  |
| GND / 25 | Ground |  |
| GPIO1_B5 / 26 | UART7_TX_M2 / SPI0_CS1_M2 |  |
| GPIO4_C6 / 27 | SPI3_CLK_M0 / I2C0_SDA_M1 / PWM7_IR_M3 |  |
| GPIO4_C5 / 28 | PWM6_M2 / I2C0_SCL_M1 |  |
| GPIO1_D7 / 29 | UART1_CTSN_M1 / PWM15_IR_M3 |  |
| GND / 30 | Ground |  |
| GPIO1_B7 / 31 | SPDIF_TX_M0 / UART1_RX_M1 / PWM13_M2 |  |
| GPIO3_C2 / 32 | PWM14_M0 / UART7_RTSN_M1 / I2C8_SCL_M4 / SPI1_CS0_M1 |  |
| GPIO3_A7 / 33 | PWM8_M0 |  |
| GND / 34 | Ground |  |
| GPIO3_B6 / 35 | I2S2_LRCK_M1 / UART3_RX_M1 / PWM13_M0 / CAN1_TX_M0 |  |
| GPIO3_B1 / 36 | PWM2_M1 / UART2_TX_M2 |  |
| GPIO0_A0 / 37 | REFCLK_OUT |  |
| GPIO3_B2 / 38 | PWM3_IR_M1 / UART2_RX_M2 / I2S2_SDI_M1 |  |
| GND / 39 | Ground |  |
| GPIO3_B3 / 40 | UART2_RTSN / I2S2_SDO_M1 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0b76d0c8e96a4389590488aa5295a402b0370861221417e6bf9be20c1c699563.svg) · Banana Pi   /   BPI-AIM7   ·   GPIO assignment table · Model and physical connector checked against Banana Pi   /   BPI-AIM7   ·   GPIO assignment table. Match the printed board revision. No bench test.

## Banana Pi BPI-AIM7 · CON2 · Component side · 1–259

**pinout image** · ArmSoM V1.2 CON2 pin table, module photos and schematic page 24. Match the notch between positions 144 and 145. Edge coverage only. No bench test. · PNG

[![BPI-AIM7 reference preview](../../../../library/thumbs/06f44183bf4acd8252449712ba875e3ad17427f9584d4464366a591bec76e4bf.webp)](../../../../library/media/06f44183bf4acd8252449712ba875e3ad17427f9584d4464366a591bec76e4bf.png)

[Open original reference](../../../../library/media/06f44183bf4acd8252449712ba875e3ad17427f9584d4464366a591bec76e4bf.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/06f44183bf4acd8252449712ba875e3ad17427f9584d4464366a591bec76e4bf.png) · [Source 2](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing) · [Source 3](https://drive.google.com/file/d/1TZir8OXdDJs9wKw_kCtAw0Jek2Q6os24/view?usp=sharing) · [Source 4](https://docs.armsom.org/assets/images/armsom-aim7-front&back-8b3892a9763917c78fcd9523dc0cbf4b.png) · [Source 5](https://docs.armsom.org/armsom-aim7) · [Source 6](https://creativecommons.org/licenses/by/4.0/)

Gold edge down. Component side odd 1–259, left to right. Verify backup supply range on pin 235 before use. Check mux and level translators.

Image revision: ArmSoM AIM7 V1.2 · CON2 · 10 Nov 2026 reference

SHA-256: `06f44183bf4acd8252449712ba875e3ad17427f9584d4464366a591bec76e4bf`

## Banana Pi BPI-AIM7 · CON2 · Underside · 260–2

**pinout image** · ArmSoM V1.2 CON2 pin table, module photos and schematic page 24. Match the notch between positions 144 and 145. Edge coverage only. No bench test. · PNG

[![BPI-AIM7 reference preview](../../../../library/thumbs/107ed7ba4e2dae8b58a3b67d966ce39f98ed46b406af8c8569328bedd7237a93.webp)](../../../../library/media/107ed7ba4e2dae8b58a3b67d966ce39f98ed46b406af8c8569328bedd7237a93.png)

[Open original reference](../../../../library/media/107ed7ba4e2dae8b58a3b67d966ce39f98ed46b406af8c8569328bedd7237a93.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/107ed7ba4e2dae8b58a3b67d966ce39f98ed46b406af8c8569328bedd7237a93.png) · [Source 2](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing) · [Source 3](https://drive.google.com/file/d/1TZir8OXdDJs9wKw_kCtAw0Jek2Q6os24/view?usp=sharing) · [Source 4](https://docs.armsom.org/assets/images/armsom-aim7-front&back-8b3892a9763917c78fcd9523dc0cbf4b.png) · [Source 5](https://docs.armsom.org/armsom-aim7) · [Source 6](https://creativecommons.org/licenses/by/4.0/)

Gold edge down. Underside even 260–2, left to right. Check HPD level on pin 96 and assembly options on 98 and 100. Check mux and level translators.

Image revision: ArmSoM AIM7 V1.2 · CON2 · 10 Nov 2026 reference

SHA-256: `107ed7ba4e2dae8b58a3b67d966ce39f98ed46b406af8c8569328bedd7237a93`

## Carrier  /  40-pin GPIO · 40 positions

**pinout image** · Model and physical connector checked against Banana Pi   /   BPI-AIM7   ·   GPIO assignment table. Match the printed board revision. No bench test. · SVG

[![BPI-AIM7 reference preview](../../../../library/thumbs/0b76d0c8e96a4389590488aa5295a402b0370861221417e6bf9be20c1c699563.webp)](../../../../library/media/0b76d0c8e96a4389590488aa5295a402b0370861221417e6bf9be20c1c699563.svg)

[Open original reference](../../../../library/media/0b76d0c8e96a4389590488aa5295a402b0370861221417e6bf9be20c1c699563.svg)

**Credit and rights:** Original Black Wire drawing © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data from Banana Pi. Applies only to this drawing.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0b76d0c8e96a4389590488aa5295a402b0370861221417e6bf9be20c1c699563.svg) · [Source 2](https://docs.banana-pi.org/en/BPI-AIM7/BananaPi_BPI-AIM7) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Pin 1 at top left, pin 2 at top right. Align the numbered pads before wiring. AIM7 development carrier only. This map excludes the module edge connector. Pin 22 is analog.

Image revision: BPI-AIM7 · Development carrier only

SHA-256: `0b76d0c8e96a4389590488aa5295a402b0370861221417e6bf9be20c1c699563`

## Banana Pi BPI-AIM7 · CON2 · 1–88

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![BPI-AIM7 reference preview](../../../../library/thumbs/5612c23d828ec3ad42e63f0161a8a9f88a799964a01b5f20807da2a69ded51de.webp)](../../../../library/media/5612c23d828ec3ad42e63f0161a8a9f88a799964a01b5f20807da2a69ded51de.png)

[Open original reference](../../../../library/media/5612c23d828ec3ad42e63f0161a8a9f88a799964a01b5f20807da2a69ded51de.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/5612c23d828ec3ad42e63f0161a8a9f88a799964a01b5f20807da2a69ded51de.png) · [Source 2](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=3) · [Source 3](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=4) · [Source 4](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=5) · [Source 5](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=6) · [Source 6](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=7) · [Source 7](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=8) · [Source 8](https://creativecommons.org/licenses/by/4.0/)

Check HPD 96 and backup 235. Pins 98 and 100 depend on assembly. Confirm translators and mux. Numbered index only. Verify connector orientation against the original drawing.

Image revision: ArmSoM AIM7 V1.2  /  CON2  /  10 Nov 2026

SHA-256: `5612c23d828ec3ad42e63f0161a8a9f88a799964a01b5f20807da2a69ded51de`

## Banana Pi BPI-AIM7 · CON2 · 89–176

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![BPI-AIM7 reference preview](../../../../library/thumbs/2a57cee948be42825d8fa9d2888b1811133cf0d1f96fa9ac8ca1ab3989bd60b3.webp)](../../../../library/media/2a57cee948be42825d8fa9d2888b1811133cf0d1f96fa9ac8ca1ab3989bd60b3.png)

[Open original reference](../../../../library/media/2a57cee948be42825d8fa9d2888b1811133cf0d1f96fa9ac8ca1ab3989bd60b3.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/2a57cee948be42825d8fa9d2888b1811133cf0d1f96fa9ac8ca1ab3989bd60b3.png) · [Source 2](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=8) · [Source 3](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=9) · [Source 4](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=10) · [Source 5](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=11) · [Source 6](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=12) · [Source 7](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=13) · [Source 8](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=14) · [Source 9](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=15) · [Source 10](https://creativecommons.org/licenses/by/4.0/)

Check HPD 96 and backup 235. Pins 98 and 100 depend on assembly. Confirm translators and mux. Numbered index only. Verify connector orientation against the original drawing.

Image revision: ArmSoM AIM7 V1.2  /  CON2  /  10 Nov 2026

SHA-256: `2a57cee948be42825d8fa9d2888b1811133cf0d1f96fa9ac8ca1ab3989bd60b3`

## Banana Pi BPI-AIM7 · CON2 · 177–260

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![BPI-AIM7 reference preview](../../../../library/thumbs/8302bbdda050d67d075bb1c0e7c3238c26cade3e5a80a755b1445d6e6a3eae76.webp)](../../../../library/media/8302bbdda050d67d075bb1c0e7c3238c26cade3e5a80a755b1445d6e6a3eae76.png)

[Open original reference](../../../../library/media/8302bbdda050d67d075bb1c0e7c3238c26cade3e5a80a755b1445d6e6a3eae76.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/8302bbdda050d67d075bb1c0e7c3238c26cade3e5a80a755b1445d6e6a3eae76.png) · [Source 2](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=15) · [Source 3](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=16) · [Source 4](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=17) · [Source 5](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=18) · [Source 6](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=19) · [Source 7](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=20) · [Source 8](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=21) · [Source 9](https://drive.google.com/file/d/14nW1fGbBQN_Z_FCgClx2a02CxWvz4FQa/view?usp=sharing#page=22) · [Source 10](https://creativecommons.org/licenses/by/4.0/)

Check HPD 96 and backup 235. Pins 98 and 100 depend on assembly. Confirm translators and mux. Numbered index only. Verify connector orientation against the original drawing.

Image revision: ArmSoM AIM7 V1.2  /  CON2  /  10 Nov 2026

SHA-256: `8302bbdda050d67d075bb1c0e7c3238c26cade3e5a80a755b1445d6e6a3eae76`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
