[All pin sheets](../PIN-SHEETS.md)

# Arduino · VENTUNO Q

 · Revision Not identified

Transcribed 2026-10-05 · Review **single-entry**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

> Not machine-confirmed: +1V8, PA8, CAN-L, GPIO\_103, +1V8, CAN-L, CAN-H, CAN-L…

## JCTL

[Open source drawing](../../library/media/55b04aaa141f3ad8f8030ba2f004d71fcbcfe6b5a89ea80638fb21267e4da671.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/datasheet/assets/ABX00181_pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | FORCE\_BOOT |  |
| 3 | POWER\_EN |  |
| 4 | GPIO\_43 | QUP0\_SE7\_TX |
| 5 | GPIO\_103 |  |
| 6 | GPIO\_44 | QUP0\_SE7\_RX |
| 7 | GND |  |
| 8 | PMIC\_RESET |  |
| 9 | +1V8 |  |
| 10 | PWR\_DISABLE |  |

## QWIIC

[Open source drawing](../../library/media/55b04aaa141f3ad8f8030ba2f004d71fcbcfe6b5a89ea80638fb21267e4da671.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/datasheet/assets/ABX00181_pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | +3V3 |  |
| 3 | PC9 | I2C3\_SDA |
| 4 | PA8 | I2C3\_SCL |

## terminal

[Open source drawing](../../library/media/55b04aaa141f3ad8f8030ba2f004d71fcbcfe6b5a89ea80638fb21267e4da671.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/datasheet/assets/ABX00181_pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | CAN-H |  |
| 2 | CAN-L |  |
| 3 | GND |  |
| 4 | GND |  |
| 5 | VIN |  |

## power

[Open source drawing](../../library/media/d07852a5c28d53c70456801b1c01bdb6c8906c354f1f056553247e640781f6dd.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | VIN |  |
| 2 | GND |  |
| 3 | GND |  |
| 4 | +5V |  |
| 5 | +3V3 |  |
| 6 | RESET |  |
| 7 | IOREF |  |
| 8 | BOOT |  |

## analog

[Open source drawing](../../library/media/d07852a5c28d53c70456801b1c01bdb6c8906c354f1f056553247e640781f6dd.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PE15 | A5 · D19 · TIM1\_CH4N |
| 2 | PE14 | A4 · D18 · MOSI · TIM1\_CH4 |
| 3 | PE13 | A3 · D17 · INPUT- · MISO · TIM1\_CH3 |
| 4 | PE12 | A2 · D16 · INPUT+ · SCK · TIM1\_CH3N |
| 5 | PA5 | A1 · D15 · DAC1 · TIM2\_CH1 |
| 6 | PA4 | A0 · D14 · DAC0 · TIM5\_ETR |

## digital-high

[Open source drawing](../../library/media/d07852a5c28d53c70456801b1c01bdb6c8906c354f1f056553247e640781f6dd.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PB4 | D8 · UART7\_TX · TIM16\_BKIN |
| 2 | PB7 | D9 · TIM17\_CH1N |
| 3 | PB12 | D10 · SS · TIM1\_BKIN |
| 4 | PB15 | D11 · MOSI · USART1\_RX · TIM1\_CH3N |
| 5 | PB14 | D12 · MISO · USART1\_TX · TIM1\_CH2N |
| 6 | PB13 | D13 · SCK · TIM1\_CH1N |
| 7 | GND |  |
| 8 | AREF |  |
| 9 | PH12 | D20 · SDA · TIM1\_BKIN |
| 10 | PH11 | D21 · SCL · TIM1\_CH1 |

## digital-low

[Open source drawing](../../library/media/d07852a5c28d53c70456801b1c01bdb6c8906c354f1f056553247e640781f6dd.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PB11 | D0 · USART3\_RX · TIM2\_CH4 |
| 2 | PB10 | D1 · USART3\_TX · TIM2\_CH3 |
| 3 | PB0 | D2 · TIM1\_CH2N |
| 4 | PB1 | D3 · OUTPUT · TIM1\_CH3N |
| 5 | PB6 | D4 · FDCAN2\_TX · UART5\_TX · TIM16\_CH1N |
| 6 | PB5 | D5 · FDCAN2\_RX · UART5\_RX · TIM17\_BKIN |
| 7 | PB2 | D6 · TIM8\_CH4N |
| 8 | PB3 | D7 · UART7\_RX · TIM2\_CH2 |

## SPI3

[Open source drawing](../../library/media/d07852a5c28d53c70456801b1c01bdb6c8906c354f1f056553247e640781f6dd.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PF14 | MISO |
| 2 | +5V |  |
| 3 | PC10 | SCK |
| 4 | PC12 | MOSI |
| 5 | RESET |  |
| 6 | GND |  |

## JHAT

[Open source drawing](../../library/media/f90ef2a213f4f4d5c05252088bb4f9e9fabf8dc65216cbd2c901be56f2de6c64.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +3V3 |  |
| 2 | +5V |  |
| 3 | GPIO\_17 | SE0\_SDA |
| 4 | +5V |  |
| 5 | GPIO\_18 | SE0\_SCL |
| 6 | GND |  |
| 7 | GPIO\_83 |  |
| 8 | GPIO\_86 | SE2\_TX |
| 9 | GND |  |
| 10 | GPIO\_87 | SE2\_RX |
| 11 | GPIO\_85 | SE2\_RFR |
| 12 | GPIO\_116 | I2S1\_SCK |
| 13 | GPIO\_109 |  |
| 14 | GND |  |
| 15 | GPIO\_90 |  |
| 16 | GPIO\_105 |  |
| 17 | +3V3 |  |
| 18 | GPIO\_106 |  |
| 19 | GPIO\_26 | SE3\_MOSI |
| 20 | GND |  |
| 21 | GPIO\_25 | SE3\_MISO |
| 22 | GPIO\_107 |  |
| 23 | GPIO\_27 | SE3\_SCK |
| 24 | GPIO\_28 | SE3\_CS |
| 25 | GND |  |
| 26 | GPIO\_88 |  |
| 27 | GPIO\_19 | SE1\_SDA |
| 28 | GPIO\_20 | SE1\_SCL |
| 29 | GPIO\_89 |  |
| 30 | GND |  |
| 31 | GPIO\_80 |  |
| 32 | GPIO\_77 |  |
| 33 | GPIO\_81 |  |
| 34 | GND |  |
| 35 | GPIO\_117 | I2S1\_WS |
| 36 | GPIO\_84 | SE2\_CTS |
| 37 | GPIO\_108 |  |
| 38 | GPIO\_118 | I2S1\_DATA0 |
| 39 | GND |  |
| 40 | GPIO\_119 | I2S1\_DATA1 |

## FAN

[Open source drawing](../../library/media/f90ef2a213f4f4d5c05252088bb4f9e9fabf8dc65216cbd2c901be56f2de6c64.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +5V |  |
| 2 | PA7 | TACH |
| 3 | PG15 | PWM |
| 4 | GND |  |

## CAMERA0

[Open source drawing](../../library/media/f90ef2a213f4f4d5c05252088bb4f9e9fabf8dc65216cbd2c901be56f2de6c64.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | CSI0\_C0\_LN0\_M |  |
| 3 | CSI0\_B0\_LN0\_P |  |
| 4 | GND |  |
| 5 | CSI0\_B1\_LN1\_M |  |
| 6 | CSI0\_A1\_LN1\_P |  |
| 7 | GND |  |
| 8 | CSI0\_A0\_CLK\_M |  |
| 9 | CSI0\_NC\_CLK\_P |  |
| 10 | GND |  |
| 11 | CSI0\_A2\_LN2\_M |  |
| 12 | CSI0\_C1\_LN2\_P |  |
| 13 | GND |  |
| 14 | CSI0\_C2\_LN3\_M |  |
| 15 | CSI0\_B2\_LN3\_P |  |
| 16 | GND |  |
| 17 | GPIO\_64 |  |
| 18 | NC |  |
| 19 | GND |  |
| 20 | CCI\_I2C0\_SCL1 |  |
| 21 | CCI\_I2C0\_SDA1 |  |
| 22 | +3V3 |  |

## CAMERA1

[Open source drawing](../../library/media/f90ef2a213f4f4d5c05252088bb4f9e9fabf8dc65216cbd2c901be56f2de6c64.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | CSI1\_C0\_LN0\_M |  |
| 3 | CSI1\_B0\_LN0\_P |  |
| 4 | GND |  |
| 5 | CSI1\_B1\_LN1\_M |  |
| 6 | CSI1\_A1\_LN1\_P |  |
| 7 | GND |  |
| 8 | CSI1\_A0\_CLK\_M |  |
| 9 | CSI1\_NC\_CLK\_P |  |
| 10 | GND |  |
| 11 | CSI1\_A2\_LN2\_M |  |
| 12 | CSI1\_C1\_LN2\_P |  |
| 13 | GND |  |
| 14 | CSI1\_C2\_LN3\_M |  |
| 15 | CSI1\_B2\_LN3\_P |  |
| 16 | GND |  |
| 17 | GPIO\_75 |  |
| 18 | NC |  |
| 19 | GND |  |
| 20 | CCI\_I2C1\_SCL1 |  |
| 21 | CCI\_I2C1\_SDA1 |  |
| 22 | +3V3 |  |

## CAMERA2

[Open source drawing](../../library/media/f90ef2a213f4f4d5c05252088bb4f9e9fabf8dc65216cbd2c901be56f2de6c64.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | CSI2\_C0\_LN0\_M |  |
| 3 | CSI2\_B0\_LN0\_P |  |
| 4 | GND |  |
| 5 | CSI2\_B1\_LN1\_M |  |
| 6 | CSI2\_A1\_LN1\_P |  |
| 7 | GND |  |
| 8 | CSI2\_A0\_CLK\_M |  |
| 9 | CSI2\_NC\_CLK\_P |  |
| 10 | GND |  |
| 11 | CSI2\_A2\_LN2\_M |  |
| 12 | CSI2\_C1\_LN2\_P |  |
| 13 | GND |  |
| 14 | CSI2\_C2\_LN3\_M |  |
| 15 | CSI2\_B2\_LN3\_P |  |
| 16 | GND |  |
| 17 | GPIO\_82 |  |
| 18 | NC |  |
| 19 | GND |  |
| 20 | CCI\_I2C2\_SCL1 |  |
| 21 | CCI\_I2C2\_SDA1 |  |
| 22 | +3V3 |  |

## JMISC

[Open source drawing](../../library/media/a828ffe098a59c76d3035138e852d50f58aed2c4c35397e25f9f1e835dc988d9.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PA9 | MCU\_PSSI\_D0 |
| 2 | PE2 | MCU\_TRACE\_CLK |
| 3 | PC7 | MCU\_PSSI\_D1 |
| 4 | PE3 | MCU\_TRACE\_D0 |
| 5 | PC8 | MCU\_PSSI\_D2 |
| 6 | PE4 | MCU\_TRACE\_D1 |
| 7 | PE1 | MCU\_PSSI\_D3 |
| 8 | PE5 | MCU\_TRACE\_D2 |
| 9 | PC11 | MCU\_PSSI\_D4 |
| 10 | PE6 | MCU\_TRACE\_D3 |
| 11 | PD3 | MCU\_PSSI\_D5 |
| 12 | PE7 | MCU\_USART2\_RX |
| 13 | PF4 | MCU\_PSSI\_D6 |
| 14 | PE8 | MCU\_USART2\_TX |
| 15 | PI7 | MCU\_PSSI\_D7 |
| 16 | PF1 | MCU\_I2C2\_SCL |
| 17 | PA6 | MCU\_PSSI\_PDCK |
| 18 | PF0 | MCU\_I2C2\_SDA |
| 19 | PI5 | MCU\_PSSI\_RDY |
| 20 | PA0 | MCU\_GPIO\_PA0 |
| 21 | PH8 | MCU\_PSSI\_DE |
| 22 | PA1 | MCU\_GPIO\_PA1 |
| 23 | PA11 | MCU\_UART4\_RX |
| 24 | PA2 | MCU\_GPIO\_PA2 |
| 25 | PA12 | MCU\_UART4\_TX |
| 26 | GND |  |
| 27 | GND |  |
| 28 | EAR\_P |  |
| 29 | MIC\_IN+ |  |
| 30 | EAR\_M |  |
| 31 | MIC\_IN- |  |
| 32 | LINEOUT\_P |  |
| 33 | MIC\_BIAS |  |
| 34 | LINEOUT\_M |  |
| 35 | GND |  |
| 36 | HPH\_L |  |
| 37 | SOC\_GPIO\_10\_SE0 | MISO |
| 38 | HPH\_R |  |
| 39 | SOC\_GPIO\_11\_SE0 | MOSI |
| 40 | HPH\_REF |  |
| 41 | SOC\_GPIO\_12\_SE0 | SCK |
| 42 | HS\_DET |  |
| 43 | SOC\_GPIO\_13\_SE0 | CS0 |
| 44 | GND |  |
| 45 | SOC\_GPIO\_15\_SE0 | CS2 |
| 46 | SOC\_GPIO\_120 | I2S2\_SCK |
| 47 | SOC\_GPIO\_14\_SE0 | CS1 |
| 48 | SOC\_GPIO\_121 | I2S2\_WS |
| 49 | SOC\_GPIO\_73 |  |
| 50 | SOC\_GPIO\_122 | I2S2\_DATA0 |
| 51 | SOC\_GPIO\_74 |  |
| 52 | SOC\_GPIO\_123 | I2S2\_DATA1 |
| 53 | +3V3 |  |
| 54 | +5V USB |  |
| 55 | +3V3 |  |
| 56 | +5V USB |  |
| 57 | +1V8 |  |
| 58 | GND |  |
| 59 | SOC\_VCOIN | MCU\_VBAT |
| 60 | NC |  |

## JMEDIA

[Open source drawing](../../library/media/a828ffe098a59c76d3035138e852d50f58aed2c4c35397e25f9f1e835dc988d9.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | GND |  |
| 3 | MIPI\_DSI0\_CLK\_M |  |
| 4 | MIPI\_DSI0\_L1\_P |  |
| 5 | MIPI\_DSI0\_CLK\_P |  |
| 6 | MIPI\_DSI0\_L1\_M |  |
| 7 | GND |  |
| 8 | GND |  |
| 9 | MIPI\_DSI0\_L2\_M |  |
| 10 | MIPI\_DSI0\_L0\_P |  |
| 11 | MIPI\_DSI0\_L2\_P |  |
| 12 | MIPI\_DSI0\_L0\_M |  |
| 13 | GND |  |
| 14 | GND |  |
| 15 | MIPI\_DSI0\_L3\_M |  |
| 16 | GPIO\_67 | SOC\_CAM\_MCLK0 |
| 17 | MIPI\_DSI0\_L3\_P |  |
| 18 | GPIO\_68 | SOC\_CAM\_MCLK1 |
| 19 | GND |  |
| 20 | GND |  |
| 21 | CSI0\_C0\_LN0\_M |  |
| 22 | GPIO\_59 | CCI\_I2C2\_SDA1 |
| 23 | CSI0\_B0\_LN0\_P |  |
| 24 | GPIO\_60 | CCI\_I2C2\_SCL1 |
| 25 | GND |  |
| 26 | GND |  |
| 27 | CSI0\_B1\_LN1\_M |  |
| 28 | CSI1\_B2\_LN3\_P |  |
| 29 | CSI0\_A1\_LN1\_P |  |
| 30 | CSI1\_C2\_LN3\_M |  |
| 31 | GND |  |
| 32 | GND |  |
| 33 | CSI0\_A0\_CLK\_M |  |
| 34 | CSI1\_C1\_LN2\_P |  |
| 35 | CSI0\_NC\_CLK\_P |  |
| 36 | CSI1\_A2\_LN2\_M |  |
| 37 | GND |  |
| 38 | GND |  |
| 39 | CSI0\_A2\_LN2\_M |  |
| 40 | CSI1\_NC\_CLK\_P |  |
| 41 | CSI0\_C1\_LN2\_P |  |
| 42 | CSI1\_A0\_CLK\_M |  |
| 43 | GND |  |
| 44 | GND |  |
| 45 | CSI0\_C2\_LN3\_M |  |
| 46 | CSI1\_A1\_LN1\_P |  |
| 47 | CSI0\_B2\_LN3\_P |  |
| 48 | CSI1\_B1\_LN1\_M |  |
| 49 | GND |  |
| 50 | GND |  |
| 51 | GPIO\_58 | CCI\_I2C0\_SCL1 |
| 52 | CSI1\_B0\_LN0\_P |  |
| 53 | GPIO\_57 | CCI\_I2C0\_SDA1 |
| 54 | CSI1\_C0\_LN0\_M |  |
| 55 | GND |  |
| 56 | GND |  |
| 57 | VIN |  |
| 58 | +3V3 |  |
| 59 | VIN |  |
| 60 | +3V3 |  |

## JOMEGA

[Open source drawing](../../library/media/6bf23d3c7ecd36076bc86eb2e73c4329a6ef7b82d5b67d8f4a9daf5407b2ae25.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | VIN |  |
| 2 | GND |  |
| 3 | VIN |  |
| 4 | GND |  |
| 5 | VIN |  |
| 6 | GND |  |
| 7 | VIN |  |
| 8 | GND |  |
| 9 | VIN |  |
| 10 | GND |  |
| 11 | VIN |  |
| 12 | GND |  |
| 13 | VIN |  |
| 14 | GND |  |
| 15 | GND |  |
| 16 | GND |  |
| 17 | GND |  |
| 18 | USB1\_SS\_TX\_P |  |
| 19 | GND |  |
| 20 | USB1\_SS\_TX\_N |  |
| 21 | GND |  |
| 22 | GND |  |
| 23 | GND |  |
| 24 | USB1\_HS\_D\_P |  |
| 25 | GND |  |
| 26 | USB1\_HS\_D\_N |  |
| 27 | GND |  |
| 28 | GND |  |
| 29 | GND |  |
| 30 | USB1\_SS\_RX\_P |  |
| 31 | GND |  |
| 32 | USB1\_SS\_RX\_N |  |
| 33 | GND |  |
| 34 | GND |  |
| 35 | GND |  |
| 36 | USB2\_SS\_TX\_P |  |
| 37 | GND |  |
| 38 | USB2\_SS\_TX\_N |  |
| 39 | MCU\_GPIO\_PC0 |  |
| 40 | GND |  |
| 41 | MCU\_GPIO\_PC1 |  |
| 42 | USB2\_HS\_D\_P |  |
| 43 | MCU\_GPIO\_PC2 |  |
| 44 | USB2\_HS\_D\_N |  |
| 45 | MCU\_GPIO\_PC3 |  |
| 46 | GND |  |
| 47 | MCU\_GPIO\_PD12 |  |
| 48 | USB2\_SS\_RX\_P |  |
| 49 | MCU\_GPIO\_PD13 |  |
| 50 | USB2\_SS\_RX\_N |  |
| 51 | MCU\_GPIO\_PD14 |  |
| 52 | GND |  |
| 53 | MCU\_GPIO\_PD15 |  |
| 54 | USB1\_PWRON |  |
| 55 | MCU\_GPIO\_PI2 |  |
| 56 | USB1\_OVERCUR |  |
| 57 | MIC2\_IN+ |  |
| 58 | USB2\_PWRON |  |
| 59 | MIC2\_IN- |  |
| 60 | USB2\_OVERCUR |  |
| 61 | MIC2\_BIAS |  |
| 62 | GPIO\_39 | MISO |
| 63 | JTAG\_TMS |  |
| 64 | GPIO\_40 | MOSI |
| 65 | JTAG\_TDO |  |
| 66 | GPIO\_37 | SCK |
| 67 | JTAG\_TDI |  |
| 68 | GPIO\_38 | CS |
| 69 | JTAG\_TCK |  |
| 70 | PM\_PS\_HOLD |  |
| 71 | JTAG\_SRST |  |
| 72 | GPIO\_52 | FORCE\_USB\_BOOT |
| 73 | JTAG\_TRST |  |
| 74 | POWER\_EN |  |
| 75 | GND |  |
| 76 | GPIO\_79 | USER\_BUTTON |
| 77 | +1V8\_SPX3 |  |
| 78 | PMIC\_RESET |  |
| 79 | +1V8 |  |
| 80 | RTSS\_RESET |  |
| 81 | +1V8 |  |
| 82 | RTSS\_PS\_HOLD |  |
| 83 | GPIO\_71 | QUP0\_SE7\_TX |
| 84 | GND |  |
| 85 | GPIO\_72 | QUP0\_SE7\_RX |
| 86 | PD5 | FDCAN1\_TX |
| 87 | PWR\_DISABLE |  |
| 88 | PI9 | FDCAN1\_RX |
| 89 | FORCE\_BOOT |  |
| 90 | GND |  |
| 91 | +3V3 |  |
| 92 | PA10 | FDCAN2\_TX |
| 93 | +3V3 |  |
| 94 | PD9 | FDCAN2\_RX |
| 95 | +3V3 |  |
| 96 | GND |  |
| 97 | +5V |  |
| 98 | PF6 | FDCAN3\_TX |
| 99 | +5V |  |
| 100 | PF7 | FDCAN3\_RX |

## Alternate view 1

This view can repeat a connector or show another revision. Check its source separately.

### JCTL

[Open source drawing](../../library/media/4f4dbe49fe5c94a3f32ed07e8f8e689b4657c7d30335ffda28f1593f2db73282.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/tutorials/first-steps/user-manual/assets/ABX00181_pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | FORCE\_BOOT |  |
| 3 | POWER\_EN |  |
| 4 | GPIO\_43 | QUP0\_SE7\_TX |
| 5 | GPIO\_103 |  |
| 6 | GPIO\_44 | QUP0\_SE7\_RX |
| 7 | GND |  |
| 8 | PMIC\_RESET |  |
| 9 | +1V8 |  |
| 10 | PWR\_DISABLE |  |

### QWIIC

[Open source drawing](../../library/media/4f4dbe49fe5c94a3f32ed07e8f8e689b4657c7d30335ffda28f1593f2db73282.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/tutorials/first-steps/user-manual/assets/ABX00181_pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | +3V3 |  |
| 3 | PC9 | I2C3\_SDA |
| 4 | PA8 | I2C3\_SCL |

### terminal

[Open source drawing](../../library/media/4f4dbe49fe5c94a3f32ed07e8f8e689b4657c7d30335ffda28f1593f2db73282.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/tutorials/first-steps/user-manual/assets/ABX00181_pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | CAN-H |  |
| 2 | CAN-L |  |
| 3 | GND |  |
| 4 | GND |  |
| 5 | VIN |  |

## Alternate view 2

This view can repeat a connector or show another revision. Check its source separately.

### JCTL

[Open source drawing](../../library/media/85b4c4530ee53f83cae06cef2af7883964d7e61a67d65e426c99253612a64f13.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | FORCE\_BOOT |  |
| 3 | POWER\_EN |  |
| 4 | GPIO\_43 | QUP0\_SE7\_TX |
| 5 | GPIO\_103 |  |
| 6 | GPIO\_44 | QUP0\_SE7\_RX |
| 7 | GND |  |
| 8 | PMIC\_RESET |  |
| 9 | +1V8 |  |
| 10 | PWR\_DISABLE |  |

### QWIIC

[Open source drawing](../../library/media/85b4c4530ee53f83cae06cef2af7883964d7e61a67d65e426c99253612a64f13.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GND |  |
| 2 | +3V3 |  |
| 3 | PC9 | I2C3\_SDA |
| 4 | PA8 | I2C3\_SCL |

### terminal

[Open source drawing](../../library/media/85b4c4530ee53f83cae06cef2af7883964d7e61a67d65e426c99253612a64f13.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | CAN-H |  |
| 2 | CAN-L |  |
| 3 | GND |  |
| 4 | GND |  |
| 5 | VIN |  |
