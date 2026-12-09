# Hornero Nests

A **Hornero Nest** is a portable, strictly **data-only** JSON preset
(`schemaVersion: 1`) that packages a complete desktop look and workflow: visual
personality, Signal theme, Chromatic settings, bar layout preset, experience
mode, workspace face, optional wallpaper, and recommended extensions.

> **Release status.** Hornero Nests (`nest.schema.json`, six starter Nests, and
> `horneroctl nest`) are part of the `v0.3.0` package wave (`hornero-shell`
> `2.2.0+`, `hornero-config` `0.14.0+`, and `horneroctl` `0.3.1+`).

## Official starter Nests

Six starter Nests ship with `HorneroOS/config` under `profiles/nests/` and
appear as **Quick Compositions** in [Hornero Welcome](hornero-welcome.md):

| Id | Personality | Theme | Layout |
| --- | --- | --- | --- |
| `cozy-desktop` | `cozy` | `hornero-signal-night` | `hornero-left` |
| `kawaii-desktop` | `kawaii` | `jacaranda` | `dock-bottom` |
| `signal-night` | `signal` | `hornero-signal-night` | `cockpit` |
| `professional-light` | `quiet` | `hornero-signal-day` | `hornero-left` |
| `studio` | `signal` | `hornero-signal-night` | `cockpit` |
| `gaming` | `arcade` | `hornero-signal-night` | `cockpit-clear` |

Mode, workspace face, and recommended extensions per starter Nest:

- **`cozy-desktop`:** `everyday` mode, `morph` face; `hornero-calendar`,
  `hornero-weather`, `hornero-quick-notes`.
- **`kawaii-desktop`:** `everyday` mode, `morph` face; `hornero-capi`,
  `hornero-emoji`, `hornero-now-playing`.
- **`signal-night`:** `signal` mode, `plate` face; `hornero-system-insight`,
  `hornero-network-scope`, `hornero-git-board`.
- **`professional-light`:** `focus` mode, `minimal` face; `hornero-agenda`,
  `hornero-pomodoro`, `hornero-world-clock`.
- **`studio`:** `studio` mode, `trace` face; `hornero-studio-audio`,
  `hornero-audio-deck`, `hornero-equalizer`, `hornero-metronome`.
- **`gaming`:** `gaming` mode, `cockpit` face; `hornero-gaming-hud`,
  `hornero-game-library`, `hornero-bitin`.

## Safety and validation guarantees

Nests are designed to be safe to inspect and share across machines:

- **Zero code execution:** A Nest file is pure declarative JSON validated
  against `nest.schema.json` (`additionalProperties: false`). Scripts, shell
  commands, QML snippets, and unknown keys are rejected outright.
- **Strict path and field allowlists:** `id`, `layoutPreset`, and extension IDs
  must be lowercase `[a-z0-9-]` slugs; `personality`, `experienceMode`,
  `workspaceFace`, and `chromatic.variant` must match fixed enums; and
  `wallpaper` rejects absolute paths, `..` traversal, URI schemes, and shell
  metacharacters.
- **Pre-validation before mutation:** `horneroctl nest apply` verifies that the
  target `theme` and `layoutPreset` exist and load cleanly before touching any
  user configuration.
- **Atomic snapshot backup:** Before writing changes, `horneroctl nest apply`
  creates a configuration snapshot (viewable via `horneroctl config snapshot
  list` and restorable with `horneroctl config snapshot restore`). If a Nest's
  optional `wallpaper` is not installed locally, your current wallpaper is kept
  with a note instead of failing.
- **Advisory extensions:** `recommendedExtensions` are informational only;
  applying a Nest never silently downloads, trusts, or enables plugins.

## Schema (`schemaVersion: 1`)

A valid Nest file contains only allowlisted keys:

```json
{
  "schemaVersion": 1,
  "id": "cozy-desktop",
  "name": "Cozy Desktop",
  "author": "HorneroOS",
  "license": "MIT",
  "description": "Warm ceramic/graphite balance with Cozy personality.",
  "personality": "cozy",
  "theme": "hornero-signal-night",
  "chromatic": { "enabled": false, "variant": "balanced" },
  "layoutPreset": "hornero-left",
  "experienceMode": "everyday",
  "workspaceFace": "morph",
  "wallpaper": "hornero-signal-night/signal-grid-night.png",
  "recommendedExtensions": [
    "hornero-calendar",
    "hornero-weather",
    "hornero-quick-notes"
  ]
}
```

Nests are discovered in precedence order: `HORNERO_NESTS_DIR`, then
`$XDG_CONFIG_HOME/hornero/nests`, `$XDG_DATA_HOME/hornero/nests`, and system
data directories (`/usr/share/hornero/nests`). Placing a validated `<id>.json`
file in `$XDG_CONFIG_HOME/hornero/nests` makes it available by ID and overrides
a built-in Nest of the same ID.

## Inspect, export, and apply with `horneroctl`

Use `horneroctl nest` to list, inspect, export, and apply Nests:

```sh
horneroctl nest list
horneroctl nest list --json
horneroctl nest show cozy-desktop
horneroctl nest apply cozy-desktop --dry-run
horneroctl nest apply cozy-desktop --yes
horneroctl nest apply ./my-nest.json --dry-run
horneroctl nest export ./my-nest.json --id my-nest --name "My Nest" --dry-run
horneroctl nest export ./my-nest.json --id my-nest --name "My Nest" --yes
```

`horneroctl nest export` reads your active theme, personality, Chromatic state,
layout preset, workspace face, experience mode, and portable relative
wallpaper path into a shareable JSON file.

## Create and share a Nest

1. Dial in your preferred look in Settings or via `horneroctl`.
2. Export it with `horneroctl nest export ./my-nest.json --yes` and review the
   resulting JSON fields (add `recommendedExtensions` if desired).
3. Test locally with `horneroctl nest apply ./my-nest.json --dry-run` or copy
   it to `~/.config/hornero/nests/`.
4. To contribute a Nest to the official catalogue, open a pull request adding
   your validated JSON file under `profiles/nests/` in
   [HorneroOS/config](https://github.com/HorneroOS/config).

## Related guides

- [Visual personalities](personalities.md) · [Themes and appearance](appearance.md)
- [Layouts](layouts.md) · [Experience modes](experience-modes.md)
- [Hornero Welcome](hornero-welcome.md) · [Profiles and snapshots](profiles-snapshots.md)
- [`horneroctl`](horneroctl.md)
