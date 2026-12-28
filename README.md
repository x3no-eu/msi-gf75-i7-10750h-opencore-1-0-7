![GF75 Afterglow — MSI GF75 Thin running OpenCore](docs/images/afterglow.svg)

# GF75 Afterglow

**MSI GF75 Thin 10UEK-038XPL** · macOS Tahoe 26.6.2 (25G83) · Windows dual boot

[Polski](docs/PL.md) **·** [Hardware](docs/HARDWARE.md) **·** [OpenCore notes](docs/OPENCORE.md) **·** [Test log](docs/TESTS.md) **·** [Changelog](CHANGELOG.md) **·** [Release notes](releases/v1.0.1.md)

This GF75 drives its **144 Hz internal panel from Intel UHD 630** and a **1080p60 TV from the RTX 3060 Laptop GPU**. The most useful discovery was the order of operations. Switch on the TV, select its HDMI input and connect the cable **before powering on the laptop**. Connecting it after login can leave the TV black or interrupt the macOS session.

![Actual macOS desktop with About This Mac showing 16 GB DDR4 and Tahoe 26.6.2](docs/images/tahoe.png)

*Captured on this MSI at 1920 × 1080. The MacBook Pro label comes from the system identity presented to macOS. Serial, location and a desktop folder were removed.*

> [!IMPORTANT]
> **v1.0.1 is a documentation release.** It contains the hardware inventory, test results, images and configuration notes. It does not include a bootable EFI, Windows loader, Apple identifiers or third-party driver binaries. The NVIDIA experiment runs with reduced platform protections. Read the [security and recovery notes](docs/OPENCORE.md) before considering a similar setup.

## Compatibility

| Component | Result | Tested on this machine |
| :-- | :-- | :-- |
| Boot | 🟢 Working | Quiet macOS startup, restart and Windows boot retained |
| Panel | 🟢 Working | 1920 × 1080 at 144 Hz, hardware brightness slider |
| Sleep | 🟢 Working | Sleep and wake on the laptop display |
| USB | 🟢 Working | Three Type-A ports, reversible Type-C data, internal devices |
| Input | 🟢 Working | Keyboard and ELAN I²C trackpad |
| Camera | 🟢 Working | Integrated webcam and FaceTime video |
| Audio | 🟢 Working | Realtek ALC235 playback and a saved QuickTime microphone recording |
| Wi-Fi / Bluetooth | 🟢 Working | Intel wireless stack and Bluetooth |
| Continuity | 🟢 Working | Brave Handoff, clipboard from M1 to MSI, M1 screen received on MSI |
| Ethernet | 🟡 Limited test | DHCP at 100 Mb/s full duplex, gigabit pending |
| RTX / HDMI | 🟡 Experimental | NullMoth 3.1, TV connected before boot. Mirroring showed colour and pacing issues |
| Battery | 🟡 Limited test | AC state visible. Worn pack prevents a runtime test |
| Microphone permissions | 🔴 Open | ChatGPT and Brave have no usable prompt on this install |
| HDMI hot-plug | 🔴 Unreliable | Black output after login, one session interruption |
| USB-C to HDMI | 🔴 No image | Baseus UCN3276. USB data works independently |
| AirDrop | ⚪ Unsupported by current stack | [AirportItlwm limitations](https://openintelwireless.github.io/itlwm/FAQ) |
| Universal Control | ⚪ Unconfirmed | Handoff and screen reception tested separately |

## Two display paths

```text
Core i7-10750H
 ├── Intel UHD 630 ──── internal panel ── 1920 × 1080 · 144 Hz
 └── PCIe x16 ── RTX 3060 Laptop ── HDMI ── LCD TV · 1080p60
```

Brave reported different active GPUs when the primary display changed. This observation does not establish automatic per-game switching. The [test log](docs/TESTS.md) separates display routing, renderer selection and frame pacing.

## Project map

- [Hardware inventory](docs/HARDWARE.md) compares the actual laptop with the factory SKU.
- [OpenCore notes](docs/OPENCORE.md) trace each fix to the bootloader, a macOS extension or a system setting.
- [Regression tests](docs/TESTS.md) include expected results and a second macOS screenshot.
- Open an issue with the build, changed component and reproduction steps. Remove serial numbers, UUIDs, network addresses and account information first.

Independent community build. Thanks to [Acidanthera](https://github.com/acidanthera/OpenCorePkg), [WhateverGreen](https://github.com/acidanthera/WhateverGreen), [USBToolBox](https://github.com/USBToolBox/tool), [VoodooI2C](https://github.com/VoodooI2C/VoodooI2C), [OpenIntelWireless](https://github.com/OpenIntelWireless/itlwm), [Mieze](https://github.com/Mieze/RTL8111_driver_for_OS_X) and [NullMoth](https://github.com/nullmoth/nvidia-macos-driver).

## Preparing a local EFI copy

Run `python3 scripts/prepare_efi.py` on macOS with Python 3.9+ to stage a private ZIP from `~/EFI`. The default path is read-only. The script selects enabled components, excludes the Microsoft directory, removes standard platform credentials and rejects several unsafe configurations. Inspect every file manually for remaining private data and redistribution restrictions. Verify the fallback loader, validate with matching ocvalidate and test privately on USB using your own platform values. The checks use synthetic files and cannot verify bootability.

The project owner's optional `--rename-only` and `--publish` flags use authenticated GitHub CLI and are restricted to this repository ID. Publication requires an interactive review. Never submit an unsanitized EFI to a public issue or branch.
