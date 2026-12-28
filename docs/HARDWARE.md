[← Afterglow](../README.md) · [Polski](PL.md)

# MSI GF75 Thin 10UEK-038XPL

The installed memory differs from the original Polish SKU. The rows below distinguish observed values from [MSI's factory specification](https://storage-asset.msi.com/specSheet/pl/nb/GF75%20Thin%2010UEK-038XPL.pdf). Frequencies, maximum power and interface ratings from the datasheet are design values.

## Compute and storage

| Part | Configuration | Evidence |
| --- | --- | --- |
| Processor | Intel Core i7-10750H, Comet Lake-H, 6 cores / 12 threads, 2.6 GHz base, up to 5.0 GHz | SKU and macOS processor summary |
| Installed RAM | **16 GB DDR4 at 2933 MHz** | About This Mac. Factory SKU shipped with one 8 GB DDR4-3200 module |
| Integrated graphics | Intel UHD Graphics 630, `8086:9bc4`, 1536 MB dynamic maximum reported, Metal 3 | System Information |
| Discrete graphics | NVIDIA GeForce RTX 3060 Laptop, GA106, `10de:2520`, PCIe x16, 6 GB GDDR6 | System Information and driver report |
| GPU power | Up to 75 W with Dynamic Boost, boost clock up to 1485 MHz | MSI rating, unmeasured on Tahoe |
| Internal drive | 512 GB class NVMe PCIe 3.0 ×4 | MSI interface specification, 512.1 GB physical disk observed |
| Disk at test time | GPT, 121.6 MB EFI System Partition, 381.3 GB Windows partition, 130.7 GB APFS container | Rounded disk inventory. No fixed device names assumed |
| System | macOS Tahoe 26.6.2, build 25G83, x86_64, Windows on the same drive | Boot and system reports |
| Presented model | MacBook Pro, 16-inch, 2019 | Earlier OpenCore config used `MacBookPro16,4`. The desktop capture confirms the marketing label |

## Display, input and connectivity

| Part | Details |
| --- | --- |
| Built-in display | 17.3-inch IPS-level AUO B173HAN04.9, EDID vendor `06af`, product `978f`, 1920 × 1080 at 144 Hz |
| External display | One HDMI connector, rated 4K60 by MSI. Tested on an LCD TV at 1920 × 1080 and 60 Hz |
| USB | 3 × USB-A 3.2 Gen 1, 1 × USB-C 3.2 Gen 1. Twelve logical entries in the tested USB map |
| Ethernet | RJ45 gigabit hardware, RealtekRTL8111 driver. Verified 100BASE-TX link |
| Wireless | Intel Wi-Fi 6 AX201, AirportItlwm, Bluetooth USB ID `8087:0026`. Factory specification lists 802.11ax and Bluetooth 5.1 |
| Touchpad | ELAN `04f3:30aa`, I²C HID precision touchpad, ACPI node `TPD0` |
| Keyboard | Internal keyboard, SteelSeries KLC in the USB map. Per-key RGB listed by MSI, lighting control unverified |
| Camera | Integrated USB webcam, factory rating 720p at 30 fps |
| Audio codec | Realtek ALC235 (`10ec:0235`), revision `0x00100002`, layout 29 in the September Codec-Info report. Controller field `1462:12f1` |
| Sound | Two 2 W speakers, microphone input and headphone output. HDAUniversal exposes stereo input and output at 48 kHz |
| Digital audio | NullMoth exposes an eight-channel HDMI/DP device. Playback through the TV remains unverified |

## Chassis and power

| Item | MSI specification | Condition |
| --- | --- | --- |
| Battery | 51 Wh | AC reported, pack does not hold a useful charge |
| Adapter | 180 W | Factory rating |
| Enclosure | Black, 397 × 260 × 22–23.1 mm, 2.3 kg including battery | Factory dimensions |

## Verification gaps

Exact SSD part number, current RAM module layout, firmware revision and panel colour calibration require a fresh inventory. The factory configuration alone cannot establish those details. For a privacy-conscious local check, review the following filtered output before sharing it.

```sh
sysctl -n machdep.cpu.brand_string
system_profiler SPNVMeDataType SPMemoryDataType | grep -Ei 'Model:|Size:|Speed:|Manufacturer:|Part Number:'
system_profiler SPDisplaysDataType | grep -Ei 'Chipset Model:|Device ID:|Resolution:|Metal Support:'
```
