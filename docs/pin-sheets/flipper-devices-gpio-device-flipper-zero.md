[All pin sheets](../PIN-SHEETS.md)

# Flipper Devices · Flipper Zero

STM32WB55 · Revision Not identified

Transcribed 2026-10-04 · Review **ocr-checked**

Use these labels to search the connector views below. **Order** follows the transcript. Confirm physical numbering, orientation and revision against the drawing before wiring.

## GPIO header

[Open source drawing](../../library/media/493bec315a31038ad4c5d3c234b531bb5417a726e997eddd996c704407edc793.jpg) · [Original source](https://cdn.flipper.net/Flipper_Zero_GPIO_Pinout_v2.jpg)

| Order | Signal | Other labels and functions |
| ---: | --- | --- |
| 1 | 5V | Up to 2A, FUSE |
| 2 | PA7 | SPI1.MOSI · I2C3.SCL · COMP2 OUT · ADC1.12 · TIM1.1N · TIM17.1 · EXTI 7 |
| 3 | PA6 | SPI1.MISO · LPUART1.CTS · ADC1.11 · TIM1.BKIN · TIM16.1 · EXTI 6 · Used by down key |
| 4 | PA4 | SPI1.CS · COMP1 IN- · COMP2 IN- · ADC1.9 · LPTIM2.OUT · EXTI 4 |
| 5 | PB3 | SWO · SPI1.SCK · USART1.DE/RTS · COMP2 IN- · TIM2.2 · EXTI 3 · Used by ok key |
| 6 | PB2 | SPI1.CS · I2C3.SMBA · COMP1 IN+ · LPTIM1.OUT · EXTI 2 |
| 7 | PC3 | ADC1.4 · LPTIM1.ETR · LPTIM2.ETR · EXTI 3 · Used by ok key |
| 8 | GND |  |
| 9 | 3.3V | Up to 1A |
| 10 | PA14 | SWCLK · LPTIM1.OUT · EXTI 14 |
| 11 | GND |  |
| 12 | PA13 | SWDIO · EXTI 13 · Used by back key |
| 13 | PB6 | MCO · USART1.TX · COMP2 IN+ · LPTIM1.ETR · EXTI 6 · Used by down key |
| 14 | PB7 | USART1.RX · COMP2 IN- · LPTIM1.IN2 · TIM1.BKIN · EXTI 7 |
| 15 | PC1 | LPUART1.TX · I2C3.SDA · ADC1.2 · LPTIM1.OUT · EXTI 1 · Shared with SubGhz |
| 16 | PC0 | LPUART1.RX · I2C3.SCL · ADC1.1 · LPTIM1.IN1 · LPTIM2.IN1 · EXTI 0 |
| 17 | PB14 | Pull-up 1K to 5V · iButton · onewire · I2C3.SDA · 5V pull-up · TIM1.2N · EXTI 14 |
| 18 | GND |  |
