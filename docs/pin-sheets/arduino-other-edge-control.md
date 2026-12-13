[All pin sheets](../PIN-SHEETS.md)

# Arduino · Edge Control

 · Revision Not identified

Transcribed 2026-10-03 · Review **double-entry**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

## Left 2x9 connector (upper, latching CMD)

[Open source drawing](../../library/media/6049e9c42fd380be11d4cf123a753ede3e76a105ea69c3640abffda647a78c6f.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/tutorials/01.user-manual/assets/simple-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | STROBE8\_P |  |
| 2 | STROBE8\_N |  |
| 3 | STROBE9\_P |  |
| 4 | STROBE9\_N |  |
| 5 | STROBE10\_P |  |
| 6 | STROBE10\_N |  |
| 7 | STROBE11\_P |  |
| 8 | STROBE11\_N |  |
| 9 | STROBE12\_P |  |
| 10 | STROBE12\_N |  |
| 11 | STROBE13\_P |  |
| 12 | STROBE13\_N |  |
| 13 | STROBE14\_P |  |
| 14 | STROBE14\_N |  |
| 15 | STROBE15\_P |  |
| 16 | STROBE15\_N |  |
| 17 | GATED\_VBAT |  |
| 18 | GND |  |

## Left 2x9 connector (lower, solar/battery/relay)

[Open source drawing](../../library/media/6049e9c42fd380be11d4cf123a753ede3e76a105ea69c3640abffda647a78c6f.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/tutorials/01.user-manual/assets/simple-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | SOLAR+ | 18V Solar Panel |
| 2 | Unlabeled |  |
| 3 | GND |  |
| 4 | RELAY1\_P |  |
| 5 | Unlabeled |  |
| 6 | RELAY1\_N |  |
| 7 | Unlabeled |  |
| 8 | RELAY2\_P |  |
| 9 | Unlabeled |  |
| 10 | RELAY2\_N |  |
| 11 | Pull Down |  |
| 12 | RELAY3\_P |  |
| 13 | NTC |  |
| 14 | RELAY3\_N |  |
| 15 | GND |  |
| 16 | RELAY4\_P |  |
| 17 | BATTERY+ | 12V Lead-Acid Battery |
| 18 | RELAY4\_N |  |

## Right 2x9 connector 1 (+BAText/IRQ/triac)

[Open source drawing](../../library/media/6049e9c42fd380be11d4cf123a753ede3e76a105ea69c3640abffda647a78c6f.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/tutorials/01.user-manual/assets/simple-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +BAText |  |
| 2 | P1.15 | IRQ\_C\_CH\_1 |
| 3 | +BAText |  |
| 4 | P1.14 | IRQ\_C\_CH\_2 |
| 5 | +BAText |  |
| 6 | P0.26 | IRQ\_C\_CH\_3 |
| 7 | +BAText |  |
| 8 | P0.06 | IRQ\_C\_CH\_4 |
| 9 | +BAText |  |
| 10 | P0.27 | IRQ\_C\_CH\_5 |
| 11 | +BAText |  |
| 12 | P1.00 | IRQ\_C\_CH\_6 · Shared with RTC Clock (U22 PCF8563T) |
| 13 | P0.13 | CMD\_TRIAC\_CLK |
| 14 | P0.15 | CM\_TRIAC\_3 |
| 15 | GND |  |
| 16 | GND |  |
| 17 | P0.14 | CMD\_TRIAC\_DATA |
| 18 | P0.16 | CM\_TRIAC\_4 |

## Right 2x9 connector 2 (+19V reference/analog in)

[Open source drawing](../../library/media/6049e9c42fd380be11d4cf123a753ede3e76a105ea69c3640abffda647a78c6f.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/tutorials/01.user-manual/assets/simple-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +19V |  |
| 2 | X8 |  |
| 3 | +19V |  |
| 4 | X9 |  |
| 5 | +19V |  |
| 6 | X10 |  |
| 7 | +19V |  |
| 8 | X11 |  |
| 9 | GND |  |
| 10 | +5V |  |
| 11 | 0-5V\_CH5\_P | X4 |
| 12 | 0-5V\_CH1\_P | X0 |
| 13 | 0-5V\_CH6\_P | X5 |
| 14 | 0-5V\_CH2\_P | X1 |
| 15 | 0-5V\_CH7\_P | X6 |
| 16 | 0-5V\_CH3\_P | X2 |
| 17 | 0-5V\_CH8\_P | X7 |
| 18 | 0-5V\_CH4\_P | X3 |

## Right 2x9 connector 3 (latching out)

[Open source drawing](../../library/media/6049e9c42fd380be11d4cf123a753ede3e76a105ea69c3640abffda647a78c6f.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/tutorials/01.user-manual/assets/simple-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PULSE\_OUT0\_P |  |
| 2 | PULSE\_OUT0\_N |  |
| 3 | PULSE\_OUT1\_P |  |
| 4 | PULSE\_OUT1\_N |  |
| 5 | PULSE\_OUT2\_P |  |
| 6 | PULSE\_OUT2\_N |  |
| 7 | PULSE\_OUT3\_P |  |
| 8 | PULSE\_OUT3\_N |  |
| 9 | PULSE\_OUT4\_P |  |
| 10 | PULSE\_OUT4\_N |  |
| 11 | PULSE\_OUT5\_P |  |
| 12 | PULSE\_OUT5\_N |  |
| 13 | PULSE\_OUT6\_P |  |
| 14 | PULSE\_OUT6\_N |  |
| 15 | PULSE\_OUT7\_P |  |
| 16 | PULSE\_OUT7\_N |  |
| 17 | GND |  |
| 18 | GND |  |

## Right 2x9 connector 4 (watermark input)

[Open source drawing](../../library/media/6049e9c42fd380be11d4cf123a753ede3e76a105ea69c3640abffda647a78c6f.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/tutorials/01.user-manual/assets/simple-pinout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | WaterMrk1 | X1 |
| 2 | WaterMrk2 | X2 |
| 3 | WaterMrk3 | X3 |
| 4 | WaterMrk4 | X4 |
| 5 | WaterMrk5 | X5 |
| 6 | WaterMrk6 | X6 |
| 7 | WaterMrk7 | X7 |
| 8 | WaterMrk8 | X8 |
| 9 | WaterMrk9 | X9 |
| 10 | WaterMrk10 | X10 |
| 11 | WaterMrk11 | X11 |
| 12 | WaterMrk12 | X12 |
| 13 | WaterMrk13 | X13 |
| 14 | WaterMrk14 | X14 |
| 15 | WaterMrk15 | X15 |
| 16 | WaterMrk16 | X16 |
| 17 | P0.05 | SENSOR COMMON |
| 18 | P0.05 | SENSOR COMMON |

## SD card reader J6 (114-00841-68)

[Open source drawing](../../library/media/23953c699f950d715e6e1175a79c4664026299d3dc2e14c0656495ede91978b5.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | DATA2 |  |
| 2 | P1.12 | CD/DAT3/SS |
| 3 | P0.20 | CMD/COPI · QSPID0 |
| 4 | VDD | +3V3 |
| 5 | P0.19 | CLK/SCK · GPIOCLK |
| 6 | GND | VSS |
| 7 | P0.21 | DAT0/CIPO · QSPID1 |

## J5 USB

[Open source drawing](../../library/media/23953c699f950d715e6e1175a79c4664026299d3dc2e14c0656495ede91978b5.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | VBUS | IN VBUS |
| 2 | USB DP |  |
| 3 | USB DM |  |
| 4 | USB ID |  |
| 5 | GND |  |

## MKR1 socket left header

[Open source drawing](../../library/media/23953c699f950d715e6e1175a79c4664026299d3dc2e14c0656495ede91978b5.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | CS |  |
| 2 | D15 | A0 |
| 3 | D16 | A1 |
| 4 | D17 | A2 |
| 5 | D18 | A3 |
| 6 | D19 | A4 |
| 7 | D20 | A5 |
| 8 | D23 | A6 |
| 9 | D0 |  |
| 10 | D1 |  |
| 11 | D2 |  |
| 12 | D3 |  |
| 13 | D4 |  |
| 14 | D5 |  |

## MKR1 socket right header

[Open source drawing](../../library/media/23953c699f950d715e6e1175a79c4664026299d3dc2e14c0656495ede91978b5.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +5V |  |
| 2 | VIN | P1.02 · ON\_MKR1 |
| 3 | +3V3 |  |
| 4 | GND |  |
| 5 | RESET | RESET\_N |
| 6 | P1.10 | D14 · TXD\_MKR1 |
| 7 | P1.11 | D13 · RXD\_MKR1 |
| 8 | P0.11 | D12 · I2C\_SCL\_1 |
| 9 | P1.09 | D11 · I2C\_SDA\_1 |
| 10 | D10 |  |
| 11 | D9 |  |
| 12 | D8 |  |
| 13 | D7 |  |
| 14 | D6 |  |

## MKR2 socket right header

[Open source drawing](../../library/media/a5f1865766c272ca0f6b8ef9905ed71b0e8b56ac220f41288617a6ee289de188.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +5V |  |
| 2 | VIN | P1.03 · ON\_MKR2 |
| 3 | +3V3 |  |
| 4 | GND |  |
| 5 | RESET | RESET\_N |
| 6 | P0.24 | D14 · TXD\_MKR2 |
| 7 | P0.25 | D13 · RXD\_MKR2 |
| 8 | P0.02 | D12 · I2C\_SCL\_2 |
| 9 | P0.31 | D11 · I2C\_SDA\_2 |
| 10 | D10 |  |
| 11 | D9 |  |
| 12 | D8 |  |
| 13 | D7 |  |
| 14 | D6 |  |

## DEBUG 2x5 header

[Open source drawing](../../library/media/d628384cffc8f5c09de2f06dcdf37e06dda76c74732e39f9d6f18d5c255235e1.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +3V3 |  |
| 2 | SWDIO |  |
| 3 | Unlabeled |  |
| 4 | SWDCLK |  |
| 5 | Unlabeled |  |
| 6 | GND |  |
| 7 | Unlabeled |  |
| 8 | GND |  |
| 9 | RESET\_N |  |
| 10 | Unlabeled |  |

## Alternate view 1

This view can repeat a connector or show another revision. Check its source separately.

### MKR2 socket left header

[Open source drawing](../../library/media/a5f1865766c272ca0f6b8ef9905ed71b0e8b56ac220f41288617a6ee289de188.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | CS |  |
| 2 | D15 | A0 |
| 3 | D16 | A1 |
| 4 | D17 | A2 |
| 5 | D18 | A3 |
| 6 | D19 | A4 |
| 7 | D20 | A5 |
| 8 | D23 | A6 |
| 9 | D0 |  |
| 10 | D1 |  |
| 11 | D2 |  |
| 12 | D3 |  |
| 13 | D4 |  |
| 14 | D5 |  |

## Alternate view 2

This view can repeat a connector or show another revision. Check its source separately.

### Left 2x9 connector (upper, latching CMD)

[Open source drawing](../../library/media/b27e61bacb78f1f3a49d7c6ad4b0014bae61d708441c254f750b4b4b007dfd70.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | STROBE8\_P |  |
| 2 | STROBE8\_N |  |
| 3 | STROBE9\_P |  |
| 4 | STROBE9\_N |  |
| 5 | STROBE10\_P |  |
| 6 | STROBE10\_N |  |
| 7 | STROBE11\_P |  |
| 8 | STROBE11\_N |  |
| 9 | STROBE12\_P |  |
| 10 | STROBE12\_N |  |
| 11 | STROBE13\_P |  |
| 12 | STROBE13\_N |  |
| 13 | STROBE14\_P |  |
| 14 | STROBE14\_N |  |
| 15 | STROBE15\_P |  |
| 16 | STROBE15\_N |  |
| 17 | GATED\_VBAT |  |
| 18 | GND |  |

### Left 2x9 connector (lower, solar/battery/relay)

[Open source drawing](../../library/media/b27e61bacb78f1f3a49d7c6ad4b0014bae61d708441c254f750b4b4b007dfd70.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | SOLAR+ | 18V Solar Panel |
| 2 | Unlabeled |  |
| 3 | GND |  |
| 4 | RELAY1\_P |  |
| 5 | Unlabeled |  |
| 6 | RELAY1\_N |  |
| 7 | Unlabeled |  |
| 8 | RELAY2\_P |  |
| 9 | Unlabeled |  |
| 10 | RELAY2\_N |  |
| 11 | Pull Down |  |
| 12 | RELAY3\_P |  |
| 13 | NTC |  |
| 14 | RELAY3\_N |  |
| 15 | GND |  |
| 16 | RELAY4\_P |  |
| 17 | BATTERY+ | 12V Lead-Acid Battery |
| 18 | RELAY4\_N |  |

## Alternate view 3

This view can repeat a connector or show another revision. Check its source separately.

### Right 2x9 connector 1 (+BAText/IRQ/triac)

[Open source drawing](../../library/media/23f3b1b92ee985086b8d1628ac7d63341128f5b26b9129f2be1631001a5a48ab.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +BAText |  |
| 2 | P1.15 | IRQ\_C\_CH\_1 |
| 3 | +BAText |  |
| 4 | P1.14 | IRQ\_C\_CH\_2 |
| 5 | +BAText |  |
| 6 | P0.26 | IRQ\_C\_CH\_3 |
| 7 | +BAText |  |
| 8 | P0.06 | IRQ\_C\_CH\_4 |
| 9 | +BAText |  |
| 10 | P0.27 | IRQ\_C\_CH\_5 |
| 11 | +BAText |  |
| 12 | P1.00 | IRQ\_C\_CH\_6 · Shared with RTC Clock (U22 PCF8563T) |
| 13 | P0.13 | CMD\_TRIAC\_CLK |
| 14 | P0.15 | CM\_TRIAC\_3 |
| 15 | GND |  |
| 16 | GND |  |
| 17 | P0.14 | CMD\_TRIAC\_DATA |
| 18 | P0.16 | CM\_TRIAC\_4 |

### Right 2x9 connector 2 (+19V reference/analog in)

[Open source drawing](../../library/media/23f3b1b92ee985086b8d1628ac7d63341128f5b26b9129f2be1631001a5a48ab.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | +19V |  |
| 2 | X8 |  |
| 3 | +19V |  |
| 4 | X9 |  |
| 5 | +19V |  |
| 6 | X10 |  |
| 7 | +19V |  |
| 8 | X11 |  |
| 9 | GND |  |
| 10 | +5V |  |
| 11 | 0-5V\_CH5\_P | X4 |
| 12 | 0-5V\_CH1\_P | X0 |
| 13 | 0-5V\_CH6\_P | X5 |
| 14 | 0-5V\_CH2\_P | X1 |
| 15 | 0-5V\_CH7\_P | X6 |
| 16 | 0-5V\_CH3\_P | X2 |
| 17 | 0-5V\_CH8\_P | X7 |
| 18 | 0-5V\_CH4\_P | X3 |

### Right 2x9 connector 3 (latching out)

[Open source drawing](../../library/media/23f3b1b92ee985086b8d1628ac7d63341128f5b26b9129f2be1631001a5a48ab.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | PULSE\_OUT0\_P |  |
| 2 | PULSE\_OUT0\_N |  |
| 3 | PULSE\_OUT1\_P |  |
| 4 | PULSE\_OUT1\_N |  |
| 5 | PULSE\_OUT2\_P |  |
| 6 | PULSE\_OUT2\_N |  |
| 7 | PULSE\_OUT3\_P |  |
| 8 | PULSE\_OUT3\_N |  |
| 9 | PULSE\_OUT4\_P |  |
| 10 | PULSE\_OUT4\_N |  |
| 11 | PULSE\_OUT5\_P |  |
| 12 | PULSE\_OUT5\_N |  |
| 13 | PULSE\_OUT6\_P |  |
| 14 | PULSE\_OUT6\_N |  |
| 15 | PULSE\_OUT7\_P |  |
| 16 | PULSE\_OUT7\_N |  |
| 17 | GND |  |
| 18 | GND |  |

### Right 2x9 connector 4 (watermark input)

[Open source drawing](../../library/media/23f3b1b92ee985086b8d1628ac7d63341128f5b26b9129f2be1631001a5a48ab.png) · [Original source](https://raw.githubusercontent.com/arduino/docs-content/dab66ecbd6ad52cd742da6c19c5b6330a7f2caae/content/hardware/pro-solutions/solutions-and-kits/edge-control/downloads/AKX00034-full-pinout.pdf)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | WaterMrk1 | X1 |
| 2 | WaterMrk2 | X2 |
| 3 | WaterMrk3 | X3 |
| 4 | WaterMrk4 | X4 |
| 5 | WaterMrk5 | X5 |
| 6 | WaterMrk6 | X6 |
| 7 | WaterMrk7 | X7 |
| 8 | WaterMrk8 | X8 |
| 9 | WaterMrk9 | X9 |
| 10 | WaterMrk10 | X10 |
| 11 | WaterMrk11 | X11 |
| 12 | WaterMrk12 | X12 |
| 13 | WaterMrk13 | X13 |
| 14 | WaterMrk14 | X14 |
| 15 | WaterMrk15 | X15 |
| 16 | WaterMrk16 | X16 |
| 17 | P0.05 | SENSOR COMMON |
| 18 | P0.05 | SENSOR COMMON |
