[All pin sheets](../PIN-SHEETS.md)

# Espressif · ESP32-DevKitC V4

ESP32 original · Revision Multiple source/revision records; see individual assets

Transcribed 2026-10-05 · Review **single-entry**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

> Not machine-confirmed: 5v

## left-header

[Open source drawing](../../library/media/e3217229b995ec7e1b5c525ffd93eced3b3a17827806907dd25a1609667283e2.png) · [Original source](https://raw.githubusercontent.com/espressif/esp-dev-kits/ab7aff2e0c171e6918c88555b700798f36caeb67/docs/_static/esp32-devkitc/esp32_devkitC_v4_pinlayout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 5V0 | 5V |
| 2 | GPIO11 | CMD · OD/IE/WPU |
| 3 | GPIO10 | D3 · OD/IE/WPU |
| 4 | GPIO9 | D2 · OD/IE/WPU |
| 5 | GPIO13 | 13 · RTC · TOUCH4 · ADC2\_4 · MTCK · HSPI\_MOSI · OD/IE/WPD |
| 6 | GND |  |
| 7 | GPIO12 | 12 · RTC · ADC2\_5 · TOUCH5 · MTDI · HSPI\_MISO · VDD\_FLASH · OD/IE/WPD |
| 8 | GPIO14 | 14 · RTC · ADC2\_6 · TOUCH6 · MTMS · HSPI\_SCK · OD/IE/WPU |
| 9 | GPIO27 | 27 · RTC · ADC2\_7 · TOUCH7 · OD/ID |
| 10 | GPIO26 | 26 · RTC · ADC2\_9 · DAC\_2 · OD/ID |
| 11 | GPIO25 | 25 · RTC · ADC2\_8 · DAC\_1 · OD/ID |
| 12 | GPIO33 | 33 · RTC · ADC1\_5 · TOUCH8 · 32K\_XN · OD/ID |
| 13 | GPIO32 | 32 · RTC · ADC1\_4 · TOUCH9 · 32K\_XP · OD/ID |
| 14 | GPIO35 | 35 · RTC · ADC1\_7 · VDET\_2 · OD/ID |
| 15 | GPIO34 | 34 · RTC · ADC1\_6 · VDET\_1 · OD/ID |
| 16 | GPIO39 | VN · RTC · ADC1\_3 · S\_VN · OD/ID |
| 17 | GPIO36 | VP · RTC · ADC1\_0 · S\_VP · OD/ID |
| 18 | EN | PU |
| 19 | 3V3 |  |

## right-header

[Open source drawing](../../library/media/e3217229b995ec7e1b5c525ffd93eced3b3a17827806907dd25a1609667283e2.png) · [Original source](https://raw.githubusercontent.com/espressif/esp-dev-kits/ab7aff2e0c171e6918c88555b700798f36caeb67/docs/_static/esp32-devkitc/esp32_devkitC_v4_pinlayout.png)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GPIO6 | CLK · SCK · OD/IE/WPU |
| 2 | GPIO7 | D0 · OD/IE/WPU |
| 3 | GPIO8 | D1 · OD/IE/WPU |
| 4 | GPIO15 | 15 · RTC · ADC2\_3 · TOUCH3 · MTDO · HSPI\_SS · LOG · OD/IE/WPU |
| 5 | GPIO2 | 2 · RTC · ADC2\_2 · TOUCH2 · OD/IE/WPD |
| 6 | GPIO0 | 0 · RTC · ADC2\_1 · TOUCH1 · BOOT · OD/IE/WPU |
| 7 | GPIO4 | 4 · RTC · ADC2\_0 · TOUCH0 · OD/IE/WPD |
| 8 | GPIO16 | 16 · OD/IE |
| 9 | GPIO17 | 17 · OD/IE |
| 10 | GPIO5 | 5 · VSPI\_SS · SDIO · OD/IE/WPU |
| 11 | GPIO18 | 18 · VSPI\_SCK · OD/IE |
| 12 | GPIO19 | 19 · VSPI\_MISO · OD/IE |
| 13 | GND |  |
| 14 | GPIO21 | 21 · WIRE\_SDA · OD/IE |
| 15 | GPIO3 | RX · U0RXD · SERIAL\_RX · OD/IE/WPU |
| 16 | GPIO1 | TX · U0TXD · SERIAL\_TX · OD/IE/WPU |
| 17 | GPIO22 | 22 · WIRE\_SCL · OD/IE |
| 18 | GPIO23 | 23 · VSPI\_MOSI · WIRE\_MOSI · OD/IE |
| 19 | GND |  |

## Alternate view 1

This view can repeat a connector or show another revision. Check its source separately.

### left-header

[Open source drawing](../../library/media/4f8547ea19c8ee6da2cea8528c77274d3a590b8891062808f4dfcdb58c55ebb3.jpg) · [Original source](https://mischianti.org/wp-content/uploads/2021/07/ESP32-DEV-KIT-DevKitC-v4-pinout-mischianti.jpg)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 5v | 5V |
| 2 | GPIO11 | CMD · 30 · RTS 1 · HSPI\_CMD · SD CMD · Flash CMD |
| 3 | GPIO10 | D3 · 29 · TXD 1 · HSPI\_Data3 · SD Data3 · Flash D3 |
| 4 | GPIO09 | D2 · 28 · RXD 1 · HSPI\_Data2 · SD Data2 · Flash D2 |
| 5 | GPIO13 | 13 · 20 · ADC2\_4 · HSPI\_ID · Touch4 · RTC GPIO14 |
| 6 | GND |  |
| 7 | GPIO12 | 12 · 18 · ADC2\_5 · HSPI\_Q · Touch5 · RTC GPIO15 |
| 8 | GPIO14 | 14 · 17 · ADC2\_6 · HSPI\_CLK · Touch6 · RTC GPIO16 |
| 9 | GPIO27 | 27 · 16 · ADC2\_7 · Touch7 · RTC GPIO17 |
| 10 | GPIO26 | 26 · 15 · ADC2\_9 · RTC GPIO7 · DAC 2 |
| 11 | GPIO25 | 25 · 14 · ADC2\_8 · RTC GPIO6 · DAC 1 |
| 12 | GPIO33 | 33 · 13 · ADC1\_5 · Touch8 · Xtal32N · RTC GPIO8 |
| 13 | GPIO32 | 32 · 12 · ADC1\_4 · Touch9 · Xtal32P · RTC GPIO9 |
| 14 | GPIO35 | 35 · 11 · ADC1\_7 · RTC GPIO5 · Input only |
| 15 | GPIO34 | 34 · 10 · ADC1\_6 · RTC GPIO4 · Input only |
| 16 | GPIO39 | VN · 8 · ADC1\_3 · SensVN · RTC GPIO3 · Input only |
| 17 | GPIO36 | VP · 5 · ADC1\_0 · SensVP · RTC GPIO0 · Input only |
| 18 | EN |  |
| 19 | 3.3v | 3V3 |

### right-header

[Open source drawing](../../library/media/4f8547ea19c8ee6da2cea8528c77274d3a590b8891062808f4dfcdb58c55ebb3.jpg) · [Original source](https://mischianti.org/wp-content/uploads/2021/07/ESP32-DEV-KIT-DevKitC-v4-pinout-mischianti.jpg)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | GPIO6 | CLK · 31 · CTS 1 · HSPI\_CLK · SD CLK · Flash SCK |
| 2 | GPIO7 | D0 · 32 · RTS 2 · HSPI\_Data0 · SD Data0 · Flash D0 |
| 3 | GPIO8 | D1 · 33 · CTS 2 · HSPI\_Data1 · SD Data1 · Flash D1 |
| 4 | GPIO15 | 15 · 21 · ADC2\_3 · HSPI\_CS0 · Touch3 · RTC GPIO13 |
| 5 | GPIO2 | 2 · 22 · ADC2\_2 · HSPI\_WP0 · Touch2 · RTC GPIO12 |
| 6 | GPIO0 | 0 · 23 · ADC2\_1 · CLK1 · Touch1 · RTC GPIO11 |
| 7 | GPIO4 | 4 · 24 · ADC2\_0 · HSPI\_HD · Touch0 · RTC GPIO10 |
| 8 | GPIO16 | 16 · 25 · RXD 2 |
| 9 | GPIO17 | 17 · 27 · TXD 2 |
| 10 | GPIO5 | 5 · 34 · V\_SPI\_CS0 · SS |
| 11 | GPIO18 | 18 · 35 · V\_SPI\_CLK · SCK |
| 12 | GPIO19 | 19 · 38 · V\_SPI\_Q · MISO · CTS 0 |
| 13 | GND |  |
| 14 | GPIO21 | 21 · 42 · VSPI\_HD · SDA |
| 15 | GPIO3 | RX · 40 · RXD 0 · CLK2 |
| 16 | GPIO1 | TX · 41 · TXD 0 · CLK3 |
| 17 | GPIO22 | 22 · 39 · V\_SPI\_WP · SCL · RTS 0 |
| 18 | GPIO23 | 23 · 36 · V\_SPI\_D · MOSI |
| 19 | GND |  |
