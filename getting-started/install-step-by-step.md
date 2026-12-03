# Installing HorneroOS step by step

HorneroOS is an operating system for everyday use: used and
maintained daily, with concrete, declared limitations. This guide
installs the published `v0.2.0` offline-capable ISO on a real machine or a
virtual machine.

## Before you start

- Back up anything on the target disk you want to keep. Confirming
  a partition operation in the installer can erase data.
- **Validation scope (`v0.2.0` ISO):** **UEFI live boot**, **UEFI unencrypted
  Calamares install (KVM + physical hardware)**, and the **Legacy BIOS live
  boot menu (KVM)** are validated. **Automated Legacy BIOS Calamares install
  and LUKS full-disk encryption remain unvalidated/advanced paths**—if your
  setup depends on them, test in a VM or on a machine you can reinstall first.
  Prefer UEFI on modern hardware when available. See
  [Hardware: tested and untested](../hardware/tested-and-untested.md).
- LUKS full-disk encryption and copy-to-RAM are selectable in the installer;
  check your target machine in Live mode first before committing changes.

## Download and verify

Follow [Getting started](README.md) for the download, SHA-256 and
GPG verification commands. Do not skip verification: write only an
image whose checksum and signature both pass.

## Write the USB stick and boot it

Use a graphical writer you trust, or `dd` as shown in
[Getting started](README.md). Confirm the whole-disk device with
`lsblk` first; writing to the wrong device destroys its data.

Boot from the stick, disable Secure Boot if your firmware blocks
the live system, and confirm the installer can see your target
disk. If an internal NVMe drive is missing on an Intel laptop, see
the VMD/RST note in [Troubleshooting](../troubleshooting/README.md).

## What to choose in the installer

Calamares (`3.4.3`) exposes the declarative choices from
`editions/catalogue.yaml` and `system-allowlist.yaml` with hardware-aware
recommendations and honest offline/first-boot boundaries:

1. **Language, keyboard, and timezone:** pick your real locale; you can
   change keyboard layouts later from the desktop.
2. **Edition & capabilities:** Desktop, Studio, Gaming (flagship integrated
   gaming experience), plus Developer capability and planned Server/Agents
   definitions from the shared ISO.
3. **Compositor, Visual Personality & Starter Nest:** Hyprland (default) or
   Niri, one of six Visual Personalities (`signal`, `cozy`, `kawaii`, `quiet`,
   `neo`, `arcade`), and a matching Starter Nest (`signal-night`,
   `cozy-desktop`, `kawaii-desktop`, `professional-light`, `studio`, `gaming`).
4. **Kernel provider & fallback kernel:** official Arch kernels (`linux`
   default, `linux-lts`, `linux-zen`, `linux-hardened`) or opt-in upstream
   CachyOS variants (`linux-cachyos`, `linux-cachyos-lts`,
   `linux-cachyos-bore`, `linux-cachyos-hardened`, `linux-cachyos-eac`), with
   hardware-aware guidance, fallback kernel selection, and EFI System Partition
   (ESP) MiB verification. Offline installs default to bundled Arch artifacts
   and note when network-only opt-ins require first-boot sync.
5. **Performance profile & `sched-ext` preset:** choose one of the seven
   canonical profiles (`balanced` default, `performance`, `development`,
   `studio`, `gaming`, `competitive-gaming`, `battery`).
6. **Bootloader, storage & Secure Boot / EAC prep:** choose GRUB or UEFI
   `systemd-boot`, optional Btrfs subvolumes (`/@snapshots` readiness),
   optional LUKS encryption, dual-boot preservation, and explicit opt-in
   Competitive Gaming / EAC Linux v2 boot preparation (never silently wiping or
   modifying firmware keys). Prefer a whole-disk or understood UEFI layout and
   verify LUKS paths in a VM or test machine first.
7. **Curated apps, extensions & gaming launchers:** select extension
   compositions (`base-graphical`, `developer`, `studio`, `gaming`, `optional`)
   and gaming launchers (`steam`, `lutris`, `heroic-games-launcher`, or guided
   `epic-games-launcher` with explicit proprietary consent).
8. **User account:** create your everyday account and a strong password.

If Calamares fails, reboot before retrying and report the failure in the
[installer issue chooser](https://github.com/HorneroOS/installer/issues/new/choose)
with the ISO name, firmware type, encryption choice, and the exact step that
failed.

## First boot

Remove the USB stick and boot the installed system. Then work
through [Post-install: your first session](../applications/post-install-first-steps.md).
If the machine does not boot, see
[Troubleshooting by symptom](../troubleshooting/by-symptom.md).
