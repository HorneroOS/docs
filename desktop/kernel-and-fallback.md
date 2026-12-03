# Kernel and fallback boot

HorneroOS does **not** maintain a custom Hornero kernel fork. Official Arch
Linux kernels (`linux` default, `linux-lts`, `linux-zen`, `linux-hardened`)
remain first-class options alongside validated opt-in upstream CachyOS kernel
variants (`linux-cachyos`, `linux-cachyos-lts`, `linux-cachyos-bore`,
`linux-cachyos-hardened`, `linux-cachyos-eac`) defined in
`editions/catalogue.yaml`.

## See what is running and what is installed

```sh
horneroctl kernel status --json
horneroctl kernel list --json
uname -r
```

`uname -r` is the running kernel. `horneroctl kernel status` also reports
reboot-required state, bootloader type (`systemd-boot` or `grub`), fallback
kernel presence, and NVIDIA/DKMS module coherence.

## Manage kernels with `horneroctl kernel`

```sh
horneroctl kernel recommend --mode gaming --json
horneroctl kernel plan install linux-lts --json
horneroctl kernel install linux-lts --dry-run
horneroctl kernel switch linux-lts --next-boot --dry-run
horneroctl kernel remove linux-lts --dry-run
horneroctl kernel migrate --target linux-cachyos --dry-run
```

Safety invariants enforced by `horneroctl kernel`:

- **Full-sync only:** `install` uses `pkexec pacman -Syu --needed`, never
  partial upgrades.
- **NVIDIA & ESP preflight:** `plan` verifies NVIDIA kernel/userspace ABI
  alignment and EFI System Partition (ESP) free space before touching packages.
- **No unsafe removal:** `remove` refuses to uninstall the currently running
  kernel or the last remaining bootable kernel (`kernel.remove_unsafe`).
- **No automatic reboot:** switches and installs set or report next-boot state
  and wait for an explicit administrator reboot.

## Opt-in CachyOS Level 1 kernel repositories

Installing CachyOS kernels requires opting into Level 1 repository integration
(`horneroctl repo plan level1`), which places `[cachyos]` below `[core]`,
`[extra]`, and `[multilib]`, keeps `SigLevel = Required DatabaseOptional`,
verifies `cachyos-keyring` (`F3B607488DB35A47`), and never replaces the Arch
userspace. To revert back to Arch-only kernels:

```sh
horneroctl kernel switch linux --yes
horneroctl repo remove-provider cachyos --dry-run
```

See [HorneroOS Performance Platform](../architecture/performance-platform.md)
for the 3-level repository policy and
[Security and privacy](../security/README.md) for the strict no-resign
`linux-cachyos-eac` UEFI boot path.

## Keep a fallback kernel before you need it

A spare kernel only helps if it is installed and has a boot entry before an
update breaks the main one. Keep `linux-lts` (or `linux`) installed alongside
any experimental or preview kernel, confirm its entry in `horneroctl boot entries`,
and test-boot it once while the system is healthy.

Do not treat a fallback kernel as full OS rollback: it changes only the kernel
you boot, not userspace packages or `/etc` files. See
[Updates and recovery: no system rollback yet](updates-and-rollback.md).

## Boot a fallback kernel

- **systemd-boot (UEFI):** use `horneroctl kernel switch linux-lts --next-boot --yes`
  (via `bootctl set-oneshot`) or hold `Space` at firmware handoff to pick the
  fallback entry.
- **GRUB:** hold or tap the firmware key to display the GRUB menu, open
  **Advanced options for HorneroOS**, and select the fallback kernel entry.

Confirm you landed on the fallback kernel:

```sh
uname -r
horneroctl doctor
```

If the machine is stable on the fallback, keep using it and save both kernel
versions and `horneroctl doctor --json` for your bug report. If both kernels
fail, see [Troubleshooting by symptom](../troubleshooting/by-symptom.md).

## After a kernel update

- Reboot promptly when an update replaces the kernel so running kernel and
  modules match.
- Graphics modules built per kernel (such as `nvidia-open-dkms` or prebuilt
  `linux-cachyos*-nvidia-open`) must match the target kernel and `nvidia-utils`.
  See [Hybrid graphics and NVIDIA](../hardware/hybrid-graphics-nvidia.md).
- GRUB Btrfs snapshot entries are not proven system recovery; the manual Btrfs
  limits in [Updates and recovery](updates-and-rollback.md) apply.
