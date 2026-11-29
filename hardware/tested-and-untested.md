# Hardware and features: tested and untested

HorneroOS is used daily in production across multiple physical workstations
and validated in KVM. That statement covers the system as a whole; each device
class and feature below keeps its own honest evidence level, and a daily-driven
system still has concrete, declared limitations. Use this page before assuming
a specific device path works on your machine.

> **Submit your hardware results:** Community bare-metal and hypervisor reports
> expand this matrix. Share sanitized output using the org-wide
> **[Hardware Compatibility Report form](https://github.com/HorneroOS/hornero/issues/new?template=hardware-report.yml)**.

## Hardware Compatibility Matrix

Only directly observed hardware and VM targets appear below; unvalidated
hardware classes are marked honestly rather than extrapolated.

<!-- markdownlint-disable MD013 -->

| Machine / Class | CPU | GPU | Wi-Fi/BT | Audio | Firmware/Boot | Compositor | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **ASUS ROG Strix G16 (`G615LR`)** *(physical Studio laptop)* | `x86_64` Intel *(VMD off)* | RTX 5070 Ti (`GB205M`, `615.78.08` manual) + eDP `2560×1600` | Intel BE200 *(Wi-Fi OK; BT pairing untested)* | PipeWire + Focusrite Scarlett *(HDMI capture untested)* | UEFI (Secure Boot off) + LUKS + Btrfs + `linux-lts` | Hyprland | **USER-VERIFIED** *(daily Studio)* |
| **Maintainer desktop fixture** *(`gaming-host-nvidia-rtx3060`)* | `x86_64` desktop | RTX 3060 (`GA106`, `615.78.08`, Vulkan 1.4.351) | Not recorded in fixture | PipeWire *(stock)* | UEFI + `linux-lts` fallback | Hyprland | **AUTOMATED-VERIFIED** *(doctor 11/13)* |
| **Additional daily-driven physical workstations** *(3+ total hosts)* | `x86_64` *(SKUs unpublished)* | Upstream Arch drivers | Upstream kernel | PipeWire + WirePlumber | UEFI unencrypted (`v0.2.0` supported path) | Hyprland & Niri | **USER-VERIFIED** *(daily Desktop/Studio/Gaming)* |
| **QEMU / KVM UEFI VM** *(`v0.2.0` ISO & Desktop QCOW2)* | `x86_64` KVM | `virtio-vga-gl` (VirGL, 60 FPS) | VirtIO NIC | PipeWire / VirtIO | UEFI (`OVMF`), unencrypted Calamares `3.4.3` & `systemd-boot` | Hyprland & Niri | **AUTOMATED-VERIFIED** *(`v0.2.0` E2E PASS)* |
| **QEMU / KVM Legacy BIOS VM** *(`v0.2.0` ISO)* | `x86_64` KVM | `virtio-vga-gl` / VGA | VirtIO NIC | PipeWire / VirtIO | Legacy BIOS live boot menu *(Calamares BIOS install & LUKS unvalidated)* | Hyprland | **Live boot menu PASS** *(auto install unvalidated)* |
| **VMware Workstation / Fusion** *(`x86_64` host)* | `x86_64` | `vmwgfx` *(3D enabled)* | Virtual NIC | Virtual audio | UEFI | Hyprland | **Compatible** *(test `QSG_RHI_BACKEND` if blank)* |
| **Oracle VirtualBox** *(`x86_64` host)* | `x86_64` | `llvmpipe` *(disable 3D)* | Virtual NIC | Virtual audio | UEFI | Hyprland | **Software fallback** *(VMSVGA 3D blanks)* |
| **Apple Silicon (`M1`–`M4`) & ARM64** | `ARM64` | N/A | N/A | N/A | N/A | N/A | **Unsupported** *(`x86_64` only; slow UTM TCG)* |

## Maturity by feature

| Area | State today | What that means |
| --- | --- | --- |
| Hyprland desktop | **Supported** (default) | Default Wayland session |
| Niri session | **Supported** | Scrolling Wayland compositor option |
| UEFI unencrypted install | **Supported** | Validated on `v0.2.0` ISO (KVM + physical) |
| Legacy BIOS Calamares & LUKS | **Unvalidated / advanced** | Live BIOS boot menu PASS; auto-install & LUKS untested on `v0.2.0` |
| System rollback | **Planned** | Backend `none`; no OS restore command exists |
| Launchers beyond Steam | **Planned or reference-only** | Lutris, Bottles, Heroic not installed support |
| Handheld and VR | **Planned or experimental** | No device qualified |
| Server and Agents editions | **Planned** | No installable image |

<!-- markdownlint-enable MD013 -->

Edition detail lives in [Editions](../editions/README.md); the rollback
contract is in [Updates and recovery](../desktop/updates-and-rollback.md).

## Not run or uncertified per-device

- Specialized per-device checks: OBS NVENC recording, Vulkan rendering
  workloads, suspend/resume, external display hotplug, and HDMI capture on
  arbitrary hardware combinations.
- Any specific third-party NVIDIA generation, hybrid wiring, handheld, VR
  headset, audio interface, or display beyond tested machines. Your own check,
  reported with versions and logs, is the evidence that counts.

## Report your hardware

1. Run sanitized diagnostics (never paste usernames, hostnames, serials,
   Wi-Fi SSIDs, or tokens):

   ```sh
   horneroctl doctor
   lspci -nnk
   journalctl -b -k -p warning --no-pager
   ```

2. Open the
   **[Hardware Compatibility Report form](https://github.com/HorneroOS/hornero/issues/new?template=hardware-report.yml)**
   with your exact ISO or AUR package versions, firmware mode (`UEFI` or
   `Legacy BIOS`), encryption choice, edition, and compositor.
3. For failure triage, see
   [Troubleshooting by symptom](../troubleshooting/by-symptom.md).
