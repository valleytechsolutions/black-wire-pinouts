# ESP32-C5-Touch-LCD-3.5

**Waveshare** · ESP32-C5

Revision: 3.5-C only / SKU 35419 / PCB revision unspecified

Coverage: Rear view of the 3.5-C. USB-C on the left, camera above J3. Pin 1 is upper left. Read both rows left to right. The odd row faces the camera. The even row faces the case edge. The label identifies contacts, not guaranteed GPIO availability. On one SKU 35419 unit, @jimgat found no path from J3 positions 15, 17, 19, 26 and 28 to GPIO0, GPIO1, GPIO9, GPIO11 and GPIO12, respectively. Check R55–R59. GPIO28 shares BOOT. Never drive it against ground. E8–E15 and ADC belong to the CH32V006. No rail current ratings are implied.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=waveshare-esp32-esp32-c5-touch-lcd-3-5)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://docs.waveshare.com/ESP32-C5-Touch-LCD-3.5)

- **schematic / board**: [ESP32-C5-Touch-LCD-3.5 Schematic](https://raw.githubusercontent.com/waveshareteam/ESP32-C5-Touch-LCD-3.5/main/hardware/schematic/ESP32-C5-Touch-LCD-3.5.pdf) · [saved document](../../../../library/media/b2140f11620022301fe3c92d5c003e6d6b9e1db9cb111cd54f892eeb7a840485.pdf)
- **hardware-guide / board**: [Manufacturer pin and hardware documentation](https://docs.waveshare.com/ESP32-C5-Touch-LCD-3.5) · online
- **hardware-guide / board**: [Contributor assembly observations and J3 reference](https://github.com/JimGat/CYM/blob/dd7f20759c00b15b0537f0e11649a2fde1b6ed19/docs/hardware/waveshare-c5-touch-lcd-35.md) · online
- **datasheet / component**: [ESP32-C5 silicon datasheet](https://documentation.espressif.com/esp32-c5_datasheet_en.pdf) · online
- **hardware-guide / board**: [3.5-C rear label and dimensions](https://www.waveshare.com/img/devkit/ESP32-C5-Touch-LCD-3.5/ESP32-C5-Touch-LCD-3.5-details-size.jpg) · online
- **hardware-guide / board**: [Waveshare hardware resources and mechanical model](https://docs.waveshare.com/ESP32-C5-Touch-LCD-3.5/Resources-And-Documents) · online

Rear view of the 3.5-C. USB-C on the left, camera above J3. Pin 1 is upper left. Read both rows left to right. The odd row faces the camera. The even row faces the case edge. The label identifies contacts, not guaranteed GPIO availability. On one SKU 35419 unit, @jimgat found no path from J3 positions 15, 17, 19, 26 and 28 to GPIO0, GPIO1, GPIO9, GPIO11 and GPIO12, respectively. Check R55–R59. GPIO28 shares BOOT. Never drive it against ground. E8–E15 and ADC belong to the CH32V006. No rail current ratings are implied. The odd row faces the camera. The even row faces the case edge. The label identifies contacts, not guaranteed GPIO availability. On one SKU 35419 unit, @jimgat found no path from J3 positions 15, 17, 19, 26 and 28 to GPIO0, GPIO1, GPIO9, GPIO11 and GPIO12, respectively. Check R55–R59. GPIO28 shares BOOT. Never drive it against ground. E8–E15 and ADC belong to the CH32V006. No rail current ratings are implied.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://www.waveshare.com/esp32-c5-touch-lcd-3.5.htm)

## J3 / 3.5-C rear socket

Rear view of the 3.5-C. USB-C on the left, camera above J3. Pin 1 is upper left. Read both rows left to right. The odd row faces the camera. The even row faces the case edge. The label identifies contacts, not guaranteed GPIO availability. On one SKU 35419 unit, @jimgat found no path from J3 positions 15, 17, 19, 26 and 28 to GPIO0, GPIO1, GPIO9, GPIO11 and GPIO12, respectively. Check R55–R59. GPIO28 shares BOOT. Never drive it against ground. E8–E15 and ADC belong to the CH32V006. No rail current ratings are implied.

Rear view of the 3.5-C. USB-C on the left, camera above J3. Pin 1 is upper left. Read both rows left to right.

| Board label / source position | Purpose | Connection notes |
|---|---|---|
| VBUS / Schematic pin 1 | 5 V / VBUS supply bus before the 3.3 V regulator | Rear sticker label: 5V. Contributor @jimgat confirms continuity to the 5 V bus before the 3.3 V regulator, and reports that this contact can accept supply voltage and provides voltage with USB connected. Not a 5 V buck-boost output. Current/power handling, allowed input range, reverse-current protection and simultaneous USB/external-supply safety have not been qualified; do not assume safe backfeeding or parallel supplies. |
| VBAT1 / Schematic pin 2 | Battery supply rail, not regulated 3.3 V | Contributor @jimgat confirms battery voltage by continuity and voltage measurement to GND. Supplied battery: 500 mAh (capacity, not a current rating). Not a regulated 3.3 V output. Header-current capability and charging-circuit behavior with an external battery are unknown; external battery/parallel battery wiring is not qualified. |
| GND / Schematic pin 3 | Ground reference | Contributor @jimgat confirms continuity for all J3 ground contacts on the tested camera/battery specimen. Current capacity remains unqualified. Orientation is based on the manufacturer’s 3.5-C rear label. |
| GND / Schematic pin 4 | Ground reference | Contributor @jimgat confirms continuity for all J3 ground contacts on the tested camera/battery specimen. Current capacity remains unqualified. Orientation is based on the manufacturer’s 3.5-C rear label. |
| SWDIO / Schematic pin 5 | Helper-controller debug data | Helper-controller debug net; not an ESP32 GPIO claim. |
| EXIO8 / Schematic pin 6 | CH32V006 helper-controller expansion signal; not ESP32 GPIO8 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| NC / Schematic pin 7 | No connection shown | Explicit schematic no-connect marker. |
| EXIO9 / Schematic pin 8 | CH32V006 helper-controller expansion signal; not ESP32 GPIO9 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| NC / Schematic pin 9 | No connection shown | Explicit schematic no-connect marker. |
| EXIO10 / Schematic pin 10 | CH32V006 helper-controller expansion signal; not ESP32 GPIO10 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| NC/GPIO22 / Schematic pin 11 | Variant/no-connect designation; native route unconfirmed | Variant/NC label; no tested ESP32-C5 native route established. The 3.5-C case marks this contact NC. Leave it unused. |
| EXIO11 / Schematic pin 12 | CH32V006 helper-controller expansion signal; not ESP32 GPIO11 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| NC/GPIO21 / Schematic pin 13 | Variant/no-connect designation; native route unconfirmed | Variant/NC label; no tested ESP32-C5 native route established. The 3.5-C case marks this contact NC. Leave it unused. |
| EXIO12 / Schematic pin 14 | CH32V006 helper-controller expansion signal; not ESP32 GPIO12 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| GPIO0_OUT / Schematic pin 15 | Selectable native GPIO0 route | GPIO0 via R55; @jimgat confirms no native route at J3 on the tested specimen by unpowered continuity to the unconnected 0-ohm selector pad; CAM_D0 selected on tested assembly. Disabling the camera in firmware cannot reconnect this hardware route. |
| EXIO13 / Schematic pin 16 | CH32V006 helper-controller expansion signal; not ESP32 GPIO13 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| GPIO1_OUT / Schematic pin 17 | Selectable native GPIO1 route | GPIO1 via R58; @jimgat confirms no native route at J3 on the tested specimen by unpowered continuity to the unconnected 0-ohm selector pad; CAM_D1 selected on tested assembly. Disabling the camera in firmware cannot reconnect this hardware route. |
| EXIO14 / Schematic pin 18 | CH32V006 helper-controller expansion signal; not ESP32 GPIO14 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| GPIO9_OUT / Schematic pin 19 | Selectable native GPIO9 route | GPIO9 via R57; @jimgat confirms no native route at J3 on the tested specimen by unpowered continuity to the unconnected 0-ohm selector pad; SDCS selected on tested assembly. Disabling the camera in firmware cannot reconnect this hardware route. |
| EXIO15 / Schematic pin 20 | CH32V006 helper-controller expansion signal; not ESP32 GPIO15 | CH32V006 helper-controller expansion line; not the same-numbered ESP32 GPIO. External behavior/limits not qualified. |
| GPIO28_OUT / Schematic pin 21 | Native GPIO28; contributor-tested GPS receive | ATGM336H GPS: @jimgat reports working receive-only GPS with UART1 RX=GPIO28, ESP32 UART TX disabled, 9600 baud and common ground. GPIO28 also shares the BOOT button: continuity confirmed by @jimgat. Holding GPIO28 to GND during reset/power-up for more than 100 ms entered boot mode in the contributor test; this is an observed test condition, not a specified minimum timing. A connected external device must tolerate that line being pulled to GND. Do not press BOOT against an actively driven GPS TX/push-pull output; isolate or disconnect the driver first. GPIO28 cannot be treated as an independent input while BOOT is used; application input and BOOT operation are not simultaneously independent. Position 21 matches the 28 label on the upper row of the 3.5-C case. |
| CHIP_PU / Schematic pin 22 | RST / ESP32 reset-enable | Rear sticker label: RST. Contributor @jimgat functionally confirms that pulling this contact to GND resets the device. Reset/enable signal, not a spare GPIO. |
| EXIO_ADC / Schematic pin 23 | Helper-controller analog input | Helper-controller ADC net, not automatically an ESP32 ADC pin; electrical range not qualified. |
| PWRON / Schematic pin 24 | PWR / power-button control | Rear sticker label: PWR. Contributor @jimgat functionally confirms that a momentary connection to GND with the unit off powers it on; holding to GND for 5 seconds while powered turns it off. Power-control signal, not a spare GPIO. |
| ESP32_SCL / Schematic pin 25 | Shared I2C clock, GPIO26 | GPIO26 assignment per manufacturer schematic matrix/BSP; shared onboard I2C bus. Contributor @jimgat functionally verified external I2C on the tested camera/battery specimen by connecting an external air-quality sensor and successfully polling it. Sensor model, I2C address, bus speed, supply voltage and pull-up arrangement were not supplied; no general electrical limits or compatibility with other sensors are inferred. This functional test is not a separate per-contact continuity test or an oriented physical pin map. |
| U0TXD / Schematic pin 26 | Selectable GPIO11 route; assembly-dependent | GPIO11 via R56; @jimgat confirms no native route at J3 on the tested specimen by unpowered continuity to the unconnected 0-ohm selector pad; CAM_PCLK selected on tested assembly. Net name does not mandate UART0. Disabling the camera in firmware cannot reconnect this hardware route. |
| ESP32_SDA / Schematic pin 27 | Shared I2C data, GPIO27 | GPIO27 assignment per manufacturer schematic matrix/BSP; shared onboard I2C bus. Contributor @jimgat functionally verified external I2C on the tested camera/battery specimen by connecting an external air-quality sensor and successfully polling it. Sensor model, I2C address, bus speed, supply voltage and pull-up arrangement were not supplied; no general electrical limits or compatibility with other sensors are inferred. This functional test is not a separate per-contact continuity test or an oriented physical pin map. |
| U0RXD / Schematic pin 28 | Selectable GPIO12 route; assembly-dependent | GPIO12 via R59; @jimgat confirms no native route at J3 on the tested specimen by unpowered continuity to the unconnected 0-ohm selector pad; CAM_VSYNC2 selected on tested assembly. Net name does not mandate UART0. Disabling the camera in firmware cannot reconnect this hardware route. |
| GND / Schematic pin 29 | Ground reference | Contributor @jimgat confirms continuity for all J3 ground contacts on the tested camera/battery specimen. Current capacity remains unqualified. Orientation is based on the manufacturer’s 3.5-C rear label. |
| GND / Schematic pin 30 | Ground reference | Contributor @jimgat confirms continuity for all J3 ground contacts on the tested camera/battery specimen. Current capacity remains unqualified. Orientation is based on the manufacturer’s 3.5-C rear label. |
| VCC3V3 / Schematic pin 31 | 3.3 V supply rail | Schematic net only; no independent header-contact continuity test supplied. |
| VCC3V3 / Schematic pin 32 | 3.3 V supply rail | Schematic net only; no independent header-contact continuity test supplied. |

[Source evidence](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f9a8367980a06dceb8b275b760c9100585b6c5928cf63e9f377f74c912cce960.svg) · ESP32-C5-Touch-LCD-3.5-C · rear J3 socket · Matched all 32 J3 contacts to the manufacturer’s 3.5-C rear label, assembly view, schematic and selector matrix. @jimgat’s observations apply to one camera and battery unit. PCB revision and limits remain unconfirmed. No new electrical tests.

## ESP32-C5-Touch-LCD-3.5-C · rear J3 socket

**pinout image** · Matched all 32 J3 contacts to the manufacturer’s 3.5-C rear label, assembly view, schematic and selector matrix. @jimgat’s observations apply to one camera and battery unit. PCB revision and limits remain unconfirmed. No new electrical tests. · SVG

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/f9a8367980a06dceb8b275b760c9100585b6c5928cf63e9f377f74c912cce960.webp)](../../../../library/media/f9a8367980a06dceb8b275b760c9100585b6c5928cf63e9f377f74c912cce960.svg)

[Open original reference](../../../../library/media/f9a8367980a06dceb8b275b760c9100585b6c5928cf63e9f377f74c912cce960.svg)

**Credit and rights:** Original Black Wire artwork © 2026 Kal / Valleytech Solutions, CC BY 4.0. Pin assignments from Waveshare. The license covers this drawing only.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/f9a8367980a06dceb8b275b760c9100585b6c5928cf63e9f377f74c912cce960.svg) · [Source 2](https://www.waveshare.com/esp32-c5-touch-lcd-3.5.htm) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Rear view of the 3.5-C. USB-C on the left, camera above J3. Pin 1 is upper left. Read both rows left to right. The odd row faces the camera. The even row faces the case edge. The label identifies contacts, not guaranteed GPIO availability. On one SKU 35419 unit, @jimgat found no path from J3 positions 15, 17, 19, 26 and 28 to GPIO0, GPIO1, GPIO9, GPIO11 and GPIO12, respectively. Check R55–R59. GPIO28 shares BOOT. Never drive it against ground. E8–E15 and ADC belong to the CH32V006. No rail current ratings are implied.

Image revision: 3.5-C only / SKU 35419 / PCB revision unspecified

SHA-256: `f9a8367980a06dceb8b275b760c9100585b6c5928cf63e9f377f74c912cce960`

## Onboard Resources ​

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · WEBP

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/a1520f3a56024749346c3a096453ec1f62e5caaca8a3fb7bfe8aa12cb100bf74.webp)](../../../../library/media/a1520f3a56024749346c3a096453ec1f62e5caaca8a3fb7bfe8aa12cb100bf74.webp)

[Open original reference](../../../../library/media/a1520f3a56024749346c3a096453ec1f62e5caaca8a3fb7bfe8aa12cb100bf74.webp)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://docs.waveshare.com/assets/images/C5-3.5-Resources-5edc8d0466e806fc6354d6a45cf89a97.webp) · [Source 2](https://docs.waveshare.com/ESP32-C5-Touch-LCD-3.5)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `a1520f3a56024749346c3a096453ec1f62e5caaca8a3fb7bfe8aa12cb100bf74`

## Interface Introduction ​

**board labeling image** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · WEBP

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/0a6253977a8864d582f7c9c5abb79e4cda7adbe0840fdc77807163ddfb65fb9c.webp)](../../../../library/media/0a6253977a8864d582f7c9c5abb79e4cda7adbe0840fdc77807163ddfb65fb9c.webp)

[Open original reference](../../../../library/media/0a6253977a8864d582f7c9c5abb79e4cda7adbe0840fdc77807163ddfb65fb9c.webp)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://docs.waveshare.com/assets/images/C5-3.5-Interfaces-96950f2d84457f0b7c957e3c5f278dd3.webp) · [Source 2](https://docs.waveshare.com/ESP32-C5-Touch-LCD-3.5)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. See the linked manufacturer page for the numbered component legend. This is not a complete physical pinout.

Image revision: As supplied in the original; match exact board revision

SHA-256: `0a6253977a8864d582f7c9c5abb79e4cda7adbe0840fdc77807163ddfb65fb9c`

## ESP32-C5-Touch-LCD-3.5 Schematic

**original reference PDF** · Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending. · PDF

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/b2140f11620022301fe3c92d5c003e6d6b9e1db9cb111cd54f892eeb7a840485.webp)](../../../../library/media/b2140f11620022301fe3c92d5c003e6d6b9e1db9cb111cd54f892eeb7a840485.pdf)

[Open original reference](../../../../library/media/b2140f11620022301fe3c92d5c003e6d6b9e1db9cb111cd54f892eeb7a840485.pdf)

**Credit and rights:** Manufacturer artwork; reuse and print rights not established. Inclusion does not relicense the original.. Source/manufacturer: Waveshare.

[Source 1](https://raw.githubusercontent.com/waveshareteam/ESP32-C5-Touch-LCD-3.5/main/hardware/schematic/ESP32-C5-Touch-LCD-3.5.pdf) · [Source 2](https://docs.waveshare.com/ESP32-C5-Touch-LCD-3.5/Resources-And-Documents)

Manufacturer source retained unchanged. Source identity and visual scope inspected; PDF review covers first-page preview. Independent electrical and all-connector completeness review pending.

Image revision: As supplied in the original; match exact board revision

SHA-256: `b2140f11620022301fe3c92d5c003e6d6b9e1db9cb111cd54f892eeb7a840485`

## J3 header and assembly identification

**board photograph** · Contributor photograph; not an electrical or complete physical pinout validation · JPG

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/7f1d8b9c90feab6a92200a9ba369aa5d5bf085d9460ec4a673c56aba73f73a8a.webp)](../../../../library/media/7f1d8b9c90feab6a92200a9ba369aa5d5bf085d9460ec4a673c56aba73f73a8a.jpg)

[Open original reference](../../../../library/media/7f1d8b9c90feab6a92200a9ba369aa5d5bf085d9460ec4a673c56aba73f73a8a.jpg)

**Credit and rights:** Photograph contributed by @jimgat. Explicit permission to publish and reframe/resize/rotate/mark up for this contribution; no blanket photo license or print clearance asserted.. Source/manufacturer: Waveshare.

[Source 1](https://github.com/jimgat) · [Source 2](https://github.com/JimGat/CYM/blob/dd7f20759c00b15b0537f0e11649a2fde1b6ed19/docs/hardware/waveshare-c5-touch-lcd-35.md)

J3 header and rear sticker on contributor specimen SKU 35419. Sticker aliases confirmed by @jimgat: VBUS=5V, CHIP_PU=RST, PWRON=PWR. Continuity and functional results, disconnected native GPIO routes, and power limits are in Documentation and Pin names & purpose. This photograph alone is not an oriented physical pin map.

Image revision: Not identified; SKU 35419 contributor specimen

SHA-256: `7f1d8b9c90feab6a92200a9ba369aa5d5bf085d9460ec4a673c56aba73f73a8a`

## Camera and battery assembly

**board photograph** · Contributor photograph; not an electrical or complete physical pinout validation · JPG

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/77013a1a662bf6ea62af54aa5a64e4ccda094967c515abc03c10e9c7bfd3af13.webp)](../../../../library/media/77013a1a662bf6ea62af54aa5a64e4ccda094967c515abc03c10e9c7bfd3af13.jpg)

[Open original reference](../../../../library/media/77013a1a662bf6ea62af54aa5a64e4ccda094967c515abc03c10e9c7bfd3af13.jpg)

**Credit and rights:** Photograph contributed by @jimgat. Explicit permission to publish and reframe/resize/rotate/mark up for this contribution; no blanket photo license or print clearance asserted.. Source/manufacturer: Waveshare.

[Source 1](https://github.com/jimgat) · [Source 2](https://github.com/JimGat/CYM/blob/dd7f20759c00b15b0537f0e11649a2fde1b6ed19/docs/hardware/waveshare-c5-touch-lcd-35.md)

Contributor specimen after disassembly for battery installation. Battery secured with double-sided tape. Exact PCB revision unknown. Factory code and serial area masked for privacy; no connector labels altered.

Image revision: Not identified; SKU 35419 contributor specimen

SHA-256: `77013a1a662bf6ea62af54aa5a64e4ccda094967c515abc03c10e9c7bfd3af13`

## ATGM336H GPS receive connection

**board photograph** · Contributor photograph; not an electrical or complete physical pinout validation · JPG

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/24d71c2d3c33905c1449ce7e4a16b7613b60f186a39ad12ea0e70b0a606c3bbd.webp)](../../../../library/media/24d71c2d3c33905c1449ce7e4a16b7613b60f186a39ad12ea0e70b0a606c3bbd.jpg)

[Open original reference](../../../../library/media/24d71c2d3c33905c1449ce7e4a16b7613b60f186a39ad12ea0e70b0a606c3bbd.jpg)

**Credit and rights:** Photograph contributed by @jimgat. Explicit permission to publish and reframe/resize/rotate/mark up for this contribution; no blanket photo license or print clearance asserted.. Source/manufacturer: Waveshare.

[Source 1](https://github.com/jimgat) · [Source 2](https://github.com/JimGat/CYM/blob/dd7f20759c00b15b0537f0e11649a2fde1b6ed19/docs/hardware/waveshare-c5-touch-lcd-35.md)

ATGM336H GPS: @jimgat reports working receive-only GPS with UART1 RX=GPIO28, ESP32 UART TX disabled, 9600 baud and common ground. GPIO28 also shares the BOOT button: continuity confirmed by @jimgat. Holding GPIO28 to GND during reset/power-up for more than 100 ms entered boot mode in the contributor test; this is an observed test condition, not a specified minimum timing. A connected external device must tolerate that line being pulled to GND. Do not press BOOT against an actively driven GPS TX/push-pull output; isolate or disconnect the driver first. GPIO28 cannot be treated as an independent input while BOOT is used; application input and BOOT operation are not simultaneously independent. Schematic pin 21 is source numbering, not an independently oriented physical contact map.

Image revision: Not identified; SKU 35419 contributor specimen

SHA-256: `24d71c2d3c33905c1449ce7e4a16b7613b60f186a39ad12ea0e70b0a606c3bbd`

## FPC Wi-Fi antenna and coax connection

**board photograph** · Contributor photograph; not an electrical or complete physical pinout validation · JPG

[![ESP32-C5-Touch-LCD-3.5 reference preview](../../../../library/thumbs/5bf77ff4a627bf8252a8331828dcc2d22143eb00fe375bf542a108b2c76ec4ef.webp)](../../../../library/media/5bf77ff4a627bf8252a8331828dcc2d22143eb00fe375bf542a108b2c76ec4ef.jpg)

[Open original reference](../../../../library/media/5bf77ff4a627bf8252a8331828dcc2d22143eb00fe375bf542a108b2c76ec4ef.jpg)

**Credit and rights:** Photograph contributed by @jimgat. Explicit permission to publish and reframe/resize/rotate/mark up for this contribution; no blanket photo license or print clearance asserted.. Source/manufacturer: Waveshare.

[Source 1](https://github.com/jimgat) · [Source 2](https://github.com/JimGat/CYM/blob/dd7f20759c00b15b0537f0e11649a2fde1b6ed19/docs/hardware/waveshare-c5-touch-lcd-35.md)

Waveshare describes IPEX Gen 1 and an FPC dual-band Wi-Fi antenna. External antenna/back-plate modification is not qualified: confirm connector, RF cable, antenna suitability, strain relief and enclosure clearance. Factory code and serial area masked for privacy.

Image revision: Not identified; SKU 35419 contributor specimen

SHA-256: `5bf77ff4a627bf8252a8331828dcc2d22143eb00fe375bf542a108b2c76ec4ef`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
