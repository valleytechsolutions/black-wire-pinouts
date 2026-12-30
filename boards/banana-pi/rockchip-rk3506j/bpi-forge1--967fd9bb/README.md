# BPI-Forge1

**Banana Pi** · Rockchip RK3506J

Revision: BPI-Forge1 · PCB revision unconfirmed

Coverage: Start at pins 1 and 2. Read the odd column on the left. The # value is the manufacturer GPIO number. OPEN marks blank cells. Select one alternate function at a time. Confirm shared peripheral use.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-forge1)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.banana-pi.org/en/BPI-Forge1/BananaPi_BPI-Forge1)

- **schematic / board**: [BPI-Forge1 · ArmSoM · J4 on p. 20](https://drive.google.com/file/d/1x7kTrinKcPKvOYwjU_3SZkT64Iw558zW/view?usp=sharing) · online
- **specifications / board**: [BPI-Forge1 · RK3506J · DDR3L · Hardware table](https://docs.banana-pi.org/en/BPI-Forge1/BananaPi_BPI-Forge1#_hardware_specifications) · online

Start at pins 1 and 2. Read the odd column on the left. The # value is the manufacturer GPIO number. OPEN marks blank cells. Select one alternate function at a time. Confirm shared peripheral use.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://docs.banana-pi.org/en/BPI-Forge1/BananaPi_BPI-Forge1)

## 40-pin GPIO header

OPEN marks blank cells. Select one alternate function at a time. Confirm shared peripheral use.

Start at pins 1 and 2. Read the odd column on the left. The # value is the manufacturer GPIO number.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| +3.3V / 1 | Supply rail. Check direction. |  |
| +5.0V / 2 | Supply rail. Check direction. |  |
| GPIO4_A2_d #130 / I2C1_SDA_M0 / UART3_RTSN / I2S1_SDI3 / 3 | Digital I/O · Two-wire data · Serial flow control · Digital audio. Documented signals share this contact. |  |
| +5.0V / 4 | Supply rail. Check direction. |  |
| GPIO4_A3_d #131 / I2C1_SCL_M0 / UART3_CTSN / I2S1_SDI2 / 5 | Digital I/O · Two-wire clock · Serial flow control · Digital audio. Documented signals share this contact. |  |
| GND / 6 | Ground return. |  |
| GPIO0_A1 #1 / REF_CLK_OUT_M0 / 7 | Digital I/O · Clock signal. Documented signals share this contact. |  |
| GPIO4_D0_d #152 / UART0_TX_M0 / JTAG_MCU_TCK_M1 / JTAG_CPU_TCK_M1 / 8 | Digital I/O · Serial transmit · Debug interface. Documented signals share this contact. |  |
| GND / 9 | Ground return. |  |
| GPIO4_C7_u #151 / UART0_RX_M0 / JTAG_MCU_TMS_M1 / JTAG_CPU_TMS_M1 / 10 | Digital I/O · Serial receive · Debug interface. Documented signals share this contact. |  |
| GPIO0_A0 #0 / 11 | Digital I/O. |  |
| GPIO4_A5_d #133 / I2S1_SCLK / UART1_RTSN / 12 | Digital I/O · Digital audio · Serial flow control. Documented signals share this contact. |  |
| OPEN / 13 | No assignment in table. Leave open. |  |
| GND / 14 | Ground return. |  |
| OPEN / 15 | No assignment in table. Leave open. |  |
| OPEN / 16 | No assignment in table. Leave open. |  |
| +3.3V / 17 | Supply rail. Check direction. |  |
| OPEN / 18 | No assignment in table. Leave open. |  |
| GPIO4_B2_d #138 / SPI0_MOSI / PDM_SDI0 / I2S1_SDO3 / 19 | Digital I/O · Controller data out · Digital audio. Documented signals share this contact. |  |
| GND / 20 | Ground return. |  |
| GPIO4_B3_d #139 / SPI0_MISO / PDM_SDI2 / I2S1_SDI1 / 21 | Digital I/O · Controller data in · Digital audio. Documented signals share this contact. |  |
| OPEN / 22 | No assignment in table. Leave open. |  |
| GPIO4_B4_d #140 / SPI0_CLK / I2S1_SDI0 / 23 | Digital I/O · Serial clock · Digital audio. Documented signals share this contact. |  |
| GPIO4_B6_u #142 / SPI0_CSN0 / PWR_CTRL1 / 24 | Digital I/O · Chip select · Dedicated signal. Check use. Documented signals share this contact. |  |
| GND / 25 | Ground return. |  |
| GPIO4_C1_d #145 / PWM6_M0 / SPI0_CSN1 / PDM_SDI3 / 26 | Digital I/O · Pulse width modulation · Chip select · Digital audio. Documented signals share this contact. |  |
| GPIO4_C3_d #147 / I2C0_SDA_M0 / PWM0_M0 / GPU_AVS / 27 | Digital I/O · Two-wire data · Pulse width modulation · Dedicated signal. Check use. Documented signals share this contact. |  |
| GPIO4_C4_d #148 / ARM_AVS / PWM1_M0 / I2C0_SCL_M0 / 28 | Digital I/O · Dedicated signal. Check use · Pulse width modulation · Two-wire clock. Documented signals share this contact. |  |
| OPEN / 29 | No assignment in table. Leave open. |  |
| GND / 30 | Ground return. |  |
| OPEN / 31 | No assignment in table. Leave open. |  |
| GPIO4_C0 #144 / PWM5_M0 / FEPHY_LED_LINK_M0 / UART3_TX_M1 / 32 | Digital I/O · Pulse width modulation · Status indicator. Check sharing · Serial transmit. Documented signals share this contact. |  |
| GPIO4_B7 #143 / PWM4_M0 / FEPHY_LED_SPD_M0 / UART3_RX_M1 / 33 | Digital I/O · Pulse width modulation · Status indicator. Check sharing · Serial receive. Documented signals share this contact. |  |
| GND / 34 | Ground return. |  |
| GPIO4_A6_d #134 / UART1_TX_M0 / I2S1_LRCK / 35 | Digital I/O · Serial transmit · Digital audio. Documented signals share this contact. |  |
| OPEN / 36 | No assignment in table. Leave open. |  |
| OPEN / 37 | No assignment in table. Leave open. |  |
| GPIO3_B2 #106 / SPI0_CLK / I2S1_SDI0 / 38 | Digital I/O · Serial clock · Digital audio. Documented signals share this contact. |  |
| GND / 39 | Ground return. |  |
| GPIO4_A7_d #135 / UART1_RX_M0 / I2S1_SDO0 / 40 | Digital I/O · Serial receive · Digital audio. Documented signals share this contact. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/79d25f777deb04cd09d2e6ec502eca76ec1c2acac50b727d6ed32506cc132ccd.svg) · Banana Pi · Hardware pin definitions · 40-pin GPIO header · Checked against Banana Pi · Hardware pin definitions. Confirm PCB and contact numbering. No electrical test.

## 14-pin expansion

These are bus, audio and RTC contacts. The second MICIN pair is an alternate channel. Check RS-485 polarity at both ends.

Read by pin number. Odd contacts on the left. Even contacts on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| RS485_A / 1 | RS-485 bus pair. |  |
| RS485_B / 2 | RS-485 bus pair. |  |
| CAN_L / 3 | CAN bus pair. |  |
| CAN_H / 4 | CAN bus pair. |  |
| GND / 5 | Ground return. |  |
| GND / 6 | Ground return. |  |
| MICIN_P / 7 | Microphone input. |  |
| MICIN_N / 8 | Microphone input. |  |
| MICIN_P / 9 | Microphone input. Alternate channel. |  |
| MICIN_N / 10 | Microphone input. Alternate channel. |  |
| GND / 11 | Audio signal ground. |  |
| VBAT_RTC / 12 | Power input. |  |
| SPK_P / 13 | Audio output. |  |
| SPK_N / 14 | Audio output. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0d3ca076c1a59dd4173ed4f2aa8ea78a5af3872bd9378d0711a0fb82d921f7cb.svg) · Banana Pi · Hardware pin definitions · 14-pin expansion · Checked against Banana Pi · Hardware pin definitions. Confirm PCB and contact numbering. No electrical test.

## BPI-Forge1 · 40-pin GPIO header

**pinout image** · Checked against Banana Pi · Hardware pin definitions. Confirm PCB and contact numbering. No electrical test. · SVG

[![BPI-Forge1 reference preview](../../../../library/thumbs/79d25f777deb04cd09d2e6ec502eca76ec1c2acac50b727d6ed32506cc132ccd.webp)](../../../../library/media/79d25f777deb04cd09d2e6ec502eca76ec1c2acac50b727d6ed32506cc132ccd.svg)

[Open original reference](../../../../library/media/79d25f777deb04cd09d2e6ec502eca76ec1c2acac50b727d6ed32506cc132ccd.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin data from Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/79d25f777deb04cd09d2e6ec502eca76ec1c2acac50b727d6ed32506cc132ccd.svg) · [Source 2](https://docs.banana-pi.org/en/BPI-Forge1/BananaPi_BPI-Forge1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Start at pins 1 and 2. Read the odd column on the left. The # value is the manufacturer GPIO number. OPEN marks blank cells. Select one alternate function at a time. Confirm shared peripheral use.

Image revision: BPI-Forge1 · PCB revision unconfirmed

SHA-256: `79d25f777deb04cd09d2e6ec502eca76ec1c2acac50b727d6ed32506cc132ccd`

## BPI-Forge1 · 14-pin expansion

**pinout image** · Checked against Banana Pi · Hardware pin definitions. Confirm PCB and contact numbering. No electrical test. · SVG

[![BPI-Forge1 reference preview](../../../../library/thumbs/0d3ca076c1a59dd4173ed4f2aa8ea78a5af3872bd9378d0711a0fb82d921f7cb.webp)](../../../../library/media/0d3ca076c1a59dd4173ed4f2aa8ea78a5af3872bd9378d0711a0fb82d921f7cb.svg)

[Open original reference](../../../../library/media/0d3ca076c1a59dd4173ed4f2aa8ea78a5af3872bd9378d0711a0fb82d921f7cb.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin data from Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/0d3ca076c1a59dd4173ed4f2aa8ea78a5af3872bd9378d0711a0fb82d921f7cb.svg) · [Source 2](https://docs.banana-pi.org/en/BPI-Forge1/BananaPi_BPI-Forge1) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Read by pin number. Odd contacts on the left. Even contacts on the right. These are bus, audio and RTC contacts. The second MICIN pair is an alternate channel. Check RS-485 polarity at both ends.

Image revision: BPI-Forge1 · PCB revision unconfirmed

SHA-256: `0d3ca076c1a59dd4173ed4f2aa8ea78a5af3872bd9378d0711a0fb82d921f7cb`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
