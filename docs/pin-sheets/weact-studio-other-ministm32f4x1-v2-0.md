[All pin sheets](../PIN-SHEETS.md)

# WeAct Studio · MiniSTM32F4x1 (v2.0+)

 · Revision Multiple source/revision records; see individual assets

Transcribed 2026-10-05 · Review **single-entry**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

> Not machine-confirmed: PA3

## left-header

[Open source drawing](../../library/media/e176d55d4b353f9cbd52e6d7029ca364f2c2fa53ec03accbe2edfe64cf4d7748.png) · [Original source](https://raw.githubusercontent.com/WeActStudio/WeActStudio.MiniSTM32F4x1/05380f5c41f38eea8966a81c5acdeb7512cd909f/images/STM32F4x1_PinoutDiagram_RichardBalint.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PB12 | B12 · 25 · SMBA2 · SCK3 (F411) · NSS2 · NSS4 · T1\_BKIN |
| 2 | PB13 | B13 · 26 · SCK4 (F411) · SCK2 · T1\_CH1N |
| 3 | PB14 | B14 · 27 · SD\_D6 · MISO2 · T2\_CH2N · EXT\_SD2 |
| 4 | PB15 | B15 · 28 · SD\_CK · MOSI2 · T1\_CH3N · RTC\_50Hz · RTC\_REFIN |
| 5 | PA8 | A8 · 29 · SCL3 · CK1 · SD\_D1 · T1\_CH1 · USB FS\_SOF |
| 6 | PA9 | A9 · 30 · SMBA3 · TX1 · SD\_D2 · T1\_CH2 · USB/OTG FS\_VBUS |
| 7 | PA10 | A10 · 31 · RX1 · MOSI5 (F411) · T1\_CH3 · USB FS\_ID |
| 8 | PA11 | A11 · 32 · CTS1 · TX6 · MISO4 (F411) · T1\_CH4 · USB FS DM(-) |
| 9 | PA12 | A12 · 33 · RTS1 · RX6 · MISO5 (F411) · T1\_ETR · USB FS DP(+) |
| 10 | PA15 | A15 · 38 · TX1 (F411) · NSS1 · NSS3 · T2\_CH1 · T2\_ETR · JTDI |
| 11 | PB3 | B3 · 39 · SDA2 · RX1 (F411) · SCK1 · SCK3 · T2\_CH2 · JTDO-SWO |
| 12 | PB4 | B4 · 40 · SDA3 · SD\_D0 · MISO1 · MISO3 · T3\_CH1 · JTRST |
| 13 | PB5 | B5 · 41 · SMBA1 · SD\_D3 · MOSI1 · MOSI3 · T3\_CH2 |
| 14 | PB6 | B6 · 42 · SCL1 · TX1 · T4\_CH1 |
| 15 | PB7 | B7 · 43 · SDA1 · RX1 · SD\_D0 · T4\_CH2 |
| 16 | PB8 | B8 · 45 · SCL1 (SDA3) · SD\_D4 · MOSI5 (F411) · T4\_CH3 · T10\_CH1 |
| 17 | PB9 | B9 · 46 · SDA1 (SDA2) · SD\_D5 · NSS2 · T4\_CH4 · T11\_CH1 |
| 18 | 5V |  |
| 19 | GND | G · 47 |
| 20 | 3V3 | 48 |

## right-header

[Open source drawing](../../library/media/e176d55d4b353f9cbd52e6d7029ca364f2c2fa53ec03accbe2edfe64cf4d7748.png) · [Original source](https://raw.githubusercontent.com/WeActStudio/WeActStudio.MiniSTM32F4x1/05380f5c41f38eea8966a81c5acdeb7512cd909f/images/STM32F4x1_PinoutDiagram_RichardBalint.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | VBAT | VB · 1 |
| 2 | PC13 | C13 · 2 · LED BLUE · RTC\_AMP1 · RTC OUT · RTC TS |
| 3 | PC14 | C14 · 3 · OSC32 IN |
| 4 | PC15 | C15 · 4 · OSC32 OUT |
| 5 | NRST | R · 7 |
| 6 | PA0 | A0 · 10 · ADC0 · CTS2 · WKUP1 · T2\_CH1 · T2\_ET · T5\_CH1 |
| 7 | PA1 | A1 · 11 · ADC1 · RTS2 · MOSI4 (F411) · T2\_CH2 · T5\_CH2 |
| 8 | PA2 | A2 · 12 · ADC2 · TX2 · T2\_CH3 · T5\_CH3 · T9\_CH1 |
| 9 | PA3 | A3 · 13 · ADC3 · RX2 · T2\_CH4 · T5\_CH4 · T9\_CH2 |
| 10 | PA4 | A4 · 14 · ADC4 · CK2 · NSS1 · NSS3 |
| 11 | PA5 | A5 · 15 · ADC5 · SCK1 · T2\_CH1 · T2\_ET |
| 12 | PA6 | A6 · 16 · ADC6 · SD CMD · MISO1 · T1\_BKIN · T3\_CH1 |
| 13 | PA7 | A7 · 17 · ADC7 · MOSI1 · T1\_CH1N · T3\_CH2 |
| 14 | PB0 | B0 · 18 · ADC8 · SCK5 (F411) · T1\_CH2N · T3\_CH3 |
| 15 | PB1 | B1 · 19 · ADC9 · NSS5 (F411) · T1\_CH3N · T3\_CH4 |
| 16 | PB2 | B2 · 20 · BOOT1 |
| 17 | PB10 | B10 · 21 · SCL2 · SD\_D7 · SCK2 · T2\_CH3 |
| 18 | 3V3 | 24 |
| 19 | GND | G · 23 |
| 20 | 5V |  |

## SWD

[Open source drawing](../../library/media/e176d55d4b353f9cbd52e6d7029ca364f2c2fa53ec03accbe2edfe64cf4d7748.png) · [Original source](https://raw.githubusercontent.com/WeActStudio/WeActStudio.MiniSTM32F4x1/05380f5c41f38eea8966a81c5acdeb7512cd909f/images/STM32F4x1_PinoutDiagram_RichardBalint.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 3V3 |  |
| 2 | PA13 | DIO · 34 · JTMS / SWDIO |
| 3 | PA14 | SCK · 37 · JTCK / SWCLK |
| 4 | GND |  |

## Alternate view 1

This view can repeat a connector or show another revision. Check its source separately.

### left-header

[Open source drawing](../../library/media/a5d61bde884c4a5e1bbed1716482ca4595cf24b9e2f18cc259832284b39ebfef.png) · [Original source](https://raw.githubusercontent.com/WeActStudio/WeActStudio.MiniSTM32F4x1/05380f5c41f38eea8966a81c5acdeb7512cd909f/General%20document/STM32F4x1%20v2.0%2B%20Pin%20Layout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PB12 | B12 · 25 · SMBA2 · SCK3 (F411) · NSS2 · NSS4 · T1\_BKIN |
| 2 | PB13 | B13 · 26 · SCK4 (F411) · SCK2 · T1\_CH1N |
| 3 | PB14 | B14 · 27 · SD\_D6 · MISO2 · T2\_CH2N · EXT\_SD2 |
| 4 | PB15 | B15 · 28 · SD\_CK · MOSI2 · T1\_CH3N · RTC\_50Hz · RTC\_REFIN |
| 5 | PA8 | A8 · 29 · SCL3 · CK1 · SD\_D1 · T1\_CH1 · USB FS\_SOF |
| 6 | PA9 | A9 · 30 · SMBA3 · TX1 · SD\_D2 · T1\_CH2 · USB/OTG FS\_VBUS |
| 7 | PA10 | A10 · 31 · RX1 · MOSI5 (F411) · T1\_CH3 · USB FS\_ID |
| 8 | PA11 | A11 · 32 · CTS1 · TX6 · MISO4 (F411) · T1\_CH4 · USB FS DM(-) |
| 9 | PA12 | A12 · 33 · RTS1 · RX6 · MISO5 (F411) · T1\_ETR · USB FS DP(+) |
| 10 | PA15 | A15 · 38 · TX1 (F411) · NSS1 · NSS3 · T2\_CH1 · T2\_ETR · JTDI |
| 11 | PB3 | B3 · 39 · SDA2 · RX1 (F411) · SCK1 · SCK3 · T2\_CH2 · JTDO-SWO |
| 12 | PB4 | B4 · 40 · SDA3 · SD\_D0 · MISO1 · MISO3 · T3\_CH1 · JTRST |
| 13 | PB5 | B5 · 41 · SMBA1 · SD\_D3 · MOSI1 · MOSI3 · T3\_CH2 |
| 14 | PB6 | B6 · 42 · SCL1 · TX1 · T4\_CH1 |
| 15 | PB7 | B7 · 43 · SDA1 · RX1 · SD\_D0 · T4\_CH2 |
| 16 | PB8 | B8 · 45 · SCL1 (SDA3) · SD\_D4 · MOSI5 (F411) · T4\_CH3 · T10\_CH1 |
| 17 | PB9 | B9 · 46 · SDA1 (SDA2) · SD\_D5 · NSS2 · T4\_CH4 · T11\_CH1 |
| 18 | 5V |  |
| 19 | GND | G · 47 |
| 20 | 3V3 | 48 |

### right-header

[Open source drawing](../../library/media/a5d61bde884c4a5e1bbed1716482ca4595cf24b9e2f18cc259832284b39ebfef.png) · [Original source](https://raw.githubusercontent.com/WeActStudio/WeActStudio.MiniSTM32F4x1/05380f5c41f38eea8966a81c5acdeb7512cd909f/General%20document/STM32F4x1%20v2.0%2B%20Pin%20Layout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 5V |  |
| 2 | GND | G · 23 |
| 3 | 3V3 | 24 |
| 4 | PB10 | B10 · 21 · SCL2 · SD\_D7 · SCK2 · T2\_CH3 |
| 5 | PB2 | B2 · 20 · BOOT1 |
| 6 | PB1 | B1 · 19 · ADC9 · NSS5 (F411) · T1\_CH3N · T3\_CH4 |
| 7 | PB0 | B0 · 18 · ADC8 · SCK5 (F411) · T1\_CH2N · T3\_CH3 |
| 8 | PA7 | A7 · 17 · ADC7 · MOSI1 · T1\_CH1N · T3\_CH2 |
| 9 | PA6 | A6 · 16 · ADC6 · SD CMD · MISO1 · T1\_BKIN · T3\_CH1 |
| 10 | PA5 | A5 · 15 · ADC5 · SCK1 · T2\_CH1 · T2\_ET |
| 11 | PA4 | A4 · 14 · ADC4 · CK2 · NSS1 · NSS3 |
| 12 | PA3 | A3 · 13 · ADC3 · RX2 · T2\_CH4 · T5\_CH4 · T9\_CH2 |
| 13 | PA2 | A2 · 12 · ADC2 · TX2 · T2\_CH3 · T5\_CH3 · T9\_CH1 |
| 14 | PA1 | A1 · 11 · ADC1 · RTS2 · MOSI4 (F411) · T2\_CH2 · T5\_CH2 |
| 15 | PA0 | A0 · 10 · ADC0 · CTS2 · WKUP1 · T2\_CH1 · T2\_ET · T5\_CH1 |
| 16 | NRST | R · 7 |
| 17 | PC15 | C15 · 4 · OSC32 OUT |
| 18 | PC14 | C14 · 3 · OSC32 IN |
| 19 | PC13 | C13 · 2 · LED BLUE · RTC\_AMP1 · RTC OUT · RTC TS |
| 20 | VBAT | VB · 1 |

### SWD

[Open source drawing](../../library/media/a5d61bde884c4a5e1bbed1716482ca4595cf24b9e2f18cc259832284b39ebfef.png) · [Original source](https://raw.githubusercontent.com/WeActStudio/WeActStudio.MiniSTM32F4x1/05380f5c41f38eea8966a81c5acdeb7512cd909f/General%20document/STM32F4x1%20v2.0%2B%20Pin%20Layout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 3V3 |  |
| 2 | PA13 | DIO · 34 · JTMS / SWDIO |
| 3 | PA14 | SCK · 37 · JTCK / SWCLK |
| 4 | GND |  |
