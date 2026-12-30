# Maix M1 / M1W modules

**Sipeed** · Kendryte K210

Revision: M1 and M1W shared module map. PCB revision unspecified.

Coverage: Separate numbered tables for M1 and M1W. Check the exact module and shared Wi-Fi pads before wiring.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=sipeed-maix-m1-m1w)

## Datasheets and original documentation

Board datasheet: **recorded**. Visual reference: **available**.

[Manufacturer model documentation](https://github.com/sipeed/sipeed_wiki/blob/630b14726dfbf306e450cb20084abc2ee0cee6a3/docs/hardware/en/maix/core_module.md)

- **connector-reference / connector**: [M1 and M1W four-edge pad assignments](https://raw.githubusercontent.com/sipeed/sipeed_wiki/630b14726dfbf306e450cb20084abc2ee0cee6a3/docs/hardware/en/maix/assets/m1_m1w/M1_pin.jpg) · online

The module drawing labels all four edges, with camera data and display data along the top. Wi-Fi control signals apply to M1W with its ESP8285. The M1 lacks this on-board radio.

Sipeed documentation. The repository includes an MIT license. Coverage of this particular illustration for redistribution and print has not been independently established. Original link only.

SHA-256 of manufacturer original: `701434dcd24044c4d6d42e2a437979f496518faddcdef8072b6c5334be945535`

- **hardware-guide / board**: [Maix M1 / M1W modules hardware guide and specifications](https://github.com/sipeed/sipeed_wiki/blob/630b14726dfbf306e450cb20084abc2ee0cee6a3/docs/hardware/en/maix/core_module.md) · online
- **datasheet / board**: [Sipeed M1 · datasheet v1.12 · M1](https://dl.sipeed.com/fileList/MAIX/HDK/Sipeed-M1%26M1W/Specifications/Sipeed%20M1%20Datasheet%20EN%20V1.12.pdf) · online
- **schematic / board**: [Maix M1 · V1.11 module schematic](https://dl.sipeed.com/MAIX/HDK/Sipeed-M1%26M1W/M1w%20V1.11/M1%20V1.11(schematic).pdf) · online
- **schematic / board**: [Maix M1W · V1.11 module schematic](https://dl.sipeed.com/MAIX/HDK/Sipeed-M1%26M1W/M1w%20V1.11/M1w%20V1.11(schematic).pdf) · online
- **datasheet / board**: [Maix M1W · V1.12 datasheet · pin map p. 5 and contacts p. 8](https://dl.sipeed.com/MAIX/HDK/Sipeed-M1%26M1W/Specifications/Sipeed%20M1W%20Datasheet%20EN%20V1.12.pdf) · online

The module drawing labels all four edges, with camera data and display data along the top. Wi-Fi control signals apply to M1W with its ESP8285. The M1 lacks this on-board radio. The linked datasheet covers the M1. Confirm M1W differences separately.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Specifications and hardware documentation

- [Manufacturer model documentation](https://github.com/sipeed/sipeed_wiki/blob/630b14726dfbf306e450cb20084abc2ee0cee6a3/docs/hardware/en/maix/core_module.md)

## Sipeed Maix M1 · M1 pads · 1–72

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![Maix M1 / M1W modules reference preview](../../../../library/thumbs/1da4224e1d383f3b88f6c9c2cdd7312de2ab6699dddbee79cd6b0f7d76aa38b2.webp)](../../../../library/media/1da4224e1d383f3b88f6c9c2cdd7312de2ab6699dddbee79cd6b0f7d76aa38b2.png)

[Open original reference](../../../../library/media/1da4224e1d383f3b88f6c9c2cdd7312de2ab6699dddbee79cd6b0f7d76aa38b2.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Sipeed.. Source/manufacturer: Sipeed.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1da4224e1d383f3b88f6c9c2cdd7312de2ab6699dddbee79cd6b0f7d76aa38b2.png) · [Source 2](https://dl.sipeed.com/fileList/MAIX/HDK/Sipeed-M1%26M1W/Specifications/Sipeed%20M1%20Datasheet%20EN%20V1.12.pdf#page=7) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

RST ≤ 1.8 V. IO16 selects the boot mode. Check I/O banks and pad orientation before wiring.

Image revision: Datasheet V1.12  /  pp. 4 and 7

SHA-256: `1da4224e1d383f3b88f6c9c2cdd7312de2ab6699dddbee79cd6b0f7d76aa38b2`

## Sipeed Maix M1W · M1W pads · 1–72

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![Maix M1 / M1W modules reference preview](../../../../library/thumbs/2fd3e55a803fa03d9f58b2074374434b101956b36cba131e36df91fd708001d0.webp)](../../../../library/media/2fd3e55a803fa03d9f58b2074374434b101956b36cba131e36df91fd708001d0.png)

[Open original reference](../../../../library/media/2fd3e55a803fa03d9f58b2074374434b101956b36cba131e36df91fd708001d0.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Sipeed.. Source/manufacturer: Sipeed.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/2fd3e55a803fa03d9f58b2074374434b101956b36cba131e36df91fd708001d0.png) · [Source 2](https://dl.sipeed.com/MAIX/HDK/Sipeed-M1%26M1W/Specifications/Sipeed%20M1W%20Datasheet%20EN%20V1.12.pdf#page=8) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

RST ≤ 1.8 V. Pads 7–9 shared with Wi-Fi. Check page 8 for the corner pads.

Image revision: Datasheet V1.12  /  pp. 5 and 8

SHA-256: `2fd3e55a803fa03d9f58b2074374434b101956b36cba131e36df91fd708001d0`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
