# BPI-VP10

**Banana Pi** · Other SBC

Revision: Not identified

Coverage: Encoder, I/O, power and motor, and debug connectors. Check the actual CN1 supply rating and confirm RS485 or CAN on CN4 before connecting.

[Browse all manufacturers](../../../../BROWSE.md) · [Devices & IoT](../../../../DEVICES.md) · [Open in the browser guide](https://valleytech-black-wire-guide.pages.dev/?board=banana-pi-other-sbc-bpi-vp10)

## Datasheets and original documentation

Board datasheet: **not yet recorded**. Visual reference: **available**.

[Manufacturer source (recorded link)](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10)

- **schematic / board**: [BPI-VP10 · FU7512L servo board · interface circuits](https://drive.google.com/file/d/1LRAIUI_Rsluw591VXfUl4_q98PePx1fQ/view) · online

A chip datasheet, schematic and board datasheet have different scopes. Match the exact hardware revision.

[Documentation coverage and remaining gaps](../../../../DOCUMENTATION.md)

## Banana Pi BPI-VP10 · Encoder · 1–12

**pinout image** · Find the white two-row connector between the two green blocks. With the raised key on top, the upper row is odd. Checked against Banana Pi VP10 connector drawing, interface table and circuit CN2 on p. 1. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/206cc47c223bcfe0a5e370c77d7b14f99177795a16f7497b92d8bbe1b274783a.webp)](../../../../library/media/206cc47c223bcfe0a5e370c77d7b14f99177795a16f7497b92d8bbe1b274783a.png)

[Open original reference](../../../../library/media/206cc47c223bcfe0a5e370c77d7b14f99177795a16f7497b92d8bbe1b274783a.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/206cc47c223bcfe0a5e370c77d7b14f99177795a16f7497b92d8bbe1b274783a.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://drive.google.com/file/d/1LRAIUI_Rsluw591VXfUl4_q98PePx1fQ/view#page=1) · [Source 4](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n_interface_260608.jpg) · [Source 5](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n-hw-5.jpg) · [Source 6](https://creativecommons.org/licenses/by/4.0/)

Pin 2 is PE and pin 4 is GND. Keep the labels distinct. Pins 9–12 change with encoder mode. SSI uses B for data and A for clock. Confirm the fitted circuit and firmware.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `206cc47c223bcfe0a5e370c77d7b14f99177795a16f7497b92d8bbe1b274783a`

## Banana Pi BPI-VP10 · Power and motor · 1–5

**pinout image** · The five-position green block sits to the right of the encoder socket. Match the keyed slots above the contact openings. Checked against Banana Pi VP10 connector drawing, interface table and circuit CN1 on p. 1. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/309135a8a5d0a9f4a62e85cfb39020a30c970ecca820134c5909c8baff106f59.webp)](../../../../library/media/309135a8a5d0a9f4a62e85cfb39020a30c970ecca820134c5909c8baff106f59.png)

[Open original reference](../../../../library/media/309135a8a5d0a9f4a62e85cfb39020a30c970ecca820134c5909c8baff106f59.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/309135a8a5d0a9f4a62e85cfb39020a30c970ecca820134c5909c8baff106f59.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://drive.google.com/file/d/1LRAIUI_Rsluw591VXfUl4_q98PePx1fQ/view#page=1) · [Source 4](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n_interface_260608.jpg) · [Source 5](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n-hw-4.jpg) · [Source 6](https://creativecommons.org/licenses/by/4.0/)

Motor phases U, V and W are outputs. Pin 4 is the DC supply. The circuit labels it +24 V. Verify the supply rating on your unit. Isolate power before handling.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `309135a8a5d0a9f4a62e85cfb39020a30c970ecca820134c5909c8baff106f59`

## Banana Pi BPI-VP10 · I/O · 1–10

**pinout image** · Use the ten-position green block to the left of the encoder socket. Keep the narrow key openings above the contacts. Checked against Banana Pi VP10 connector drawing, interface table and circuit CN3 on p. 1. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/166340a116e8dbe3d826a608a9c51365dc8838413bb8de4e4adcb6b03d02b49f.webp)](../../../../library/media/166340a116e8dbe3d826a608a9c51365dc8838413bb8de4e4adcb6b03d02b49f.png)

[Open original reference](../../../../library/media/166340a116e8dbe3d826a608a9c51365dc8838413bb8de4e4adcb6b03d02b49f.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/166340a116e8dbe3d826a608a9c51365dc8838413bb8de4e4adcb6b03d02b49f.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://drive.google.com/file/d/1LRAIUI_Rsluw591VXfUl4_q98PePx1fQ/view#page=1) · [Source 4](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n_interface_260608.jpg) · [Source 5](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n-hw-6.jpg) · [Source 6](https://creativecommons.org/licenses/by/4.0/)

Read the marked + and − contacts as pairs. Positions 7 and 8 are alarm outputs. The analog pair is at 9 and 10. Confirm I/O limits and isolation before wiring.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `166340a116e8dbe3d826a608a9c51365dc8838413bb8de4e4adcb6b03d02b49f`

## Banana Pi BPI-VP10 · 485 debug · 1–4

**pinout image** · The four-position white debug socket is on the left edge. Look directly into the opening with the keyed lip above. Checked against Banana Pi VP10 connector drawing, interface table and circuit CN4 on p. 1. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/a5277f54a3642bef67b1afe9a414b64269affb788605264b65680ace07fee10f.webp)](../../../../library/media/a5277f54a3642bef67b1afe9a414b64269affb788605264b65680ace07fee10f.png)

[Open original reference](../../../../library/media/a5277f54a3642bef67b1afe9a414b64269affb788605264b65680ace07fee10f.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/a5277f54a3642bef67b1afe9a414b64269affb788605264b65680ace07fee10f.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://drive.google.com/file/d/1LRAIUI_Rsluw591VXfUl4_q98PePx1fQ/view#page=1) · [Source 4](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n_interface_260608.jpg) · [Source 5](https://docs.banana-pi.org/bp-en-bj2303n/bj2403n-hw-3.jpg) · [Source 6](https://creativecommons.org/licenses/by/4.0/)

Check the transceiver and fitted resistors. The schematic also shows a CAN option. Confirm pin 1 on your assembly before use. This is not a TTL UART.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `a5277f54a3642bef67b1afe9a414b64269affb788605264b65680ace07fee10f`

## Banana Pi BPI-VP10 · 485 debug · 1–4

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/06a5a7101e6e804eca214eea9e12aafbf2b527e4e350afea6df110ea805e9b16.webp)](../../../../library/media/06a5a7101e6e804eca214eea9e12aafbf2b527e4e350afea6df110ea805e9b16.png)

[Open original reference](../../../../library/media/06a5a7101e6e804eca214eea9e12aafbf2b527e4e350afea6df110ea805e9b16.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/06a5a7101e6e804eca214eea9e12aafbf2b527e4e350afea6df110ea805e9b16.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Match connector and signal type before wiring. Check signal levels and polarity in the manual. Numbered index only. Verify connector orientation against the original drawing.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `06a5a7101e6e804eca214eea9e12aafbf2b527e4e350afea6df110ea805e9b16`

## Banana Pi BPI-VP10 · Encoder · 1–12

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/4cd365b79ff8c1575522de4e239db6bf623952c7b685ee2bcfd2e6e9a5ea4472.webp)](../../../../library/media/4cd365b79ff8c1575522de4e239db6bf623952c7b685ee2bcfd2e6e9a5ea4472.png)

[Open original reference](../../../../library/media/4cd365b79ff8c1575522de4e239db6bf623952c7b685ee2bcfd2e6e9a5ea4472.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/4cd365b79ff8c1575522de4e239db6bf623952c7b685ee2bcfd2e6e9a5ea4472.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Match connector and signal type before wiring. 9–12 depend on encoder mode. Numbered index only. Verify connector orientation against the original drawing.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `4cd365b79ff8c1575522de4e239db6bf623952c7b685ee2bcfd2e6e9a5ea4472`

## Banana Pi BPI-VP10 · I/O · 1–10

**pin function reference** · Checked against manufacturer documents. Confirm orientation, bank voltage and revision. No bench test. · PNG

[![BPI-VP10 reference preview](../../../../library/thumbs/1d8f6c482795cef14134ca3deef6c2acb31de95260ae025f69b0596c6bb4216d.webp)](../../../../library/media/1d8f6c482795cef14134ca3deef6c2acb31de95260ae025f69b0596c6bb4216d.png)

[Open original reference](../../../../library/media/1d8f6c482795cef14134ca3deef6c2acb31de95260ae025f69b0596c6bb4216d.png)

**Credit and rights:** Original Black Wire diagram © 2026 Kal / Valleytech Solutions, CC BY 4.0. Signal data credited to Banana Pi.. Source/manufacturer: Banana Pi.

[Source 1](https://raw.githubusercontent.com/valleytechsolutions/black-wire-pinouts/main/library/media/1d8f6c482795cef14134ca3deef6c2acb31de95260ae025f69b0596c6bb4216d.png) · [Source 2](https://docs.banana-pi.org/en/BPI-VP10/BananaPi_BPI-VP10) · [Source 3](https://creativecommons.org/licenses/by/4.0/)

Match connector and signal type before wiring. Check signal levels and polarity in the manual. Numbered index only. Verify connector orientation against the original drawing.

Image revision: Interface tables · PCB revision unspecified

SHA-256: `1d8f6c482795cef14134ca3deef6c2acb31de95260ae025f69b0596c6bb4216d`

Pin assignments have not been independently electrically verified. Check board revision before wiring.
