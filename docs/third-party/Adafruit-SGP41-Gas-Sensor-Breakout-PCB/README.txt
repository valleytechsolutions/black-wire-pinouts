## Adafruit SGP41 Multi-Pixel Gas Sensor Breakout - VOC & NOx - STEMMA QT / Qwiic PCB

<a href="http://www.adafruit.com/products/6455"><img src="assets/6455.jpg?raw=true" width="500px"><br/>
Click here to purchase one from the Adafruit shop</a>

PCB files for the Adafruit SGP41 Multi-Pixel Gas Sensor Breakout - VOC & NOx - STEMMA QT / Qwiic.

Format is EagleCAD schematic and board layout
* https://www.adafruit.com/product/6455

### Description

*sniff* *sniff* ... do you smell that? No need to stick your nose into a carton of milk anymore, you can build a digital nose with the <b>Adafruit SGP41 Multi-Pixel Gas Sensor</b>, a fully integrated MOX gas sensor. This is a very fine air quality sensor from the sensor experts at Sensirion, with I2C interfacing so you don't have to manage the heater and analog reading of a MOX sensor. It combines multiple metal-oxide sensing and heating elements on one chip to provide more detailed air quality signals — and unlike the SGP40, the SGP41 adds a dedicated NOx sensing pixel so you can measure both VOCs and nitrogen oxides!

The SGP41 has two MOX hot-plate sensor elements (one for VOC, one for NOx), as well as a small microcontroller that controls power to the plates, reads the analog voltages, and provides an I2C interface to read from. Unlike the CCS811, this sensor does not require I2C clock stretching. [We currently have an Arduino library for reading the raw VOC and NOx signals](https://github.com/adafruit/Adafruit_SGP41) and a [Python/CircuitPython library](https://github.com/adafruit/Adafruit_CircuitPython_SGP41) that can be used with Linux computers like the Raspberry Pi or our CircuitPython boards.

This is a gas sensor that can detect a wide range of Volatile Organic Compounds (VOCs) as well as oxidizing gases such as NOx, and is intended for indoor air quality monitoring. <b>The SGP41 is the next generation after the SGP40, adding a second NOx sensing pixel. It does not give TVOC/eCO2 values out like the SGP30.</b> Instead, [the two raw signals from the sensor are processed using Sensirion's Gas Index Algorithm to give VOC and NOx Index values on a scale from 1 to 500](https://github.com/Sensirion/gas-index-algorithm) — where 100 indicates a typical indoor environment.

<b>Please note, this sensor, like all VOC/gas sensors, has variability, and to get precise measurements you will want to calibrate it against known sources!</b> That said, for general environmental sensors, it will give you a good idea of trends and comparison.

Another nice element to this sensor is the ability to set humidity and temperature compensation for better accuracy. An external humidity/temperature sensor is required and then the RH% and temperature are written over I2C to the sensor, so it can better calibrate the MOX sensor readings and reduce humidity/temperature-based variations.

Nice sensor right? So we made it easy for you to get right into your next project. The surface-mount sensor is soldered onto a custom made PCB in the [STEMMA QT form factor](https://www.adafruit.com/?q=stemma%20qt%20sensor), making them easy to interface with. The [STEMMA QT connectors](https://learn.adafruit.com/introducing-adafruit-stemma-qt/what-is-stemma-qt) on either side are compatible with the [SparkFun Qwiic](https://www.sparkfun.com/qwiic) I2C connectors. This allows you to make solderless connections between your development board and the SGP41 or to chain it with a wide range of other sensors and accessories using a [compatible cable](https://www.adafruit.com/?q=stemma%20qt%20cable). [QT Cable is not included, but we have a variety in the shop](https://www.adafruit.com/?q=stemma+qt+cable&sort=BestMatch).

We've of course broken out all the pins to standard headers and added a 3.3V voltage regulator and level shifting so allow you to use it with either 3.3V or 5V systems such as the Arduino Uno, or Feather M4.

### License

Adafruit invests time and resources providing this open source design, please support Adafruit and open-source hardware by purchasing products from [Adafruit](https://www.adafruit.com)!

Designed by Limor Fried/Ladyada for Adafruit Industries.

Creative Commons Attribution/Share-Alike, all text above must be included in any redistribution.
See license.txt for additional details.
