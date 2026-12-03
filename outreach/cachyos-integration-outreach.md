# Outreach Draft: CachyOS Maintainers

- **Status:** Draft — DO NOT SEND without human review (`GATE-OUTREACH`)
- **To:** CachyOS Maintainers (`https://github.com/CachyOS` / CachyOS channels)
- **Subject:** HorneroOS Attribution & Non-Replacing 3-Level CachyOS Repository
  and EAC Linux v2 Integration

---

Hello CachyOS Team,

We are reaching out from **HorneroOS** (<https://github.com/HorneroOS>) to
share how we integrate and attribute CachyOS's upstream work across HorneroOS,
and to verify that our repository policy, keyring verification, and EAC Linux v2
consumption match your guidelines.

## 1. Attribution and upstream-first posture

HorneroOS is an Arch-based, Wayland-first workstation distribution. Rather than
forking CachyOS kernels or duplicating kernel maintenance, HorneroOS keeps
official Arch Linux kernels (`linux`, `linux-lts`, `linux-zen`,
`linux-hardened`) as first-class defaults and offers upstream CachyOS kernels
and `sched-ext` tooling strictly through opt-in consumption with full credit to
CachyOS (`cachyos.org`, `CachyOS/linux-cachyos`, `CachyOS/CachyOS-Settings`,
and the CachyOS Wiki).

## 2. Three-level non-replacing repository policy

We implemented a strict three-level integration policy in
`HorneroOS/config` (`system/pacman/cachyos-policy.toml`) and
`HorneroOS/hornero` (`horneroctl repo` / `horneroctl kernel`):

1. **Level 1 — Kernel Integration (Priority, Opt-In):**
   - Places `[cachyos]` **below** `[core]`, `[extra]`, and `[multilib]` in
     `/etc/pacman.conf` so official Arch userspace packages are never replaced.
   - Allowlisted strictly to upstream kernels, headers, matching prebuilt
     modules (`*-nvidia-open`, `*-zfs`), `cachyos-keyring`,
     `cachyos-mirrorlist`, `cachyos-eac-signing-key`, and
     `systemd-boot-cachyos-signed`.
2. **Level 2 — Performance Integration (Opt-In):**
   - Extends Level 1 (still below Arch official repos) with allowlisted
     `sched-ext` / scheduler packages (`scx-scheds`, `scx-tools`,
     `cachyos-rate-mirrors`, and conflict-checked `ananicy-cpp`), enforcing
     single-scheduler exclusivity so conflicting daemons never run together.
3. **Level 3 — Experimental Optimized Userspace (Explicit Opt-In Only):**
   - Never enabled by default; gated behind CPU ISA probing (`x86-64-v3`,
     `x86-64-v4`, `znver4`), explicit confirmation (`--yes`), a pre-change
     snapshot/backup plan, and full `pacman -Syu` sync (never partial upgrades).

Across all levels:

- `SigLevel = Required DatabaseOptional` (or stricter) is mandatory; `TrustAll`
  and `Never` fail closed.
- Bootstrapping `cachyos-keyring` checks the pinned CachyOS signing key
  (`F3B607488DB35A47`, fingerprint
  `882DCFE48E2051D48E2562ABF3B607488DB35A47`).
- Existing third-party repositories (such as `[chaotic-aur]`) trigger explicit
  overlap and precedence checks.

## 3. Strict no-resign consumption of CachyOS EAC Linux v2

For users opting into Easy Anti-Cheat Linux v2 via `linux-cachyos-eac`:

- HorneroOS consumes `linux-cachyos-eac`, `cachyos-eac-signing-key`, and
  `systemd-boot-cachyos-signed` verbatim without re-signing or stripping PE or
  module signatures.
- Our diagnostic checks (`horneroctl security eac-check`) fail closed if any
  EAC artifact is found inside `sbctl`'s auto-signing database
  (`/usr/share/secureboot/files.db`).
- `systemd-boot-cachyos-signed` is installed into an isolated ESP path
  (`/boot/EFI/hornero-eac/systemd-bootx64.efi`) with its own UEFI NVRAM entry
  rather than chainloading from unsigned GRUB or overwriting existing boot
  entries.

## 4. Feedback & next steps

We have completed the declarative catalogue, repository policy, `horneroctl`
CLI contracts, Calamares installer wiring, and static/unit verification, and
we are preparing physical hardware testing (including ASUS ROG Strix G16
G615LR). Please let us know if you have any preferences regarding mirrorlist
usage, keyring bootstrap instructions, or attribution wording in our docs.

Thank you for your engineering work across `linux-cachyos`, `scx`, and EAC
Linux v2.

Best regards,
HorneroOS Maintainers
<https://github.com/HorneroOS>
