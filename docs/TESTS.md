[← Afterglow](../README.md) · [OpenCore notes](OPENCORE.md)

# Regression tests

Record the build with `sw_vers` and change one variable at a time. Start on mains power with a tested recovery USB available. These are manual checks for this laptop. The release workflow checks the documents and images only.

| Test | Procedure | Passing observation |
| --- | --- | --- |
| Startup | Cold boot without a TV, then restart | macOS reaches the desktop without verbose output |
| Panel | Select 144 Hz, move brightness from 25% to 75% | Physical backlight changes, slider remains active |
| Touchpad | Move, click, scroll and repeat after sleep | Pointer and scrolling respond after wake |
| USB | Check each Type-A socket and flip a Type-C data cable | Devices appear in both orientations. Camera and Bluetooth stay available |
| Network | Join Wi-Fi, pair a device, then test Ethernet separately | DHCP address and local connectivity on each network path |
| Camera and audio | Start FaceTime preview, then record and replay a short QuickTime audio clip | Live image and intelligible voice |
| Continuity | Copy text on an M1 Mac, paste on MSI, then hand off a Brave page | Clipboard transfers and Handoff opens the page |
| HDMI | With power off, connect a TV set to the correct input and boot | TV appears under the RTX at 1080p60 |
| Dual boot | Confirm that both existing OS entries remain reachable | Both operating systems reach login |

## HDMI and frame pacing

The original mirrored pair ran at **144 Hz and 60 Hz**. The TV was the mirror master. With HDMI primary, Brave could report NVIDIA as active. Bright colours and uneven window motion were also observed. To isolate mirroring, compare an extended desktop with the panel as primary and repeat with the TV primary. Record the active renderer in `brave://gpu` after restarting Brave. Report smoothness and display colour separately.

Save work before changing the display topology. Hot-plugging previously triggered a session logout. A cold boot with the TV connected is the known workaround. No successful 4K60, hot-plug fix or end-to-end game benchmark is claimed.

## Microphone access · open

QuickTime recorded an audible file from the built-in microphone. ChatGPT and Brave could not get a usable microphone permission prompt. At the time of the capture the macOS microphone list was empty.

![macOS Privacy and Security, empty Microphone permissions list](images/microphone.png)

The observed ChatGPT request was a preflight query with an undetermined result. The later screen-capture allowance was for a different service. Resetting that app's microphone permission did not resolve the symptom. The cause remains open. See [Apple's microphone controls](https://support.apple.com/pl-pl/guide/mac-help/mchla1b1e1fe/mac).

## Next measurements

- Negotiate gigabit on a known gigabit switch using a tested cable and automatic negotiation at both ends.
- Verify TV audio independently from the appearance of an HDMI audio device.
- Retest access prompts in a clean user account and browser profile.
- Check external-display wake separately from the successful internal-panel sleep test.
