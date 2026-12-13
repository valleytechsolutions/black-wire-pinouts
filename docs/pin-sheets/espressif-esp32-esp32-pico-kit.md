[All pin sheets](../PIN-SHEETS.md)

# Espressif · ESP32-PICO-KIT

ESP32 original · Revision Multiple source/revision records; see individual assets

Transcribed 2026-10-04 · Review **single-entry**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

> Not machine-confirmed: 33, GPIO37, GPIO38, 35, GPIO21, GPIO7

## Left header

[Open source drawing](../../library/media/17fa616a69998d633a3226f8ea191309c9f8e7897e8e523368e3093fc5b02a3d.png) · [Original source](https://raw.githubusercontent.com/espressif/esp-dev-kits/ab7aff2e0c171e6918c88555b700798f36caeb67/docs/_static/esp32-pico-kit/esp32-pico-kit-v4-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 5V0 | 5V |
| 2 | GND |  |
| 3 | 3V3 |  |
| 4 | 0 | ADC2\_CH1 · TOUCH1 · RTC\_GPIO11 · CLK\_OUT1 · EMAC\_TX\_CLK |
| 5 | 4 | ADC2\_CH0 · TOUCH0 · RTC\_GPIO10 · HSPIHD · HS2\_DATA1 · SD\_DATA1 · EMAC\_TX\_ER |
| 6 | 2 | ADC2\_CH2 · TOUCH2 · RTC\_GPIO12 · HSPIWP · HS2\_DATA0 · SD\_DATA0 |
| 7 | 15 | ADC2\_CH3 · TOUCH3 · RTC\_GPIO13 · MTDO · HSPICS0 · HS2\_CMD · SD\_CMD · EMAC\_RXD3 |
| 8 | 13 | ADC2\_CH4 · TOUCH4 · RTC\_GPIO14 · MTCK · HSPID · HS2\_DATA3 · SD\_DATA3 · EMAC\_RX\_ER |
| 9 | 12 | ADC2\_CH5 · TOUCH5 · RTC\_GPIO15 · MTDI · HSPIQ · HS2\_DATA2 · SD\_DATA2 · EMAC\_TXD3 |
| 10 | 14 | ADC2\_CH6 · TOUCH6 · RTC\_GPIO16 · MTMS · HSPICLK · HS2\_CLK · SD\_CLK · EMAC\_TXD2 |
| 11 | GPIO27 | 27 · ADC2\_CH7 · TOUCH7 · RTC\_GPIO17 · EMAC\_RX\_DV |
| 12 | 33 | 32K\_XN · ADC1\_CH5 · TOUCH8 · RTC\_GPIO8 |
| 13 | 32 | 32K\_XP · ADC1\_CH4 · TOUCH9 · RTC\_GPIO9 |
| 14 | GPIO26 | 26 · DAC\_2 · ADC2\_CH9 · RTC\_GPIO7 · EMAC\_RXD1 |
| 15 | GPIO25 | 25 · DAC\_1 · ADC2\_CH8 · RTC\_GPIO6 · EMAC\_RXD0 |
| 16 | GPIO39 | VN · ADC1\_CH3 · RTC\_GPIO3 |
| 17 | GPIO36 | VP · ADC1\_CH0 · RTC\_GPIO0 |
| 18 | GPIO11 | D2 · SD\_CMD · SPICS0 · HS1\_CMD · U1RTS |
| 19 | GPIO17 | D0 · HS1\_DATA5 · U2TXD · EMAC\_CLK\_OUT\_180 |
| 20 | GPIO16 | CS · HS1\_DATA4 · U2RXD · EMAC\_CLK\_OUT |

## Right header

[Open source drawing](../../library/media/17fa616a69998d633a3226f8ea191309c9f8e7897e8e523368e3093fc5b02a3d.png) · [Original source](https://raw.githubusercontent.com/espressif/esp-dev-kits/ab7aff2e0c171e6918c88555b700798f36caeb67/docs/_static/esp32-pico-kit/esp32-pico-kit-v4-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 3V3 |  |
| 2 | GND |  |
| 3 | CHIP\_PU | EN |
| 4 | GPIO37 | 37 · ADC1\_CH1 · RTC\_GPIO1 |
| 5 | GPIO38 | 38 · ADC1\_CH2 · RTC\_GPIO2 |
| 6 | 34 | ADC1\_CH6 · RTC\_GPIO4 |
| 7 | 35 | ADC1\_CH7 · RTC\_GPIO5 |
| 8 | GPIO1 | TX0 · U0TXD · CLK\_OUT3 · EMAC\_RXD2 |
| 9 | GPIO3 | RX0 · U0RXD · CLK\_OUT2 |
| 10 | GPIO9 | 9 · SD\_DATA2 · SPIHD · HS1\_DATA2 · U1RXD |
| 11 | GPIO10 | 10 · SD\_DATA3 · SPIWP · HS1\_DATA3 · U1TXD |
| 12 | GPIO5 | 5 · VSPICS0 · HS1\_DATA6 · EMAC\_RX\_CLK |
| 13 | GPIO18 | 18 · VSPICLK · HS1\_DATA7 |
| 14 | GPIO23 | 23 · VSPID · HS1\_STORE |
| 15 | GPIO19 | 19 · VSPIQ · U0CTS · EMAC\_TXD0 |
| 16 | GPIO22 | 22 · VSPIWP · U0RTS · EMAC\_TXD1 |
| 17 | GPIO21 | 21 · VSPIHD · EMAC\_TX\_EN |
| 18 | GPIO6 | CLK · SD\_CLK · SPICLK · HS1\_CLK · U1CTS |
| 19 | GPIO7 | D3 · SD\_DATA0 · SPIQ · HS1\_DATA0 · U2RTS |
| 20 | GPIO8 | D1 · SD\_DATA1 · SPID · HS1\_DATA1 · U2CTS |
