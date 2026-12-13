[All pin sheets](../PIN-SHEETS.md)

# Adafruit · Metro M7 with microSD

i.MX RT1011 · Revision Not identified

Transcribed 2026-10-03 · Review **double-entry**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

## Left power header

[Open source drawing](../../library/media/a0b1e5657a9122e0b7aa4ab8bbee4f91e6026c37a089e6d30bff53391cab041e.png) · [Original source](https://raw.githubusercontent.com/adafruit/Adafruit-Metro-M7-with-microSD-PCB/d7e0bc2ff4d5b9304a915f01442e9cbdc6535e0e/Adafruit%20Metro%20M7%20microSD%20Pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | Unlabeled |  |
| 2 | 3.3V |  |
| 3 | RESET | RST |
| 4 | 3.3V |  |
| 5 | 5V |  |
| 6 | GND |  |
| 7 | GND |  |
| 8 | VIN |  |

## Left analog header

[Open source drawing](../../library/media/a0b1e5657a9122e0b7aa4ab8bbee4f91e6026c37a089e6d30bff53391cab041e.png) · [Original source](https://raw.githubusercontent.com/adafruit/Adafruit-Metro-M7-with-microSD-PCB/d7e0bc2ff4d5b9304a915f01442e9cbdc6535e0e/Adafruit%20Metro%20M7%20microSD%20Pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GPIO\_AD\_02 | A0 · ADC2 · SCL · PCS1 · TXD · TRACE\_CLK |
| 2 | GPIO\_AD\_01 | A1 · ADC1 · SDA · PCS1 · RXD · TRACE\_SWO |
| 3 | GPIO\_AD\_00 | A2 · ADC0 · PCS2 · TXD · TRACE0 |
| 4 | GPIO\_AD\_05 | A3 · ADC5 · PWM3\_B · PCS0 |
| 5 | GPIO\_AD\_10 | A4 · ADC10 · PWM2\_X · SDO · JTAG\_TDI |
| 6 | GPIO\_AD\_08 | A5 · ADC8 · SCL · CTS\_B/TXD · CM7\_TXEV/JTAG\_TRSTB |

## Right upper digital header

[Open source drawing](../../library/media/a0b1e5657a9122e0b7aa4ab8bbee4f91e6026c37a089e6d30bff53391cab041e.png) · [Original source](https://raw.githubusercontent.com/adafruit/Adafruit-Metro-M7-with-microSD-PCB/d7e0bc2ff4d5b9304a915f01442e9cbdc6535e0e/Adafruit%20Metro%20M7%20microSD%20Pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GPIO\_02 | SCL · PWM0\_A · RX\_SYNC |
| 2 | GPIO\_01 | SDA · PWM0\_B · RX\_BCLK |
| 3 | 3.3V |  |
| 4 | GND |  |
| 5 | GPIO\_03 | D13 · PWM1\_B · RX\_DATA0 |
| 6 | GPIO\_04 | D12 · PWM1\_A · TX\_DATA0 |
| 7 | GPIO\_05 | D11 · PWM2\_B · RXD · TX\_DATA1/RX\_DATA1 |
| 8 | GPIO\_06 | D10 · PWM2\_A · TXD · TX\_BCLK |
| 9 | GPIO\_07 | D9 · PWM3\_B · RTS\_B/RXD · TX\_SYNC |
| 10 | GPIO\_08 | D8 · PWM3\_A · CTS\_B/TXD · MCLK |

## Right lower digital header

[Open source drawing](../../library/media/a0b1e5657a9122e0b7aa4ab8bbee4f91e6026c37a089e6d30bff53391cab041e.png) · [Original source](https://raw.githubusercontent.com/adafruit/Adafruit-Metro-M7-with-microSD-PCB/d7e0bc2ff4d5b9304a915f01442e9cbdc6535e0e/Adafruit%20Metro%20M7%20microSD%20Pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GPIO\_11 | D7 · SDA · SS1\_B · RXD · TRACE3 |
| 2 | GPIO\_SD\_02 | D6 · PWM0\_A · DATA2 · TX\_DATA |
| 3 | GPIO\_SD\_01 | D5 · PWM0\_B · DATA1 · TX\_BCLK |
| 4 | GPIO\_SD\_00 | D4 · SS0\_B · TX\_SYNC · CM7\_RXEV |
| 5 | GPIO\_12 | D3 · SCL · TXD · TRACE2 |
| 6 | GPIO\_13 | D2 · PCS2 · RXD · TRACE1 |
| 7 | GPIO\_10 | D1 · D1/TX · HREQ/SCL · TXD |
| 8 | GPIO\_09 | D0 · D0/RX · SDA · SS1\_B · RXD |

## ICSP 2x3 header at bottom edge

[Open source drawing](../../library/media/a0b1e5657a9122e0b7aa4ab8bbee4f91e6026c37a089e6d30bff53391cab041e.png) · [Original source](https://raw.githubusercontent.com/adafruit/Adafruit-Metro-M7-with-microSD-PCB/d7e0bc2ff4d5b9304a915f01442e9cbdc6535e0e/Adafruit%20Metro%20M7%20microSD%20Pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 5V |  |
| 2 | GPIO\_AD\_03 | MI · MISO · ADC3 · PWM2\_B · SDI · JTAG\_DE\_B |
| 3 | GPIO\_AD\_04 | MO · MOSI · ADC4 · PWM2\_A · SDO |
| 4 | GPIO\_AD\_06 | SCK · ADC6 · PWM3\_A · HREQ |
| 5 | GND |  |
| 6 | RESET | RST |

## STEMMA QT I2C connector at bottom edge

[Open source drawing](../../library/media/a0b1e5657a9122e0b7aa4ab8bbee4f91e6026c37a089e6d30bff53391cab041e.png) · [Original source](https://raw.githubusercontent.com/adafruit/Adafruit-Metro-M7-with-microSD-PCB/d7e0bc2ff4d5b9304a915f01442e9cbdc6535e0e/Adafruit%20Metro%20M7%20microSD%20Pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GPIO\_02 | SCL · PWM0\_A · RX\_SYNC |
| 2 | GPIO\_01 | SDA · PWM0\_B · RX\_BCLK |
| 3 | 3.3V |  |
| 4 | GND |  |
