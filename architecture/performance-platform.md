# HorneroOS Performance Platform

The HorneroOS Performance Platform extends HorneroOS across kernel selection,
opt-in CachyOS integration, `sched-ext` (SCX) scheduling profiles, systemd
workstation resource slices, measured sysctl defaults, and read-only Secure
Boot / TPM 2.0 / Easy Anti-Cheat Linux v2 readiness—without maintaining a
Hornero kernel fork, replacing the Arch userspace by default, or auto-rebooting.

## Multi-provider kernel architecture

The canonical kernel inventory lives in
[`editions/catalogue.yaml`](https://github.com/HorneroOS/hornero/blob/main/editions/catalogue.yaml)
(`apiVersion: hornero.os/v1`). Both `horneroctl kernel` and the Calamares
installer consume that single source of truth:

- **Arch Official (`arch-official`, `repositoryLevel: 0`, default):**
  `linux` (default), `linux-lts`, `linux-zen`, and `linux-hardened`.
  Official Arch kernels remain first-class options on every edition.
- **CachyOS Upstream (`cachyos`, `repositoryLevel: 1`, opt-in):**
  `linux-cachyos`, `linux-cachyos-lts`, `linux-cachyos-bore`,
  `linux-cachyos-hardened`, and `linux-cachyos-eac` (the upstream-signed
  EAC Linux v2 variant).

Every kernel entry declares its matching `-headers` package, boot image,
maturity (`supported`, `preview`, or `experimental`), `schedExt` support,
`eacSigned` status, and NVIDIA module mapping (`nvidia-open`, `nvidia-open-dkms`,
or prebuilt `linux-cachyos*-nvidia-open`).

### Kernel Manager safety guards

```sh
horneroctl kernel list --json
horneroctl kernel status --json
horneroctl kernel recommend --mode gaming --json
horneroctl kernel plan install linux-cachyos-eac --json
horneroctl kernel install linux-lts --dry-run
horneroctl kernel switch linux-lts --next-boot --dry-run
horneroctl kernel remove linux-lts --dry-run
horneroctl kernel migrate --target linux-cachyos --dry-run
```

- **Full-sync transactions:** installs plan `pkexec pacman -Syu --needed`
  (never partial `-Sy <pkg>` upgrades) after checking NVIDIA kernel/userspace
  ABI coherence and EFI System Partition (ESP) free space.
- **Running and last-kernel protection:** `horneroctl kernel remove` refuses to
  remove the currently running kernel or the last remaining bootable kernel
  (`kernel.remove_unsafe`).
- **No silent reboot:** kernel installs and switches record reboot-required
  state and let the administrator reboot explicitly.

## Three-level CachyOS repository integration

HorneroOS integrates upstream CachyOS repositories across three strict opt-in
levels defined in `config/system/pacman/cachyos-policy.toml` and enforced by
`horneroctl repo`:

<!-- markdownlint-disable MD013 -->
| Level | Scope | Precedence | Replaces Arch userspace? |
| --- | --- | --- | --- |
| Level 1 (`level1`) | Allowlisted kernels, headers, matching NVIDIA/ZFS modules, keyring, mirrorlist, and EAC artifacts | Below `[core]`, `[extra]`, `[multilib]` | No |
| Level 2 (`level2`) | Extends Level 1 with allowlisted SCX tooling (`scx-scheds`, `scx-tools`, `cachyos-rate-mirrors`, conflict-checked `ananicy-cpp`) | Below `[core]`, `[extra]`, `[multilib]` | No |
| Level 3 (`level3`) | Explicit opt-in ISA-optimized userspace (`cachyos-v3`, `cachyos-v4`, `cachyos-znver4`) | Above `[core]`, `[extra]`, `[multilib]` | Yes (explicit opt-in only) |
<!-- markdownlint-enable MD013 -->

```sh
horneroctl repo status --json
horneroctl repo plan level1 --isa auto --json
horneroctl repo apply level1 --dry-run
horneroctl repo remove-provider cachyos --dry-run
```

Integrity and precedence rules:

- **Signature policy:** `SigLevel` must remain `Required DatabaseOptional` (or
  stricter). `TrustAll`, `Never`, and `Optional` fail closed.
- **Bootstrap trust anchor:** before enabling a CachyOS stanza on stock Arch,
  `cachyos-keyring` is verified against the pinned CachyOS signing key
  (`F3B607488DB35A47`, fingerprint
  `882DCFE48E2051D48E2562ABF3B607488DB35A47`).
- **Third-party overlap detection:** `horneroctl repo status` probes for
  overlapping repositories such as `[chaotic-aur]` so competing kernel or SCX
  packages cannot silently shadow Level 1/2 packages.
- **Level 3 gates:** Level 3 requires CPU ISA verification (`x86-64-v3`,
  `x86-64-v4`, or `znver4`), a pre-change backup/snapshot plan, `--yes`, and a
  full `pacman -Syu` sync.
- **Safe removal:** `horneroctl repo remove-provider cachyos` checks that an
  official Arch fallback kernel (`linux` or `linux-lts`) is active and bootable
  before removing the CachyOS repository drop-in.

## `sched-ext` (SCX) and the seven performance profiles

Performance profiles are declared in `config/system/scx/profiles.toml` and
managed by `horneroctl perf` and Control Center:

<!-- markdownlint-disable MD013 -->
| Profile ID | SCX scheduler | Power profile | Target slice | Experience mode | EAC kernel required? |
| --- | --- | --- | --- | --- | --- |
| `balanced` | Native EEVDF (or optional `scx_cosmos` `Auto`) | `balanced` | `user.slice` | `everyday` | No |
| `performance` | `scx_bpfland` (`LowLatency`) | `performance` | `user.slice` | `signal` | No |
| `development` | `scx_rusty` (`Auto`) | `balanced` | `app-agents.slice` | `focus` | No |
| `studio` | `scx_lavd` (`LowLatency`) | `performance` | `app-studio.slice` | `studio` | No |
| `gaming` | `scx_lavd` (`Gaming`) | `performance` | `app-games.slice` | `gaming` | No |
| `competitive-gaming` | `scx_flash` (`Gaming`) | `performance` | `app-games.slice` | `gaming` | Yes (`linux-cachyos-eac`) |
| `battery` | `scx_cosmos` (`PowerSave`) | `power-saver` | `user.slice` | `everyday` | No |
<!-- markdownlint-enable MD013 -->

### Runtime changes vs reboot boundaries

- **Runtime (no reboot):** switching SCX schedulers via `scx_loader.service`,
  updating `powerprofilesctl`, applying PipeWire studio quantum, and toggling
  Hyprland GameMode take effect immediately when `/sys/kernel/sched_ext` is
  present.
- **Reboot required:** switching to a `sched-ext`-capable kernel (if absent)
  or booting into `linux-cachyos-eac` requires an explicit reboot.
- **Single-scheduler exclusivity:** preflight checks refuse conflicting
  scheduler/tuning daemons (`auto-cpufreq.service`, `tuned.service`,
  `ananicy-cpp.service`, or concurrent `scx.service` and `scx_loader.service`).

### Disable and native EEVDF fallback

Every SCX profile can be reverted to the native Linux EEVDF scheduler in one
command:

```sh
horneroctl perf scheduler disable --dry-run
horneroctl perf scheduler disable --yes
```

Or directly via systemd:

```sh
sudo systemctl disable --now scx_loader.service scx.service
```

## Workstation systemd resource slices

HorneroOS enables cgroup v2 accounting in
`/usr/lib/systemd/system/user-.slice.d/10-hornero-workstation.conf`
(`CPUAccounting=true`, `IOAccounting=true`, `MemoryAccounting=true`,
`TasksAccounting=true`) and ships four user-level isolation slices so heavy
workloads do not starve interactive compositors, audio pipelines, or games:

<!-- markdownlint-disable MD013 -->
| Slice | Workload | `CPUWeight` | `IOWeight` | `MemoryHigh` | `systemd-oomd` policy |
| --- | --- | --- | --- | --- | --- |
| `app-agents.slice` | Coding agent sandboxes, builds, containers | `50` | `50` | `60%` | `ManagedOOMSwap=kill`, `ManagedOOMMemoryPressure=kill` |
| `app-models.slice` | Local LLM inference (`ollama`, `llama-server`) | `20` | `20` | `50%` | `ManagedOOMSwap=kill`, `ManagedOOMMemoryPressure=kill` |
| `app-studio.slice` | DAWs, OBS, video/3D creative pipelines | `150` | `150` | `75%` | `ManagedOOMSwap=auto`, `ManagedOOMMemoryPressure=auto` |
| `app-games.slice` | Games, Wine/Proton, Gamescope | `200` | `200` | Unbounded | `ManagedOOMSwap=auto`, `ManagedOOMMemoryPressure=auto` |
<!-- markdownlint-enable MD013 -->

## Measured sysctl defaults and restore commands

`/usr/lib/sysctl.d/99-hornero-workstation.conf` contains nine audited sysctl
parameters. Every parameter records its rationale, tradeoff, and exact restore
command (mask globally with
`sudo touch /etc/sysctl.d/99-hornero-workstation.conf && sudo sysctl --system`):

<!-- markdownlint-disable MD013 -->
| Key | Value | Stock default | Rationale & tradeoff | Restore command |
| --- | --- | --- | --- | --- |
| `vm.swappiness` | `180` | `60` | Favors compressing cold anonymous pages into fast zram before dropping active page cache; higher zram CPU compression under memory pressure | `sudo sysctl -w vm.swappiness=60` |
| `vm.page-cluster` | `0` | `3` | Disables speculative 2^N swap readahead on zero-seek zram; suboptimal only on rotational HDD swap | `sudo sysctl -w vm.page-cluster=3` |
| `vm.watermark_boost_factor` | `0` | `15000` | Prevents premature `kswapd` thrashing on large allocations; slightly less aggressive hugepage compaction | `sudo sysctl -w vm.watermark_boost_factor=15000` |
| `vm.watermark_scale_factor` | `125` | `10` | Keeps ~1.25% reclaim headroom so allocation spikes rarely stall on direct reclaim | `sudo sysctl -w vm.watermark_scale_factor=10` |
| `vm.max_map_count` | `1048576` | `65530` | Prevents `ENOMEM` in Proton/Wine/EAC titles, large IDEs, and local LLMs | `sudo sysctl -w vm.max_map_count=65530` |
| `fs.inotify.max_user_watches` | `524288` | `65536` | Prevents `ENOSPC` across concurrent editors, QuickShell hot-reload, and agent worktrees | `sudo sysctl -w fs.inotify.max_user_watches=65536` |
| `fs.inotify.max_user_instances` | `1024` | `128` | Supports concurrent LSPs and file watchers without `EMFILE` | `sudo sysctl -w fs.inotify.max_user_instances=128` |
| `net.core.default_qdisc` | `fq` | `fq_codel` | Fair Queue pacing required by BBR; slightly higher per-packet pacing CPU cost at very high PPS | `sudo sysctl -w net.core.default_qdisc=fq_codel` |
| `net.ipv4.tcp_congestion_control` | `bbr` | `cubic` | Maintains throughput and low interactive/gaming RTT during concurrent downloads; slightly more aggressive probing on shallow-buffer Wi-Fi | `sudo sysctl -w net.ipv4.tcp_congestion_control=cubic` |
<!-- markdownlint-enable MD013 -->

## Related

- [Competitive and baseline benchmarks](competitive-benchmarks.md)
- [Kernel and fallback boot](../desktop/kernel-and-fallback.md)
- [Security, Secure Boot, TPM 2.0, and EAC Linux v2](../security/README.md)
- [Power and performance](power-performance.md)
- [Gaming applications](../applications/gaming.md)
