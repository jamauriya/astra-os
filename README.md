# Astra OS

**Five-Leaf Crimson Linux Desktop — Built on Debian Trixie & KDE Plasma 6**

No bloat. Pure Anti-Magic speed. Dark obsidian WindowGlass UI, smooth dock magnification, real-hardware drivers ready on boot, and local AES-256 encryption.

[![Website](https://img.shields.io/badge/Website-astra--os.cv-e50914?style=for-the-badge)](https://astra-os.cv)
[![Version](https://img.shields.io/badge/Release-v0.1.34%20(amd64)-130e12?style=for-the-badge)](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.34/astraos-0.1.34-amd64.iso)
[![License](https://img.shields.io/badge/License-GPL--3.0--or--later-e50914?style=for-the-badge)](https://www.gnu.org/licenses/gpl-3.0.html)

---

## Download Astra OS 0.1.34 (amd64)

| File | Size | Direct Link |
|---|---|---|
| **`astraos-0.1.34-amd64.iso`** | 2.6 GB (`2,754,934,784` bytes) | [Download ISO](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.34/astraos-0.1.34-amd64.iso) |
| **`astraos-0.1.34-amd64.iso.sha256`** | 91 bytes | [Download SHA-256](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.34/astraos-0.1.34-amd64.iso.sha256) |

**SHA-256 Checksum:**
```text
c74ca2a11d748376cb64223bfcfb48da5a965801fd659e85a5ddea084d8b94d5
```

### Verify & Flash to USB
```bash
sha256sum astraos-0.1.34-amd64.iso
sudo dd if=astraos-0.1.34-amd64.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

### VirtualBox Setup
- **Type:** Linux | **Version:** Debian (64-bit)
- **Memory:** 4096 MB (min 2048 MB) | **CPUs:** 2+
- **Storage:** 40 GB+ VDI | **Video:** 128 MB VMSVGA
- Remove the ISO from the virtual drive after installation before rebooting.

---

## Core Features

- **WindowGlass UI** — Translucent dark obsidian glass across Start Menu, Quick Settings, Notification Center, Alt+Tab switcher, Taskbar pill, and Capture bar.
- **Dock Hover & Stipple** — Cosine taskbar icon magnification on hover and native KWin Stipple minimize/restore transitions with zero idle CPU cost.
- **Icon Style Switcher** — Switch live between Windows 11 Fluent vector icons and macOS Glass squircle tiles in Settings → Personalisation.
- **Astra Vault 2.0.0** — Bind AES-256-CBC encrypted archives to any carrier file without modifying it. Auto-locks on close, 5 min idle, logout, or panic lock.
- **Focus Boost & zram** — One-click Focus mode mutes alerts and trims idle cache into compressed zram, backed by `earlyoom` freeze protection.
- **Drivers Ready on Boot** — Intel, AMD, NVIDIA open firmware, Realtek, MediaTek, Atheros, Broadcom Wi-Fi, SOF laptop audio, and Thunderbolt built in.

---

## System Requirements

| Component | Minimum | Recommended |
|---|---|---|
| Processor | 64-bit Dual-Core CPU | Quad-Core Intel Core i5 / AMD Ryzen 5+ |
| Memory | 4 GB RAM | 8 GB–16 GB RAM |
| Storage | 40 GB free space | 64 GB+ SSD |
| Graphics | OpenGL 2.1 capable GPU | Intel HD 630 / AMD Radeon / NVIDIA |
| Network | Optional (offline install works) | Ethernet or Wi-Fi |

---

## Links & Contact

- **Official Website:** [https://astra-os.cv](https://astra-os.cv)
- **Website Repository:** [jamauriya/astra-os-website](https://github.com/jamauriya/astra-os-website)
- **Security & Contact:** [info.veerr@gmail.com](mailto:info.veerr@gmail.com)
- **Privacy:** Zero telemetry, zero tracking, no online account required.
- **License:** Original Astra OS scripts and packages are distributed under `GPL-3.0-or-later`.
