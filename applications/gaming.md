# Gaming applications

Verified application, source, license, and support matrix for HorneroOS
Gaming. This page is a reading view of the canonical Hornero catalogue
([`editions/catalogue.yaml`](https://github.com/HorneroOS/hornero/blob/main/editions/catalogue.yaml)
in HorneroOS/hornero); it is not a second catalogue. If this page and the
catalogue disagree, the catalogue wins and this page is stale.

**Last verified: 2026-11-03** against the
[Arch package index](https://archlinux.org/packages/). Package presence is
not Hornero support: Gaming is a **Supported** edition
(HorneroOS/hornero#328) that installs from the shared signed ISO
(validated on physical hardware and KVM); no individual third-party game or
launcher below is certified by Hornero across arbitrary hardware.

## Profiles

Gaming selections are composable profiles (specializations), not a fixed
bundle:

| Profile | Meaning | Status |
| --- | --- | --- |
| Desktop Gaming | Default desktop gaming profile | Supported |
| Handheld | Controller-first session | Planned — none qualified |
| Streaming | Capture/recording with OBS Studio | Supported |
| Multi-Launcher | Lutris, Bottles, and Wine runners | Planned |
| VR | SteamVR path | Experimental — reference-only |
| Advanced Compatibility | User-managed Proton/Wine opt-ins | Planned |

## Matrix

| Application | Packages | Source | License | Install | Status | Profiles |
| --- | --- | --- | --- | --- | --- | --- |
| Steam | steam | [arch-multilib](https://archlinux.org/packages/multilib/x86_64/steam/) | proprietary (Steam Subscriber Agreement) | pacman-repository-opt-in | Supported — opt-in only | Desktop Gaming, Handheld, VR |
| Lutris | lutris | [arch-extra](https://archlinux.org/packages/extra/x86_64/lutris/) | open-source (GPL-3.0-or-later) | pacman-repository | Planned | Multi-Launcher |
| Bottles | bottles | [AUR](https://aur.archlinux.org/packages/bottles) (manual) | open-source (GPL-3.0-or-later) | manual | Planned — manual only | Multi-Launcher |
| Wine | wine | [arch-multilib](https://archlinux.org/packages/multilib/x86_64/wine/) | open-source (LGPL-2.1-or-later) | pacman-repository | Planned | Multi-Launcher, Advanced Compatibility |
| vkBasalt | vkbasalt (+ lib32 via AUR) | [arch-extra](https://archlinux.org/packages/extra/x86_64/vkbasalt/) | open-source (MIT) | pacman-repository / manual | Planned | Advanced Compatibility |
| OBS Studio | obs-studio | [arch-extra](https://archlinux.org/packages/extra/x86_64/obs-studio/) | open-source (GPL-2.0-only) | pacman-repository | Planned | Streaming |
| Heroic Games Launcher | — | [upstream](https://heroicgameslauncher.com/) | open-source (GPL-3.0-or-later) | none | Reference-only | Multi-Launcher |
| Epic Games Launcher | — (`guided` setup) | [Epic Games](https://launcher.epicgames.com/) | proprietary (`LicenseRef-Epic-EULA`, account required) | guided proprietary opt-in | Supported — explicit consent | Desktop Gaming, Multi-Launcher |
| Fortnite | — (launcher-managed) | [Epic Games](https://www.fortnite.com/) | proprietary (`LicenseRef-Epic-EULA`, account required) | launcher-managed via Epic Games Launcher | Preview — EAC Linux v2 opt-in | Desktop Gaming |
| SteamVR | — | — | — | none | Reference-only, experimental | VR |

AUR entries stay manual and optional: no HorneroOS consumer ever executes
AUR build recipes. Windows games and community compatibility binaries are
never run as root.

## Platform baseline

Every Gaming selection builds on the hardware-neutral platform from the
catalogue: Mesa/Vulkan (64-bit and 32-bit), `steam-devices`, Feral
GameMode, Gamescope, MangoHud, Vulkan tools, PipeWire/WirePlumber, and
the desktop portal. Vendor GPU drivers are a hardware decision made by
the installer and first-boot diagnostics — never derived from a PCI ID
by this catalogue, and never promised here.

## Diagnostics

After a Gaming candidate is installed, readiness is self-reported by:

```sh
horneroctl gaming doctor
horneroctl gaming doctor --json
```

Doctor reports local capability and registration (`vulkan-icd`, 32-bit loader,
Steam, GameMode, Gamescope, MangoHud, `ntsync`, `vm.max_map_count`,
`nvidia_drm.modeset` / `fbdev`, `scx-scheduler`, `secure-boot`, `tpm2`,
`luks-pcr7-recovery`, `eac-kernel-signature`, audio/portal, controllers,
recovery readiness). It explicitly distinguishes **local system readiness**
from **upstream Epic Games / Easy Anti-Cheat server-side acceptance**, and
never claims game compatibility, hardware qualification, or measured frame
rates.

## Official Gaming plugins (`hornero-game-library` & `hornero-gaming-hud`)

- **`hornero-game-library`:** read-only local manifest discovery across Steam,
  Heroic/Legendary, Lutris, and Epic Games Launcher (`*.item` manifests). Never
  reads, caches, or exposes auth tokens, cookies, or credentials, and never
  performs background polling.
- **`hornero-gaming-hud`:** displays genuine local telemetry (GameMode,
  Gamescope, MangoHud, UPower controllers, active SCX/power profile, and
  kernel/EAC readiness). Performs **zero** process or overlay injection into
  protected games and disables polling while hidden or while Gaming mode is
  active.

![Settings, Gaming page with the Gaming doctor results. A notice
states Gaming readiness status and installs nothing until you
confirm; below it, nineteen of twenty readiness checks pass, each with
a short plain-language detail.](https://www.horneroos.com/captures/cap-cc-14.png)

*The same readiness checks in Settings → Gaming. Gaming is a Supported
edition: this reports readiness only and installs nothing.
Running-desktop capture from the maintainer's machine,
19 November 2026.*

## Honest limits

- **Proprietary launchers & EAC Linux v2:** `epic-games-launcher` and
  launcher-managed `fortnite` in `catalog/apps.v1.json` require explicit
  proprietary consent (`--accept-proprietary`), an Epic Games account, and
  intact upstream `linux-cachyos-eac` + `systemd-boot-cachyos-signed`
  signatures (no `sbctl` re-signing). Local readiness never guarantees
  upstream Epic/EAC server-side allowlisting.
- HorneroOS never bypasses Epic authentication, invents unverified deep links,
  or forces replacement of Epic's or Steam's supported Proton runtime.
- Opt-in SCX performance profiles (`gaming`, `competitive-gaming`) are managed
  explicitly via `horneroctl perf set`; native EEVDF remains the baseline
  default.
- VRR and HDR are experimental and only meaningful on qualified
  displays; handheld devices need per-device qualification (Steam Deck
  is the reference target; ROG Ally, Legion Go, and others are not
  assumed compatible).
- Graphics recovery uses the existing HorneroOS update/snapshot path
  and a known-good kernel; there is no Gaming-only snapshot framework.
