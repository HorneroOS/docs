# Getting started

## Know what is available

HorneroOS is used daily in production across physical workstations and
validated in KVM. **`v0.3.0`** is the current **package-wave release**
(delivered via package updates and AUR), while the signed **`v0.2.0`**
(`x86_64`) release remains the current downloadable installation media until
the `v0.3.0` VM/ISO build and upload complete, shipping two official signed
artifacts from [horneroos.com/install](https://www.horneroos.com/install) and
the [v0.2.0 release](https://github.com/HorneroOS/hornero/releases/tag/v0.2.0):

- **Official Offline-Capable Live & Installable ISO (`6.55 GiB` / `7.0 GB`,
  UEFI validated on physical hardware & KVM; Legacy BIOS live boot menu
  validated in KVM):** Installs HorneroOS **Desktop**, **Studio**, or **Gaming**
  with selectable creative
  specializations, the 1,107-package `offline-repo`, **Hornero Signal**,
  **Hornero Apps**, **Signal Flight Welcome (`v1.6.0`)**, and **Calamares
  `3.4.3`** (`v0.2.0` branding).
  - URL:
    `https://apvhgc6x8t0o0dzm.public.blob.vercel-storage.com/iso/horneroos-2026.11-x86_64.iso`
  - SHA-256:
    `f2c6f8b5bf01efcdec9330cc8bb2a2851807bf9ccfd7612df7d599c7d4302f17`
- **Official Preinstalled Desktop QCOW2 (`1.88 GiB` / `2.0 GB`):** Clean-room
  built, scrubbed, and E2E-validated in UEFI KVM for immediate local VM booting.
  - URL:
    `https://apvhgc6x8t0o0dzm.public.blob.vercel-storage.com/vm/horneroos-0.2.0-desktop-qemu-x86_64.qcow2.zst`
  - SHA-256:
    `3d548aa017e1ff7acb04144ce244f0d9009f172667aa8304652046281bf458fc`
- **Signature:** Detached GPG signature (`.sig`), `.sha256`, and
  `.manifest.json` from the HorneroOS releases key
  `FCFBEE43925AB5429362278AE59EAB44AA2498DC`. The public key is
  `packaging/keys/hornero-release.pub.asc` in `HorneroOS/hornero`.

Verify every copy before writing it to media or booting a VM:

The public key comes straight from the release tag, no checkout needed:

```sh
key_base="https://raw.githubusercontent.com/HorneroOS/hornero"
curl -fsSL \
  "$key_base/v0.2.0/packaging/keys/hornero-release.pub.asc" \
  | gpg --import
gpg --verify horneroos-2026.11-x86_64.iso.sig \
  horneroos-2026.11-x86_64.iso
sha256sum -c horneroos-2026.11-x86_64.iso.sha256
```

## Requirements and limits

- `x86_64` machine or VM; UEFI firmware (preferred) or Legacy BIOS.
- The ISO installs with **Calamares 3.4.3** (Signal Night chrome). Disk
  layout and encryption (LUKS) are chosen during installation; nothing is
  preselected, and confirming a partition operation can erase data.
- **Supported editions and compositors:** **Desktop**, **Studio**, and
  **Gaming** are **Supported** daily-driven editions. **Hyprland** is the
  default compositor and **Niri** is supported as a scrolling Wayland
  compositor option (see [Wayland compositors](../desktop/compositors.md) for
  compositor-specific capability differences). **Server**, **Agents**, and
  **Labwc** remain **Planned** with no bootable images.
- **Validation scope:** HorneroOS runs daily in production across multiple
  physical workstations. On `v0.2.0`, **UEFI live boot**, **UEFI unencrypted
  Calamares install (KVM + physical hardware)**, and the **Legacy BIOS live
  boot menu (KVM)** are validated (alongside E2E UEFI KVM validation of the
  preinstalled Desktop QCOW2). **Automated Legacy BIOS Calamares install and
  LUKS full-disk encryption remain unvalidated/advanced paths**—test in a VM or
  on a machine you can reinstall first. Specialized per-hardware checks
  (individual GPU/audio/handheld rigs) are tracked in
  [Tested and untested](../hardware/tested-and-untested.md); full OS root
  rollback remains **Planned**
  ([Updates and recovery](../desktop/updates-and-rollback.md)).

Write the ISO to a USB stick with a graphical writer you trust, or with
`dd`. With `dd`, first confirm the whole-disk device with `lsblk` (writing
to the wrong device destroys its data), then run it with privileges:

```sh
sudo dd if=horneroos-2026.11-x86_64.iso of=/dev/sdX bs=4M \
  status=progress conv=fsync
```

Boot from the stick and follow the Calamares steps. Report installation
problems in the [HorneroOS/installer issue
chooser](https://github.com/HorneroOS/installer/issues/new/choose) with
the ISO name, your firmware (UEFI or BIOS), whether the disk is
encrypted, and the step where it failed.

Individual components are also packaged for people already running Arch
Linux and Hyprland. That AUR path is a supported alternative for an
existing Arch system — follow [Installing HorneroOS on an existing Arch
Linux system](install-on-arch.md) for the packages, the missing-only
first-time setup and the rollback path. Do not treat a bare package
list, a dotfiles checkout, or an old wiki page as an installer.

## Explore and migrate before installing

- Start with the [Public launch guide](public-preview-launch-guide.md)
  for Windows, macOS (Apple Silicon caveats), and Arch Linux paths, known
  limitations, practical troubleshooting, and hardware/security reporting.
- **Switching from another Linux distribution:** Read
  [Migrating from another Linux distribution](migrating-from-linux.md) for
  Omarchy, CachyOS, Bazzite, Pop!_OS COSMIC, and Ubuntu/Debian package
  equivalents, Hyprland/Niri keybinds, and safe dotfile seeding with
  `/usr/share/hornero/seed-user.sh`.
- **Switching from macOS or Windows:** Read
  [Migrating from macOS and Windows](migrating-from-macos-windows.md) for
  Super-key muscle memory, BitLocker/Secure Boot/dual-boot caveats,
  NTFS/exFAT drives, Steam/Proton, and Creative Studio alternatives.
- Follow [Try HorneroOS without installing](try-horneroos.md) for browser
  Playground sessions, local virtual machines, Live USB, and Presenter Mode.
- **Adopting across a team or organization:** Read
  [HorneroOS for Organizations](../organizations/README.md) (and the
  [web overview](https://www.horneroos.com/en/organizations/)) to roll out
  shared upstream HorneroOS via `HorneroOS/org-template` without maintaining a
  private OS fork.
- Review the [v0.2.0 release announcement](../releases/v0.2.0-announcement.md)
  for launch highlights, verified artifacts, and the YouTube demonstration
  checklist.
- See real product captures in the [Showroom](https://horneroos.com/showroom/).
- Compare the available [themes](https://horneroos.com/themes/)
  and [bar layouts](https://horneroos.com/layouts/).
- Read [desktop basics](../desktop/README.md), [shortcuts](../desktop/shortcuts.md),
  and [appearance](../desktop/appearance.md).

## After installing

Work through [Installing HorneroOS step by step](install-step-by-step.md)
for the installer choices in order, then
[Post-install: your first session](../applications/post-install-first-steps.md).

Follow the release notes for changes to package availability. Use the
[HorneroOS/installer issue chooser](https://github.com/HorneroOS/installer/issues/new/choose)
for installation failures, the
[Hardware Compatibility Report form](https://github.com/HorneroOS/hornero/issues/new?template=hardware-report.yml)
for hardware results, and the owning repository's tracker for post-install
problems.

## Historical / Legacy pre-release upgrades

Only needed if you are maintaining an older pre-release installation from
before `v0.2.0`:

- Systems installed from `v0.2.0-preview24` need a one-time manual migration
  before normal updates work:
  [Upgrading an existing preview24 installation](upgrading-from-preview24.md).
- Systems moving from preview25–preview28 (or post-preview24 migration) to
  `v0.2.0-preview29`:
  [Upgrading an existing installation to preview29](upgrading-to-preview29.md).
