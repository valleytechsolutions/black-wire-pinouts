# Compute modules and connector references

First Edition / 2026 · Digital snapshot 2026.12.17 · Reviewed 29 December 2026

Start with the module model and revision. Identify the mating connector and pin 1 before checking a signal. A matching outline or connector count does not guarantee that two modules can use the same carrier.

[Numbered contacts](../catalog/compute-module-contacts.csv) · [Source and revision ledger](../catalog/module-documentation-2026.12.17.json) · [All documentation gaps](../catalog/documentation-coverage.csv)

## Read the differences before wiring

- **Seeed reComputer RK3576 Module** — Match the 4/32, 4/64 or 8/64 GB SKU to its sheet. Use module V1.0 page 20 for J56 and J58. The I/O board on page 12 of its separate schematic leaves some signals unused. The development kit’s 40-pin header is a third interface.
- **Banana Pi BPI-CM5 Pro** — Use the V1.1 net names. The older pin lists disagree with V1.1 on CN1 contact 51 and CN2 HDMI routing. Those images have been retired from this listing. The A311D2 BPI-CM5 needs its own reference.
- **Radxa** — Check connector names each time numbering restarts. The CM3 table shows reference I/O functions for V1.3 only. CM3I has 54 unspecified positions. Treat these as unknown. The CM4 index uses net names because alternate-function columns conflict.
- **Orange Pi** — CM5 V1.1 has three 100-contact connectors. The V1.2 baseboard schematic applies to the baseboard. A file labeled as a core schematic contained a pin table. The CM4 V1.4 file still needs review.
- **Raspberry Pi** — CM4S uses a SODIMM connector. CM4 and CM5 have two board-to-board connectors. For CM5, compare the underside drawing here to the top view in Figure 4 and review the differences in Appendix B. The IO board drawings have separate listings.
- **BPI-SM10 and BPI-LM7** — Only symbol labels 1–240 are shown for the SM10 because grouped power pins need review. The LM7 pad workbook is withheld pending resolution of PCIe naming differences.

## Find the source

53 listings · 22 with a datasheet · 24 with a schematic · 4 with both. This index includes related modules with different footprints. A dash means a document is still needed in the guide. Numbered indexes can cover only part of a module. They do not certify the physical orientation or all alternate functions.

| Module | Connector evidence | Datasheet | Module schematic |
|---|---|---|---|
| [BIGTREETECH CB1](https://valleytech-black-wire-guide.pages.dev/?board=bigtreetech-cb1) | 200 positions | — | [PDF](https://raw.githubusercontent.com/bigtreetech/CB1/master/Hardware/BIGTREETECH_CB1_V22_220812_SCH.pdf) |
| [BIGTREETECH CB2](https://valleytech-black-wire-guide.pages.dev/?board=bigtreetech-cb2) | 200 positions | — | — |
| [Banana Pi BPI-AI2N](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-ai2n) | Review needed | — | [Source](https://drive.google.com/file/d/1qzXm5ewjoLi1XCA6IGpTQ08pZScMkjhc/view?usp=sharing) |
| [Banana Pi BPI-AIM7](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-aim7) | Saved diagram | — | [Source](https://drive.google.com/file/d/1TZir8OXdDJs9wKw_kCtAw0Jek2Q6os24/view?usp=sharing) |
| [Banana Pi BPI-CM2](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm2) | Review needed | — | — |
| [Banana Pi BPI-CM4](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm4) | Saved diagram | [Source](https://drive.google.com/file/d/1FQzHy510SBKjwisMDWA-bZmt8fkb_wxs/view?usp=sharing) | [Source](https://drive.google.com/file/d/1IXXok1P2OLiW3p8tavkbfEPTGTrM3b-R/view?usp=sharing) |
| [Banana Pi BPI-CM5](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm5) | Review needed | — | — |
| [Banana Pi BPI-CM5 Pro](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm5-pro) | 200 positions | — | [Source](https://drive.google.com/file/d/144J06sJoxvJGBPH1Lac2uimxRN9A9PI2/view?usp=sharing) |
| [Banana Pi BPI-CM6](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm6) | Saved diagram | — | — |
| [Banana Pi BPI-CM7](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm7) | 200 positions | — | — |
| [Banana Pi BPI-CM7s](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-cm7s) | Saved diagram | — | [Source](https://drive.google.com/file/d/1oVJpAKiUTo4EhyUCRH5IXEIALPgJ1alD/view?usp=sharing) |
| [Banana Pi BPI-LM7](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-bpi-lm7) | Review needed | — | [Source](https://drive.google.com/file/d/1NJgIviD1CKJq6S8FEVKVZcvLGzA1LDTd/view?usp=sharing) |
| [Banana Pi BPI-SM10](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-sm10) | 240 positions | — | [PDF](https://cdn-resource.spacemit.com/file/product/K3/k3_com260_hw/k3-com260_p1_lp5315b_32x2_v03_20260312.pdf) |
| [FriendlyELEC CM3588](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-cm3588) | Saved diagram | — | [PDF](https://wiki.friendlyelec.com/wiki/images/0/00/CM3588_2309_SCH.PDF) |
| [FriendlyELEC CM3588 Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-cm3588-plus) | Saved diagram | — | [PDF](https://wiki.friendlyelec.com/wiki/images/2/2b/CM3588_Plus_2404_SCH.pdf) |
| [FriendlyELEC Smart4418](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-smart4418) | Saved diagram | — | [PDF 1](https://wiki.friendlyelec.com/wiki/images/c/c2/Smart4418-1711-Schematic.pdf) · [PDF 2](https://wiki.friendlyelec.com/wiki/images/0/0b/Smart4418-1512-Schematic.pdf) · [PDF 3](https://wiki.friendlyelec.com/wiki/images/3/32/Smart4418-1608-Schematic.pdf) |
| [FriendlyELEC Smart6818](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-smart6818) | Saved diagram | — | [PDF](https://wiki.friendlyelec.com/wiki/images/5/5a/Smart4418_6818-1711-Schematic.pdf) |
| [Milk-V Mars CM Lite](https://valleytech-black-wire-guide.pages.dev/?board=milk-v-mars-cm-lite) | Circuit symbols | — | [PDF 1](https://raw.githubusercontent.com/milkv-mars/mars-files/main/Mars-CM_Hardware_Schematices/Milk-V_Mars-CM_SCH_V1.0-2023-0905_Lite.pdf#page=17) · [PDF 2](https://raw.githubusercontent.com/milkv-mars/mars-files/main/Mars-CM_Hardware_Schematices/Milk-V_Mars-CM_SCH_V1.01_2024-0425_Lite.pdf#page=14) |
| [Milk-V Mars CM eMMC](https://valleytech-black-wire-guide.pages.dev/?board=milk-v-mars-cm-emmc) | Circuit symbols | — | [PDF 1](https://raw.githubusercontent.com/milkv-mars/mars-files/main/Mars-CM_Hardware_Schematices/Milk-V_Mars-CM_SCH_V1.01_2024-0425_eMMC.pdf#page=14) · [PDF 2](https://raw.githubusercontent.com/milkv-mars/mars-files/main/Mars-CM_Hardware_Schematices/Milk-V_Mars-CM_SCH_V1.0_2023-0905_eMMC.pdf#page=17) |
| [Olimex AM3352-SOM](https://valleytech-black-wire-guide.pages.dev/?board=olimex-am3352-som) | Saved diagram | — | — |
| [Orange Pi CM4](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-cm4) | Review needed | — | — |
| [Orange Pi CM5](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-cm5) | 300 positions | — | — |
| [PINE64 SOQuartz](https://valleytech-black-wire-guide.pages.dev/?board=pine64-soquartz) | Circuit symbols | — | [PDF](https://files.pine64.org/doc/quartz64/SOQuartz_SOM_schematic_v1.1_20210816.pdf#page=18) |
| [Particle B-SoM B404 / B402](https://valleytech-black-wire-guide.pages.dev/?board=particle-b404-b402) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/b404-b402-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/b-series/b404-b402-datasheet/) | — |
| [Particle B-SoM B404X](https://valleytech-black-wire-guide.pages.dev/?board=particle-b404x) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/b404x-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/b-series/b404x-datasheet/) | — |
| [Particle B-SoM B504e](https://valleytech-black-wire-guide.pages.dev/?board=particle-b504e) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/b504-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/b-series/b504-datasheet/) | — |
| [Particle B-SoM B524 / B523](https://valleytech-black-wire-guide.pages.dev/?board=particle-b524-b523) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/b524-b523-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/b-series/b524-b523-datasheet/) | — |
| [Particle E-Series cellular module](https://valleytech-black-wire-guide.pages.dev/?board=particle-e-series) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/e-series-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/e-series/e-series-datasheet/) | — |
| [Particle E404X cellular module](https://valleytech-black-wire-guide.pages.dev/?board=particle-e404x) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/e404x-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/e-series/e404x-datasheet/) | — |
| [Particle M-SoM M404 / M524](https://valleytech-black-wire-guide.pages.dev/?board=particle-m404-m524) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/msom-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/m-series/msom-datasheet/) | — |
| [Particle M-SoM M635e](https://valleytech-black-wire-guide.pages.dev/?board=particle-m635e) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/m635e-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/m-series/m635e-datasheet/) | — |
| [Particle P2 Wi-Fi module](https://valleytech-black-wire-guide.pages.dev/?board=particle-p2) | Saved diagram | [PDF 1](https://docs.particle.io/assets/pdfs/datasheets/p2-datasheet.pdf) · [Source 2](https://docs.particle.io/reference/datasheets/wi-fi/p2-datasheet/) | — |
| [Radxa CM-A7](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm-a7) | 300 positions | — | [PDF](https://dl.radxa.com/cm-a7/hw/radxa_cm_a7_schematic_v1.10.pdf) |
| [Radxa CM-Q64](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm-q64) | Review needed | — | — |
| [Radxa CM3](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm3) | 300 positions | [PDF](https://dl.radxa.com/cm3/docs/radxa_cm3_datasheet.pdf) | [PDF 1](https://dl.radxa.com/cm3/docs/hw/RADXA_CM3_V1.31A_SCH_20221010.pdf) · [PDF 2](https://dl.radxa.com/cm3/docs/v1.321/radxa_cm3_v1.321_schematic.pdf) · [PDF 3](https://dl.radxa.com/cm3/docs/v1.322/radxa_cm3_v1.322_schematic.pdf) |
| [Radxa CM3I](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm3i) | 400 positions | — | [PDF](https://dl.radxa.com/cm3i/docs/hw/radxa_cm3i_v1310_schematic.pdf) |
| [Radxa CM3J](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm3j) | 200 positions | — | [PDF](https://dl.radxa.com/cm3j/docs/hw/radxa_cm3j_schematic_v1.2_20250115.pdf) |
| [Radxa CM3S](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm3s) | 200 positions | — | [PDF 1](https://dl.radxa.com/cm3s/docs/hw/RADXA_CM3S_V1.5_SCH.pdf) · [PDF 2](https://dl.radxa.com/cm3s/docs/hw/SCH_CM3_SODIMM_V1.51.pdf) |
| [Radxa CM4](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm4) | 300 positions | — | [PDF](https://dl.radxa.com/cm4/docs/hw/radxa_cm4_schematic_v1.20.pdf) |
| [Radxa CM5](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm5) | 300 positions | — | [PDF](https://dl.radxa.com/cm5/v2210/radxa_cm5_v2210_schematic.pdf) |
| [Radxa CM5 Lite](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cm5-lite) | Review needed | — | — |
| [Raspberry Pi Compute Module 1](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-1) | Saved diagram | [PDF](https://pip-assets.raspberrypi.com/categories/617-raspberry-pi-compute-module-1/documents/RP-008161-DS-3-cm1-and-cm3-datasheet.pdf) | — |
| [Raspberry Pi Compute Module 3](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-3) | Saved diagram | [PDF](https://pip-assets.raspberrypi.com/categories/617-raspberry-pi-compute-module-1/documents/RP-008161-DS-3-cm1-and-cm3-datasheet.pdf) | — |
| [Raspberry Pi Compute Module 3+](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-3-plus) | Saved diagram | [PDF](https://pip-assets.raspberrypi.com/categories/627-raspberry-pi-compute-module-3/documents/RP-008163-DS-3-cm3-plus-datasheet.pdf) | — |
| [Raspberry Pi Compute Module 4](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-compute-module-4) | Saved diagram | [PDF](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf) | — |
| [Raspberry Pi Compute Module 4S](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-4s) | 200 positions | [PDF](https://pip-assets.raspberrypi.com/categories/793-raspberry-pi-compute-module-4s/documents/RP-008177-DS-5-cm4s-datasheet.pdf) | — |
| [Raspberry Pi Compute Module 5](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-5) | 200 positions | [PDF](https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-9-cm5-datasheet.pdf) | — |
| [Raspberry Pi Compute Module Zero](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-zero) | Saved diagram | [PDF](https://pip-assets.raspberrypi.com/categories/1286-raspberry-pi-compute-module-zero/documents/RP-009251-DS-2-cm0-datasheet.pdf) | — |
| [Seeed Studio SOM STM32MP157C](https://valleytech-black-wire-guide.pages.dev/?board=source-board-b4dea0da76a7bbd456) | Review needed | [PDF](https://files.seeedstudio.com/Bazaar/product_pdf/102110318.pdf) | [PDF](https://files.seeedstudio.com/wiki/Seeed-NPi-STM32MP157C/Hardware/Seeed%20SoM%20-%20STM32MP157C%20v1.0_191212.pdf) |
| [Seeed Studio reComputer RK3576 Module](https://valleytech-black-wire-guide.pages.dev/?board=seeed-studio-recomputer-rk3576-module) | 200 positions | [PDF 1](https://files.seeedstudio.com/Bazaar/product_pdf/100083394.pdf) · [PDF 2](https://files.seeedstudio.com/Bazaar/product_pdf/100027907.pdf) · [PDF 3](https://files.seeedstudio.com/Bazaar/product_pdf/100076682.pdf) | [PDF](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_rk3576_module/reComputer_RK3576_Module_v1.0_260821_sch.pdf#page=20) |
| [Sipeed M0S module](https://valleytech-black-wire-guide.pages.dev/?board=sipeed-m0s-module) | Review needed | — | — |
| [Sipeed Maix M1 / M1W modules](https://valleytech-black-wire-guide.pages.dev/?board=sipeed-maix-m1-m1w) | Review needed | [PDF](https://dl.sipeed.com/fileList/MAIX/HDK/Sipeed-M1%26M1W/Specifications/Sipeed%20M1%20Datasheet%20EN%20V1.12.pdf) | — |
| [Waveshare Core3566](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-other-core3566) | Saved diagram | [PDF](https://files.luckfox.com/wiki/Core3566/Core3566-datasheet.pdf) | — |

## Board documentation audit

3083 listings · 508 with a datasheet · 982 with a schematic · 160 with both. This includes development boards, computers, devices and expansion hardware. The [CSV](../catalog/documentation-coverage.csv) also covers maker listings. Filter by kind, manufacturer, boardDatasheets and schematics. The [endpoint report](../catalog/document-link-audit.json) tracks link responses independently of document identity.

Original drawings by Kal / Valleytech Solutions are CC BY 4.0. Raspberry Pi PDFs are unchanged originals under the license stated in each file. External documents remain with their publishers. Manufacturer-derived assignments have not been bench tested.
