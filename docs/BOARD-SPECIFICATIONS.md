# Board specifications

**Black Wire Technical Reference Guide · First Edition / 2026** · [Download the printable comparison sheets](BOARD-SPECIFICATIONS.pdf) · [Source ledger](../catalog/module-documentation-2026.12.22.json)

Select a model for its guide entry or use the source column to open the relevant manufacturer table or PDF page. These editorial comparisons cover selected processor and memory options. Interface terms identify topics in the source. Confirm the installed options, pin assignments and voltage limits for your revision before wiring.

## Banana Pi

M2 Berry and M2 Ultra share a chip family. Check the board name and memory options before following a connector drawing. R4 Pro users should match the 8X or 4E column.

| Model | Processor or core | Memory | Index terms | Manufacturer source |
|---|---|---|---|---|
| [BPI-3A5000](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-3a5000) | 3A5000 | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-3A5000/BananaPi_BPI-3A5000#_hardware_spec) |
| [BPI-3A6000](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-3a6000) | 3A6000 | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-3A6000/BananaPi_BPI-3A6000#_hardware_spec) |
| [BPI-AI](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-ai) | K210 | Static RAM | SPI, USB | [Table](https://docs.banana-pi.org/en/BPI-AI/BananaPi_BPI-AI#_hardware_spec) |
| [BPI-AI2H](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-ai2h) | RZ/V2H | LPDDR4X | M.2, SPI, GPIO | [Table](https://docs.banana-pi.org/en/BPI-AI2H/BananaPi_BPI-AI2H#_hardware_spec) |
| [BPI-AI2N](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-ai2n) | RZ/V2N | LPDDR4X | M.2, SPI, GPIO | [Table](https://docs.banana-pi.org/en/BPI-AI2N/BananaPi_BPI-AI2N#_hardware_spec) |
| [BPI-AIM7](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-aim7) | RK3588 | LPDDR4X | PCIe, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-AIM7/BananaPi_BPI-AIM7#_hardware_spec) |
| [BPI-CanMV-K230D](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-canmv-k230d) | K230D | LPDDR4 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-CanMV-K230D/BananaPi_BPI-CanMV-K230D-Zero#_hardware_spec) |
| [BPI-F2](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-f2) | iMX6 | DDR3 | PCIe, CAN, UART | [Table](https://docs.banana-pi.org/en/BPI-F2/BananaPi_BPI-F2#_hardware_spec) |
| [BPI-F2P](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-f2p) | SP7021 | DDR3 | UART, GPIO, HDMI | [Table](https://docs.banana-pi.org/en/BPI-F2P/BananaPi_BPI-F2P#_hardware_spec) |
| [BPI-F2S](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-f2s) | SP7021 | DDR3 | UART, GPIO, HDMI | [Table](https://docs.banana-pi.org/en/BPI-F2S/BananaPi_BPI-F2S#_hardware_spec) |
| [BPI-F3](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-f3) | SpacemiT K1 | LPDDR4 | PCIe, M.2, SPI | [Table](https://docs.banana-pi.org/en/BPI-F3/BananaPi_BPI-F3#_hardware_spec) |
| [BPI-F4](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-f4) | SP7350 | LPDDR4 | HDMI, microSD, Ethernet | [Table](https://docs.banana-pi.org/en/BPI-F4/BananaPi_BPI-F4#_hardware_spec) |
| [BPI-Forge1](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-forge1) | RK3506J | DDR3L | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-Forge1/BananaPi_BPI-Forge1#_hardware_specifications) |
| [BPI-KVM](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-kvm) | RK3568 | DDR4 | HDMI, USB | [Table](https://docs.banana-pi.org/en/BPI-KVM/BananaPi_BPI-KVM#_hardware_spec) |
| [BPI-M1](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m1) | A20 | DDR3 | CAN, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-M1/BananaPi_BPI-M1#_hardware_spec) |
| [BPI-M1 Plus](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m1-plus) | A20 | DDR3 | CAN, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-M1_Plus/BananaPi_BPI-M1_Plus#_hardware_spec) |
| [BPI-M1S](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m1s) | RK3528 | LPDDR4X | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M1S/BananaPi_BPI-M1S#_hardware_spec) |
| [BPI-M2 Berry](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-berry) | A40i/R40/V40 | DDR3 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M2_Berry/BananaPi_BPI-M2_Berry#_hardware_spec) |
| [BPI-M2 Magic](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-magic) | R16 | LPDDR3 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M2_Magic/BananaPi_BPI-M2_Magic#_hardware_spec) |
| [BPI-M2 Plus](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-plus) | H3 | DDR3 | GPIO, HDMI, Ethernet | [Table](https://docs.banana-pi.org/en/BPI-M2_Plus/BananaPi_BPI-M2_Plus#_hardware_spec) |
| [BPI-M2 Pro](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-pro) | S905X3 | LPDDR4 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M2_Pro/BananaPi_BPI-M2_Pro#_hardware_spec) |
| [BPI-M2 Super](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-super) | A311D | LPDDR4 | PCIe, GPIO, HDMI | [Table](https://docs.banana-pi.org/en/BPI-M2_Super/BananaPi_BPI-M2_Super#_hardware_spec) |
| [BPI-M2 Ultra](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-ultra) | A40i/R40/V40 | DDR3 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M2_Ultra/BananaPi_BPI-M2_Ultra#_hardware_spec) |
| [BPI-M2 Zero](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2-zero) | H3/H2+ | DDR3 | UART, GPIO, HDMI | [Table](https://docs.banana-pi.org/en/BPI-M2_Zero/BananaPi_BPI-M2_Zero#_hardware_spec) |
| [BPI-M2C](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m2c) | UIS7885 | LPDDR4X | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M2C/BananaPi_BPI-M2C#_hardware_spec) |
| [BPI-M3](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m3) | A83T | LPDDR3 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M3/BananaPi_BPI-M3#_hardware_spec) |
| [BPI-M4](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m4) | RTD1395 | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-M4/BananaPi_BPI-M4#_hardware_spec) |
| [BPI-M4 Berry](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m4-berry) | H618 | LPDDR4 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M4_Berry/BananaPi_BPI-M4_Berry#_hardware_spec) |
| [BPI-M4 Zero](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m4-zero) | H618 | LPDDR4 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M4_Zero/BananaPi_BPI-M4_Zero#_hardware_spec) |
| [BPI-M4S](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m4s) | RK3568B2 | LPDDR4X | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-M4S/BananaPi_BPI-M4S#_hardware_spec) |
| [BPI-M5](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m5) | S905X3 | LPDDR4 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M5/BananaPi_BPI-M5#_hardware_spec) |
| [BPI-M6](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m6) | VS680 | LPDDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-M6/BananaPi_BPI-M6#_hardware_spec) |
| [BPI-M7](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m7) | RK3588 | LPDDR4/LPDDR4X | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-M7/BananaPi_BPI-M7#_hardware_specifications) |
| [BPI-M7S](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m7s) | RK3588S | LPDDR4/LPDDR4X | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M7S/BananaPi_BPI-M7S#_hardware_spec) |
| [BPI-M8](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m8) | A733 | LPDDR5 | PCIe, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-M8/BananaPi_BPI-M8#_hardware_specifications) |
| [BPI-M64](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-m64) | Cortex-A53 | LPDDR3 | UART, I2C, SPI | [Table](https://docs.banana-pi.org/en/BPI-M64/BananaPi_BPI-M64#_hardware_spec) |
| [BPI-P2 Pro](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-p2-pro) | RK3308B-S | 512 MB | UART, GPIO, USB | [Table](https://docs.banana-pi.org/en/BPI-P2_Pro/BananaPi_BPI-P2_Pro#_hardware_spec) |
| [BPI-P2 Zero](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-p2-zero) | H3/H2+ | DDR3 | UART, GPIO, HDMI | [Table](https://docs.banana-pi.org/en/BPI-P2_Zero/BananaPi_BPI-P2_Zero#_hardware_spec) |
| [BPI-R1](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r1) | A20 | DDR3 | CAN, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-R1/BananaPi_BPI-R1#_hardware_spec) |
| [BPI-R2](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r2) | MT7623N | DDR3 | PCIe, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-R2/BananaPi_BPI-R2#_hardware_spec) |
| [BPI-R2 Pro](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r2-pro) | RK3568 | LPDDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-R2_Pro/BananaPi_BPI-R2_Pro#_hardware_spec) |
| [BPI-R3](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r3) | MT7986 | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-R3/BananaPi_BPI-R3#_hardware_spec) |
| [BPI-R3 Mini](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r3-mini) | MT7986A | DDR4 | PCIe, M.2, SPI | [Table](https://docs.banana-pi.org/en/BPI-R3_Mini/BananaPi_BPI-R3_Mini#_hardware_spec) |
| [BPI-R4](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r4) | MT7988A | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-R4/BananaPi_BPI-R4#_hardware_spec) |
| [BPI-R4 Lite](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r4-lite) | MT7987A | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-R4_Lite/BananaPi_BPI-R4_Lite#_hardware_spec) |
| [BPI-R4 Mini](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r4-mini) | MT7987A | DDR4 | PCIe, M.2, USB | [Table](https://docs.banana-pi.org/en/BPI-R4_Mini/BananaPi_BPI-R4_Mini#_hardware_spec) |
| [BPI-R4 Pro](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r4-pro) | MT7988A | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-R4_Pro/BananaPi_BPI-R4_Pro#_hardware_spec) |
| [BPI-R64](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-r64) | MT7622 | DDR3 | PCIe, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-R64/BananaPi_BPI-R64#_hardware_spec) |
| [BPI-RT2](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-rt2) | RTL8198D | DDR3 | SPI, Ethernet, USB | [Table](https://docs.banana-pi.org/en/BPI-RT2/BananaPi_BPI-RT2#_hardware_spec) |
| [BPI-RV2](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-rv2) | SF21H8898 | DDR3 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-RV2/BananaPi_BPI-RV2#_hardware_spec) |
| [BPI-S64 Core](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-s64-core) | S700 | LPDDR3 | GPIO | [Table](https://docs.banana-pi.org/en/BPI-S64_Core/BananaPi_BPI-S64_Core#_hardware_spec) |
| [BPI-Secure-Pi](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-secure-pi) | MH1905 | DDR3L | GPIO, HDMI, Ethernet | [Table](https://docs.banana-pi.org/en/BPI-Secure-Pi/BananaPi_Secure-Pi#_hardware_spec) |
| [BPI-W2](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-w2) | RTD1296 | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/BPI-W2/BananaPi_BPI-W2#_hardware_spec) |
| [BPI-W3](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-w3) | RK3588 | LPDDR4 | PCIe, UART, I2C | [Table](https://docs.banana-pi.org/en/BPI-W3/BananaPi_BPI-W3#_bpi_w3) |
| [BPI-WiFi5](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-wifi5) | SF19A2890S2 | DDR2 | Board details | [Table](https://docs.banana-pi.org/en/BPI-WiFi5/BananaPi_BPI-WiFi5_Router#_hardware_spec) |
| [OpenWRT-One](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-openwrt-one) | MT7981B | DDR4 | PCIe, M.2, UART | [Table](https://docs.banana-pi.org/en/OpenWRT-One/BananaPi_OpenWRT-One#_hardware_spec) |

## FriendlyELEC

The M4, M5 and R4S have multiple configurations. Confirm the capacity and memory type on the board label. A shared family manual can cover several assemblies.

| Model | Processor or core | Memory | Index terms | Manufacturer source |
|---|---|---|---|---|
| [NanoPC-T2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t2) | S5P4418 | DDR3 | GPIO, HDMI, Ethernet | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T2#Hardware_Spec) |
| [NanoPC-T3](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t3) | S5P6818 | DDR3 | GPIO, HDMI, Ethernet | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T3#Hardware_Spec) |
| [NanoPC-T3 Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t3-plus) | S5P6818 | DDR3 | GPIO, HDMI, microSD | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T3_Plus#Hardware_Spec) |
| [NanoPC-T4](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t4) | RK3399 | LPDDR3 | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T4#Hardware_Spec) |
| [NanoPC-T6](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t6) | RK3588 | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T6#Hardware_Spec) |
| [NanoPC-T6 LTS](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t6-lts) | RK3588 | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T6#Hardware_Spec) |
| [NanoPC-T6 Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopc-t6-plus) | RK3588 | LPDDR5 | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T6_Plus#Hardware_Spec) |
| [NanoPi 2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-2) | S5P4418 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_2#Features) |
| [NanoPi 2 Fire](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-2-fire) | S5P4418 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_2_Fire#Hardware_Spec) |
| [NanoPi A64](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-a64) | A64 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_A64#Hardware_Spec) |
| [NanoPi Duo](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-duo) | H2+ | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo#Hardware_Spec) |
| [NanoPi Duo2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-duo2) | H3 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Duo2#Hardware_Spec) |
| [NanoPi Fire2A](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-fire2a) | S5P4418 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Fire2A#Hardware_Spec) |
| [NanoPi Fire3](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-fire3) | S5P6818 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Fire3#Hardware_Spec) |
| [NanoPi K1 Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-k1-plus) | H5 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_K1_Plus#Hardware_Spec) |
| [NanoPi K2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-k2) | S905 | DDR3 | UART, I2C, GPIO | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_K2#Hardware_Spec) |
| [NanoPi M1](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m1) | H3 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M1#Hardware_Spec) |
| [NanoPi M1 Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m1-plus) | H3 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M1_Plus#Hardware_Spec) |
| [NanoPi M2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m2) | S5P4418 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M2#Hardware_Spec) |
| [NanoPi M2A](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m2a) | S5P4418 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M2A#Hardware_Spec) |
| [NanoPi M3](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m3) | S5P6818 | DDR3 | GPIO, HDMI, microSD | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M3#Hardware_Spec) |
| [NanoPi M4 2GB](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m4-2gb) | RK3399 | DDR3 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M4#Hardware_Spec) |
| [NanoPi M4 4GB](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m4-4gb) | RK3399 | LPDDR3 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M4#Hardware_Spec) |
| [NanoPi M4B](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m4b) | RK3399 | DDR3 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M4B#Hardware_Spec) |
| [NanoPi M4V2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m4v2) | RK3399 | LPDDR4 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M4V2#Hardware_Spec) |
| [NanoPi M5 LPDDR4X](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m5-lpddr4x) | RK3576 | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M5#Hardware_Spec) |
| [NanoPi M5 LPDDR5](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m5-lpddr5) | RK3576 | LPDDR5 | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M5#Hardware_Spec) |
| [NanoPi M6](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m6) | RK3588S | LPDDR5 | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M6#Hardware_Spec) |
| [NanoPi M6V2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-m6v2) | RK3588S | LPDDR5 | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M6V2#Hardware_Spec) |
| [NanoPi NEO](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo) | H3 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO#Hardware_Spec) |
| [NanoPi NEO2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo2) | H5 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO2#Hardware_Spec) |
| [NanoPi NEO2 Black](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo2-black) | H5 | DDR3 | UART, I2C, GPIO | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO2_Black#Hardware_Spec) |
| [NanoPi NEO3](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo3) | RK3328 | DDR4 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO3#Hardware_Spec) |
| [NanoPi NEO3 Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo3-plus) | RK3528A | LPDDR4 | UART, GPIO, microSD | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO3_Plus#Hardware_Spec) |
| [NanoPi NEO4](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo4) | RK3399 | DDR3 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO4#Hardware_Spec) |
| [NanoPi NEO Air](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo-air) | H3 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO_Air#Hardware_Spec) |
| [NanoPi NEO Core](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo-core) | H3 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO_Core#Hardware_Spec) |
| [NanoPi NEO Core2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo-core2) | H5 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO_Core2#Hardware_Spec) |
| [NanoPi NEO Plus2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-neo-plus2) | H5 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_NEO_Plus2#Hardware_Spec) |
| [NanoPi R1](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r1) | H3 | DDR3 | UART, microSD, Ethernet | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R1#Hardware_Spec) |
| [NanoPi R1S-H3](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r1s-h3) | H3 | DDR3 | microSD, Ethernet, USB | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R1S-H3#Hardware_Spec) |
| [NanoPi R1S-H5](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r1s-h5) | H5 | DDR3 | microSD, Ethernet, USB | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R1S-H5#Hardware_Spec) |
| [NanoPi R2C](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r2c) | RK3328 | DDR4 | microSD, Ethernet, USB | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R2C#Hardware_Spec) |
| [NanoPi R2C Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r2c-plus) | RK3328 | DDR4 | microSD, Ethernet, USB | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R2C_Plus#Hardware_Spec) |
| [NanoPi R2S](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r2s) | RK3328 | DDR4 | microSD, Ethernet, USB | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R2S#Hardware_Spec) |
| [NanoPi R2S Plus](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r2s-plus) | RK3328 | DDR4 | M.2, UART, GPIO | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R2S_Plus#Hardware_Spec) |
| [NanoPi R3S LTS](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r3s-lts) | RK3566 | LPDDR4X | PCIe, HDMI, microSD | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R3S#Hardware_Spec) |
| [NanoPi R4S 1GB](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r4s-1gb) | RK3399 | DDR3 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R4S#Hardware_Spec) |
| [NanoPi R4S 4GB](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r4s-4gb) | RK3399 | LPDDR4 | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R4S#Hardware_Spec) |
| [NanoPi R4SE](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r4se) | RK3399 | LPDDR4 | PCIe, UART, GPIO | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R4SE#Hardware_Spec) |
| [NanoPi R5C](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r5c) | RK3568B2 | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R5C#Hardware_Spec) |
| [NanoPi R5S](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r5s) | RK3568B2 | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R5S#Hardware_Spec) |
| [NanoPi R6C](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r6c) | RK3588S | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R6C#Hardware_Spec) |
| [NanoPi R6S](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r6s) | RK3588S | LPDDR4X | PCIe, UART, I2C | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R6S#Hardware_Spec) |
| [NanoPi R28S](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r28s) | RK3528A | LPDDR4 | UART, GPIO, microSD | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R28S#Hardware_Spec) |
| [NanoPi R76S](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-r76s) | RK3576 | LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_R76S#Hardware_Spec) |
| [NanoPi S2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-s2) | S5P4418 | DDR3 | UART, I2C, SPI | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_S2#Hardware_Spec) |
| [NanoPi Zero2](https://valleytech-black-wire-guide.pages.dev/?board=friendlyelec-nanopi-zero2) | RK3528A | LPDDR4/LPDDR4X | PCIe, M.2, UART | [Table](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_Zero2#Hardware_Spec) |

## Orange Pi

Look for the full suffix and board revision on the PCB. The 3B revisions share a hardware table. Match the actual board before using a header drawing.

| Model | Processor or core | Memory | Index terms | Manufacturer source |
|---|---|---|---|---|
| [Orange Pi 2G-IoT](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-2g-iot) | Cortex-A5 | LPDDR2 | UART, GPIO, USB | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_2G-IoT#Hardware.C2.A0specification) |
| [Orange Pi 3](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-3) | H6 | LPDDR3 | Board details | [PDF p. 4](https://www.orangepi.net/assets/manuals/orange%20pi%203%20user%20manual-v_1.2.pdf#page=4) |
| [Orange Pi 3 LTS](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-3-lts) | H6 | LPDDR3 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_3_LTS#Hardware_specification) |
| [Orange Pi 3B V1.1.1](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-3b-v1-1-1) | RK3566 | LPDDR4/4X | PCIe, M.2, UART | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_3B#Hardware_Features_of_Orange_Pi_3B) |
| [Orange Pi 3B V2.1](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-3b-v2-1) | RK3566 | LPDDR4/4X | PCIe, M.2, UART | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_3B#Hardware_Features_of_Orange_Pi_3B) |
| [Orange Pi 3G- IoT -A](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-3g-iot-a) | MT6572 | 256MB DDR2 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_3G-_IoT_-A#Orange_Pi_3G-IoT_Hardware_Specification) |
| [Orange Pi 3G- IoT -B](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-3g-iot-b) | MT6572 | 512MB DDR2 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_3G-_IoT_-B#Orange_Pi_3G-IoT_Hardware_Specification) |
| [Orange Pi 4](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-4) | RK3399 | LPDDR4 | PCIe, UART, I2C | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_4#Hardware_Specification) |
| [Orange Pi 4 LTS](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-4-lts) | RK3399 | LPDDR4 | PCIe, UART, I2C | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_4_LTS#Hardware_specification) |
| [Orange Pi 4 Pro](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-4-pro) | A733 | LPDDR5 | PCIe, M.2, SPI | [PDF p. 9](https://www.orangepi.net/assets/manuals/OrangePi_4_Pro_A733_User%20Manual_v1.4.pdf#page=9) |
| [Orange Pi 4A](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-4a) | T527 | LPDDR4/4X | PCIe, M.2, UART | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_4A#Hardware_Features_of_Orange_Pi_4A) |
| [Orange Pi 4B](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-4b) | RK3399 | LPDDR4 | PCIe, UART, I2C | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_4B#Orange_Pi_4B_Hardware_Specification) |
| [Orange Pi 4G- IoT](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-4g-iot) | MT6737 | DDR3 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_4G-_IoT#Orange_Pi_4G-IoT_Hardware_Specification) |
| [Orange Pi 5 Max](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-5-max) | RK3588 | LPDDR5 | PCIe, M.2, UART | [PDF p. 12](https://www.orangepi.net/assets/manuals/OrangePi_5_Max_RK3588_User%20Manual_v1.3.pdf#page=12) |
| [Orange Pi 5 Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-5-plus) | RK3588 | 4GB/8GB/16GB/32GB | PCIe, M.2, CAN | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_5_Plus#Hardware_Specifications_of_Orange_Pi_5_Plus) |
| [Orange Pi 5 Pro](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-5-pro) | RK3588S | LPDDR5 | PCIe, M.2, HDMI | [PDF p. 12](https://www.orangepi.net/assets/manuals/OrangePi_5_Pro_RK3588S_User%20Manual_v1.3.pdf#page=12) |
| [Orange Pi 5 Ultra](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-5-ultra) | RK3588 | LPDDR5 | PCIe, M.2, CAN | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_5_Ultra#Orange_Pi_5_Ultra_hardware_features) |
| [Orange Pi 5B](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-5b) | RK3588S | LPDDR4/4X | CAN, UART, I2C | [PDF p. 11](https://www.orangepi.net/assets/manuals/OrangePi_5B_RK3588S_User%20Manual_v1.5.1.pdf#page=11) |
| [Orange Pi 6 Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-6-plus) | Cortex-A720 | LPDDR5 | PCIe, M.2, SPI | [PDF p. 9](https://mobismart.ru/wp-content/uploads/2026/10/orangepi_6_plus_cix_linux-system_user-manual_v0.7.pdf#page=9) |
| [Orange Pi 800](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-800) | RK3399 | LPDDR4 | GPIO, HDMI, Ethernet | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_800#Uses) |
| [Orange Pi CM4](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-cm4) | RK3566 | LPDDR4/4X | PCIe, SPI, HDMI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_CM4#Hardware_specifications_of_Orange_Pi_CM4_core_board) |
| [Orange Pi i96](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-i96) | RDA8810PL | LPDDR2 | UART, GPIO, USB | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_i96#Hardware.C2.A0Specification) |
| [Orange Pi Lite](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-lite) | H3 | DDR3 | UART, HDMI, USB | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Lite#Hardware_features_of_Orange_Pi_Lite) |
| [Orange Pi Lite 2](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-lite-2) | H6 | LPDDR3 | Board details | [PDF p. 4](https://www.orangepi.net/assets/manuals/orange%20pi%20%20lite2%20user%20manual%20v1_2.pdf#page=4) |
| [Orange Pi One](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-one) | H3 | DDR3 | UART, HDMI, Ethernet | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_One#Hardware_features_of_Orange_Pi_One) |
| [Orange Pi One Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-one-plus) | H6 | LPDDR3 | Board details | [PDF p. 4](https://www.orangepi.net/assets/manuals/OrangePi%20One_Plus_User%20Manual%20_v1.2.pdf#page=4) |
| [Orange Pi PC](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-pc) | H3 | DDR3 | UART, HDMI, Ethernet | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_PC#Orange_Pi_PC_Hardware_Specification) |
| [Orange Pi PC 2](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-pc-2) | H5 | DDR3 | UART, GPIO, HDMI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_PC_2#Hardware_specification_of_Orange_Pi_PC2) |
| [Orange Pi PC Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-pc-plus) | H3 | DDR3 | UART, HDMI, Ethernet | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_PC_Plus#Hardware_Specification) |
| [Orange Pi Plus 2E](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-plus-2e) | H3 | DDR3 | UART, GPIO, HDMI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Plus_2E#Hardware_specification_of_Orange_Pi_Plus_2E) |
| [Orange Pi Prime](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-prime) | H5 | DDR3 | UART, GPIO, HDMI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Prime#Hardware_specification_of_Orange_Pi_Prime) |
| [Orange Pi R1](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-r1) | H2 | DDR3 | UART, SPI, GPIO | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_R1#Hardware_specification_of_Orange_Pi_R1) |
| [Orange Pi R1 Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-r1-plus) | RK3328 | DDR4 | UART, SPI, GPIO | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_R1_Plus#Hardware_features_of_Orange_Pi_R1_Plus) |
| [Orange Pi R1 Plus LTS](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-r1-plus-lts) | RK3328 | LPDDR3 | UART, SPI, GPIO | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_R1_Plus_LTS#Hardware_features_of_Orange_Pi_R1_Plus_LTS) |
| [Orange Pi R2S](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-r2s) | X1 | LPDDR4X | PCIe, UART, Ethernet | [PDF p. 7](https://www.orangepi.net/assets/manuals/OrangePi_R2S_X1_User%20Manual_v1.0.pdf#page=7) |
| [Orange Pi RK3399](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-rk3399) | RK3399 | DDR3 | PCIe, UART, I2C | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_RK3399#Orange_Pi_RK3399_Hardware_specification) |
| [Orange Pi RV2](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-rv2) | RISC-V | LPDDR4X | PCIe, M.2, CAN | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_RV2#Hardware_Features_of_Orange_Pi_RV2) |
| [Orange Pi Win](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-win) | A64 | DDR3 | Board details | [PDF p. 3](https://www.orangepi.net/assets/manuals/OrangePi%20Win_A64%20User%20Manual_v0.9.1.pdf#page=3) |
| [Orange Pi Win Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-win-plus) | A64 | DDR3 | UART, GPIO, HDMI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Win_Plus#Hardware_specification_of_Orange_Pi_Win.2FWin_Plus) |
| [Orange Pi Zero](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero) | H2 | DDR3 | UART, GPIO, Ethernet | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero#Hardware_specification_of_Orange_Pi_Zero) |
| [Orange Pi Zero 2](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero-2) | H616 | DDR3 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero_2#Hardware_Features_of_Orange_Pi_Zero_2) |
| [Orange Pi Zero 2W](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero-2w) | H618 | LPDDR4 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero_2W#Hardware_features_of_Orange_Pi_Zero_2w) |
| [Orange Pi Zero 3](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero-3) | H618 | LPDDR4 | UART, I2C, SPI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero_3#Hardware_Features_of_Orange_Pi_Zero_3) |
| [Orange Pi Zero 3W](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-zero-3w) | A733 | LPDDR5 | HDMI, USB | [PDF p. 9](https://cdn.promelec.ru/upload/items/2026/10/22/OrangePi_Zero3W_A733_User%20Manual_v1.0.pdf#page=9) |
| [Orange Pi Zero 4](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-zero-4) | A733 | LPDDR5 | HDMI, Ethernet, USB | [PDF p. 9](https://www.orangepi.net/assets/manuals/OrangePi_Zero4_A733_User%20Manual_v1.0.pdf#page=9) |
| [Orange Pi Zero LTS](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero-lts) | H2 | DDR3 | UART, GPIO, Ethernet | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero_LTS#Hardware_specification_of_Orange_Pi_Zero_LTS) |
| [Orange Pi Zero Plus](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero-plus) | H5 | DDR3 | UART, SPI, GPIO | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero_Plus#Hardware_specification_of_Orange_Pi_Zero_Plus) |
| [Orange Pi Zero Plus 2](https://valleytech-black-wire-guide.pages.dev/?board=orange-pi-other-sbc-zero-plus-2) | Cortex-A53 | DDR3 | UART, GPIO, HDMI | [Table](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_Zero_Plus_2#Hardware_specification_of_Orange_Pi_Zero_Plus2) |

## Radxa

The fitted module can determine the processor and RAM. For the C200, check the Orin module as well as the carrier. A product brief may list multiple configurations.

| Model | Processor or core | Memory | Index terms | Manufacturer source |
|---|---|---|---|---|
| [C200](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-c200) | Orin | LPDDR5 | Board details | [PDF p. 6](https://dl.radxa.com/c200/docs/radxa_c200_orin_developer_kit_product_brief_en.pdf#page=6) |
| [Cubie A5E](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-cubie-a5e) | A527/T527 | LPDDR4X | PCIe, M.2, SPI | [PDF pp. 4-5](https://dl.radxa.com/cubie/a5e/radxa_cubie_a5e_product_brief.pdf#page=4) |
| [Cubie A7A](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-cubie-a7a) | A733 | LPDDR5 | PCIe, SPI, HDMI | [PDF pp. 4-5](https://dl.radxa.com/cubie/a7a/docs/radxa_cubie_a7a_product_brief.pdf#page=4) |
| [Cubie A7S](https://valleytech-black-wire-guide.pages.dev/?board=radxa-cubie-a7s) | A733 | LPDDR5 | PCIe, GPIO, microSD | [PDF p. 5](https://dl.radxa.com/cubie/a7s/docs/radxa_cubie_a7s_product_brief.pdf#page=5) |
| [Cubie A7Z](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-cubie-a7z) | A733 | LPDDR4/4X | PCIe, GPIO, HDMI | [PDF p. 7](https://dl.radxa.com/cubie/a7z/docs/radxa_cubie_a7z_product_brief.pdf#page=7) |
| [Dragon Q6A](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-dragon-q6a) | QCS6490 | LPDDR5 | SPI, HDMI | [PDF p. 5](https://dl.radxa.com/q6a/docs/radxa_dragon_q6a_product_brief.pdf#page=5) |
| [Dragon Q8B](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-dragon-q8b) | 8cx Gen 3 | LPDDR4X | SPI | [PDF p. 5](https://dl.radxa.com/dragon/q8b/docs/radxa_dragon_q8b_product_brief_en.pdf#page=5) |
| [E24C](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-e24c) | RK3528A | LPDDR4 | M.2, UART, Ethernet | [PDF p. 5](https://dl.radxa.com/e/e24c/docs/rad-doc-0116_radxa_e24c_product_brief__revision_1.1_gc0fb69b.pdf#page=5) |
| [Orion O6](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-orion-o6) | CIX P1 | LPDDR5 | HDMI, USB | [PDF p. 5](https://dl.radxa.com/orion/o6/docs/radxa_orion_o6_product_brief.pdf#page=5) |
| [ROCK 4D](https://valleytech-black-wire-guide.pages.dev/?board=radxa-other-sbc-rock-4d) | RK3576 | LPDDR5 | HDMI, microSD | [PDF p. 5](https://dl.radxa.com/rock4/4d/docs/radxa_rock4d_product_brief.pdf#page=5) |
| [ROCK 5B](https://valleytech-black-wire-guide.pages.dev/?board=radxa-rock-5b) | RK3588 | LPDDR4X | HDMI, microSD, USB | [PDF p. 6](https://dl.radxa.com/rock5/5b/docs/hw/radxa_rock5b_product_brief_Revision_1.2.pdf#page=6) |
| [ROCK 5B+](https://valleytech-black-wire-guide.pages.dev/?board=radxa-rock-5b-plus) | RK3588 | LPDDR5 | HDMI, USB | [PDF p. 5](https://dl.radxa.com/rock5/5b%2B/docs/radxa_rock5bp_product_brief.pdf#page=5) |
| [SiRider S1](https://valleytech-black-wire-guide.pages.dev/?board=radxa-sirider-s1) | SE1000 | LPDDR5 | PCIe, M.2, HDMI | [PDF pp. 4-5](https://dl.radxa.com/sirider/s1/radxa_sirider_s1_product_brief.pdf#page=4) |
| [Radxa X2L](https://valleytech-black-wire-guide.pages.dev/?board=radxa-x2l) | J4125 | LPDDR4 | M.2, HDMI, Ethernet | [PDF p. 5](https://dl.radxa.com/x/x2l/radxa_x2l_product_brief.pdf#page=5) |
| [Radxa X4](https://valleytech-black-wire-guide.pages.dev/?board=radxa-x4) | Intel N100 | LPDDR5 | PCIe, M.2, SPI | [PDF pp. 4-5](https://dl.radxa.com/x/x4/radxa_x4_product_brief.pdf#page=4) |
| [X5](https://valleytech-black-wire-guide.pages.dev/?board=radxa-x5) | N150 | LPDDR5 | PCIe, M.2, SPI | [PDF pp. 4-5](https://dl.radxa.com/x/x5/docs/radxa_x5_product_brief.pdf#page=4) |

## Raspberry Pi

The GPIO header and underside test points use separate numbering systems. Check the square pin 1 marker for the header and the printed PP or TP number for each pad.

| Model | Processor or core | Memory | Index terms | Manufacturer source |
|---|---|---|---|---|
| [Raspberry Pi 3 Model A+](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-3-model-a) | BCM2837B0 | LPDDR2 | GPIO, HDMI, microSD | [PDF p. 3](https://datasheets.raspberrypi.com/rpi3/raspberry-pi-3-a-plus-product-brief.pdf#page=3) |
| [Raspberry Pi 3 Model B+](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-3-model-b) | BCM2837B0 | 1GB | GPIO, HDMI, microSD | [PDF p. 3](https://datasheets.raspberrypi.com/rpi3/raspberry-pi-3-b-plus-product-brief.pdf#page=3) |
| [Raspberry Pi 5](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-5) | BCM2712 | LPDDR4X | PCIe, M.2, GPIO | [PDF p. 3](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf#page=3) |
| [Raspberry Pi 500 Plus](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-500-plus) | Cortex-A76 | LPDDR4X | M.2, GPIO, HDMI | [PDF p. 3](https://pip-assets.raspberrypi.com/categories/1271-raspberry-pi-500/documents/RP-009158-MM-8-Raspberry%20Pi%20500_%20product%20brief.pdf#page=3) |
| [Raspberry Pi Zero 2 W](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-zero-2-w) | BCM2710A1 | LPDDR2 | HDMI, microSD, USB | [PDF p. 3](https://pip-assets.raspberrypi.com/categories/584-raspberry-pi-zero-2-w/documents/RP-008359-DS-1-raspberry-pi-zero-2-w-product-brief.pdf#page=3) |
