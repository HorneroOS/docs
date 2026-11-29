# Migrating from macOS and Windows

This guide helps switchers coming from **macOS** or **Windows 10/11** try and
adopt **HorneroOS (`v0.2.0`, `x86_64`)** without risking existing data,
guessing disk steps, or getting stuck on shortcut muscle memory.

> **Apple Silicon (`M1`–`M4`) notice — read before downloading:** HorneroOS
> ships **`x86_64` images only**. Apple Silicon Macs cannot hardware-virtualize
> `x86_64` via `Hypervisor.framework`, so UTM falls back to slow QEMU TCG CPU
> emulation, and native ARM64 / Parallels FEX are unsupported. Use an `x86_64`
> PC (Live USB or local VM) or self-host `HorneroOS/playground` on a Linux
> `/dev/kvm` machine.

## 1. Zero-risk trial first (Live ISO or Preinstalled QCOW2)

You do **not** need to erase macOS or Windows to test the real HorneroOS
desktop. Pick the safest option in [Try without installing](try-horneroos.md):

- **Preinstalled Desktop QCOW2 (`1.88 GiB` / `2.0 GB`):** Fastest option if you
  have a Linux host or `x86_64` QEMU/KVM (`libvirt`, `virt-manager`, Quickemu)
  for smooth 60 FPS VirGL acceleration.
- **VMware Workstation Pro (Windows) or VMware Fusion (Intel Mac):** Free for
  personal use. Boot the `6.55 GiB` (`7.0 GB`) ISO in a **64-bit Linux UEFI**
  VM with **4 GiB+ RAM**, **4 CPU cores**, and **Accelerate 3D graphics**
  enabled.
- **Oracle VirtualBox (Windows fallback):** Uncheck **Enable 3D Acceleration**
  (VMSVGA 3D causes black screens in Hyprland/Niri) and expect slower software
  rendering.
- **Live USB on real `x86_64` hardware:** Tests real Wi-Fi, Bluetooth, audio,
  and displays in RAM without touching internal drives unless you confirm
  partitioning in Calamares.
  - **Windows ISO verification & USB writing:** Print the SHA-256 hash in
    PowerShell with `CertUtil -hashfile horneroos-2026.11-x86_64.iso SHA256`
    and compare it against the published `.sha256` checksum (`f2c6f8b5...`),
    then flash with **Rufus** in **DD Image mode** (never ISO Image mode) or
    **balenaEtcher**.
  - **macOS (Intel) ISO verification:** Print the SHA-256 hash in Terminal with
    `shasum -a 256 horneroos-2026.11-x86_64.iso` and compare it against the
    published `.sha256` checksum before flashing.

Full download URLs, SHA-256 checksums, and GPG verification live in
[Getting started](README.md).

## 2. Super-key muscle memory (macOS `Cmd` & Windows `Win`)

HorneroOS is a keyboard-driven Wayland desktop (`Hyprland` by default, or
`Niri` as a scrolling option). In Hornero shortcuts, **`Super`** means the
**Windows key** on PC keyboards or the **Command (`⌘`) key** on Mac keyboards.

<!-- markdownlint-disable MD013 -->

| Everyday action | macOS | Windows | HorneroOS (Hyprland default) |
| --- | --- | --- | --- |
| Copy / Paste / Undo | `Cmd + C/V/Z` | `Ctrl + C/V/Z` | `Ctrl + C/V/Z` (in apps; `Ctrl+Shift+C/V` in terminal) |
| Spotlight / PowerToys Run | `Cmd + Space` | `Win` / `Alt + Space` | `Ctrl + Space` (Hornero Launcher) |
| Clipboard history | Third-party | `Win + V` | `Super + V` |
| Terminal | Spotlight → Terminal | `Win + X` → Terminal | `Super + T` or `Super + Enter` |
| Graphical file manager | Finder | `Win + E` | `Super + F` (`Super + E` for terminal Yazi) |
| Lock screen | `Ctrl + Cmd + Q` | `Win + L` | `Super + L` |
| Power / logout menu | Apple menu | `Alt + F4` / Start | `Super + X` |
| Screenshot / region | `Cmd + Shift + 4` | `Win + Shift + S` | `Print` / `Shift + Print` |
| Close active window | `Cmd + Q` / `Cmd + W` | `Alt + F4` | `Super + Shift + Q` |
| Switch workspaces | `Ctrl + Left/Right` | `Win + Ctrl + Arrows` | `Super + 1…9, 0` or `Super + Tab` |
| **View / edit all shortcuts** | System Settings | PowerToys Guide | **`Super + /`** (live searchable overlay) |

<!-- markdownlint-enable MD013 -->

> **Tip for macOS switchers:** Inside **`Super + /`**, you can highlight any
> shortcut and press **`Ctrl + E`** to rebind it in place (or use
> `Control Center → Keybinds` / `horneroctl hardware keyboard rebind`). You can
> also configure keyboard layouts with `horneroctl hardware keyboard layout`.

## 3. BitLocker, Secure Boot, and dual-boot caveats

Before booting a Live USB or installing alongside Windows on an `x86_64` PC:

1. **Back up your BitLocker recovery key first:** Disabling Secure Boot or
   changing UEFI storage settings can trigger a BitLocker recovery screen the
   next time Windows boots. Save your 48-digit key to your Microsoft account or
   printed paper before touching BIOS/UEFI.
2. **Disable Windows Fast Startup:** Windows Fast Startup puts the system disk
   into a hibernation-like state instead of a clean shutdown. Turn it off in
   Windows Control Panel (or `powercfg /h off` in an admin terminal) so Linux
   can mount shared drives safely.
3. **Disable Secure Boot in UEFI:** HorneroOS does not ship signed Secure Boot
   shims yet. You must disable Secure Boot in firmware settings to boot the
   live ISO and installed system.
4. **Intel VMD / RST on laptops:** If Calamares does not see your internal NVMe
   drive on an Intel laptop, UEFI is likely set to **Intel VMD / RST** instead
   of **AHCI**. Back up Windows before switching storage modes (Windows needs
   safe-mode AHCI preparation to avoid a BSOD).
5. **Prefer a dedicated SSD over partition shrinking:** If your desktop or
   laptop has two M.2 slots, installing HorneroOS onto its own disk avoids
   Windows Update bootloader collisions. Remember that on `v0.2.0`, **UEFI
   unencrypted Calamares install is the validated path**; automated Legacy BIOS
   installs and LUKS encryption remain unvalidated/advanced paths
   ([Install step by step](install-step-by-step.md)).

## 4. NTFS and exFAT drives

- **External USB drives (`exFAT` / `NTFS`):** Arch/HorneroOS mounts `exFAT`
  (via `exfatprogs`) and `NTFS` (via the Linux kernel `ntfs3` driver) for
  reading and copying personal files.
- **Dirty NTFS warning:** If Windows hibernated or used Fast Startup on an NTFS
  volume, the dirty-volume flag stays set and Linux (`ntfs3`) refuses
  read-write mounting or falls back to read-only to prevent corruption. Always
  perform a full Windows shutdown or restart first.
- **Do not run Linux Steam libraries from NTFS:** File permissions and Proton
  prefix symlinks break or degrade badly on NTFS. Format your Linux game/data
  partition as `ext4` or `Btrfs`.

## 5. Steam, Proton, and controller readiness

Installing from the **Gaming** edition (or configuring Desktop later) gives you
a ready baseline without third-party driver wrappers:

- **Check gaming readiness (read-only) and launch options:**

  ```sh
  horneroctl gaming doctor
  horneroctl gaming launch-options
  ```

- **Switch to Gaming mode when playing:**

  ```sh
  horneroctl mode set gaming
  ```

- **Steam & Proton:** Install Steam via **Hornero Apps** (`horneroctl store`)
  and enable Steam Play (Proton) in Steam Settings → Compatibility.
- **Controllers:** Xbox controllers (USB/Bluetooth), PlayStation DualShock 4 /
  DualSense, and Nintendo Switch Pro controllers work through upstream Linux
  kernel HID drivers and `steam-devices` rules (`horneroctl gaming doctor`
  checks controller readiness).
- **Honest anti-cheat limit:** Kernel-level anti-cheat (such as Riot Vanguard,
  or EAC/BattlEye games where the publisher has not enabled Proton support)
  does **not** run on Linux. Check compatibility before wiping Windows if a
  competitive title is mandatory for you. See
  [Gaming: Proton, GameMode, Gamescope and MangoHud](../applications/gaming-proton-gamemode.md).

## 6. Creative Studio audio and video alternatives

HorneroOS **Studio** replaces CoreAudio / ASIO and proprietary media suites
with PipeWire and upstream creative applications:

<!-- markdownlint-disable MD013 -->

| Workflow | macOS / Windows common app | HorneroOS Studio / Apps path |
| --- | --- | --- |
| Audio engine & routing | CoreAudio / ASIO + Loopback | **PipeWire + WirePlumber** (`pipewire-jack`, `qpwgraph`, `horneroctl studio routing status`) |
| DAW / recording | Logic Pro, Ableton, Cubase, FL | **REAPER** (native Linux, proprietary opt-in), **Ardour**, **Carla**, **Guitarix**, **Audacity** |
| Windows VST plugins | Native `.vst3` | `yabridge` (user-supplied Windows VSTs, not bundled) |
| Streaming & screen capture | OBS Studio | **OBS Studio** (PipeWire compositor capture) |
| Video editing | Final Cut Pro, Premiere, CapCut | **Kdenlive** |
| RAW photo & raster | Lightroom, Photoshop | **darktable**, **RawTherapee**, **GIMP**, **Krita** |
| Vector & 3D | Illustrator, Maya / C4D | **Inkscape**, **Blender**, **FreeCAD**, **Godot** |

<!-- markdownlint-enable MD013 -->

> **Honest Studio limits:** HorneroOS Studio uses the standard Arch kernel (no
> RT kernel or IRQ hacks) and starts in **Balanced** audio mode. Check health
> with `horneroctl studio doctor`; no specific third-party audio interface is
> pre-certified ([Studio audio setup](../applications/studio-audio.md),
> [Studio hardware](../hardware/studio.md)).

## Next steps

- Pick your trial method in [Try HorneroOS without installing](try-horneroos.md).
- Verify your hardware class in
  [Tested and untested hardware](../hardware/tested-and-untested.md).
- Follow [Installing HorneroOS step by step](install-step-by-step.md) when you
  are ready to install.
