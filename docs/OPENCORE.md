[← Afterglow](../README.md) · [Hardware](HARDWARE.md) · [Tests](TESTS.md)

# OpenCore field notes

The original repository name references OpenCore 1.0.7. The running binary has not been independently version-checked for this release. Versions below were observed across test boots. They are a record of this laptop, not a dependency lockfile.

## Boot and recovery

The target is quiet startup into macOS with Windows still available. Keep a tested USB recovery path and a private copy of the complete internal ESP, including Microsoft boot files. This unit has only **121.6 MB** of ESP space. Compare the size of the staged tree with available space before making any change. Never delete the only working loader to make space.

A boot test on this machine once entered Windows directly because the USB fallback loader was wrong. On test media, check that `EFI/BOOT/BOOTx64.efi` belongs to the intended OpenCore build. Verify the USB from the MSI F11 boot menu before touching internal files. Use the matching version of `ocvalidate` against a private copy of the configuration.

## What changed

| Layer | Observation | Working configuration |
| --- | --- | --- |
| Backlight | The panel stayed at maximum with a grey slider even though AppleBacklightDisplay existed | `applbkl=1` restored control in the tested configuration with `-igfxblt` and WhateverGreen 1.7.0 |
| Touchpad | TPD0 matched VoodooI2CHID but did not move the cursor | VoodooI2C 2.9.1, VoodooGPIO 1.1, VoodooI2CHID and one active VoodooInput plug-in. Polling alone was insufficient |
| USB | Missing connectors and camera | USBToolBox 1.2.0 with a machine-specific UTBMap, including camera, Bluetooth, KLC and both Type-C orientations |
| Ethernet | Autoselect returned inactive | RealtekRTL8111 3.0.4, manual 100BASE-TX full duplex, MTU 1500 and DHCP on a TL-WR841N |
| Wireless | Working network and Bluetooth | AirportItlwm and the existing patched macOS installation. Preserve a record of OCLP-Mod changes before any upgrade |
| Audio | Playback and recording | HDAUniversal 1.0.18 installed in `/Library/Extensions` outside the EFI |
| External graphics | HDMI is wired to the discrete GPU | NullMoth 3.1 installed in macOS. NVRMFB, NVRM, NVAccel, NVRMAGDC and NMXAudio appeared in the loaded extension list |
| Windows volume | NTFS data accessible from macOS | Separate macFUSE and NTFS-3G installation with a local startup job. Never write to a hibernated Windows volume |

## Earlier configuration records

The archived OpenCore configuration identifies the system as `MacBookPro16,4` and lists NVMeFix 1.1.2. The September audio probe matched Realtek ALC235 with layout 29. An earlier Bluetooth trace located the Intel AX201 on HS04 and showed IntelBluetoothFirmware, IntelBTPatcher and BlueToolFixup. USB mapping changed later, so confirm the port assignment before reusing it. The model identifier is shared across machines. Individual platform credentials are excluded.

## Experimental graphics and security

The NVIDIA test used a manually installed driver and firmware. macOS reported Metal 4 via the driver. This reflects the exposed API level, with game compatibility, sustained performance and cross-GPU rendering still unverified. Intel handles the panel.

The test system used a custom SIP configuration, relaxed AMFI checks and AMFIPass 1.4.1. This reduces system protection. No security-disabling command line, firmware payload or installer is distributed here. Review upstream requirements and retain a recovery plan for the system volume as well as the ESP. Booting an older EFI alone cannot undo a system-level driver installation.

## Read-only checks

```sh
sw_vers
nvram -p | grep -i opencore-version
kmutil showloaded --list-only | grep -Ei 'WhateverGreen|VoodooI2C|VoodooInput|USBToolBox|RealtekRTL8111|AirportItlwm|HDAUniversal|NullMoth'
ioreg -r -c AppleBacklightDisplay -w0 | grep IODisplayParameters
```

OpenCore version reporting can be disabled. An empty result leaves the bootloader version unconfirmed. Keep full NVRAM dumps, platform identifiers and raw system reports private.
