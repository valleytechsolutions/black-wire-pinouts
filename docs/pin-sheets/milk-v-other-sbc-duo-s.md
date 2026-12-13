[All pin sheets](../PIN-SHEETS.md)

# Milk-V · Duo S

 · Revision Not identified

Transcribed 2026-10-04 · Review **ocr-checked**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

> Not machine-confirmed: B3

## Right 2x13 header (pins 1-26, upper diagram)

[Open source drawing](../../library/media/8d169269477ccc90ab02a67cc2a083520ebe9999a2ccdfc0a5cccd83ecdb9447.webp) · [Original source](https://raw.githubusercontent.com/milk-v/milkv.io/01bc64d3d71bce30faec2bc4ba6dd34310e4ac8c/static/duo-s/duos-pinout.webp)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 3V3 |  |
| 2 | VSYS |  |
| 3 | B20 | I2C3\_SCL/I2C4\_SDA · PWM3 |
| 4 | VSYS |  |
| 5 | B21 | I2C3\_SDA/I2C4\_SCL |
| 6 | GND |  |
| 7 | B18 | I2C1\_SCL |
| 8 | A16 | UART0\_TX/UART1\_TX · PWM4 |
| 9 | GND |  |
| 10 | A17 | UART0\_RX/UART1\_RX · PWM5 |
| 11 | B11 | UART2\_TX · I2C1\_SDA · PWM1 |
| 12 | B19 | UART2\_TX · PWM2 |
| 13 | B12 | UART2\_RX · I2C1\_SCL · PWM2 |
| 14 | GND |  |
| 15 | B22 | UART2\_RX |
| 16 | A20 | JTAG\_TRST |
| 17 | 3V3 |  |
| 18 | A19 | UART1\_TX/UART1\_RTS · PWM7 · JTAG\_TMS |
| 19 | B13 | I2C2\_SCL · PWM3 · SPI3\_SDO |
| 20 | GND |  |
| 21 | B14 | I2C2\_SDA · SPI3\_SDI |
| 22 | A18 | UART1\_RX/UART1\_CTS · PWM6 · JTAG\_TCK |
| 23 | B15 | UART2\_TX · SPI3\_SCK |
| 24 | B16 | UART2\_RX · SPI3\_CS |
| 25 | GND |  |
| 26 | A28 | UART2\_TX/UART1\_TX |

## Left 2x13 header (pins 27-52, lower diagram)

[Open source drawing](../../library/media/8d169269477ccc90ab02a67cc2a083520ebe9999a2ccdfc0a5cccd83ecdb9447.webp) · [Original source](https://raw.githubusercontent.com/milk-v/milkv.io/01bc64d3d71bce30faec2bc4ba6dd34310e4ac8c/static/duo-s/duos-pinout.webp)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | C13 | MIPI\_TX\_0P · PWM15 |
| 2 | C15 | MIPI\_TX\_1P · I2C2\_SCL · PWM11 · SPI0\_SDI |
| 3 | C12 | MIPI\_TX\_0N · PWM14 |
| 4 | C14 | MIPI\_TX\_1N · I2C2\_SDA · PWM10 · SPI0\_SDO |
| 5 | GND |  |
| 6 | GND |  |
| 7 | C17 | MIPI\_TX\_2P · I2C1\_SCL · PWM9 · SD1\_D3 · SPI0\_CS\_X |
| 8 | C21 | MIPI\_TX\_3P · I2C1\_SCL/I2C2\_SCL · PWM15 · SD1\_D1 |
| 9 | C16 | MIPI\_TX\_2N · I2C1\_SDA · PWM8 · SD1\_D2 · SPI0\_SCK |
| 10 | C20 | MIPI\_TX\_3N · I2C1\_SDA/I2C2\_SDA · PWM14 · SD1\_D0 |
| 11 | GND |  |
| 12 | GND |  |
| 13 | C19 | MIPI\_TX\_4P · I2C2\_SCL · PWM13 · SD1\_CMD |
| 14 | E0 | UART2\_TX · PWM8 |
| 15 | C18 | MIPI\_TX\_4N · I2C2\_SDA · PWM12 · SD1\_CLK |
| 16 | E1 | UART2\_RX · I2C2\_SCL · PWM9 |
| 17 | 3V3 |  |
| 18 | E2 | I2C2\_SDA · PWM10 |
| 19 | AUDIO\_IN\_L |  |
| 20 | B3 |  |
| 21 | AUDIO\_IN\_R |  |
| 22 | B2 | UART3\_RX · I2C4\_SDA · PWM13 |
| 23 | AUDIO\_OUT\_L |  |
| 24 | B1 | UART3\_TX · I2C4\_SCL · PWM12 |
| 25 | AUDIO\_OUT\_R |  |
| 26 | VSYS |  |
