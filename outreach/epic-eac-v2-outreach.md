# Outreach Draft: Epic Games (`linux-gaming@epicgames.com`)

- **Status:** Draft — DO NOT SEND without human review (`GATE-OUTREACH`)
- **To:** `<mailto:linux-gaming@epicgames.com>`
- **Subject:** HorneroOS Gaming Edition — Upstream CachyOS EAC Linux v2
  Signature-Preservation & Non-Injection Integration Summary

---

Hello Epic Games Linux Gaming Team,

We are reaching out from the **HorneroOS** project
([HorneroOS on GitHub](https://github.com/HorneroOS)) to share a technical
summary of how **HorneroOS Gaming Edition** integrates **upstream CachyOS Easy
Anti-Cheat (EAC) Linux v2** artifacts and official Epic Games storefront
contracts, and to confirm whether any additional platform checks or
verification details are helpful from a downstream Arch-based workstation.

## 1. Upstream EAC Linux v2 package consumption (strict no-resign policy)

HorneroOS does **not** maintain a custom kernel fork, does **not** rebuild EAC
kernel binaries, and strictly preserves upstream signatures on every EAC
artifact:

- **Packages consumed directly from upstream CachyOS:**
  - `linux-cachyos-eac` (and `linux-cachyos-eac-headers`)
  - `cachyos-eac-signing-key`
  - `systemd-boot-cachyos-signed`
  - Matching upstream signed kernel modules (such as
    `linux-cachyos-eac-nvidia-open` / `linux-cachyos-eac-zfs`)
- **Strict no-resign / no-`sbctl`-DB rule (fail-closed):**
  - `horneroctl security eac-check` and `horneroctl gaming doctor` verify that
    `linux-cachyos-eac`, `systemd-boot-cachyos-signed`, and the isolated ESP
    path (`/boot/EFI/hornero-eac/systemd-bootx64.efi`) are **never**
    registered in `sbctl`'s auto-signing database
    (`/usr/share/secureboot/files.db`) and are never stripped or re-signed.
  - If any EAC artifact is found in `sbctl`'s auto-sign database or fails
    signature verification, HorneroOS fails closed (`unverified`) and instructs
    the user to remove the `sbctl` entry and reinstall the unmodified upstream
    signed packages.
- **Isolated UEFI boot path (no unsigned GRUB chainload):**
  - HorneroOS does **not** chainload `systemd-boot-cachyos-signed` from
    unsigned GRUB binaries.
  - `horneroctl boot eac-plan` prepares an isolated EFI System Partition path
    (`/boot/EFI/hornero-eac/systemd-bootx64.efi`) and dedicated UEFI NVRAM
    entry (`HorneroOS Competitive Gaming (EAC Linux v2)`) while keeping
    Microsoft UEFI CA, OEM/firmware keys, user keys, and dual-boot Windows Boot
    Manager entries untouched.

## 2. Epic Games Launcher & Fortnite catalog contract

In `HorneroOS/hornero` (`catalog/apps.v1.json`, validated by
`catalog/apps.schema.json`), `epic-games-launcher` and launcher-managed
`fortnite` follow a strict proprietary-consent and runtime-fidelity policy:

- Explicit proprietary consent (`is_open_source: false`,
  `requires_account: true`, `proprietary_consent.required: true` linking to
  Epic Games Terms of Service).
- Zero authentication bypass, zero credential scraping, and zero invented
  deep links.
- HorneroOS does **not** replace or override Epic's supported Proton runtime by
  default.
- Local readiness diagnostics (`horneroctl gaming doctor` and
  `horneroctl security status`) explicitly distinguish **local machine
  readiness** (UEFI, Secure Boot, TPM 2.0, `vm.max_map_count`, intact upstream
  signatures) from **upstream Epic Games / EAC server-side allowlisting**.

## 3. Non-injection HUD & read-only library policy

- **`hornero-gaming-hud`:** reports local session/system telemetry only
  (GameMode, Gamescope, MangoHud availability, UPower controllers, active
  `sched-ext`/SCX profile, kernel/EAC readiness summary). It performs **zero
  process or memory injection** into protected games, injects no overlays, and
  disables background polling when hidden or when Gaming mode is active.
- **`hornero-game-library`:** strictly read-only local manifest discovery
  across Steam, Heroic/Legendary, Lutris, and Epic Games Launcher `*.item`
  manifests; never reads, caches, or exposes auth tokens, cookies, or refresh
  credentials.

## 4. Current validation status (transparent boundary)

- CLI unit tests, repository allowlist checks, schema validation, and
  read-only host diagnostics are implemented in `HorneroOS/hornero`,
  `HorneroOS/config`, `HorneroOS/installer`, `HorneroOS/plugins`, and
  `HorneroOS/shell`.
- Physical hardware boot and live Epic/Fortnite account gameplay validation on
  our target test laptop (ASUS ROG Strix G16 G615LR with RTX 5070 Ti) are
  explicitly queued behind our hardware-validation checklist before we make any
  live compatibility claims.

We would welcome any feedback on our upstream signature-preservation checks,
UEFI boot isolation, or telemetry boundaries.

Best regards,
HorneroOS Maintainers
<https://github.com/HorneroOS>
