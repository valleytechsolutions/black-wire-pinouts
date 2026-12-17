# Compute Module Zero

**Raspberry Pi** · RP3A0

Revision: Compute Module Zero · PCB revision unconfirmed

Coverage: Component side. Pin 1 starts at the top left. Count counterclockwise around the four edges. 132 numbered contacts in two views. Check reserved contacts, GPIO reference and Lite-only routes.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=raspberry-pi-compute-module-zero)

Architecture: **ARM**

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Original manufacturer documentation](https://www.raspberrypi.com/products/compute-module-zero/)

- **hardware-guide / board**: [Manufacturer hardware documentation and specifications](https://www.raspberrypi.com/products/compute-module-zero/) · online
- **datasheet / board**: [Compute Module Zero board datasheet](https://pip-assets.raspberrypi.com/categories/1286-raspberry-pi-compute-module-zero/documents/RP-009251-DS-2-cm0-datasheet.pdf) · [saved document](../../../../library/media/861c9d1849bf206cce79bfa1beaabe8f86b195356f8db8d534b58cb49e8cd28e.pdf)

Component side. Pin 1 starts at the top left. Count counterclockwise around the four edges. 132 numbered contacts in two views. Check reserved contacts, GPIO reference and Lite-only routes.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer specifications and hardware documentation](https://www.raspberrypi.com/products/compute-module-zero/)
- [Manufacturer model documentation](https://pip-assets.raspberrypi.com/categories/1286-raspberry-pi-compute-module-zero/documents/RP-009251-DS-3-cm0-datasheet.pdf)

## Castellations · left and right edges

Use the module top view to locate pad 1. The underside and mating views reverse the contact order. Choose the GPIO reference on pad 120. SD reference and card signals are Lite only. Pads 70 and 71 must stay open. Alternate signals require software selection.

Component side. Put pin 1 at upper left. Count down the left edge and up the right edge.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 1 | Ground return. |  |
| DSI_D3_P / 2 | DSI display differential data pair. Observe polarity. |  |
| DSI_D3_N / 3 | DSI display differential data pair. Observe polarity. |  |
| GND / 4 | Ground return. |  |
| DSI_D2_P / 5 | DSI display differential data pair. Observe polarity. |  |
| DSI_D2_N / 6 | DSI display differential data pair. Observe polarity. |  |
| GND / 7 | Ground return. |  |
| DSI_CK_P / 8 | DSI display differential clock pair. Observe polarity. |  |
| DSI_CLK_N / 9 | DSI display differential clock pair. Observe polarity. |  |
| GND / 10 | Ground return. |  |
| DSI_D1_P / 11 | DSI display differential data pair. Observe polarity. |  |
| DSI_D1_N / 12 | DSI display differential data pair. Observe polarity. |  |
| GND / 13 | Ground return. |  |
| DSI_D0_P / 14 | DSI display differential data pair. Observe polarity. |  |
| DSI_D0_N / 15 | DSI display differential data pair. Observe polarity. |  |
| GND / 16 | Ground return. |  |
| HDMI_HPD / 17 | Display hot-plug input. |  |
| HDMI_SDA / 18 | HDMI display identification bus. Data. |  |
| HDMI_SCL / 19 | HDMI display identification bus. Clock. |  |
| HDMI_CEC / 20 | HDMI device control bus. |  |
| GND / 21 | Ground return. |  |
| HDMI_CK_N / 22 | HDMI differential clock pair. Observe polarity. |  |
| HDMI_CK_P / 23 | HDMI differential clock pair. Observe polarity. |  |
| GND / 24 | Ground return. |  |
| HDMI_D0_N / 25 | HDMI differential data pair. Observe polarity. |  |
| HDMI_D0_P / 26 | HDMI differential data pair. Observe polarity. |  |
| GND / 27 | Ground return. |  |
| HDMI_D1_N / 28 | HDMI differential data pair. Observe polarity. |  |
| HDMI_D1_P / 29 | HDMI differential data pair. Observe polarity. |  |
| GND / 30 | Ground return. |  |
| HDMI_D2_N / 31 | HDMI differential data pair. Observe polarity. |  |
| HDMI_D2_P / 32 | HDMI differential data pair. Observe polarity. |  |
| GND / 33 | Ground return. |  |
| 5V (Input) / 67 | Main input rail. Check module supply specifications. |  |
| 5V (Input) / 68 | Main input rail. Check module supply specifications. |  |
| GND / 69 | Ground return. |  |
| NC / 70 | Reserved or unconnected. Leave open. |  |
| NC / 71 | Reserved or unconnected. Leave open. |  |
| GND / 72 | Ground return. |  |
| GPIO21 / 73 | Digital I/O. ALT0 PCM_DOUT, ALT4 SPI1_SCLK, ALT5 GPCLK1 |  |
| GPIO20 / 74 | Digital I/O. ALT0 PCM_DIN, ALT4 SPI1_MOSI, ALT5 GPCLK0 |  |
| GND / 75 | Ground return. |  |
| GPIO26 / 76 | Digital I/O. ALT0 SD0_DAT2, ALT3 SD1_DAT2, ALT4 ARM_TDI · JTAG |  |
| GPIO16 / 77 | Digital I/O. ALT3 CTS0, ALT4 SPI1_CE2_N, ALT5 CTS1 · UART |  |
| GND / 78 | Ground return. |  |
| GPIO19 / 79 | Digital I/O. ALT0 PCM_FS, ALT4 SPI1_MISO, ALT5 PWM1 |  |
| GPIO13 / 80 | Digital I/O. ALT0 PWM1, ALT5 ARM_TCK · JTAG |  |
| GND / 81 | Ground return. |  |
| GPIO12 / 82 | Digital I/O. ALT0 PWM0, ALT5 ARM_TMS · JTAG |  |
| GPIO6 / 83 | Digital I/O. ALT0 GPCLK2, ALT5 ARM_RTCK · JTAG |  |
| GND / 84 | Ground return. |  |
| GPIO5 / 85 | Digital I/O. ALT0 GPCLK1, ALT5 ARM_TDO · JTAG |  |
| ID_SC / 86 | GPIO1 · ID EEPROM bus. Check carrier use. ALT0 SCL0 · I²C |  |
| GND / 87 | Ground return. |  |
| ID_SD / 88 | GPIO0 · ID EEPROM bus. Check carrier use. ALT0 SDA0 · I²C |  |
| GPIO7 / 89 | Digital I/O. ALT0 SPI0_CE1_N |  |
| GND / 90 | Ground return. |  |
| GPIO8 / 91 | Digital I/O. ALT0 SPI0_CE0_N |  |
| GPIO11 / 92 | Digital I/O. ALT0 SPI0_SCLK |  |
| GND / 93 | Ground return. |  |
| GPIO25 / 94 | Digital I/O. ALT0 SD0_DAT1, ALT3 SD1_DAT1, ALT4 ARM_TCK · JTAG |  |
| GPIO9 / 95 | Digital I/O. ALT0 SPI0_MISO |  |
| GND / 96 | Ground return. |  |
| GPIO10 / 97 | Digital I/O. ALT0 SPI0_MOSI |  |
| GPIO24 / 98 | Digital I/O. ALT0 SD0_DAT0, ALT3 SD1_DAT0, ALT4 ARM_TDO · JTAG |  |
| GND / 99 | Ground return. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/945efbfc7115c01cff06962de34c55e14787f8128214e1e8c0a66b89a4a63279.svg) · Compute Module Zero · Castellations · left and right edges · Checked against Raspberry Pi CM0 datasheet r3, Figures 2–3 and Table 5 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test.

## Castellations · bottom and top edges

Use the module top view to locate pad 1. The underside and mating views reverse the contact order. Choose the GPIO reference on pad 120. SD reference and card signals are Lite only. Pads 70 and 71 must stay open. Alternate signals require software selection.

Component side. Rotate clockwise so the original bottom edge is on the left and the original top edge on the right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| GND / 34 | Ground return. |  |
| USB_N / 35 | USB negative data line. |  |
| USB_P / 36 | USB positive data line. |  |
| GND / 37 | Ground return. |  |
| USB_OTG / 38 | USB role selection. |  |
| CVBS / 39 | Composite video output. |  |
| GND / 40 | Ground return. |  |
| CM0_3.3V (Output) / 41 | Regulated output. Check the combined rail current limit. |  |
| SDA0 / 42 | GPIO44. I²C data. Camera and display bus with module pull-up to 3.3 V. |  |
| SCL0 / 43 | GPIO45. I²C clock. Camera and display bus with module pull-up to 3.3 V. |  |
| CAM_GPIO / 44 | GPIO40. Camera control. Check attached peripherals. |  |
| GND / 45 | Ground return. |  |
| CSI_D3_P / 46 | CSI camera differential data pair. Observe polarity. |  |
| CSI_D3_N / 47 | CSI camera differential data pair. Observe polarity. |  |
| GND / 48 | Ground return. |  |
| CSI_D2_P / 49 | CSI camera differential data pair. Observe polarity. |  |
| CSI_D2_N / 50 | CSI camera differential data pair. Observe polarity. |  |
| GND / 51 | Ground return. |  |
| CSI_CK_P / 52 | CSI camera differential clock pair. Observe polarity. |  |
| CSI_CK_N / 53 | CSI camera differential clock pair. Observe polarity. |  |
| GND / 54 | Ground return. |  |
| CSI_D1_P / 55 | CSI camera differential data pair. Observe polarity. |  |
| CSI_D1_N / 56 | CSI camera differential data pair. Observe polarity. |  |
| GND / 57 | Ground return. |  |
| CSI_D0_P / 58 | CSI camera differential data pair. Observe polarity. |  |
| CSI_D0_N / 59 | CSI camera differential data pair. Observe polarity. |  |
| GND / 60 | Ground return. |  |
| RUN_PG / 61 | Run and power-good line. See reset timing and drive requirements. |  |
| GLOBAL_EN / 62 | Enable input. Pulling low shuts the module down. Pulled up to 5 V. |  |
| GND / 63 | Ground return. |  |
| CM0_1.8V (Output) / 64 | Regulated output. Check the combined rail current limit. |  |
| CM0_1.8V (Output) / 65 | Regulated output. Check the combined rail current limit. |  |
| GND / 66 | Ground return. |  |
| GND / 100 | Ground return. |  |
| GPIO23 / 101 | Digital I/O. ALT0 SD0_CMD, ALT3 SD1_CMD, ALT4 ARM_RTCK · JTAG |  |
| GPIO22 / 102 | Digital I/O. ALT0 SD0_CLK, ALT3 SD1_CLK, ALT4 ARM_TRST · JTAG |  |
| GND / 103 | Ground return. |  |
| GPIO27 / 104 | Digital I/O. ALT0 SD0_DAT3, ALT3 SD1_DAT3, ALT4 ARM_TMS · JTAG |  |
| GPIO18 / 105 | Digital I/O. ALT0 PCM_CLK, ALT4 SPI1_CE0_N, ALT5 PWM0 |  |
| GND / 106 | Ground return. |  |
| GPIO17 / 107 | Digital I/O. ALT3 RTS0, ALT4 SPI1_CE1_N, ALT5 RTS1 · UART |  |
| GPIO15 / 108 | Digital I/O. ALT0 RXD0, ALT5 RXD1 · UART |  |
| GND / 109 | Ground return. |  |
| GPIO14 / 110 | Digital I/O. ALT0 TXD0, ALT5 TXD1 · UART |  |
| GPIO4 / 111 | Digital I/O. ALT0 GPCLK0, ALT5 ARM_TDI · JTAG |  |
| GND / 112 | Ground return. |  |
| GPIO3 / 113 | Digital I/O. ALT0 SCL1 · I²C |  |
| GPIO2 / 114 | Digital I/O. ALT0 SDA1 · I²C |  |
| GND / 115 | Ground return. |  |
| WiFi_ON / 116 | Low disables Wi-Fi on equipped models. |  |
| BT_ON / 117 | Low disables Bluetooth on equipped models. |  |
| LED_nACT / 118 | Activity LED control. |  |
| CM0_3.3V (Output) / 119 | Regulated output. Check the combined rail current limit. |  |
| GPIO_VREF (Input) / 120 | GPIO voltage reference. Select the documented module 3.3 V or 1.8 V output. Never float or ground. |  |
| nRPI_BOOT / 121 | Boot-mode input. Check startup configuration. |  |
| SD_VREF / 122 | SD level reference on Lite. Follow the rail selection in the datasheet. Do not float or ground. |  |
| GND / 123 | Ground return. |  |
| SD_DAT1 / 124 | Lite variant only. Data line 1. |  |
| SD_DAT0 / 125 | Lite variant only. Data line 0. |  |
| GND / 126 | Ground return. |  |
| SD_CLK / 127 | Lite variant only. Clock. |  |
| SD_CMD / 128 | Lite variant only. Command. |  |
| GND / 129 | Ground return. |  |
| SD_DAT3 / 130 | Lite variant only. Data line 3. |  |
| SD_DAT2 / 131 | Lite variant only. Data line 2. |  |
| GND / 132 | Ground return. |  |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a1a1643029a12ae5b1af59d9004e86f67ebbaa10a1eef2c963974fba2ed697ac.svg) · Compute Module Zero · Castellations · bottom and top edges · Checked against Raspberry Pi CM0 datasheet r3, Figures 2–3 and Table 5 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test.

## Compute Module Zero · Castellations · left and right edges

**pinout image** · Checked against Raspberry Pi CM0 datasheet r3, Figures 2–3 and Table 5 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test. · SVG

[![Compute Module Zero reference preview](../../../../library/thumbs/945efbfc7115c01cff06962de34c55e14787f8128214e1e8c0a66b89a4a63279.webp)](../../../../library/media/945efbfc7115c01cff06962de34c55e14787f8128214e1e8c0a66b89a4a63279.svg)

[Open original reference](../../../../library/media/945efbfc7115c01cff06962de34c55e14787f8128214e1e8c0a66b89a4a63279.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/945efbfc7115c01cff06962de34c55e14787f8128214e1e8c0a66b89a4a63279.svg) · [Source 2](https://pip-assets.raspberrypi.com/categories/1286-raspberry-pi-compute-module-zero/documents/RP-009251-DS-3-cm0-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Put pin 1 at upper left. Count down the left edge and up the right edge. Use the module top view to locate pad 1. The underside and mating views reverse the contact order. Choose the GPIO reference on pad 120. SD reference and card signals are Lite only. Pads 70 and 71 must stay open. Alternate signals require software selection.

Image revision: Compute Module Zero · PCB revision unconfirmed

SHA-256: `945efbfc7115c01cff06962de34c55e14787f8128214e1e8c0a66b89a4a63279`

## Compute Module Zero · Castellations · bottom and top edges

**pinout image** · Checked against Raspberry Pi CM0 datasheet r3, Figures 2–3 and Table 5 and Raspberry Pi pinctrl signal tables. Verify the board version and viewing side before use. No bench test. · SVG

[![Compute Module Zero reference preview](../../../../library/thumbs/a1a1643029a12ae5b1af59d9004e86f67ebbaa10a1eef2c963974fba2ed697ac.webp)](../../../../library/media/a1a1643029a12ae5b1af59d9004e86f67ebbaa10a1eef2c963974fba2ed697ac.svg)

[Open original reference](../../../../library/media/a1a1643029a12ae5b1af59d9004e86f67ebbaa10a1eef2c963974fba2ed697ac.svg)

**Credit and rights:** Original Black Wire illustration © 2026 Kal / Valleytech Solutions, CC BY 4.0. Hardware and pin data credited to Raspberry Pi Ltd.. Source/manufacturer: Raspberry Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a1a1643029a12ae5b1af59d9004e86f67ebbaa10a1eef2c963974fba2ed697ac.svg) · [Source 2](https://pip-assets.raspberrypi.com/categories/1286-raspberry-pi-compute-module-zero/documents/RP-009251-DS-3-cm0-datasheet.pdf) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Component side. Rotate clockwise so the original bottom edge is on the left and the original top edge on the right. Use the module top view to locate pad 1. The underside and mating views reverse the contact order. Choose the GPIO reference on pad 120. SD reference and card signals are Lite only. Pads 70 and 71 must stay open. Alternate signals require software selection.

Image revision: Compute Module Zero · PCB revision unconfirmed

SHA-256: `a1a1643029a12ae5b1af59d9004e86f67ebbaa10a1eef2c963974fba2ed697ac`

## Compute Module Zero board datasheet

**reference PDF** · Source identity and visual reference scope reviewed; independent electrical and all-connector completeness review pending · PDF

[![Compute Module Zero reference preview](../../../../library/thumbs/861c9d1849bf206cce79bfa1beaabe8f86b195356f8db8d534b58cb49e8cd28e.webp)](../../../../library/media/861c9d1849bf206cce79bfa1beaabe8f86b195356f8db8d534b58cb49e8cd28e.pdf)

[Open original reference](../../../../library/media/861c9d1849bf206cce79bfa1beaabe8f86b195356f8db8d534b58cb49e8cd28e.pdf)

**Credit and rights:** Original manufacturer/publisher artwork; redistribution and print rights not established. Attribution does not grant a license or relicense the original.. Source/manufacturer: Raspberry Pi.

[Source 1](https://pip-assets.raspberrypi.com/categories/1286-raspberry-pi-compute-module-zero/documents/RP-009251-DS-2-cm0-datasheet.pdf) · [Source 2](https://www.raspberrypi.com/products/compute-module-zero/)

Original source retained unchanged. Scope review does not establish every connector or electrical limit.

Image revision: Match the revision printed in the original source

SHA-256: `861c9d1849bf206cce79bfa1beaabe8f86b195356f8db8d534b58cb49e8cd28e`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
