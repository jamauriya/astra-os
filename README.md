<p align="center">
  <a href="https://astra-os.cv"><img src="./cards/hero.svg" width="100%" alt="Astra OS" /></a>
</p>

<p align="center">
  <img src="./cards/grid.svg" width="100%" alt="Astra OS Crimson Build Activity Graph" />
</p>

<p align="center">
  <img src="./cards/bars.svg" width="100%" alt="Astra OS Memory and Size Chart" />
</p>

<p align="center">
  <a href="https://astra-os.cv#download"><img src="./cards/tile-download.svg" width="32.5%" alt="Download Astra OS 0.1.55 ISO" /></a>
  <a href="https://astra-os.cv"><img src="./cards/tile-website.svg" width="32.5%" alt="Official Website astra-os.cv" /></a>
  <a href="https://astra-os.cv#features"><img src="./cards/tile-vault.svg" width="32.5%" alt="Astra Vault 2.0.0" /></a>
</p>

<p align="center">
  <img src="./cards/features.svg" width="100%" alt="Astra OS Core Features" />
</p>

---

## About Astra OS

Astra OS is a Debian Trixie + KDE Plasma 6 desktop operating system built for people who want the clean feel of Windows 11 and macOS without telemetry, ads, forced accounts, or sluggish bloat. It runs fast on older laptops and desktops as well as inside VirtualBox/QEMU, boots straight to a usable desktop, and includes everyday drivers and privacy tools out of the box.

- **Latest release:** `0.1.55` (`amd64`, ~3.0 GB ISO — `3,164,401,664 bytes`)
- **Website:** [astra-os.cv](https://astra-os.cv)
- **Live APT Updates:** [apt.astra-os.cv](https://apt.astra-os.cv) (`Settings → Updates` or `sudo apt update && sudo apt upgrade`)
- **1-Command Download & Verify:** `curl -fsSL https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/download-astraos-0.1.55.sh | bash`
- **Direct Parts (all 7 required):** [Part 00](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part00) · [Part 01](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part01) · [Part 02](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part02) · [Part 03](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part03) · [Part 04](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part04) · [Part 05](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part05) · [Part 06](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.part06)
- **SHA-256:** [astraos-0.1.55-amd64.iso.sha256](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.sha256)
- **Parts SHA-256:** [astraos-0.1.55-amd64.iso.parts.sha256](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/astraos-0.1.55-amd64.iso.parts.sha256)
- **Previous Build (0.1.52):** [download-astraos-0.1.52.sh](https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.52/download-astraos-0.1.52.sh)
- **License:** `GPL-3.0-or-later` (with package-level notices in `/usr/share/doc/astra-os/`)
- **Contact / Security:** `info.veerr@gmail.com`

---

## Why Astra OS Is Different

| Area | Typical Windows / Bloated Distro | Astra OS |
| --- | --- | --- |
| **Telemetry & Tracking** | Background diagnostics, ad IDs, forced cloud accounts | Zero telemetry, zero ads, local accounts by default |
| **Desktop & UI** | Heavy widgets, inconsistent dark/light modes | Custom **WindowGlass** shell on KDE Plasma 6 with matching Start, Taskbar, Clock, Quick Settings & Switcher |
| **Local File Privacy** | Paid third-party lockers or plain zip passwords | Built-in **Astra Vault 2.0.0** (AES-256-CBC + PBKDF2-SHA256) bound to any carrier file |
| **Resource Usage** | High idle RAM and disk thrashing | Lightweight Debian Trixie base with tuned `zram` & sysctl defaults |
| **Hardware Support** | Missing Wi-Fi/audio firmware on fresh installs | Broad Linux firmware, Intel/AMD/Realtek/Wi-Fi/Bluetooth drivers bundled |
| **App Freedom** | Restricted stores & background updaters | Full `apt` Debian ecosystem plus optional security/dev tools |

---

## What's Inside

### Desktop Shell & Visual System
- **WindowGlass UI:** Translucent surfaces across Start Menu, Quick Settings, Clock & Notifications flyout, Task Switcher, Taskbar, and Capture Toolbar.
- **Light & Dark Themes:** Balanced neutral contrast on both light and dark modes with automatic icon theme switching (`AstraOS` / `AstraOS-dark`).
- **Taskbar Dock Hover Animation:** Cosine hover magnification, subtle neighbor spread, and active-window glow indicator.
- **Icon Style Switcher:** Switch between **Windows 11 Fluent** and **macOS Glass** squircle icon tiles from `Settings → Personalisation`.
- **Stipple Window Motion:** Tuned open/close/minimize/restore animations via KWin (`org.astra.windowmotion`).
- **Five-Leaf Clover Identity:** Cohesive Astra OS mark across boot splash, SDDM login screen, desktop wallpaper, terminal banner (`astra-banner`), and default avatars.

### Astra Vault 2.0.0
- Bind an encrypted vault to **any file type** (image, PDF, video, audio, or document) without altering the visible carrier file.
- Encryption: **AES-256-CBC** with **PBKDF2-SHA256** (`200,000` iterations) and SHA-256 carrier fingerprinting.
- **Auto-lock protection:** Locks and wipes decrypted runtime files on window close, 5 minutes of inactivity, session logout, or manual panic lock (`Super+Shift+L`).
- **Decoy Calculator PIN:** Optional numeric PIN unlock through Calculator mode.
- Accessible directly from the **Astra Vault** app launcher, **Settings → Privacy & Security**, and **Astra Files** right-click menu.

### Productivity & Utilities
- **Astra Files:** Modernized file manager with clean navigation, preview workflows, and Astra Vault integration.
- **Astra Settings:** Unified control center for Display, Personalisation, Taskbar, Top bar, Privacy & Security, Multitasking, Windows mode, and Updates.
- **Dynamic Island & 1-Click Focus/Game Boost:** Turning on Do Not Disturb triggers RAM cache optimization for smoother gaming or focused work.
- **Astra Capture:** Built-in screenshot & annotation toolbar styled to match the desktop.
- **Astra Terminal:** Clean zsh experience with the Five-Leaf Clover ASCII banner.

---

## System Requirements

| Component | Minimum | Recommended |
| --- | --- | --- |
| **CPU** | 64-bit dual-core (x86_64) | Quad-core or newer |
| **RAM** | 4 GB | 8 GB+ |
| **Storage** | **40 GB** free space | 64 GB+ SSD |
| **Graphics** | OpenGL 2.1+ (Intel / AMD / NVIDIA / VMSVGA) | Hardware-accelerated GPU |
| **Boot** | UEFI or Legacy BIOS | UEFI |

---

## Verify & Flash

Always verify the ISO checksum before flashing to a USB drive:

```bash
# Option 1: Auto-download, join & verify in one command
curl -fsSL https://gitlab.com/api/v4/projects/90544016/packages/generic/astra-os/0.1.55/download-astraos-0.1.55.sh | bash

# Option 2: Join manually after downloading all 7 parts
cat astraos-0.1.55-amd64.iso.part0[0-6] > astraos-0.1.55-amd64.iso
sha256sum astraos-0.1.55-amd64.iso
# Expected: bbbd6f1be17e0422b135701ca7bf82e20a375bcbe097e841da6b78c0633aa787
```

Flash to USB on Linux (replace `/dev/sdX` with your USB device):

```bash
sudo dd if=astraos-0.1.55-amd64.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

On Windows, use **Rufus** or **balenaEtcher** and select the downloaded ISO.

### VirtualBox Testing Settings
- **Type / Version:** Linux → Debian (64-bit)
- **Memory:** 4096 MB (or higher)
- **Processors:** 2+ CPUs
- **Disk:** 40 GB+ VDI
- **Video Memory:** 128 MB, Graphics Controller: `VMSVGA` (enable 3D acceleration if supported)

---

## Privacy, Licenses & Security

- Astra OS ships with local documentation in `/usr/share/doc/astra-os/`: `PRIVACY.md`, `TERMS.md`, `THIRD_PARTY_NOTICES.md`, `SOURCE_OFFER.md`, and `SECURITY.md`.
- Every packaged component includes its own `debian/copyright` notice.
- To report a security issue privately, email **`info.veerr@gmail.com`**.

---

## Maintainer

Built and maintained by **Ranveer Singh** ([@jamauriya](https://github.com/jamauriya)) — Ethical Hacker, Cybersecurity Researcher, and Educator.

- Website: [astra-os.cv](https://astra-os.cv)
- Email: `info.veerr@gmail.com`
