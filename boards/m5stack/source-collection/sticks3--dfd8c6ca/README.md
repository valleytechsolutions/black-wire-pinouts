# StickS3

**M5Stack** · Source collection

Revision: StickS3 · K150 · CN2 drawing v0.6

Coverage: Rotate the rear label clockwise. GND and G5 start the two columns. Reserve Boot and strap G3. G43 and G44 can carry UART0. Check console routing first. Use Hat2-Bus positions here. CN2 numbers down one column and back up the other.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-baa53577358800c353)

Device category: **Controllers & instruments**

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/StickS3)

- **schematic / board**: [StickS3 Schematics PDF](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1207/K150_Stick_S3_PRJ_V0.6_20251111_2025_11_17_16_10_24.pdf) · [saved document](../../../../library/media/e5272c97bbe52d6937bde89c9c85bfddb7d1d076145e4d2b960ff596c20d0226.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.m5stack.com/en/core/StickS3) · online
- **hardware-guide / board**: [StickS3 — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/StickS3.pdf) · [saved document](../../../../library/media/31a5afefb6429412256252f8b5bd161210f18e0100d8e2fb4e6280f2f82f51b3.pdf)

Rotate the rear label clockwise. GND and G5 start the two columns. Reserve Boot and strap G3. G43 and G44 can carry UART0. Check console routing first. Use Hat2-Bus positions here. CN2 numbers down one column and back up the other.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/StickS3)

## Hat2-Bus

Reserve Boot and strap G3. G43 and G44 can carry UART0. Check console routing first. Use Hat2-Bus positions here. CN2 numbers down one column and back up the other.

Rotate the rear label clockwise. GND and G5 start the two columns.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground |  |
| G5 / 2 | GPIO · ADC1_CH4 |  |
| EXT_5V / 3 | External 5 V rail |  |
| G4 / 4 | GPIO · ADC1_CH3 |  |
| Boot / 5 | BOOT_OUT |  |
| G6 / 6 | GPIO · ADC1_CH5 |  |
| G1 / 7 | GPIO · ADC1_CH0 |  |
| G7 / 8 | GPIO · ADC1_CH6 |  |
| G8 / 9 | GPIO · ADC1_CH7 |  |
| G43 / 10 | UART0 TX |  |
| BAT / 11 | Battery connection |  |
| G44 / 12 | UART0 RX |  |
| 3V3_L2 / 13 | L2 supply rail |  |
| G2 / 14 | GPIO · ADC1_CH1 |  |
| 5V_IN / 15 | 5 V input |  |
| G3 / 16 | GPIO · STRAP · ADC1_CH2 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3869f4ec9a3f70babdb2591a3c2e839d826515a811caad10db5d2a972213ed57.svg) · Hat2-Bus · contact numbers · Checked Hat2-Bus table, rear label and CN2 and M5Stack K150 on 2026-12-17. No electrical test.

## PORT.CUSTOM / HY2.0-4P

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| 5V / Red | 5 V power rail | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G9 / Yellow | Configurable GPIO 9 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |
| G10 / White | Configurable GPIO 10 | Wire color from manufacturer table. Confirm voltage, configured function and orientation in source. |

[Source evidence](https://docs.m5stack.com/en/core/StickS3) · HY2.0-4P / PORT.CUSTOM · Transcribed from manufacturer table; independent electrical validation pending

## Hat2-Bus

Only the named external connector is covered. Other connectors and internal signals are not included.

Use the manufacturer diagram for orientation. Source labels are preserved; physical order is not inferred.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground reference | Left column in source table. |
| G5 / 2 | Configurable GPIO 5 | Right column in source table. |
| EXT_5V / 3 | External 5 V rail | Left column in source table. |
| G4 / 4 | Configurable GPIO 4 | Right column in source table. |
| Boot / 5 | Boot control signal | Left column in source table. |
| G6 / 6 | Configurable GPIO 6 | Right column in source table. |
| G1 / 7 | Configurable GPIO 1 | Left column in source table. |
| G7 / 8 | Configurable GPIO 7 | Right column in source table. |
| G8 / 9 | Configurable GPIO 8 | Left column in source table. |
| G43 / 10 | Configurable GPIO 43 | Right column in source table. |
| BAT / 11 | Battery rail | Left column in source table. |
| G44 / 12 | Configurable GPIO 44 | Right column in source table. |
| 3V3_L2 / 13 | Switched 3.3 V rail | Left column in source table. |
| G2 / 14 | Configurable GPIO 2 | Right column in source table. |
| 5V_IN / 15 | 5 V input | Left column in source table. |
| G3 / 16 | Configurable GPIO 3 | Right column in source table. |

[Source evidence](https://docs.m5stack.com/en/core/StickS3) · Hat2-Bus · Transcribed from manufacturer table; independent electrical validation pending

## M5Stack StickS3 · K150 · Hat2-Bus

**pinout image** · Checked Hat2-Bus table, rear label and CN2 and M5Stack K150 on 2026-12-17. No electrical test. · SVG

[![StickS3 reference preview](../../../../library/thumbs/3869f4ec9a3f70babdb2591a3c2e839d826515a811caad10db5d2a972213ed57.webp)](../../../../library/media/3869f4ec9a3f70babdb2591a3c2e839d826515a811caad10db5d2a972213ed57.svg)

[Open original reference](../../../../library/media/3869f4ec9a3f70babdb2591a3c2e839d826515a811caad10db5d2a972213ed57.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/3869f4ec9a3f70babdb2591a3c2e839d826515a811caad10db5d2a972213ed57.svg) · [Source 2](https://docs.m5stack.com/en/core/StickS3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Reserve Boot and strap G3. G43 and G44 can carry UART0. Check console routing first. Use Hat2-Bus positions here. CN2 numbers down one column and back up the other.

Image revision: StickS3 · K150 · CN2 drawing v0.6

SHA-256: `3869f4ec9a3f70babdb2591a3c2e839d826515a811caad10db5d2a972213ed57`

## Dimensions

**source reference** · Unreviewed source · PNG

[![StickS3 reference preview](../../../../library/thumbs/81b9f54bfc655e1391907ef10ed1e8463138aa53b11ec6cc057ab068c94d15e0.webp)](../../../../library/media/81b9f54bfc655e1391907ef10ed1e8463138aa53b11ec6cc057ab068c94d15e0.png)

[Open original reference](../../../../library/media/81b9f54bfc655e1391907ef10ed1e8463138aa53b11ec6cc057ab068c94d15e0.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1207/K150-sticks3_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/StickS3)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `81b9f54bfc655e1391907ef10ed1e8463138aa53b11ec6cc057ab068c94d15e0`

## StickS3 — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![StickS3 reference preview](../../../../library/thumbs/31a5afefb6429412256252f8b5bd161210f18e0100d8e2fb4e6280f2f82f51b3.webp)](../../../../library/media/31a5afefb6429412256252f8b5bd161210f18e0100d8e2fb4e6280f2f82f51b3.pdf)

[Open original reference](../../../../library/media/31a5afefb6429412256252f8b5bd161210f18e0100d8e2fb4e6280f2f82f51b3.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/StickS3.pdf) · [Source 2](https://docs.m5stack.com/en/core/StickS3)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `31a5afefb6429412256252f8b5bd161210f18e0100d8e2fb4e6280f2f82f51b3`

## StickS3 Schematics PDF

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![StickS3 reference preview](../../../../library/thumbs/e5272c97bbe52d6937bde89c9c85bfddb7d1d076145e4d2b960ff596c20d0226.webp)](../../../../library/media/e5272c97bbe52d6937bde89c9c85bfddb7d1d076145e4d2b960ff596c20d0226.pdf)

[Open original reference](../../../../library/media/e5272c97bbe52d6937bde89c9c85bfddb7d1d076145e4d2b960ff596c20d0226.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1207/K150_Stick_S3_PRJ_V0.6_20251111_2025_11_17_16_10_24.pdf) · [Source 2](https://docs.m5stack.com/en/core/StickS3)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `e5272c97bbe52d6937bde89c9c85bfddb7d1d076145e4d2b960ff596c20d0226`

## HY2.0-4P · PORT.CUSTOM · cable view

**connector reference** · M5Stack K150 manual p. 12 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![StickS3 reference preview](../../../../library/thumbs/cf0a3d63f7ca4f5f6a55106c1465b4036ef6b7611a3c1044be1bc4829bcf8058.webp)](../../../../library/media/cf0a3d63f7ca4f5f6a55106c1465b4036ef6b7611a3c1044be1bc4829bcf8058.svg)

[Open original reference](../../../../library/media/cf0a3d63f7ca4f5f6a55106c1465b4036ef6b7611a3c1044be1bc4829bcf8058.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/cf0a3d63f7ca4f5f6a55106c1465b4036ef6b7611a3c1044be1bc4829bcf8058.svg) · [Source 2](https://docs.m5stack.com/en/core/StickS3) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. The guide heads this section PORT.A and labels the signal row PORT.CUSTOM.

Image revision: StickS3 · K150 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `cf0a3d63f7ca4f5f6a55106c1465b4036ef6b7611a3c1044be1bc4829bcf8058`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
