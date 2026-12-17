# PowerHub

**M5Stack** · Source collection

Revision: PowerHub · C148/K148 · main drawing b0.3

Coverage: Align the BAT-2S pair at top and HVIN immediately below the left battery pin. G14 controls the header 5 V supply. RST reaches the power management MCU. nWKUP is its wake line. G43/G44 can carry UART0. Check console use. The battery pair, adapter input and 5 V output are distinct.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=source-board-6185da76f83b0f69dd)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.m5stack.com/en/core/PowerHub)

- **hardware-guide / board**: [PowerHub — manufacturer hardware guide](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/PowerHub.pdf) · [saved document](../../../../library/media/4211cfb6359d832d30ef6ca9556ff4e8b45df392f9cf8b6f2ae61d9ae874947a.pdf)
- **schematic / board**: [PowerHub Mainboard Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1183/PowerHub_SCH_Main_b0.3_20250704_Docs_2025_09_09_14_01_58.pdf) · [saved document](../../../../library/media/45f49ece52cecc73bcc4c3d650d3676555f0408a55284f6dff85a8feb4e5d1c3.pdf)
- **schematic / board**: [PowerHub Baseboard Schematics PDF — schematic](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1183/PowerHub_SCH_ext_b03_20250718_Docs_2025_09_09_14_01_53.pdf) · [saved document](../../../../library/media/8a49a5c41bf3ac027cee34e36c6ec90c473cc617c45bc2ed9a64a9bd105282e8.pdf)
- **hardware-guide / board**: [M5Stack C148/K148 · PowerHub](https://docs.m5stack.com/en/core/PowerHub) · online

Align the BAT-2S pair at top and HVIN immediately below the left battery pin. G14 controls the header 5 V supply. RST reaches the power management MCU. nWKUP is its wake line. G43/G44 can carry UART0. Check console use. The battery pair, adapter input and 5 V output are distinct.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.m5stack.com/en/core/PowerHub)

## EXT 2.54-16P

G14 controls the header 5 V supply. RST reaches the power management MCU. nWKUP is its wake line. G43/G44 can carry UART0. Check console use. The battery pair, adapter input and 5 V output are distinct.

Align the BAT-2S pair at top and HVIN immediately below the left battery pin.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| BAT-2S / 1 | Battery rail |  |
| BAT-2S / 2 | Battery rail |  |
| HVIN / 3 | Adapter input |  |
| 5VOUT / 4 | Switched 5 V output |  |
| GND / 5 | Ground |  |
| GND / 6 | Ground |  |
| G43 / 7 | UART0 TX |  |
| RST / 8 | PMU reset |  |
| G44 / 9 | UART0 RX |  |
| nWKUP / 10 | Standby wake |  |
| G42 / 11 | GPIO |  |
| G7 / 12 | GPIO · ADC1_CH6 |  |
| G41 / 13 | GPIO |  |
| G6 / 14 | GPIO · ADC1_CH5 |  |
| G4 / 15 | GPIO · ADC1_CH3 |  |
| G5 / 16 | GPIO · ADC1_CH4 |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ece8f788453fa2025992dc22d7b23c90d31a17f52e78502e81395d077fb2bc96.svg) · EXT 2.54-16P · contact numbers · Checked EXT table and J5 and M5Stack C148/K148 on 2026-12-17. No electrical test.

## PORT.A / HY2.0-4P

Grove cable contacts only. Check power control and the supply mode in the manual before attaching a load.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G15 / Yellow | GPIO 15 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G16 / White | GPIO 16 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a.svg) · PORT.A / HY2.0-4P · cable colors · M5Stack C148/K148 manual p. 13 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## PORT.C / HY2.0-4P

Grove cable contacts only. Check power control and the supply mode in the manual before attaching a load.

Cable view with the plug above the leads. Read black, red, yellow, white from left to right. Do not mirror this onto a socket face.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / Black | Ground reference |  |
| 5V / Red | 5 V supply rail. Confirm direction and available current first. |  |
| G1 / Yellow | GPIO 1 as labeled by M5Stack. Confirm direction and shared functions. |  |
| G2 / White | GPIO 2 as labeled by M5Stack. Confirm direction and shared functions. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a.svg) · PORT.C / HY2.0-4P · cable colors · M5Stack C148/K148 manual p. 13 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests.

## M5Stack PowerHub · C148/K148 · EXT 2.54-16P

**pinout image** · Checked EXT table and J5 and M5Stack C148/K148 on 2026-12-17. No electrical test. · SVG

[![PowerHub reference preview](../../../../library/thumbs/ece8f788453fa2025992dc22d7b23c90d31a17f52e78502e81395d077fb2bc96.webp)](../../../../library/media/ece8f788453fa2025992dc22d7b23c90d31a17f52e78502e81395d077fb2bc96.svg)

[Open original reference](../../../../library/media/ece8f788453fa2025992dc22d7b23c90d31a17f52e78502e81395d077fb2bc96.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/ece8f788453fa2025992dc22d7b23c90d31a17f52e78502e81395d077fb2bc96.svg) · [Source 2](https://docs.m5stack.com/en/core/PowerHub) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

G14 controls the header 5 V supply. RST reaches the power management MCU. nWKUP is its wake line. G43/G44 can carry UART0. Check console use. The battery pair, adapter input and 5 V output are distinct.

Image revision: PowerHub · C148/K148 · main drawing b0.3

SHA-256: `ece8f788453fa2025992dc22d7b23c90d31a17f52e78502e81395d077fb2bc96`

## Dimensions

**source reference** · Unreviewed source · PNG

[![PowerHub reference preview](../../../../library/thumbs/bbca08521c9e31e2b73425881e035a88470df4c4dfb702e2d3ae23ce549d7794.webp)](../../../../library/media/bbca08521c9e31e2b73425881e035a88470df4c4dfb702e2d3ae23ce549d7794.png)

[Open original reference](../../../../library/media/bbca08521c9e31e2b73425881e035a88470df4c4dfb702e2d3ae23ce549d7794.png)

**Credit and rights:** Source rights not yet established. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1183/K148_Model_Size_01_page_01.png) · [Source 2](https://docs.m5stack.com/en/core/PowerHub)

Original source index: Dimensions. This file is searchable but has not been promoted to a reviewed physical board pinout.

Image revision: Not identified

SHA-256: `bbca08521c9e31e2b73425881e035a88470df4c4dfb702e2d3ae23ce549d7794`

## PowerHub — manufacturer hardware guide

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![PowerHub reference preview](../../../../library/thumbs/4211cfb6359d832d30ef6ca9556ff4e8b45df392f9cf8b6f2ae61d9ae874947a.webp)](../../../../library/media/4211cfb6359d832d30ef6ca9556ff4e8b45df392f9cf8b6f2ae61d9ae874947a.pdf)

[Open original reference](../../../../library/media/4211cfb6359d832d30ef6ca9556ff4e8b45df392f9cf8b6f2ae61d9ae874947a.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack.oss-cn-shenzhen.aliyuncs.com/resource/docs/static/pdf/static/en/core/PowerHub.pdf) · [Source 2](https://docs.m5stack.com/en/core/PowerHub)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a hardware manual, not a separately classified board datasheet.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `4211cfb6359d832d30ef6ca9556ff4e8b45df392f9cf8b6f2ae61d9ae874947a`

## PowerHub Mainboard Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![PowerHub reference preview](../../../../library/thumbs/45f49ece52cecc73bcc4c3d650d3676555f0408a55284f6dff85a8feb4e5d1c3.webp)](../../../../library/media/45f49ece52cecc73bcc4c3d650d3676555f0408a55284f6dff85a8feb4e5d1c3.pdf)

[Open original reference](../../../../library/media/45f49ece52cecc73bcc4c3d650d3676555f0408a55284f6dff85a8feb4e5d1c3.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1183/PowerHub_SCH_Main_b0.3_20250704_Docs_2025_09_09_14_01_58.pdf) · [Source 2](https://docs.m5stack.com/en/core/PowerHub)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `45f49ece52cecc73bcc4c3d650d3676555f0408a55284f6dff85a8feb4e5d1c3`

## PowerHub Baseboard Schematics PDF — schematic

**reference PDF** · Source model/link and PDF signature/title checked; individual pin assignments and electrical validation pending · PDF

[![PowerHub reference preview](../../../../library/thumbs/8a49a5c41bf3ac027cee34e36c6ec90c473cc617c45bc2ed9a64a9bd105282e8.webp)](../../../../library/media/8a49a5c41bf3ac027cee34e36c6ec90c473cc617c45bc2ed9a64a9bd105282e8.pdf)

[Open original reference](../../../../library/media/8a49a5c41bf3ac027cee34e36c6ec90c473cc617c45bc2ed9a64a9bd105282e8.pdf)

**Credit and rights:** Original publisher/manufacturer artwork; redistribution and print rights not established. Attribution is not a license grant.. Source/manufacturer: M5Stack.

[Source 1](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1183/PowerHub_SCH_ext_b03_20250718_Docs_2025_09_09_14_01_53.pdf) · [Source 2](https://docs.m5stack.com/en/core/PowerHub)

Original document linked from this model’s manufacturer page. Preserve the document’s exact revision and named subassembly scope; a linked accessory schematic is not a whole-device pinout. This is a circuit schematic, not a physical board pinout.

Image revision: Use the revision printed in the original document; do not assume all hardware revisions are interchangeable

SHA-256: `8a49a5c41bf3ac027cee34e36c6ec90c473cc617c45bc2ed9a64a9bd105282e8`

## HY2.0-4P · PORT.A, PORT.C · cable view

**connector reference** · M5Stack C148/K148 manual p. 13 and matching online table. Cable orientation verified against M5Stack Grove Port p. 2 on 2026-12-15. No electrical tests. · SVG

[![PowerHub reference preview](../../../../library/thumbs/4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a.webp)](../../../../library/media/4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a.svg)

[Open original reference](../../../../library/media/4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a.svg)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from M5Stack. The license applies to this drawing only.. Source/manufacturer: M5Stack.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a.svg) · [Source 2](https://docs.m5stack.com/en/core/PowerHub) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Grove cable contacts only. Check power control and the supply mode in the manual before attaching a load.

Image revision: PowerHub · C148/K148 · M5Stack manual 2026-12-04 · match your PCB revision

SHA-256: `4675773044e7856d003159612379b8fff71213ada78dda65c6fc9481711df90a`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
