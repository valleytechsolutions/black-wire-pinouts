# LLM630 Compute Kit

**M5Stack** · Other SBC

Revision: LLM630 Compute Kit · K143 · M.2 base b03

Coverage: Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view. J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-other-sbc-llm630-compute-kit)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/LLM630_Compute_Kit)

- **hardware-guide / board**: [LLM630 Compute Kit — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/LLM630_Compute_Kit.pdf) · [saved document](../../../../library/media/2eb11cf982b283a3c554fb8c2aae43a9240d1ca6c2f6bc1e970bc1e643edefc7.pdf)
- **schematic / board**: [LLM630 Compute Kit Schematic PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/459/K143_SCH_ax630c_m2_base_b03_SCH_2024_11_29_17_06_23.pdf) · [saved document](../../../../library/media/54073acdc8438a7e3af9917c5bab114ca094c455559e718434cf9915a32f6664.pdf)
- **hardware-guide / board**: [M5Stack K143 · LLM630 Compute Kit](https://docs.m5stack.com/en/core/LLM630_Compute_Kit) · online

Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view. J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/LLM630_Compute_Kit)

## J11

J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 24 | Ground |  |
| SOC_3.3V / 23 | SoC rail |  |
| SOC_3.3V / 22 | SoC rail |  |
| LCD_RST / 21 | Expander P2 |  |
| GND / 20 | Ground |  |
| MIPI_TX1_P / 19 | GPIO2_A13 |  |
| MIPI_TX1_N / 18 | GPIO2_A12 |  |
| GND / 17 | Ground |  |
| MIPI_TX2_P / 16 | GPIO2_A15 |  |
| MIPI_TX2_N / 15 | GPIO2_A14 |  |
| GND / 14 | Ground |  |
| MIPI_TX0_P / 13 | GPIO2_A11 |  |
| MIPI_TX0_N / 12 | GPIO2_A10 |  |
| GND / 11 | Ground |  |
| SYS_I2C_SCL / 10 | GPIO0_A26 |  |
| SYS_I2C_SDA / 9 | GPIO0_A27 |  |
| TP_INT / 8 | GPIO0_A2 |  |
| TP_RST / 7 | Expander P1 |  |
| SOC_3.3V / 6 | SoC rail |  |
| GND / 5 | Ground |  |
| LCD_LEDA / 4 | LED anode |  |
| LCD_LEDA / 3 | LED anode |  |
| LCD_LEDK / 2 | LED cathode |  |
| LCD_LEDK / 1 | LED cathode |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg) · J11 · contact numbers · Checked M5Stack PinMap and J11, J3, J1, J12 and J2 and M5Stack K143 on 2026-12-17. No electrical test.

## J12

J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 8 | Ground |  |
| 5VIN / 7 | SYS_VIN |  |
| 5VOUT / 6 | SOC_VIN |  |
| SCL / 5 | GPIO0_A26 |  |
| SDA / 4 | GPIO0_A27 |  |
| LED / 3 | Expander P7 |  |
| PWR / 2 | PMS150G PA4 |  |
| TRG / 1 | PMS150G PA6 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg) · J12 · contact numbers · Checked M5Stack PinMap and J11, J3, J1, J12 and J2 and M5Stack K143 on 2026-12-17. No electrical test.

## J3

J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 30 | Ground |  |
| MIPI_RX4_P / 29 | RX_CD4_P |  |
| MIPI_RX4_N / 28 | RX_CD4_N |  |
| GND / 27 | Ground |  |
| MIPI_RX3_P / 26 | RX_CD3_P |  |
| MIPI_RX3_N / 25 | RX_CD3_N |  |
| GND / 24 | Ground |  |
| MIPI_RX2_P / 23 | RX_CD2_P |  |
| MIPI_RX2_N / 22 | RX_CD2_N |  |
| GND / 21 | Ground |  |
| MIPI_RX1_P / 20 | RX_CD1_P |  |
| MIPI_RX1_N / 19 | RX_CD1_N |  |
| GND / 18 | Ground |  |
| MIPI_RX0_P / 17 | RX_CD0_P |  |
| MIPI_RX0_N / 16 | RX_CD0_N |  |
| GND / 15 | Ground |  |
| CAM_MCLK / 14 | GPIO0_A18 |  |
| CAM_RSTN / 13 | GPIO3_A1 |  |
| CAM_SCL_1V8 / 12 | 1.8 V clock |  |
| CAM_SDA_1V8 / 11 | 1.8 V data |  |
| GND / 10 | Ground |  |
| CAM_2.8V / 9 | Camera rail |  |
| CAM_1.8V / 8 | Camera rail |  |
| CAM_1.2V / 7 | Camera rail |  |
| GND / 6 | Ground |  |
| NC / 5 | No net shown |  |
| NC / 4 | No net shown |  |
| NC / 3 | No net shown |  |
| NC / 2 | No net shown |  |
| NC / 1 | No net shown |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg) · J3 · contact numbers · Checked M5Stack PinMap and J11, J3, J1, J12 and J2 and M5Stack K143 on 2026-12-17. No electrical test.

## J1

J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| SPK_N / 5 | Amp VON |  |
| SPK_P / 4 | Amp VOP |  |
| AGND / 3 | Analog ground |  |
| MIC_P / 2 | GPIO1_A4 |  |
| A3V3 / 1 | APWR via R51 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg) · J1 · contact numbers · Checked M5Stack PinMap and J11, J3, J1, J12 and J2 and M5Stack K143 on 2026-12-17. No electrical test.

## J2

J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

Component face, Ethernet at top. Pin 1 is at the bottom of each connector in this view.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| BAT+ / 2 | Battery + |  |
| BAT− / 1 | Battery return |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg) · J2 · contact numbers · Checked M5Stack PinMap and J11, J3, J1, J12 and J2 and M5Stack K143 on 2026-12-17. No electrical test.

## M5Stack LLM630 Compute Kit · K143 · Display, camera and I/O

**pinout image** · Checked M5Stack PinMap and J11, J3, J1, J12 and J2 and M5Stack K143 on 2026-12-17. No electrical test. · SVG

[![LLM630 Compute Kit reference preview](../../../../library/thumbs/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.webp)](../../../../library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg)

[Open original reference](../../../../library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e.svg) · [Source 2](https://docs.m5stack.com/en/core/LLM630_Compute_Kit) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

J11 and J12 share SYS_I2C clock and data. The camera bus uses level translation to its 1.8 V side. J3 contacts 1–5 have no assigned net in the drawing. Keep them clear. APWR feeds the microphone circuit.

Image revision: LLM630 Compute Kit · K143 · M.2 base b03

SHA-256: `ad58344c19b58dfef1da0fbb35e42fb8ec62120cd496ef9468e50def5317194e`

## Pinout

**GPIO reference image** · Reviewed source · JPG

[![LLM630 Compute Kit reference preview](../../../../library/thumbs/25c21fc75f8e57d8fe641fa552d9a346766db263a1ed04eee308d847d0f6677a.webp)](../../../../library/media/25c21fc75f8e57d8fe641fa552d9a346766db263a1ed04eee308d847d0f6677a.jpg)

[Open original reference](../../../../library/media/25c21fc75f8e57d8fe641fa552d9a346766db263a1ed04eee308d847d0f6677a.jpg)

**Credit and rights:** Not established; source attribution retained. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/LLM630%20Computer%20Kit/LLM630%20PinMap.jpg) · [Source 2](https://docs.m5stack.com/en/core/LLM630%20Compute%20Kit)

Imported from existing M5Stack Board Reference; original working path preserved.

Image revision: Not identified

SHA-256: `25c21fc75f8e57d8fe641fa552d9a346766db263a1ed04eee308d847d0f6677a`

## Dimensions

**source reference** · Unreviewed source · PNG

[![LLM630 Compute Kit reference preview](../../../../library/thumbs/84e8db4c9296ccf2d8d4d01faab10cb3042b84828a9ea287b8b60baf920b4a9a.webp)](../../../../library/media/84e8db4c9296ccf2d8d4d01faab10cb3042b84828a9ea287b8b60baf920b4a9a.png)

[Open original reference](../../../../library/media/84e8db4c9296ccf2d8d4d01faab10cb3042b84828a9ea287b8b60baf920b4a9a.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/products/core/LLM630%20Computer%20Kit/model%20size.png) · [Source 2](https://docs.m5stack.com/en/core/LLM630%20Compute%20Kit)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `84e8db4c9296ccf2d8d4d01faab10cb3042b84828a9ea287b8b60baf920b4a9a`

## LLM630 Compute Kit — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![LLM630 Compute Kit reference preview](../../../../library/thumbs/2eb11cf982b283a3c554fb8c2aae43a9240d1ca6c2f6bc1e970bc1e643edefc7.webp)](../../../../library/media/2eb11cf982b283a3c554fb8c2aae43a9240d1ca6c2f6bc1e970bc1e643edefc7.pdf)

[Open original reference](../../../../library/media/2eb11cf982b283a3c554fb8c2aae43a9240d1ca6c2f6bc1e970bc1e643edefc7.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/LLM630_Compute_Kit.pdf) · [Source 2](https://docs.m5stack.com/en/core/LLM630%20Compute%20Kit)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `2eb11cf982b283a3c554fb8c2aae43a9240d1ca6c2f6bc1e970bc1e643edefc7`

## LLM630 Compute Kit Schematic PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![LLM630 Compute Kit reference preview](../../../../library/thumbs/54073acdc8438a7e3af9917c5bab114ca094c455559e718434cf9915a32f6664.webp)](../../../../library/media/54073acdc8438a7e3af9917c5bab114ca094c455559e718434cf9915a32f6664.pdf)

[Open original reference](../../../../library/media/54073acdc8438a7e3af9917c5bab114ca094c455559e718434cf9915a32f6664.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/459/K143_SCH_ax630c_m2_base_b03_SCH_2024_11_29_17_06_23.pdf) · [Source 2](https://docs.m5stack.com/en/core/LLM630%20Compute%20Kit)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `54073acdc8438a7e3af9917c5bab114ca094c455559e718434cf9915a32f6664`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
