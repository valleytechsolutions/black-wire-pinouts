# Compute Module 4

**Raspberry Pi** · BCM2711

Revision: Compute Module 4 · PCB revision unconfirmed

Coverage: Underside. Flip Figure 4 left to right and rotate clockwise. Both connectors sit closer to the bottom end. 200 numbered contacts in two views. Check reserved contacts, GPIO reference and Lite-only routes.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-raspberry-pi-sbc-compute-module-4)

Architecture: **ARM**

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer source (recorded link)](https://www.raspberrypi.com/products/compute-module-4/)

- **datasheet / board**: [Compute Module 4 datasheet](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf) · [saved document](../../../../library/media/d6946f8bb3e0276defa95b99b9d402a01a4805d3de02d53f835e93044ea7af97.pdf)

Underside. Flip Figure 4 left to right and rotate clockwise. Both connectors sit closer to the bottom end. 200 numbered contacts in two views. Check reserved contacts, GPIO reference and Lite-only routes.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf)

## Contacts 1–100

These are module contacts. Carrier sockets mirror the mating face. Align both corner numbers before connecting. Reserve pins 76, 104 and 106. SD clock, command and data are Lite only. Confirm GPIO_VREF at pin 78. Alternate signals require software selection.

Back facing you. Shorter end margin down. Read the right connector top to bottom. Odd numbers are on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground return. |  |
| GND / 2 | Ground return. |  |
| Ethernet_Pair3_P / 3 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| Ethernet_Pair1_P / 4 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| Ethernet_Pair3_N / 5 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| Ethernet_Pair1_N / 6 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| GND / 7 | Ground return. |  |
| GND / 8 | Ground return. |  |
| Ethernet_Pair2_N / 9 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| Ethernet_Pair0_N / 10 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| Ethernet_Pair2_P / 11 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| Ethernet_Pair0_P / 12 | Ethernet differential pair. Route through Ethernet magnetics. |  |
| GND / 13 | Ground return. |  |
| GND / 14 | Ground return. |  |
| Ethernet_nLED3 / 15 | Ethernet activity LED. Active low. |  |
| Ethernet_SYNC_IN / 16 | IEEE 1588 synchronization input. |  |
| Ethernet_nLED2 / 17 | Ethernet speed LED. Active low. |  |
| Ethernet_SYNC_OUT / 18 | IEEE 1588 synchronization output. |  |
| Ethernet_nLED1 / 19 | Ethernet speed LED. Active low. |  |
| EEPROM_nWP / 20 | Boot EEPROM write protection. Leave floating for normal use. |  |
| Pi_nLED_Activity / 21 | System activity LED output. |  |
| GND / 22 | Ground return. |  |
| GND / 23 | Ground return. |  |
| GPIO26 / 24 | Digital I/O. ALT0 SD0_DAT2, ALT3 SD1_DAT2, ALT4 ARM_TDI, ALT5 SPI5_CE1_N · JTAG |  |
| GPIO21 / 25 | Digital I/O. ALT0 PCM_DOUT, ALT3 SPI6_SCLK, ALT4 SPI1_SCLK, ALT5 GPCLK1 |  |
| GPIO19 / 26 | Digital I/O. ALT0 PCM_FS, ALT3 SPI6_MISO, ALT4 SPI1_MISO, ALT5 PWM0_1 |  |
| GPIO20 / 27 | Digital I/O. ALT0 PCM_DIN, ALT3 SPI6_MOSI, ALT4 SPI1_MOSI, ALT5 GPCLK0 |  |
| GPIO13 / 28 | Digital I/O. ALT0 PWM0_1, ALT3 SPI5_MISO, ALT4 RXD5, ALT5 SCL5 · I²C · UART |  |
| GPIO16 / 29 | Digital I/O. ALT3 CTS0, ALT4 SPI1_CE2_N, ALT5 CTS1 · UART |  |
| GPIO6 / 30 | Digital I/O. ALT0 GPCLK2, ALT3 SPI4_MOSI, ALT4 CTS3, ALT5 SDA4 · I²C · UART |  |
| GPIO12 / 31 | Digital I/O. ALT0 PWM0_0, ALT3 SPI5_CE0_N, ALT4 TXD5, ALT5 SDA5 · I²C · UART |  |
| GND / 32 | Ground return. |  |
| GND / 33 | Ground return. |  |
| GPIO5 / 34 | Digital I/O. ALT0 GPCLK1, ALT3 SPI4_MISO, ALT4 RXD3, ALT5 SCL3 · I²C · UART |  |
| ID_SC / 35 | GPIO1 · ID EEPROM bus. Check carrier use. ALT0 SCL0, ALT3 SPI3_MISO, ALT4 RXD2, ALT5 SCL6 · I²C · UART |  |
| ID_SD / 36 | GPIO0 · ID EEPROM bus. Check carrier use. ALT0 SDA0, ALT3 SPI3_CE0_N, ALT4 TXD2, ALT5 SDA6 · I²C · UART |  |
| GPIO7 / 37 | Digital I/O. ALT0 SPI0_CE1_N, ALT3 SPI4_SCLK, ALT4 RTS3, ALT5 SCL4 · I²C · UART |  |
| GPIO11 / 38 | Digital I/O. ALT0 SPI0_SCLK, ALT4 RTS4, ALT5 SCL5 · I²C · UART |  |
| GPIO8 / 39 | Digital I/O. ALT0 SPI0_CE0_N, ALT4 TXD4, ALT5 SDA4 · I²C · UART |  |
| GPIO9 / 40 | Digital I/O. ALT0 SPI0_MISO, ALT4 RXD4, ALT5 SCL4 · I²C · UART |  |
| GPIO25 / 41 | Digital I/O. ALT0 SD0_DAT1, ALT3 SD1_DAT1, ALT4 ARM_TCK, ALT5 SPI4_CE1_N · JTAG |  |
| GND / 42 | Ground return. |  |
| GND / 43 | Ground return. |  |
| GPIO10 / 44 | Digital I/O. ALT0 SPI0_MOSI, ALT4 CTS4, ALT5 SDA5 · I²C · UART |  |
| GPIO24 / 45 | Digital I/O. ALT0 SD0_DAT0, ALT3 SD1_DAT0, ALT4 ARM_TDO, ALT5 SPI3_CE1_N · JTAG |  |
| GPIO22 / 46 | Digital I/O. ALT0 SD0_CLK, ALT3 SD1_CLK, ALT4 ARM_TRST, ALT5 SDA6 · I²C · JTAG |  |
| GPIO23 / 47 | Digital I/O. ALT0 SD0_CMD, ALT3 SD1_CMD, ALT4 ARM_RTCK, ALT5 SCL6 · I²C · JTAG |  |
| GPIO27 / 48 | Digital I/O. ALT0 SD0_DAT3, ALT3 SD1_DAT3, ALT4 ARM_TMS, ALT5 SPI6_CE1_N · JTAG |  |
| GPIO18 / 49 | Digital I/O. ALT0 PCM_CLK, ALT3 SPI6_CE0_N, ALT4 SPI1_CE0_N, ALT5 PWM0_0 |  |
| GPIO17 / 50 | Digital I/O. ALT3 RTS0, ALT4 SPI1_CE1_N, ALT5 RTS1 · UART |  |
| GPIO15 / 51 | Digital I/O. ALT0 RXD0, ALT3 SPI5_SCLK, ALT4 RTS5, ALT5 RXD1 · UART |  |
| GND / 52 | Ground return. |  |
| GND / 53 | Ground return. |  |
| GPIO4 / 54 | Digital I/O. ALT0 GPCLK0, ALT3 SPI4_CE0_N, ALT4 TXD3, ALT5 SDA3 · I²C · UART |  |
| GPIO14 / 55 | Digital I/O. ALT0 TXD0, ALT3 SPI5_MOSI, ALT4 CTS5, ALT5 TXD1 · UART |  |
| GPIO3 / 56 | Digital I/O. ALT0 SCL1, ALT3 SPI3_SCLK, ALT4 RTS2, ALT5 SCL3 · I²C · UART |  |
| SD_CLK / 57 | Lite variant only. Clock. |  |
| GPIO2 / 58 | Digital I/O. ALT0 SDA1, ALT3 SPI3_MOSI, ALT4 CTS2, ALT5 SDA3 · I²C · UART |  |
| GND / 59 | Ground return. |  |
| GND / 60 | Ground return. |  |
| SD_DAT3 / 61 | Lite variant only. Data line 3. |  |
| SD_CMD / 62 | Lite variant only. Command. |  |
| SD_DAT0 / 63 | Lite variant only. Data line 0. |  |
| SD_DAT5 / 64 | Lite variant only. Data line 5. |  |
| GND / 65 | Ground return. |  |
| GND / 66 | Ground return. |  |
| SD_DAT1 / 67 | Lite variant only. Data line 1. |  |
| SD_DAT4 / 68 | Lite variant only. Data line 4. |  |
| SD_DAT2 / 69 | Lite variant only. Data line 2. |  |
| SD_DAT7 / 70 | Lite variant only. Data line 7. |  |
| GND / 71 | Ground return. |  |
| SD_DAT6 / 72 | Lite variant only. Data line 6. |  |
| SD_VDD_OVERRIDE / 73 | SD voltage override. Leave open for the default signaling level. |  |
| GND / 74 | Ground return. |  |
| SD_PWR_ON / 75 | Lite variant only. Card power enable output. |  |
| Reserved / 76 | Reserved or unconnected. Leave open. |  |
| +5V (Input) / 77 | Main input rail. Check module supply specifications. |  |
| GPIO_VREF / 78 | GPIO voltage reference. Select the documented module 3.3 V or 1.8 V output. Never float or ground. |  |
| +5V (Input) / 79 | Main input rail. Check module supply specifications. |  |
| SCL0 / 80 | GPIO45. I²C clock. Camera and display bus with module pull-up to 3.3 V. |  |
| +5V (Input) / 81 | Main input rail. Check module supply specifications. |  |
| SDA0 / 82 | GPIO44. I²C data. Camera and display bus with module pull-up to 3.3 V. |  |
| +5V (Input) / 83 | Main input rail. Check module supply specifications. |  |
| CM4_3.3V (Output) / 84 | Regulated output. Check the combined rail current limit. |  |
| +5V (Input) / 85 | Main input rail. Check module supply specifications. |  |
| CM4_3.3V (Output) / 86 | Regulated output. Check the combined rail current limit. |  |
| +5V (Input) / 87 | Main input rail. Check module supply specifications. |  |
| CM4_1.8V (Output) / 88 | Regulated output. Check the combined rail current limit. |  |
| WL_nDisable / 89 | Low disables wireless LAN. |  |
| CM4_1.8V (Output) / 90 | Regulated output. Check the combined rail current limit. |  |
| BT_nDisable / 91 | Low disables Bluetooth. |  |
| RUN_PG / 92 | Run and power-good line. See reset timing and drive requirements. |  |
| nRPIBOOT / 93 | Boot-mode input. Check startup configuration. |  |
| AnalogIP1 / 94 | Power-management analog input. Commonly used for USB-C CC sensing. |  |
| PI_LED_nPWR / 95 | Power LED driver output. |  |
| AnalogIP0 / 96 | Power-management analog input. Commonly used for USB-C CC sensing. |  |
| Camera_GPIO / 97 | Camera shutdown control. Retain the intended use. |  |
| GND / 98 | Ground return. |  |
| GLOBAL_EN / 99 | Enable input. Pulling low shuts the module down. Pulled up to 5 V. |  |
| nEXTRST / 100 | Reset status output. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9488287a35b2cc502134700e0213ef5b7ff3f1037716cdf93cc6043187fa0a17.svg) · Compute Module 4 · Contacts 1–100 · Checked against Raspberry Pi CM4 datasheet r4, Figure 4 and Table 6 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test.

## Contacts 101–200

These are module contacts. Carrier sockets mirror the mating face. Align both corner numbers before connecting. Route differential pairs as a matched interface. Keep reserved pins 104 and 106 open. N and P mark polarity. Alternate signals require software selection.

Back facing you. Shorter end margin down. Read the left connector top to bottom. Odd numbers are on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| USB_OTG_ID / 101 | USB role-selection input. |  |
| PCIe_CLK_nREQ / 102 | PCI Express clock request input. |  |
| USB_N / 103 | USB negative data line. |  |
| Reserved / 104 | Reserved or unconnected. Leave open. |  |
| USB_P / 105 | USB positive data line. |  |
| Reserved / 106 | Reserved or unconnected. Leave open. |  |
| GND / 107 | Ground return. |  |
| GND / 108 | Ground return. |  |
| PCIe_nRST / 109 | PCI Express reset output. |  |
| PCIe_CLK_P / 110 | PCI Express differential pair. Check direction and polarity. |  |
| VDAC_COMP / 111 | Composite video output. |  |
| PCIe_CLK_N / 112 | PCI Express differential pair. Check direction and polarity. |  |
| GND / 113 | Ground return. |  |
| GND / 114 | Ground return. |  |
| CAM1_D0_N / 115 | CSI camera differential data pair. Observe polarity. |  |
| PCIe_RX_P / 116 | PCI Express differential pair. Check direction and polarity. |  |
| CAM1_D0_P / 117 | CSI camera differential data pair. Observe polarity. |  |
| PCIe_RX_N / 118 | PCI Express differential pair. Check direction and polarity. |  |
| GND / 119 | Ground return. |  |
| GND / 120 | Ground return. |  |
| CAM1_D1_N / 121 | CSI camera differential data pair. Observe polarity. |  |
| PCIe_TX_P / 122 | PCI Express differential pair. Check direction and polarity. |  |
| CAM1_D1_P / 123 | CSI camera differential data pair. Observe polarity. |  |
| PCIe_TX_N / 124 | PCI Express differential pair. Check direction and polarity. |  |
| GND / 125 | Ground return. |  |
| GND / 126 | Ground return. |  |
| CAM1_C_N / 127 | CSI camera differential clock pair. Observe polarity. |  |
| CAM0_D0_N / 128 | CSI camera differential data pair. Observe polarity. |  |
| CAM1_C_P / 129 | CSI camera differential clock pair. Observe polarity. |  |
| CAM0_D0_P / 130 | CSI camera differential data pair. Observe polarity. |  |
| GND / 131 | Ground return. |  |
| GND / 132 | Ground return. |  |
| CAM1_D2_N / 133 | CSI camera differential data pair. Observe polarity. |  |
| CAM0_D1_N / 134 | CSI camera differential data pair. Observe polarity. |  |
| CAM1_D2_P / 135 | CSI camera differential data pair. Observe polarity. |  |
| CAM0_D1_P / 136 | CSI camera differential data pair. Observe polarity. |  |
| GND / 137 | Ground return. |  |
| GND / 138 | Ground return. |  |
| CAM1_D3_N / 139 | CSI camera differential data pair. Observe polarity. |  |
| CAM0_C_N / 140 | CSI camera differential clock pair. Observe polarity. |  |
| CAM1_D3_P / 141 | CSI camera differential data pair. Observe polarity. |  |
| CAM0_C_P / 142 | CSI camera differential clock pair. Observe polarity. |  |
| HDMI1_HOTPLUG / 143 | Display hot-plug input. |  |
| GND / 144 | Ground return. |  |
| HDMI1_SDA / 145 | HDMI display identification bus. Data. |  |
| HDMI1_TX2_P / 146 | HDMI differential data pair. Observe polarity. |  |
| HDMI1_SCL / 147 | HDMI display identification bus. Clock. |  |
| HDMI1_TX2_N / 148 | HDMI differential data pair. Observe polarity. |  |
| HDMI1_CEC / 149 | HDMI device control bus. |  |
| GND / 150 | Ground return. |  |
| HDMI0_CEC / 151 | HDMI device control bus. |  |
| HDMI1_TX1_P / 152 | HDMI differential data pair. Observe polarity. |  |
| HDMI0_HOTPLUG / 153 | Display hot-plug input. |  |
| HDMI1_TX1_N / 154 | HDMI differential data pair. Observe polarity. |  |
| GND / 155 | Ground return. |  |
| GND / 156 | Ground return. |  |
| DSI0_D0_N / 157 | DSI display differential data pair. Observe polarity. |  |
| HDMI1_TX0_P / 158 | HDMI differential data pair. Observe polarity. |  |
| DSI0_D0_P / 159 | DSI display differential data pair. Observe polarity. |  |
| HDMI1_TX0_N / 160 | HDMI differential data pair. Observe polarity. |  |
| GND / 161 | Ground return. |  |
| GND / 162 | Ground return. |  |
| DSI0_D1_N / 163 | DSI display differential data pair. Observe polarity. |  |
| HDMI1_CLK_P / 164 | HDMI differential clock pair. Observe polarity. |  |
| DSI0_D1_P / 165 | DSI display differential data pair. Observe polarity. |  |
| HDMI1_CLK_N / 166 | HDMI differential clock pair. Observe polarity. |  |
| GND / 167 | Ground return. |  |
| GND / 168 | Ground return. |  |
| DSI0_C_N / 169 | DSI display differential clock pair. Observe polarity. |  |
| HDMI0_TX2_P / 170 | HDMI differential data pair. Observe polarity. |  |
| DSI0_C_P / 171 | DSI display differential clock pair. Observe polarity. |  |
| HDMI0_TX2_N / 172 | HDMI differential data pair. Observe polarity. |  |
| GND / 173 | Ground return. |  |
| GND / 174 | Ground return. |  |
| DSI1_D0_N / 175 | DSI display differential data pair. Observe polarity. |  |
| HDMI0_TX1_P / 176 | HDMI differential data pair. Observe polarity. |  |
| DSI1_D0_P / 177 | DSI display differential data pair. Observe polarity. |  |
| HDMI0_TX1_N / 178 | HDMI differential data pair. Observe polarity. |  |
| GND / 179 | Ground return. |  |
| GND / 180 | Ground return. |  |
| DSI1_D1_N / 181 | DSI display differential data pair. Observe polarity. |  |
| HDMI0_TX0_P / 182 | HDMI differential data pair. Observe polarity. |  |
| DSI1_D1_P / 183 | DSI display differential data pair. Observe polarity. |  |
| HDMI0_TX0_N / 184 | HDMI differential data pair. Observe polarity. |  |
| GND / 185 | Ground return. |  |
| GND / 186 | Ground return. |  |
| DSI1_C_N / 187 | DSI display differential clock pair. Observe polarity. |  |
| HDMI0_CLK_P / 188 | HDMI differential clock pair. Observe polarity. |  |
| DSI1_C_P / 189 | DSI display differential clock pair. Observe polarity. |  |
| HDMI0_CLK_N / 190 | HDMI differential clock pair. Observe polarity. |  |
| GND / 191 | Ground return. |  |
| GND / 192 | Ground return. |  |
| DSI1_D2_N / 193 | DSI display differential data pair. Observe polarity. |  |
| DSI1_D3_N / 194 | DSI display differential data pair. Observe polarity. |  |
| DSI1_D2_P / 195 | DSI display differential data pair. Observe polarity. |  |
| DSI1_D3_P / 196 | DSI display differential data pair. Observe polarity. |  |
| GND / 197 | Ground return. |  |
| GND / 198 | Ground return. |  |
| HDMI0_SDA / 199 | HDMI display identification bus. Data. |  |
| HDMI0_SCL / 200 | HDMI display identification bus. Clock. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b77bb56ddd9cc680046698487a3bc182b223961443209ee1ee51390cb5bb13df.svg) · Compute Module 4 · Contacts 101–200 · Checked against Raspberry Pi CM4 datasheet r4, Figure 4 and Table 6 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test.

## Compute Module 4 · Contacts 1–100

**pinout image** · Checked against Raspberry Pi CM4 datasheet r4, Figure 4 and Table 6 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test. · SVG

[![Compute Module 4 reference preview](../../../../library/thumbs/9488287a35b2cc502134700e0213ef5b7ff3f1037716cdf93cc6043187fa0a17.webp)](../../../../library/media/9488287a35b2cc502134700e0213ef5b7ff3f1037716cdf93cc6043187fa0a17.svg)

[Open original reference](../../../../library/media/9488287a35b2cc502134700e0213ef5b7ff3f1037716cdf93cc6043187fa0a17.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/9488287a35b2cc502134700e0213ef5b7ff3f1037716cdf93cc6043187fa0a17.svg) · [Source 2](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Back facing you. Shorter end margin down. Read the right connector top to bottom. Odd numbers are on the right. These are module contacts. Carrier sockets mirror the mating face. Align both corner numbers before connecting. Reserve pins 76, 104 and 106. SD clock, command and data are Lite only. Confirm GPIO_VREF at pin 78. Alternate signals require software selection.

Image revision: Compute Module 4 · PCB revision unconfirmed

SHA-256: `9488287a35b2cc502134700e0213ef5b7ff3f1037716cdf93cc6043187fa0a17`

## Compute Module 4 · Contacts 101–200

**pinout image** · Checked against Raspberry Pi CM4 datasheet r4, Figure 4 and Table 6 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test. · SVG

[![Compute Module 4 reference preview](../../../../library/thumbs/b77bb56ddd9cc680046698487a3bc182b223961443209ee1ee51390cb5bb13df.webp)](../../../../library/media/b77bb56ddd9cc680046698487a3bc182b223961443209ee1ee51390cb5bb13df.svg)

[Open original reference](../../../../library/media/b77bb56ddd9cc680046698487a3bc182b223961443209ee1ee51390cb5bb13df.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/b77bb56ddd9cc680046698487a3bc182b223961443209ee1ee51390cb5bb13df.svg) · [Source 2](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Back facing you. Shorter end margin down. Read the left connector top to bottom. Odd numbers are on the right. These are module contacts. Carrier sockets mirror the mating face. Align both corner numbers before connecting. Route differential pairs as a matched interface. Keep reserved pins 104 and 106 open. N and P mark polarity. Alternate signals require software selection.

Image revision: Compute Module 4 · PCB revision unconfirmed

SHA-256: `b77bb56ddd9cc680046698487a3bc182b223961443209ee1ee51390cb5bb13df`

## CM4 · original datasheet and connector definitions

**reference PDF** · Document and pinout page reviewed. Check exact variant. · PDF

[![Compute Module 4 reference preview](../../../../library/thumbs/d6946f8bb3e0276defa95b99b9d402a01a4805d3de02d53f835e93044ea7af97.webp)](../../../../library/media/d6946f8bb3e0276defa95b99b9d402a01a4805d3de02d53f835e93044ea7af97.pdf)

[Open original reference](../../../../library/media/d6946f8bb3e0276defa95b99b9d402a01a4805d3de02d53f835e93044ea7af97.pdf)

**Credit and rights:** © Raspberry Pi Ltd. Unmodified original PDF, CC BY-ND 4.0. https://creativecommons.org/licenses/by-nd/4.0/. Source/manufacturer: Raspberry Pi.

[Source 1](https://pip-assets.raspberrypi.com/categories/634-raspberry-pi-compute-module-4/documents/RP-008168-DS-4-cm4-datasheet.pdf) · [Source 2](https://creativecommons.org/licenses/by-nd/4.0/)

Underside. Flip Figure 4 left to right and rotate clockwise. Both connectors sit closer to the bottom end. 200 numbered contacts in two views. Check reserved contacts, GPIO reference and Lite-only routes.

Image revision: Compute Module 4 · PCB revision unconfirmed

SHA-256: `d6946f8bb3e0276defa95b99b9d402a01a4805d3de02d53f835e93044ea7af97`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
