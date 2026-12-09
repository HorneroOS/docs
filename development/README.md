# Development and contribution

HorneroOS is developed across repositories. Start by identifying the layer
that owns the behavior, then read that repository's `AGENTS.md`, README, and
contributor instructions before editing.

## Choose a contributor path

- [Architecture](../architecture/README.md) — find the owner of a change.
- [Design language](design-language.md) — shared product identity, interface
  principles, and authoritative design sources across repositories.
- [RFC 0001 — Hornero Signal](rfc-0001-hornero-signal.md) — the first-party
  design system: tokens, type, glyphs, motion, anchored surfaces and Cockpit.
- [RFC 0002 — Hornero Chromatic](rfc-0002-hornero-chromatic.md) — the
  optional native dynamic colour engine: Signal palettes and variants from a
  wallpaper, an image or a chosen colour.
- [RFC 0003 — PluginKit contribution surfaces](rfc-0003-pluginkit-contribution-surfaces.md)
  — the extension platform: contribution-point matrix, per-instance
  configuration, typed settings schema v2, capability model, versioning.
- [Signal Visual Language](signal-visual-language.md) — bar anatomy, meters,
  framing, motion choreography, Cockpit Clear and per-preset art direction.
- [Hornero Motion System](motion-system.md) — consolidated motion tokens,
  profiles, wallpaper transitions, visualizers, `PluginKit` helpers, and
  pixel-art companions.
- [Visual quality audit](visual-quality-audit.md) — independent per-surface
  ratings, prioritised visual defects and the capture coverage gaps.
- [Testing](testing.md) — select focused checks and graphical acceptance.
- [Virtual workstations, display profiles, and screenshot factory](../contributing/virtual-workstations-and-screenshots.md)
  — QCOW2 VM builds, hypervisor compatibility, scenarios, and CI tiers.
- [YouTube and content production workflow](../studio/youtube-production-workflow.md)
  — Hornero Demo Studio, OBS/PipeWire capture, and Kdenlive export.
- [Quality assurance and release engineering](quality-and-releases.md) —
  evidence classes, graphical acceptance, signing and how releases are built.
- [Interaction contract for extension authors](interaction-contract.md) —
  popups, focus, Escape and motion rules extensions must follow.
- [PluginKit 4: the extension platform](pluginkit-platform.md) — author tour of
  the contribution surfaces, settings schema v2 and per-instance widgets.
- [Extensions authoring guide](extensions.md) — PluginKit 3 and manifest
  v3, the Signal Theme and glyphs, surfaces, desktop widgets, providers,
  settings, translations, trust model, the catalogue of 38, and a
  complete worked example extension.
- [Contributing](contributing.md) — branch, review, and cross-repository
  expectations.
- [Internationalization](i18n.md) — current language and string contract.
- [Historical dotfiles wiki disposition](dotfiles-wiki-disposition.md) — how
  earlier knowledge was evaluated before being reused.
- [Desktop experience reference study](experience-reference-study.md) — current
  product patterns from related projects and the decisions HorneroOS makes
  from them.
- [Competitive capability matrix](competitive-capability-matrix.md) —
  evidence-backed comparison against upstream desktop references.
- [Outreach drafts (unsent, review-ready)](../outreach/README.md) —
  review-ready technical drafts for Epic Games (`linux-gaming@epicgames.com`)
  and CachyOS maintainers (`GATE-OUTREACH`).
- [Hermes assistant architecture](hermes-assistant-architecture.md) — the
  design contract for the optional Hermes-backed Hornero Assistant.
- [Backlog audit 2026-10-19](backlog-audit-2026-10-19.md) — ecosystem
  audit findings, backlog reconciliation, and filed-issue index.

## Source-of-truth rule

Implement behavior in the repository that owns it. Keep this handbook
focused on user and contributor guidance; keep API details and code-level
contracts with their implementation. The website imports this repository at
a reviewed commit and owns navigation and presentation, not a parallel copy
of the documentation.

## Product truth

HorneroOS is used daily in production across physical workstations and
validated in UEFI and Legacy BIOS KVM. Even so, a working developer setup or
component package does not imply every sub-feature is certified. Check current
release and installation status before writing guides or claims. Label
planned features and package-specific constraints explicitly.

## Report a bug

Open a focused report in the repository that owns the failing behavior. Include
the component revision, expected and actual result, shortest reproduction,
and the first relevant sanitized error lines. Never attach private screenshots
or full personal logs.

- [Shell](https://github.com/HorneroOS/shell/issues) — desktop and Settings.
- [Config](https://github.com/HorneroOS/config/issues) — defaults and theme packs.
- [horneroctl](https://github.com/HorneroOS/hornero/issues) — CLI behavior.
- [Website](https://github.com/HorneroOS/website/issues) — public pages and
  docs presentation.
- [Installer](https://github.com/HorneroOS/installer/issues) — ISO boot,
  Calamares installation and first-boot reports.
