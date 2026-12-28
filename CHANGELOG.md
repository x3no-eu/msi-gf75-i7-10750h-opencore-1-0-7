# Changelog

Versions describe the Afterglow documentation. The bootloader and driver projects use independent version numbers.

## [1.0.1](releases/v1.0.1.md) · 2026-12-28

- Identified the Realtek ALC235 and layout 29 from the archived Codec-Info report.
- Added the earlier MacBookPro16,4, NVMeFix and AX201 records with their verification limits.
- Updated both language editions. No boot changes.

## [1.0.0](releases/v1.0.0.md) · 2026-12-28

### Added

- Hardware inventory for the Polish 038XPL SKU with actual RAM, panel ID, touchpad ID and GPU topology.
- English and Polish guides, two redacted macOS captures and a post-update checklist.
- Packaging workflow with Markdown link checks, PNG verification and a SHA-256 checksum for the documentation archive.

### Changes observed on the laptop

- Replaced the previous USB map with twelve logical entries, restoring the webcam and USB-C data.
- Enabled VoodooInput for the ELAN touchpad and restored panel brightness control with `applbkl=1`.
- Brought up 100BASE-TX Ethernet and experimental RTX HDMI output at boot.
- Retained Windows boot support and removed verbose output from normal macOS startup.

### Known issues

HDMI hot-plug, mirrored colour and pacing, USB-C hub video, limited battery testing and microphone permissions in ChatGPT and Brave. See [test details](docs/TESTS.md).
