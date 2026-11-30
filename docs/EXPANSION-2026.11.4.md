# November 29 board and module pinouts

First Edition / 2026 · Digital collection 2026.11.4

Collection 2026.11.4 adds 21 listings. The 24 physical diagrams include the requested eight drawings for seven boards and modules, plus 16 found in the maker search. 3 originals ship with the collection and 21 open at the publisher.

## Models and original drawings

### Previously identified diagrams

#### M5Stack Chain Captain

SKU C160. The published schematic is V0.6. Case-side artwork carries no PCB revision. Manufacturer product-history date 2026-11-20.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-chain-captain-c160) · [Manufacturer documentation](https://docs.m5stack.com/en/chain/Chain_Captain)

- [Ext.Port 15-contact GPIO side view](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1295/C160_Chain_Captain_main-pictures_10.jpg) — Straight-on view of the actual keyed female header and its one-to-one contact labels, left to right from GND/5VOUT through G13–G8, G43/G44, G0, EN, 3V3, BAT and 5VIN. Scope is the 15-way Ext.Port. Manufacturer table agrees.

#### M5Stack Chain ENV

SKU U234. Manufacturer schematic V1.0. Gallery drawing has no independent PCB revision. Manufacturer product-history date 2026-11-20.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=m5stack-chain-env-u234) · [Manufacturer documentation](https://docs.m5stack.com/en/chain/Chain_ENV)

- [Chain bus IN and OUT physical port pinouts](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1303/U234_Chain_ENV_main_pictures_01.jpg) — Illustrated case underside with arrows to both 4-position ports. IN labels TX1/RX1/5V/G, OUT labels G/5V/TX2/RX2. Chain bridge orientation shown. These are UART chain connections.

#### M5Stack Unit EncoderMotor Driver

Single-channel SKU U232. Maker drawing for schematic V0.3, without confirmed production PCB revision. Manufacturer product-history date 2026-11-13.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=m5stack-unit-encodermotor-driver-u232) · [Manufacturer documentation](https://docs.m5stack.com/en/unit/Unit_EncoderMotor_Driver)

- [Power and motor/encoder contact order, front view](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1300/U232_Unit_EncoderMotor_Driver_main_pictures_07.jpg) — Face of device aligned to separate 2-pin HV/GND power input and 6-pin A/B/5V/GND/M-/M+ motor/encoder connector. Top view. Keyed connector and Grove port visible.
- [Rear connector labels and PORT.A I2C](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1300/U232_Unit_EncoderMotor_Driver_main_pictures_08.jpg) — Opposite viewing direction, four labeled Grove positions SCL/SDA/5V/GND below the device diagram. Upper labels identify motor/encoder and supply in the rear-view orientation. Preserve both original viewing directions.

#### Adafruit MCP2222 Breakout

SKU 6559. Manufacturer Eagle board and schematic name Rev A. The guide PDF schematic title calls it MCP2222 Rev A. Adafruit announced the product in stock and shipping on 2026-11-11. The guide was published 2026-11-19.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=adafruit-mcp2222-breakout-6559) · [Manufacturer documentation](https://learn.adafruit.com/adafruit-mcp2222-breakout/downloads)

- [Rev A fabrication print, both external header rows](https://cdn-learn.adafruit.com/assets/assets/000/147/662/original/adafruit_products_fab.png?1794835018) — Full PCB layout oriented with USB on the left. Top nine pads RX/TX/G3/G2/G1/G0/SCK/MI/MO, bottom nine pads 5V/GND/3V/!R/SCL/SDA/G5/G4/Vio. Scope is the physical header placement. The labeled layout does not specify individual STEMMA connector positions.

#### Wireless-Tag WT01P461-S1 core module

Module datasheet V1.0. Figure 7 labels the WT01P461-S1. Chip stepping and carrier-board revision are separate. Manufacturer datasheet revision table dates its first release to 2026-03-25. First hardware-sale date unverified.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=wireless-tag-wt01p461-s1) · [Manufacturer documentation](https://shop.wireless-tag.com/products/new-esp32-p4-v3-2-esp32-c61-som-board-wt01p461-s1-with-esp32p4c61-chip-risc-v-dual-core-processor-400mhz-support-2-4ghz-wi-fi6)

- [88-pad core-module pin layout and numbered signal key, PDF pp.10–14](https://img03.71360.com/w3/77q677/20260408/08a2260ff4c4227e03ce6ef5bd303e97.pdf?dl=1&dlf=WT01P461-S1_datasheet_V1.0.pdf#page=10) — Page 10 figure 7 marks contact 1 at upper left, numbering all 88 perimeter pads. Section 3.2 (pp.10–14) maps numbered pads to P4/C61 functions, power, ground, reset and reserved positions. This is the assembled core module, not the silicon package or the WT99 development carrier.

#### makerdiary nRF54L15 Connect Kit

Rev.A printed on drawing and identified in the first public release. 2025-08-22 initial public hardware release per GitHub release record. Older catalog gap.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=makerdiary-nrf54l15-connect-kit) · [Manufacturer documentation](https://makerdiary.com/products/nrf54l15-connectkit)

- [Rev.A 40-pin header map and underside test points](https://wiki.makerdiary.com/nrf54l15-connectkit/assets/attachments/nrf54l15-connect-kit-pinout-diagram_reva.pdf) — Forty castellated/through-hole positions along both long edges, USB-C at top. Front maps power, MCU GPIO, analog and NFC. Rear maps TP1–TP5 for interface USB/debug.

#### Adafruit VL53L5CX Time-of-Flight Distance 8x8 Pixel Camera

SKU 6503. OSHWA identifies the project as Rev B. The pad drawing itself has no visible revision. In stock on the manufacturer site at review. The Rev B open hardware certification is dated November 20, 2026. Exact launch date unverified.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=adafruit-vl53l5cx-6503) · [Manufacturer documentation](https://learn.adafruit.com/adafruit-vl53l5cx-time-of-flight-distance-8x8-pixel-camera/downloads)

- [VL53L5CX fabrication drawing and six-position breakout header](https://cdn-learn.adafruit.com/assets/assets/000/147/754/original/adafruit_products_fab.png?1795116174) — Top view with the six bottom-edge pads labeled VIN, GND, SCL, SDA, INT and LPN. Two side STEMMA QT connector bodies are located without a per-contact breakout.

### Additional maker discoveries

#### M5Stack Chain IMU

SKU U235. The product-gallery original does not identify a PCB revision. M5Stack release history lists 2026-11-27.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=m5stack-chain-imu-u235) · [Manufacturer documentation](https://docs.m5stack.com/en/chain/Chain_IMU)

- [Chain Bus UART 1 and UART 2 physical connector pinout](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1298/U235_Chain_IMU_Product_Image_08.jpg) — Rear view of both HY2.0 four-contact Chain Bus sockets. With the arrow pointing right, the left column reads TX1, RX1, 5V, G from top to bottom, and the right reads G, 5V, TX2, RX2. The product PinMap associates UART1 with PB6/PB7 and UART2 with PA2/PA3.

#### M5Stack Chain DLight

SKU U236. The product-gallery original does not identify a PCB revision. M5Stack release history lists 2026-11-27.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=m5stack-chain-dlight-u236) · [Manufacturer documentation](https://docs.m5stack.com/en/chain/Chain_DLight)

- [Chain Bus UART 1 and UART 2 physical connector pinout](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1299/U236_Chain_DLight_Product_Image_08.jpg) — Rear view of both HY2.0 four-contact Chain Bus sockets. With the arrow pointing right, the left column reads TX1, RX1, 5V, G from top to bottom, and the right reads G, 5V, TX2, RX2. The product PinMap associates UART1 with PB6/PB7 and UART2 with PA2/PA3.

#### M5Stack CoreMatrix

SKU C158. The published schematic is V0.7. The gallery image does not identify a PCB revision. M5Stack release history lists 2026-11-06.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=m5stack-corematrix-c158) · [Manufacturer documentation](https://docs.m5stack.com/en/core/CoreMatrix)

- [Rear connector map for Grove PORT.A, USB, battery and M-Bus](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1274/C158_CoreMatrix_main_pictures_10.webp) — Straight-on rear label places G1/G0/5V/G beside the red PORT.A connector and gives USB and battery contact order. The two-column M-Bus chart shows power, UART, SPI and I2C. Use the manufacturer M5-Bus table for connector contact numbers. It lists some different alternate functions for the same GPIOs.

#### Waveshare ESP32-S3-RS485-2CH

The product page covers standard onboard antenna and -U external antenna options. The SMA pictured on the case is variant-specific. PCB revision unspecified. Waveshare’s public example repository was created 2026-11-27. The manufacturer lists the hardware. Commercial launch date is unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-s3-rs485-2ch) · [Manufacturer documentation](https://www.waveshare.com/esp32-s3-rs485-2ch.htm)

- [Internal 20-pin GPIO header and RS485 control signals](https://www.waveshare.com/img/devkit/accBoard/ESP32-S3-RS485-2CH/ESP32-S3-RS485-2CH-details-15.jpg) — Board-side two-column 20-pin header map, oriented by the board photo. Shows rails, UART, USB D+/D− and GPIOs. A separate table gives the GPIOs used by each RS485 channel.
- [Enclosure screw terminals and keyed SH1.0 socket](https://www.waveshare.com/img/devkit/accBoard/ESP32-S3-RS485-2CH/ESP32-S3-RS485-2CH-details-17.jpg) — End views and an upright enclosure map locate the power pair, two RS485 channel pairs marked B−/A+, and the SH1.0 contact legend. The SMA belongs to the external antenna option.

#### Waveshare ESP32-C6-Relay-1CH-U

SKU 36290, external-antenna version. PCB revision unspecified. Waveshare’s public example repository was created 2026-11-20. The manufacturer lists the hardware. Commercial launch date is unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-c6-relay-1ch-u) · [Manufacturer documentation](https://www.waveshare.com/esp32-c6-relay-1ch-u.htm)

- [Enclosure relay, RS485, power and SH1.0 contact map](https://www.waveshare.com/img/devkit/ESP32-C6-Relay-1CH-U/ESP32-C6-Relay-1CH-U-details-11.jpg) — The upright enclosure and terminal ends show supply VCC/GND, relay NO/COM, RS485 B−/A+ and the adjacent four-pin SH1.0 socket legend. Use the manufacturer specifications for load ratings.

#### Wireless-Tag WT9932C2-TINY

Manufacturer pinout V1.0. PCB revision is not established. Official feature page first published 2025-12-05 and updated 2026-05-12. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=wireless-tag-wt9932c2-tiny) · [Manufacturer documentation](https://wiki.wireless-tag.com/docs/en/WT9932C2-TINY/board_features.html)

- [WT9932C2-TINY physical header pinout V1.0](https://raw.githubusercontent.com/wireless-tag-com/WT9932Cx-TINY/2f68486807b030f193155c4ef884ba486aad9424/other/WT9932C2-TINY/WT9932C2-TINY_%E5%BC%95%E8%84%9A%E5%AE%9A%E4%B9%89_V1.0.png) — Antenna up and USB-C down, front view. Both 15-position edge headers are labeled. Left row includes IO18 then three consecutive 3.3 V contacts. J2 position 11 is TXD from the CH343 bridge (ESP RXD0), and position 12 is RXD from the bridge (ESP TXD0). The wiki table reverses the bridge-direction descriptions. The manufacturer schematic traces J2-11 to U2 TXD and J2-12 to U2 RXD.

#### Wireless-Tag WT9932C3-TINY

Manufacturer pinout V1.0. PCB revision is not established. Official feature page first published 2025-12-05 and updated 2026-05-12. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=wireless-tag-wt9932c3-tiny) · [Manufacturer documentation](https://wiki.wireless-tag.com/docs/en/WT9932C3-TINY/board_features.html)

- [WT9932C3-TINY physical header pinout V1.0](https://raw.githubusercontent.com/wireless-tag-com/WT9932Cx-TINY/2f68486807b030f193155c4ef884ba486aad9424/other/WT9932C3-TINY/WT9932C3-TINY_%E5%BC%95%E8%84%9A%E5%AE%9A%E4%B9%89_V1.0.png) — Antenna up and USB-C down, front view. Both 15-position edge headers are labeled. The left row includes IO18 and IO19 before its two 3.3 V contacts. J2 position 11 is TXD from the CH343 bridge (ESP RXD0), and position 12 is RXD from the bridge (ESP TXD0). The wiki table reverses the bridge-direction descriptions. The manufacturer schematic traces J2-11 to U2 TXD and J2-12 to U2 RXD.

#### Wireless-Tag WT9932C61-TINY

Manufacturer pinout V1.1. PCB revision is not established. Official feature page first published 2025-12-05 and updated 2026-05-12. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=wireless-tag-wt9932c61-tiny) · [Manufacturer documentation](https://wiki.wireless-tag.com/docs/en/WT9932C61-TINY/board_features.html)

- [WT9932C61-TINY physical header pinout V1.1](https://raw.githubusercontent.com/wireless-tag-com/WT9932Cx-TINY/2f68486807b030f193155c4ef884ba486aad9424/other/WT9932C61-TINY/WT9932C61-TINY_%E5%BC%95%E8%84%9A%E5%AE%9A%E4%B9%89_V1.1.png) — Antenna up and USB-C down, front view. Both 15-position edge headers are labeled. The left row starts IO1/IO2/IO3 and includes IO23/IO22. The right row includes IO25–IO28. J2 position 11 is TXD from the CH343 bridge (ESP RXD0), and position 12 is RXD from the bridge (ESP TXD0). The wiki table reverses the bridge-direction descriptions. The manufacturer schematic traces J2-11 to U2 TXD and J2-12 to U2 RXD. Use the January 2026 schematic in the revised user guide for the V1.1 diagram. The archived October 2025 V1.0 schematic shows a different GPIO map.

#### WeAct Studio STM32G473 Core Board

Compact PCB layout V1.0, 36.28 × 28.14 mm. The same repository also documents a separate Long board. Manufacturer first committed this artwork to its public hardware repository on 2026-11-21. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-stm32g473-core-board) · [Manufacturer documentation](https://github.com/WeActStudio/WeActStudio.STM32G473CoreBoard)

- [Compact V1.0 dual-row GPIO and SWD layout](https://raw.githubusercontent.com/WeActStudio/WeActStudio.STM32G473CoreBoard/c0a3850c54df7339cb21648639b9b47c740ab4da/Hardware/WeAct-STM32G47xCoreBoard_V10%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) — Page 1 shows two double-row through-hole headers arranged around the MCU, including PA/PB/PC port abbreviations, 3V3, GND, VCC and reset. A keyed four-pad SWD connector is labeled GND, CLK, DIO and 3V3. Pages 2–3 show assembled board views.

#### WeAct Studio STM32G473 Core Board Long

Long PCB V1.0, 61.42 × 18.24 mm. Use only with the long, single-row-per-side layout. Manufacturer first committed this artwork to its public hardware repository on 2026-11-21. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-stm32g473-core-board-long) · [Manufacturer documentation](https://github.com/WeActStudio/WeActStudio.STM32G473CoreBoard)

- [Long V1.0 single-row GPIO and SWD layout](https://raw.githubusercontent.com/WeActStudio/WeActStudio.STM32G473CoreBoard/c0a3850c54df7339cb21648639b9b47c740ab4da/Hardware/WeAct-STM32G47xCoreBoard_Long/WeAct-STM32G47xCoreBoard_Long_V10%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=1) — Page 1 ties physical single rows to power, ground, port abbreviations and NR reset. Right debug connector shows G, CLK, DIO and 3V3. The USB end and 61.42 mm dimension distinguish it from the compact double-row board.

#### WeAct Studio Logic Analyzer V2

Logic Analyzer V2 product with V1.0 printed on the pictured PCB. Manufacturer first committed this artwork to its public hardware repository on 2026-11-03. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=weact-studio-logic-analyzer-v2) · [Manufacturer documentation](https://github.com/WeActStudio/WeActStudio.LogicAnalyzerV2)

- [Logic Analyzer V2 two-row probe header and channel map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.LogicAnalyzerV2/5b9925353b93d21321ed6f5d4c4e98f4d2afecdf/Images/2.png) — USB-C up. The 2×10 probe header is labeled with D0–D15 (even and odd channel rows), with ground pairs at the two ends. Adjacent UART / SWD legend and README bind mode-specific signals to channel numbers. Scope is the external probe header.

#### WeAct Studio CANFD DevBoard V1 ESP32-C5

V1.0. The manufacturer documents terminal-block and OBD2 connector assemblies on the same PCB. Manufacturer first committed this artwork to its public hardware repository on 2026-10-08. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=weact-studio-esp32c5-canfd-devboard-v1) · [Manufacturer documentation](https://github.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5)

- [Terminal-block assembly, connector and GPIO map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/Hardware/WeAct-ESP32C5CANFD_DevBoardV1%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=3) — Page 2 shows the connector assembly. Page 3 physically locates the headers, gives the 18-position FPC GPIO/power legend, and lists the OBD2 CANH/CANL, VIN and ground positions. The pictured assembly is the pair of terminal blocks, labeled GND/VIN and G/L/H.
- [OBD2 assembly, connector and GPIO map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.CANFDDevBoardV1_ESP32C5/143842e3c12bba5c3fd9f02ceb5764410045baa5/Hardware/WeAct-ESP32C5CANFD_DevBoardV1%20OBD2%20Board%20Shape%20%E5%A4%96%E5%BD%A2.pdf#page=3) — Page 2 shows the connector assembly. Page 3 physically locates the headers, gives the 18-position FPC GPIO/power legend, and lists the OBD2 CANH/CANL, VIN and ground positions. The pictured assembly is the OBD2 plug.

#### WeAct Studio Windows Hello Fingerprint Module

Bare sensor and Type-C adapter assembly shown V1.2 (V12). The diagram applies to their connector. Manufacturer first committed this artwork to its public hardware repository on 2026-09-24. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?tab=makers&part=weact-studio-windows-hello-fingerprint-module) · [Manufacturer documentation](https://github.com/WeActStudio/WeActStudio.WindowsHello)

- [V1.2 fingerprint sensor USB connector map](https://raw.githubusercontent.com/WeActStudio/WeActStudio.WindowsHello/6da33f9952fcb8162a8a5adaed24efbdbd730fdd/Hardware/%E5%B0%BA%E5%AF%B8%26PIN.png) — Oriented hardware drawings show the bare fingerprint sensor and separate Type-C adapter. Four red callouts on the sensor FPC identify GND, USB_DP, USB_DN and 5V. The schematic corroborates the power and USB pair. The drawing covers the USB subset of the connector. Debug pins are outside its scope.

#### Wireless-Tag WT9932S3-NANO

Model WT9932S3-NANO. The drawing has no PCB revision marking. Feature documentation first issued 2025-12-17 and updated 2026-05-12. Manufacturer example project August 2026. Retail launch date unconfirmed.

[Guide entry](https://valleytech-black-wire-guide.pages.dev/?board=wireless-tag-wt9932s3-nano) · [Manufacturer documentation](https://wiki.wireless-tag.com/docs/en/WT9932S3-NANO/board_features.html)

- [WT9932S3-NANO physical header and Arduino-to-GPIO map](https://res.8ms.xyz/wiki_assets/WT9932S3-NANO/pin.png) — Top/component view with USB-C up. The two 15-position rows align the board’s Arduino analog/digital labels with ESP GPIOs and SPI, I²C and UART functions, plus 3V3, VBUS, VIN, GND and reset. The Wi-Fi board’s drawing is specific to this model.

## Candidates awaiting better documentation

- **M5Stack Cardputer UNO Q**. M5Stack marks the carrier as work in progress and lists a provisional SKU. The Arduino SBC datasheet does not establish the carrier contact order. [Manufacturer source](https://docs.m5stack.com/en/Cardputer_UNO_Q)
- **Waveshare ESP32-C5-Touch-LCD-2.73**. Waveshare publishes example code for the touch variant. Its similarly named non-touch board has separate documentation. An exact touch-board contact drawing is still needed. [Manufacturer source](https://github.com/waveshareteam/ESP32-C5-Touch-LCD-2.73)
- **Waveshare ESP32-C5-Relay-1CH-U**. The manufacturer lists firmware for the C5. The C6 relay drawing applies to a different model. A C5 drawing is still needed. [Manufacturer source](https://github.com/waveshareteam/ESP32-C5-Relay-1CH-U)
- **Waveshare ESP32-P4-WIFI6-DB-Touch-LCD-10.1**. Example code identifies the display configuration. The base ESP32-P4-WIFI6-DB already has a guide entry. A different physical carrier layout remains unconfirmed. [Manufacturer source](https://github.com/waveshareteam/ESP32-P4-WIFI6-DB-Touch-LCD-10.1)
- **Adafruit VL53L7CX (PID 6574)**. Adafruit identifies this sensor separately from the VL53L5CX (PID 6503). A labeled fabrication drawing for this exact breakout remains unverified. [Manufacturer source](https://www.adafruit.com/product/6574)
- **WT99P4C5-S1**. Separate legacy development board outside staged WT01P461-S1. 2025 documentation calls out header locations and includes separate pin-number tables. Retained for a later full per-contact drawing review. [Manufacturer source](https://wiki.wireless-tag.com/docs/en/WT99P4C5-S1/board_features.html)
- **WT9932P4X-TINY**. Espressif recognizes a separate board definition. Manufacturer wiki route at that SKU did not yield an exact physical drawing in this sweep. Do not assume a P4 or P4C61 pinout fits an X variant. [Manufacturer source](https://docs.espressif.com/projects/arduino-esp32/en/latest/boards/wireless-tag-tiny.html)
- **WeAct PD Trigger V1**. October product figures display case controls, USB-C and terminal polarity. They do not identify GPIO or a sufficiently documented expansion connector for a separate GPIO pinout. [Manufacturer source](https://github.com/WeActStudio/WeActStudio.PDTriggerV1)

## Two Tindie diagrams on hold

The ACH-ESP32-S3F16R8 drawing conflicts with the schematic on USB D− and D+. The RP2350B BellsNWhistles drawing repeats J8 pin 6 at the position for pin 8. Both drawings are excluded. [Schematic and PCB evidence](EXPANSION-2026.11.3.md#drawings-held-for-clarification).

Review covered the named products and exact connector positions shown. Independent electrical testing is pending. Each source retains its own terms. [Original URLs, SHA-256 hashes, rights and review notes](../catalog/vendor-intake-2026.11.4.json).
