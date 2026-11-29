# HorneroOS for Organizations

Adopt **shared upstream HorneroOS** across your organization without building
or maintaining a private Linux fork. Whether you run a software engineering
team, an AI-native group, a creative or audiovisual studio, a music production
room, a data and research lab, or general corporate workstations, you can
standardize trust policies, role-based applications, baseline power/extension
settings, and internal shell extensions through a lightweight Git overlay
([`HorneroOS/org-template`](https://github.com/HorneroOS/org-template)) while
letting every person choose their own compositor, theme, bar layout, and
personal apps.

See also the [HorneroOS for Organizations overview](https://www.horneroos.com/en/organizations/)
on the website, or read this guide in [Spanish (Español rioplatense)](../es/organizations/README.md).

> **Honest status today:** HorneroOS is used daily in production across
> multiple physical workstations and validated in UEFI KVM (live + unencrypted
> install) and Legacy BIOS live boot. **`v0.2.0`** (`x86_64`) ships **Desktop**,
> **Studio**, and **Gaming** as **Supported** editions, with **Hyprland**
> (default) and **Niri** as **Supported** Wayland compositors. **Server**,
> **Agents**, **Labwc**, and full OS root rollback remain **Planned**
> ([Updates and recovery](../desktop/updates-and-rollback.md)).

---

## Shared upstream vs. a private OS fork

HorneroOS is open source (MIT and package-specific upstream licenses), so
forking it is always permitted under its licenses. For almost every
organization, however, maintaining a private OS fork creates heavy operational
drag without improving security or developer experience.

- **Maintenance burden:** A private OS fork requires rebuilding ISOs, rebasing
  packages, and debugging custom patches. An organization overlay uses plain
  JSON manifests, a baseline profile, and an idempotent onboarding script.
- **Security and updates:** Custom OS forks delay upstream fixes behind
  internal merges and rebuilds. Shared upstream HorneroOS delivers Arch and
  Hornero updates directly.
- **Employee freedom:** Custom images often lock everyone into one rigid
  desktop setup. With an overlay, each person chooses **Hyprland** or
  **Niri**, any Signal theme, any shell layout preset, and personal apps.
- **Onboarding and drift:** Re-imaging machines or running heavy imperative
  scripts is replaced by repeatable `horneroctl` commands and `--dry-run`
  drift previews.
- **Upstream collaboration:** Internal forks let fixes diverge quietly. An
  overlay lets catalog additions, hardware reports, and extensions flow cleanly
  upstream.

With [`HorneroOS/org-template`](https://github.com/HorneroOS/org-template),
your organization owns only its **policy**, **role-based manifests**,
**baseline workspace profile**, **optional internal PluginKit extensions**, and
**onboarding script**—never a custom kernel or forked desktop distribution.

---

## Teams beyond software engineering

HorneroOS editions and declarative `horneroctl` tooling map cleanly across
technical, creative, scientific, and general-purpose teams:

### Software engineering

- **Edition & compositor:** HorneroOS **Desktop** with **Hyprland** (default)
  or **Niri** scrolling workspaces.
- **Typical stack:** Editors and IDEs (`zed`, `vscodium`, `neovim`),
  containers (`podman-desktop`), terminal tooling, and read-only GitHub pulse
  (`horneroctl github status`).
- **Workspace hygiene:** Non-destructive user seeding via
  `/usr/share/hornero/seed-user.sh` and Hyprland `load_user` override hooks
  (`*-user.lua`) let engineers customize keybindings and monitor layouts without
  losing factory module updates.

### AI-native organizations

- **Sandboxed local AI coding CLIs:** `horneroctl agent` registers local AI
  coding tools (`javi-hermes`, `codex`, `claude-code`, `muse`, `cursor`,
  `opencode`, `veasel`). Executing via `horneroctl agent run <id> --sandbox`
  confines the CLI inside a `bubblewrap` workspace cage with an isolated
  `tmpfs` `$HOME`, masked credentials/browser profiles, optional `--no-net`,
  and explicit `--allow-git-auth` opt-in
  ([AI agent confinement](../security/README.md#ai-agent-confinement-bubblewrap)).
- **Optional local assistant & orchestration:** The optional Hermes assistant
  (`horneroctl assistant`, disabled by default) talks only to the local
  gateway with ABAC policy controls, and teams can layer
  [Agent Toolkit](https://github.com/ulises-jeremias/agent-toolkit) workflows
  or local model runners (`ollama`, `jan`) via manifests.
- **Policy guardrail:** `horneroctl store policy` prevents AI assistants from
  proposing disallowed package sources such as unverified community repos.

### Creative studios & agencies

- **Edition:** HorneroOS **Studio** (**Supported** edition) ships curated
  creative specializations without forcing unrelated gaming or office bloat
  ([Studio applications](../applications/studio.md)).
- **Pipeline tools:** Blender, Kdenlive, OBS Studio, FFmpeg/MLT, and typed,
  allow-listed background renders through `horneroctl studio jobs`
  (`blender-render`, `ffmpeg-export`, `kdenlive-render`, `melt-render`), which
  never overwrite existing outputs or modify source files.
- **Optional AI-assisted editing:** Teams using Kdenlive or Blender workflows
  can opt into
  [Agent Toolkit Creative Studio](https://github.com/ulises-jeremias/agent-toolkit/blob/main/docs/creative-studio/README.md)
  MCP integrations on copies of project directories
  ([Studio AI-assisted production](../applications/studio-ai-creative.md)).

### Designers, artists & audiovisual teams

- **Core tools:** Krita, GIMP, Inkscape, darktable, RawTherapee, and Scribus
  from official Arch repositories via declarative manifests.
- **Visual & color discipline:** The [Hornero Signal](../desktop/hornero-signal.md)
  system provides 24 contrast-checked palettes (including Signal High
  Contrast, Signal Day, and Signal Night) plus [Hornero Chromatic](../desktop/chromatic.md)
  with transactional rollback, while allowing each designer to choose tiling or
  scrolling window behavior.

### Music & audio production

- **Low-latency PipeWire without a custom RT kernel:** `horneroctl studio audio`
  applies and reverts user-space PipeWire/JACK quantum and clock drop-ins with
  zero root hacks ([Studio low-latency audio](../applications/studio-low-latency.md)).
- **Reversible routing kits:** `horneroctl studio routing` enables one-click
  virtual audio kits (`live-call`, `browser-backing`, `reaper-low-latency`) and
  per-stream routing alongside `qpwgraph`.
- **DAWs & plugins:** Ardour, Carla, Guitarix, Audacity, and MuseScore Studio
  from Arch `extra`; proprietary **REAPER** (`LicenseRef-EULA`) and Windows VST
  bridging (`yabridge`) remain explicit opt-in selections when licensed by the
  studio.
- **Instant profile switching:** Capture a music rig in `horneroctl profile`
  (Experience, Audio & Routing, Power, Extensions, Companion Apps) and switch
  back to everyday mode with a 15-second safety bar
  ([Profiles & Snapshots](../desktop/profiles-snapshots.md)).

### Data science & research

- **Reproducible toolsets:** Declarative manifests for JupyterLab, R, GNU
  Octave, QGIS, Zotero, Calibre, Kiwix, and local Ollama/Jan runtimes.
- **Trust & provenance:** Lock `horneroctl store policy` to official Arch and
  verified Flathub sources so research workstations stay auditable without
  manual `PKGBUILD` guesswork.

### General-purpose corporate workstations

- **Edition:** HorneroOS **Desktop** with the **Cockpit** default layout or
  **Classic Top / Classic Bottom / Dock Bottom** presets for familiar desktop
  ergonomics.
- **Everyday stack & isolated Web Apps:** Browser, LibreOffice/office tools,
  email, password manager, VPN, and isolated internal SaaS/intranet shortcuts
  via `horneroctl store webapp add` (separate browser `--user-data-dir` per
  app so cookies and sessions stay isolated).
- **Config backup discipline:** `horneroctl backup create` and
  `horneroctl config snapshot create` protect Hornero settings cleanly.

---

## Standardization without uniformity

Most fleet tools force a false choice between total anarchy and a locked-down
desktop. HorneroOS separates **organizational invariants** from **personal
ergonomics**:

- **What the organization standardizes:**
  - Package source trust boundaries (`horneroctl store policy`)
  - Baseline and role-specific software (`horneroctl store manifest apply`)
  - Baseline power/idle and vetted extension state
    (`horneroctl profile apply --domains power,extensions`)
  - Optional internal links or status widgets (`extensions/org-links` via PluginKit)
- **What each employee chooses freely:**
  - **Compositor:** **Hyprland** (default) or **Niri** scrolling compositor
    ([Wayland compositors](../desktop/compositors.md))
  - **Theme:** Any of the 24 **Hornero Signal** themes or **Hornero Chromatic**
    palettes ([Appearance](../desktop/appearance.md))
  - **Bar layout:** Any of the 16 **Hornero Shell** presets such as Cockpit,
    Hornero Left, Hornero Right, Horizon, or Minimal Top
    ([Bar layouts](../desktop/layouts.md))
  - **Personal apps:** Any personal application permitted under the
    organization's active `store policy`

Because `horneroctl profile apply <id> --domains power,extensions` explicitly
skips the `experience` domain (`mode`, `theme`, `layout_preset`), re-running
onboarding never resets someone's theme, wallpaper, or layout.

---

## Technical adoption architecture

Every pattern below uses capabilities that ship in `HorneroOS/hornero`,
`HorneroOS/shell`, `HorneroOS/config`, and
[`HorneroOS/org-template`](https://github.com/HorneroOS/org-template) today.

### 1. Hornero Apps & declarative manifests (`horneroctl store manifest`)

[Hornero Apps](../desktop/hornero-apps.md) unifies Arch native repositories,
Flathub, AppImages, official vendor channels, and isolated Web Apps behind a
signed declarative catalog (`catalog/apps.v1.json`) with an 8-tier provenance
model (`arch_official`, `hornero_official`, `vendor_official_repo`,
`vendor_official_binary`, `flathub_verified`, `flathub_community`,
`community_package`, `official_web_app`).

Export a reference workstation or apply version-controlled team manifests
idempotently:

```sh
# Export store-managed apps and policy from a reference host
horneroctl store manifest export ./team-workstation.json --yes

# Preview what a manifest would install without changing anything
horneroctl store manifest apply ./manifests/engineering-ai.json --dry-run

# Import and apply a role manifest with explicit confirmation
horneroctl store manifest import ./manifests/engineering-ai.json --yes
horneroctl store manifest apply ./manifests/engineering-ai.json --yes
```

Every store mutation (`install`, `remove`, `update`, `policy`, `manifest`,
`sources`) writes a structured JSON entry to the user audit log at
`~/.local/state/hornero/store/audit.jsonl`.

### 2. Software source policies (`horneroctl store policy`)

Define which provenance tiers and package formats are allowed before any
installation runs:

```sh
# Inspect active policy
horneroctl store policy show --json

# Restrict to Official and Verified Flathub entries
horneroctl store policy set --verified-only true --yes

# Restrict to OSI/FSF-approved open-source licenses
horneroctl store policy set --open-source-only true --yes

# Allow explicit sources only (blocks AUR and unverified Flathub)
horneroctl store policy set \
  --allowed-sources arch_official,hornero_official,flathub_verified --yes
```

Policy enforcement runs inside `horneroctl store` prior to execution and also
blocks Hornero AI assistants from suggesting disallowed sources.

### 3. Workstation profiles (`horneroctl profile`)

[Profiles & Snapshots](../desktop/profiles-snapshots.md) package 5 composable
user-space domains (`experience`, `audio`, `power`, `extensions`,
`companion_apps`) with an immutable `baseline` snapshot, automatic `previous`
backup, and a 15-second confirmation bar in Quickshell:

```sh
# Import a portable organization baseline profile
horneroctl profile import ./profiles/org-base.json --id org-base --yes

# Apply only power and extensions while preserving personal theme/layout
horneroctl profile apply org-base --domains power,extensions --yes

# Inspect drift or revert if needed
horneroctl profile diff org-base --json
horneroctl profile revert --to previous --yes
```

### 4. Non-destructive seeding, themes, and layouts

When provisioning an existing Arch Linux system or refreshing factory defaults
for an existing user account, `/usr/share/hornero/seed-user.sh` (also exposed
via `horneroctl config materialize --dest "$HOME"`) copies **missing files
only** and never overwrites personal configurations:

```sh
/usr/share/hornero/seed-user.sh --dest "$HOME" --dry-run
/usr/share/hornero/seed-user.sh --dest "$HOME"
horneroctl config refresh-hypr --dry-run
```

Employees can switch themes and bar layouts independently at any time:

```sh
horneroctl appearance theme list
horneroctl appearance theme apply patagonia --yes
horneroctl shell preset list
horneroctl shell preset apply hornero-left --yes
```

### 5. Organization Hornero Shell extensions (PluginKit)

Organizations can ship lightweight internal widgets—such as an intranet links
bar item and dashboard card (`extensions/org-links/` in `HorneroOS/org-template`)—without
forking `HorneroOS/shell`:

```sh
horneroctl plugin validate ./extensions/org-links
horneroctl plugin install-local ./extensions/org-links --dry-run
horneroctl plugin trust org-links --yes
horneroctl plugin enable org-links --yes
horneroctl plugin action list
```

> **Extension trust boundary:** Hornero Shell QML extensions run **in-process
> inside Quickshell with the logged-in user's permissions** and are not OS
> sandboxed. Newly installed plugins start disabled, non-official plugins
> require explicit `trust` on their payload hash before enabling, and any typed
> broker actions in `horneroctl plugin action` are governed by ABAC policy and
> audit-logged. Review extension QML in code review before trusting it across
> a team ([Extensions authoring guide](../development/extensions.md),
> [PluginKit platform](../development/pluginkit-platform.md)).

### 6. Studio workflows, Agent Toolkit, and AI coding harnesses

- **Studio diagnostics & audio/render tooling:**

```sh
horneroctl studio doctor
horneroctl studio audio status
horneroctl studio routing enable live-call --yes
horneroctl studio jobs list
```

- **Sandboxed AI coding agents & optional assistant:**

```sh
horneroctl agent list
horneroctl agent doctor
horneroctl agent run codex --sandbox --dry-run
horneroctl assistant status
horneroctl assistant policy
```

For multi-repository orchestration and Creative Studio MCP integrations, teams
can layer [Agent Toolkit](https://github.com/ulises-jeremias/agent-toolkit) on
top without bundling an agent runtime inside the base OS image.

### 7. Updates, recovery posture, and honest limits

Be explicit about operational boundaries when planning an organizational
rollout:

- **No OS system rollback today:** HorneroOS currently reports its snapshot
  backend as `none`. `horneroctl package check` is read-only and
  `horneroctl package upgrade --yes` executes a full `pkexec pacman -Syu`
  system upgrade **without** creating an automatic OS restore point
  ([Updates and recovery: no system rollback yet](../desktop/updates-and-rollback.md)).
- **Verify recovery readiness explicitly:** Run `horneroctl recovery doctor`
  to inspect local readiness plumbing; do not treat Btrfs layout or `snapper`
  presence as a supported HorneroOS restore feature.
- **What *is* reversible today:** User-space Hornero configurations
  (`horneroctl config snapshot create --yes`, `horneroctl backup create --yes`),
  workstation profiles (`horneroctl profile revert`), Chromatic theme applies
  (`horneroctl appearance chromatic rollback --yes`), and Flatpak/WebApp
  removals.
- **Recommended org update practice:** Take a config snapshot first, test full
  Arch/Hornero upgrades on 1–2 pilot machines before team-wide upgrades, and
  keep LUKS/Secure Boot verification in your pilot checklist (on `v0.2.0`,
  UEFI unencrypted Calamares installs and the Desktop QCOW2 are validated,
  while LUKS full-disk encryption and Legacy BIOS Calamares installs remain
  unvalidated/advanced paths; `Server`, `Agents`, and `Labwc` remain
  **Planned**). See [Security and privacy](../security/README.md) and
  [Editions](../architecture/editions.md).

---

## Step-by-step rollout playbook

1. **Evaluate safely without wiping hardware:**
   - Download the signed `v0.2.0` **Preinstalled Desktop QCOW2** or **Live &
     Installable ISO**, verify both `.sig` and `.sha256` against the HorneroOS
     releases GPG key (`FCFBEE43925AB5429362278AE59EAB44AA2498DC`), and test
     locally in KVM or on spare hardware ([Getting started](../getting-started/README.md),
     [Try without installing](../getting-started/try-horneroos.md)).
   - Never enter corporate secrets or production credentials into a public
     ephemeral Browser Playground session.
2. **Create your organization overlay from `HorneroOS/org-template`:**
   - Use [`HorneroOS/org-template`](https://github.com/HorneroOS/org-template)
     to create an internal repository (for example, `your-org/hornero-overlay`).
   - Customize `policy/hornero-apps-policy.json`, role manifests under
     `manifests/`, `profiles/org-base.json`, and `extensions/org-links/`.
3. **Pilot with 2–3 workstations:**
   - Run `horneroctl system info --json` and `horneroctl hardware rollcall --markdown`
     to record baseline hardware and edition status.
   - Preview onboarding safely before mutating state:

     ```sh
     ./scripts/onboard.sh --team engineering --dry-run
     ```

   - Inspect `horneroctl doctor`, `horneroctl store doctor`, and
     `horneroctl store policy show --json`.
4. **Roll out team profiles:**
   - Run `./scripts/onboard.sh --team <base|engineering|studio|research> --yes`
     on new workstations (or pass `--with-agent-toolkit` for AI-native
     engineering teams).
   - Invite employees to customize their compositor (`Hyprland` or `Niri`),
     Hornero Signal theme, and shell layout preset immediately after onboarding.
   - Establish a lightweight upgrade cadence (pilot `horneroctl package check`
     and `horneroctl package upgrade` on test hosts after taking
     `horneroctl config snapshot create --yes`).
5. **Contribute & collaborate upstream:**
   - Keep your internal repository small. Send verified application catalog
     additions to Hornero Apps, submit redacted hardware compatibility
     reports, and contribute reusable PluginKit extensions or docs fixes
     upstream so your team never gets stuck maintaining a private fork.

---

## Direct maintainer collaboration & voluntary GitHub Sponsors

HorneroOS is open source and free to adopt. **Sponsorship is completely
voluntary and is never required to use, deploy, customize, or fork HorneroOS.**

Organizations that rely on HorneroOS and want to sustain upstream development
or collaborate directly with the maintainers can support the project via
[GitHub Sponsors (`https://github.com/sponsors/ulises-jeremias`)](https://github.com/sponsors/ulises-jeremias).

Subject to maintainer availability and a mutually agreed scope, direct
collaboration with HorneroOS maintainers can help organizations with:

- **Adoption guidance & rollout planning:** Evaluating fit across engineering,
  AI-native, studio, research, or general desktop fleets without building a
  private fork.
- **Organization setup repositories:** Structuring and reviewing your overlay
  repository based on `HorneroOS/org-template`.
- **Custom profiles, app collections & extensions:** Designing verified
  `ApplicationManifest` bundles, `SoftwarePolicy` baselines, portable
  workstation profiles, and internal PluginKit extensions.
- **Internal tool, AI & Studio integrations:** Integrating internal portals as
  isolated Web Apps, configuring sandboxed AI coding harnesses (`horneroctl agent`
  and [Agent Toolkit](https://github.com/ulises-jeremias/agent-toolkit)), or
  tuning Creative Studio audio/render workflows.
- **Troubleshooting & diagnostics:** Reviewing redacted `horneroctl doctor` and
  `horneroctl hardware rollcall` findings across specific hardware or workflows.
- **Upstream prioritization:** Aligning shared upstream improvements and
  catalog additions that benefit both your organization and the wider
  HorneroOS community.

No commercial SLA, guaranteed response time, certification, or paid support tier
is implied or offered here—any direct engagement is coordinated transparently
around availability and agreed scope.

---

## Related guides

- [HorneroOS Organization Overlay Template (`HorneroOS/org-template`)](https://github.com/HorneroOS/org-template)
- [Hornero Apps](../desktop/hornero-apps.md)
- [`horneroctl` CLI overview](../desktop/horneroctl.md)
- [Profiles & Snapshots](../desktop/profiles-snapshots.md)
- [Wayland compositors](../desktop/compositors.md)
- [Updates and recovery: no system rollback yet](../desktop/updates-and-rollback.md)
- [Security and privacy](../security/README.md)
- [Studio applications](../applications/studio.md)
- [Getting started](../getting-started/README.md)
