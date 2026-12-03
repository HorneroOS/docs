# Architecture

Hornero is a set of collaborating repositories with explicit ownership. The
repositories compose into the published, signed `v0.2.0` release (Desktop,
Studio and Gaming offline-capable ISO plus Desktop QCOW2); no single repository
on its own is the installable operating system. The
[release ledger](https://github.com/HorneroOS/hornero/releases) records which
component revisions were composed together.

## Where a change belongs

| Repository | Owns |
| --- | --- |
| [hornero](https://github.com/HorneroOS/hornero) | V-based system CLI, capability entry points, and release composition |
| [config](https://github.com/HorneroOS/config) | Factory defaults, package metadata, theme packs, and generated catalogues |
| [shell](https://github.com/HorneroOS/shell) | Quickshell UI and live session services: bars, launcher, Dashboard, Settings, notifications, lock, and appearance |
| [greeter](https://github.com/HorneroOS/greeter) | SDDM theme, Qt/QML assets, and package validation |
| [qa](https://github.com/HorneroOS/qa) | Isolated graphical acceptance runs and evidence |
| [playground](https://github.com/HorneroOS/playground) | Ephemeral KVM browser demos, local VM launchers, cloud IaC, and presenter overlay |
| [docs](https://github.com/HorneroOS/docs) | This user and contributor handbook |
| [website](https://github.com/HorneroOS/website) | Public product presentation and the rendered view of this handbook |

## Guides

- [Design language](../development/design-language.md) — shared product identity,
  interface principles, and the repository map for design decisions.
- [Editions and package composition](editions.md) — the shared catalogue,
  composition model, and honest maturity boundary.
- [ADR: Hornero Apps architecture](adr-hornero-apps.md) — software store
  architecture, rejected options, and provenance taxonomy.
- [ADR: Hornero Welcome architecture](adr-hornero-welcome.md) — Signal Flight
  creative direction, motion tokens, live preview transactions, and v2 state.
- [ADR: Hornero Motion System architecture](adr-hornero-motion-system.md) —
  consolidated motion language, global profiles, `#version 440` shaders, and
  zero-idle-cost lifecycle rules.
- [Hornero Apps threat model](hornero-apps-threat-model.md) — STRIDE and
  supply-chain policy for Hornero Apps.
- [ADR: Hornero Playground architecture](adr-hornero-playground.md) — dedicated
  `HorneroOS/playground` boundaries, virtualization matrix, and streaming
  economics.
- [Hornero Playground threat model](hornero-playground-threat-model.md) —
  multi-tenant ephemeral KVM STRIDE analysis and incident runbook.
- [Cloud provider decision kit](../infrastructure/cloud-provider-decision-kit.md)
  — verified provider matrix, Argentina latency, and budget scenarios.
- [Playground deployment runbook](../infrastructure/playground-deployment-runbook.md)
  — 19-step final deployment sequence and emergency kill-switch.
- [Appearance system](appearance-system.md) — theme, wallpaper, palette, and
  toolkit responsibilities.
- [Experience modes](experience-modes.md) — how modes compose with
  edition, layout and theme, and how the Signal deck is built.
- [Updates and delivery](updates-delivery.md) — how source, packages, and
  tested compositions relate.
- [Power and performance](power-performance.md) — measurement and current
  reference data.
- [HorneroOS Performance Platform](performance-platform.md) — multi-provider
  kernel architecture, 3-level CachyOS integration, `sched-ext`/SCX profiles,
  systemd slices, and audited sysctls.
- [Competitive and baseline benchmarks](competitive-benchmarks.md) — `colibri`
  bare-metal baseline and honest 7-distro comparison matrix.

Detailed contracts stay close to their implementation: see the Shell
[architecture](https://github.com/HorneroOS/shell/blob/main/docs/ARCHITECTURE.md),
[layout](https://github.com/HorneroOS/shell/blob/main/docs/LAYOUTS.md), and
[focus](https://github.com/HorneroOS/shell/blob/main/docs/FOCUS.md) documents.
