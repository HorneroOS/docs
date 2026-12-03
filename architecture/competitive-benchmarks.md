# Competitive Matrix and Host Baseline Benchmarks

This page summarizes verified architectural capabilities across seven Linux
workstation/gaming distributions alongside live bare-metal measurements from
reference host `colibri`, sourced from `HorneroOS/playground`:

- [`distributions/competitive-matrix.json`](https://github.com/HorneroOS/playground/blob/main/distributions/competitive-matrix.json)
- [`distributions/benchmarks/colibri-baseline.json`](https://github.com/HorneroOS/playground/blob/main/distributions/benchmarks/colibri-baseline.json)

**Truthfulness policy:** architectural comparisons reflect verified public
specifications and repository contracts. Bare-metal performance numbers are
reported **only** where executed on real hardware; unbooted kernels and external
distributions are explicitly marked `not_measured_on_metal` (`GATE-HOST-BOOT`).

## Reference host baseline (`colibri`)

Measured live on `2026-12-03T16:20:27Z` on `colibri` (AMD Ryzen 9 5900X 12-Core
/ 24 CPUs, `x86-64-v2` + `x86-64-v3`, 15878 MiB RAM, NVIDIA GPU, Linux
`7.3.6-arch1-2`, native `eevdf` scheduler, `sched_ext_supported: true` with SCX
tools not yet installed):

<!-- markdownlint-disable MD013 -->
| Probe | Sample count | Median | p95 | Stddev | Status |
| --- | --- | --- | --- | --- | --- |
| Idle wakeup jitter (10 ms target) | `n=20` | `0.072 ms` | `0.085 ms` | `0.058 ms` | `measured` |
| Capped-load wakeup jitter (`app-agents` load: `CPUQuota=400%`, `MemoryHigh=512M`, `CPUWeight=50`) | `n=20` | `0.058 ms` | `0.073 ms` | `0.007 ms` | `measured` (`p95_delta_ms: -0.012`) |
| `horneroctl --json version` | `n=7` | `2.121 ms` | `2.519 ms` | `0.228 ms` | `measured` |
| `horneroctl --json mode status` | `n=7` | `46.792 ms` | `108.31 ms` | `32.194 ms` | `measured` |
| `horneroctl --json gaming doctor` | `n=7` | `3.539 ms` | `53.866 ms` | `26.84 ms` | `measured` |
| `hyprctl -j version` | `n=7` | `3.808 ms` | `19.998 ms` | `8.707 ms` | `measured` |
| `qs ... ipc call debug dump` | `n=7` | `20.382 ms` | `24.672 ms` | `2.44 ms` | `measured` |
<!-- markdownlint-enable MD013 -->

All nine workstation sysctls in `/usr/lib/sysctl.d/99-hornero-workstation.conf`
(`vm.swappiness=180`, `vm.page-cluster=0`, `vm.watermark_boost_factor=0`,
`vm.watermark_scale_factor=125`, `vm.max_map_count=1048576`,
`fs.inotify.max_user_watches=524288`, `fs.inotify.max_user_instances=1024`,
`net.core.default_qdisc=fq`, `net.ipv4.tcp_congestion_control=bbr`) were
verified active (`matches_target: true`) on `colibri`.

### Unbooted kernel & scheduler gates

The following targets are **not** measured on metal on `colibri` because
changing host kernels, pacman repositories, or Secure Boot/TPM firmware state
requires explicit user authorization (`GATE-HOST-BOOT` / `GATE-HOST-SB-TPM`):

- `linux-cachyos`: `not_measured_on_metal` (`GATE-HOST-BOOT`)
- `linux-cachyos-eac`: `not_measured_on_metal` (`GATE-HOST-BOOT`,
  `GATE-HOST-SB-TPM`)
- `scx_loader` profiles (`scx_bpfland`, `scx_lavd`, `scx_rusty`, `scx_flash`,
  `scx_cosmos`): `not_measured_on_metal` (`GATE-HOST-BOOT`; SCX packages not
  installed on baseline host)

## Seven-distribution competitive architecture matrix

<!-- markdownlint-disable MD013 -->
| Distribution | Kernel provider model | `sched-ext` / SCX orchestration | Secure Boot & EAC Linux v2 posture | Workstation slice isolation | Metal benchmark status |
| --- | --- | --- | --- | --- | --- |
| **HorneroOS** | Declarative `arch-official` default + opt-in 3-level CachyOS integration (no Hornero fork) | 7 canonical profiles via `scx_loader`, exclusivity preflight, 1-cmd EEVDF fallback | Read-only SB/TPM/LUKS PCR 7 checks; strict no-resign `linux-cachyos-eac` + isolated `systemd-boot-cachyos-signed` | `user-.slice.d` + `app-agents`, `app-models`, `app-studio`, `app-games` slices | `measured_on_colibri_baseline` |
| **Omarchy** | Stock Arch `linux` | No built-in 7-profile SCX orchestrator | Manual Arch Secure Boot; no upstream EAC v2 signed `systemd-boot` entry | Default `user.slice` | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **CachyOS** | First-party `linux-cachyos` + ISA repos replacing Arch userspace by default | Upstream `scx-scheds` / `scx-tools` + optional `ananicy-cpp` | Upstream publisher of `linux-cachyos-eac`, `cachyos-eac-signing-key`, `systemd-boot-cachyos-signed` | Standard `user.slice` | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Bazzite** | Immutable Fedora Atomic custom kernel per OCI rebase | `scx_lavd` / `scx-scheds` via `ujust` / Handheld Daemon | Fedora `shim-signed` + MOK enrollment; no CachyOS EAC v2 `systemd-boot` | Standard Fedora `user.slice` | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Universal Blue** | Immutable Fedora/UBlue OCI kernel per image tag | Fedora `tuned` defaults unless derived | Fedora shim + UBlue MOK workflow; no CachyOS EAC v2 `systemd-boot` | Podman/devcontainer focus; no Hornero agent/model/game slices | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Fedora** | Official Fedora kernel (EEVDF + mainline `sched_ext`) | `tuned` / `tuned-ppd`; SCX via packages/COPR | First-party shim + Red Hat UEFI CA | Standard `user.slice` + `systemd-oomd` | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Nobara** | Custom `kernel-nobara` primary kernel | Gaming/scheduler tweaks + optional SCX | Secure Boot disabled/unsupported by default due to unsigned custom kernel | Standard Fedora/KDE slices | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
<!-- markdownlint-enable MD013 -->

## Related

- [HorneroOS Performance Platform](performance-platform.md)
- [Power and performance](power-performance.md)
- [Competitive capability matrix](../development/competitive-capability-matrix.md)
