# `horneroctl`

`horneroctl` is Hornero's command-line interface for system capabilities,
desktop settings, diagnostics, and scripts. Use it when you want repeatable
commands or need to inspect state without opening a settings page.

Start with the help for the command you need:

```sh
horneroctl --help
horneroctl appearance --help
horneroctl appearance theme --help
```

Use `--json` for machine-readable output. Read-only commands do not need
confirmation. For a change, inspect the dry run and then pass `--yes`:

```sh
horneroctl shell preset apply cockpit --dry-run
horneroctl shell preset apply cockpit --yes
```

## Command groups

`horneroctl` organizes its subcommands into 41 top-level groups:

- `agent` — manage local AI coding agents, defaults, config, sandboxed runs,
  and usage (`horneroctl agent list`).
- `appearance` — themes, visual personalities, Chromatic palettes, GTK/Qt
  sync, night mode, and colors (`horneroctl appearance status --json`).
- `apps` — app launcher, switcher, git-status watcher, toggles,
  performance, and XDG WebApp/TUI launchers (`horneroctl apps toggle launcher`).
- `assistant` — optional Hermes AI assistant gateway, sessions, tools,
  ABAC policy, workspaces, and prompts (`horneroctl assistant status`).
- `audio` — PipeWire DSP equalizer (`horneroctl audio eq`).
- `backup` — create, list, restore, and schedule user backups
  (`horneroctl backup list`).
- `bluetooth` — Bluetooth diagnostics, status, devices, power, and service
  restart (`horneroctl bluetooth doctor`).
- `boot` — UEFI bootloader inspection, loader entries, and isolated EAC Linux
  v2 boot planning (`horneroctl boot status --json`).
- `capture` — screenshots, screen recording, OCR, color picker, and clipboard
  capture (`horneroctl capture status`).
- `completion` — generate shell completion scripts for `bash`, `fish`, and
  `zsh` (`horneroctl completion bash`).
- `compositor` — Wayland compositor detection, rules, and keybinds across
  supported and experimental backends (`horneroctl compositor detect`).
- `config` — Control Center GUI, paths, validation, snapshots, and default
  apps (`horneroctl config validate`).
- `displays` — display inspection, drop-in persistence, VRR/HDR, and named
  profiles (`horneroctl displays status`).
- `doctor` — run system and session health checks (`horneroctl doctor`).
- `gaming` — Gaming edition diagnostics, launch options, and selections
  (`horneroctl gaming doctor`).
- `github` — read-only GitHub activity, inbox, status, stats, and export
  via `gh` (`horneroctl github status`).
- `hardware` — battery, brightness, keyboard, microphone, network,
  Bluetooth, and redacted hardware rollcall diagnostics
  (`horneroctl hardware battery status`).
- `help` — print CLI help for any command group (`horneroctl help`).
- `hypr` — Hyprland animations, cursor, input, layouts, monitors, and
  plugins (`horneroctl hypr monitors list`).
- `kernel` — multi-provider kernel manager for official Arch and opt-in
  CachyOS kernels (`horneroctl kernel list --json`).
- `lock` — lock screen control and status (`horneroctl lock status`).
- `mode` — switch or inspect desktop experience modes
  (`horneroctl mode list`).
- `nest` — list, inspect, export, and apply data-only Hornero Nests
  (`horneroctl nest list`).
- `package` — query repository/AUR updates, dependencies, upgrades, and
  repair (`horneroctl package check`).
- `perf` — hardware-aware performance profiles and `sched-ext`/SCX scheduler
  controls (`horneroctl perf status --json`).
- `playground` — Playground VM diagnostics, profiles, scenarios, and local
  sessions (`horneroctl playground status`).
- `plugin` — browse PluginKit catalogs, install, validate, trust,
  enable/disable, run typed actions, or scaffold plugins
  (`horneroctl plugin catalog`).
- `power` — lock, logout, suspend, reboot, shutdown, and power status
  (`horneroctl power status`).
- `presenter` — Presenter mode and YouTube recording studio export
  (`horneroctl presenter status`).
- `profile` — universal 5-domain workspace profiles and snapshots
  (`horneroctl profile list`).
- `recovery` — read-only snapshot and recovery readiness diagnostics
  (`horneroctl recovery doctor`).
- `repo` — 3-level CachyOS repository integration and `SigLevel` verification
  (`horneroctl repo status --json`).
- `security` — read-only Secure Boot, TPM 2.0, LUKS PCR 7, and EAC Linux v2
  diagnostics (`horneroctl security status --json`).
- `shell` — start, stop, restart, inspect logs, IPC, and bar presets
  (`horneroctl shell status`).
- `store` — Verified Application Store search, install, policies, manifests,
  and queue (`horneroctl store list`).
- `studio` — Studio audio profiles, jobs, modes, apps, and diagnostics
  (`horneroctl studio doctor`).
- `system` — installed edition profile and active compositor info
  (`horneroctl system info`).
- `update` — unified system update orchestrator across pacman, AUR, Flatpak,
  and Btrfs checkpoints (`horneroctl update --check`).
- `version` — print the `horneroctl` version (`horneroctl version`).
- `wallpaper` — inspect, discover, or change the active wallpaper
  (`horneroctl wallpaper current`).
- `welcome` — open, reset, configure login behavior, and inspect
  `preview-tx` state for Hornero Welcome (`horneroctl welcome status`).

Run `horneroctl <group> --help` to inspect every subcommand and flag in a
group.

## Open a Settings page

The CLI can open Control Center directly to a pane:

```sh
horneroctl config gui
horneroctl config gui --pane appearance
horneroctl config gui --pane network
```

Pane IDs come from the Shell's
[pane registry](https://github.com/HorneroOS/shell/blob/main/modules/controlcenter/PaneRegistry.qml);
examples above use `appearance` and `network`. If a destination cannot open,
run the corresponding CLI command directly; see `horneroctl <command> --help`.

## Useful commands

| Need | Command |
| --- | --- |
| Check the runtime environment | `horneroctl doctor` |
| See resolved config and state paths | `horneroctl config paths` |
| Validate the shell configuration | `horneroctl config validate` |
| See active theme and appearance | `horneroctl appearance status --json` |
| Get or set visual personality | `horneroctl appearance personality get` |
| List or apply Hornero Nests | `horneroctl nest list` |
| Check theme consistency | `horneroctl appearance doctor` |
| List installed themes | `horneroctl appearance theme list` |
| Find the current wallpaper | `horneroctl wallpaper current` |
| List and inspect shell presets | `horneroctl shell preset list --full` |
| Read Shell logs | `horneroctl shell logs --lines 100` |
| Read current key bindings | `horneroctl hardware keyboard keys` |

![A terminal showing doctor output: fourteen checks listed with OK
marks, covering the Wayland session, the selected terminal, the shell
configuration paths and the Qt themes, ending with "all 14 checks
passed".](https://www.horneroos.com/captures/cap-term-04.png)

*Example `doctor` output on the maintainer's machine — the paths shown
are that machine's home directory; yours will differ. Capture,
19 November 2026.*

## Check for updates

AUR-aware update checks report repository packages through `checkupdates` and
AUR packages through `yay -Qua` or `paru -Qua` when one of those helpers is
installed. These checks only query package state; they do not install or
upgrade packages. The AUR query has a 30-second limit.

```sh
horneroctl package check
horneroctl package updates --json
horneroctl package check --dry-run
```

`package check` lists each source separately. `package updates` includes a
combined `count`, plus `repository_count`, `aur_count`, and `aur_status` in
JSON output. If neither `yay` nor `paru` is available, repository results
remain available and the AUR lane is explicitly marked as unchecked. A dry run
shows which commands would run without invoking either query. A full system upgrade is a separate, explicit operation:
`horneroctl package upgrade`, and `horneroctl package repair` previews or runs
transaction recovery when needed.

## Kernel, CachyOS repos, SCX profiles, and Secure Boot / EAC

`horneroctl` exposes the Performance Platform across five dedicated command
groups without replacing Arch userspace by default or auto-rebooting:

```sh
horneroctl kernel list --json
horneroctl kernel plan install linux-cachyos-eac --json
horneroctl repo status --json
horneroctl repo plan level1 --isa auto --json
horneroctl perf list --json
horneroctl perf set gaming --dry-run
horneroctl perf scheduler disable --dry-run
horneroctl security status --json
horneroctl security eac-check --json
horneroctl boot eac-plan --dry-run --json
```

See [Performance Platform](../architecture/performance-platform.md),
[Kernel and fallback boot](kernel-and-fallback.md), and
[Security and privacy](../security/README.md).

## Edition and compositor information

`horneroctl system info` reports the installed composition separately from
the compositor active in the current session:

```sh
horneroctl system info
horneroctl system info --json
```

The command reads the profile record installed by a HorneroOS composition. It
reports the edition, package sets, configured compositor, maturity, and source
revision, alongside the compositor detected in the running session. It does
not infer an edition from packages that happen to be installed. Systems
without the profile record are reported as **unrecorded**.

## Updates and recovery readiness

There is no HorneroOS system rollback today, and no command creates
or restores an operating-system snapshot. `horneroctl package
upgrade --yes` is a full system upgrade with no snapshot step. The
only recovery subcommand is read-only:

```sh
horneroctl recovery doctor
horneroctl recovery doctor --json
```

It probes the shipped snapshot backend (currently `none`), the root
filesystem, the `/.snapshots` store, snapper and its timers.
Readiness is not proof that a restore works. See
[Updates and recovery: no system rollback yet](updates-and-rollback.md).

## Configuration recovery

`horneroctl config snapshot list` shows saved snapshots. Create or restore a
snapshot only after reviewing its dry run and selecting the intended target.
`horneroctl config show <key>` reads one materialized value; `config paths`
shows which files are active. A configuration snapshot archives
Hornero settings only; it is never a system snapshot or an OS
rollback.

The CLI does not rewrite data from another product or a retired path
namespace. To recover a broken Hornero configuration, inspect
`horneroctl config paths`, use a reviewed snapshot, or reset the specific
user-owned file described by the relevant settings page.

## Assistant and agents

The optional Hermes AI assistant (`assistant`) is disabled by default and never
required. When enabled, it talks to the local Hermes gateway on
`http://127.0.0.1:8642` with a user-owned `0600` Bearer key. Nothing is
auto-approved and nothing runs as root:

```sh
horneroctl assistant status
horneroctl assistant health
horneroctl assistant enable --dry-run
horneroctl assistant gateway status
horneroctl assistant tools --json
horneroctl assistant policy
horneroctl assistant ask "what updates are available?" --mode ask
```

Use `horneroctl assistant shell-proposal --command "<cmd>"` to classify command
risk without executing anything, or
`horneroctl assistant delegate <agent-id> --workspace <dir> "<task>"` for a
dry-run handoff proposal.

`horneroctl agent` is a declarative registry of local AI coding CLIs
(`javi-hermes`, `codex`, `claude-code`, `muse`, `cursor`, `opencode`,
`veasel`). Inspection commands are read-only, credential contents are never
read, and `agent launch` prints a dry-run proposal only without executing an
agent.

To execute a registered agent directly, use `horneroctl agent run <id>
--sandbox`: it refuses to run unsandboxed and launches the CLI inside a
`bubblewrap` workspace cage with `$HOME` replaced by `tmpfs`, sensitive
credential and browser directories masked, `--workspace <dir>` (default:
current directory) and the agent's own config directory bound read-write, and
no shell interpolation or auto-approve flags. Pass `--no-net` to unshare
networking, `--allow-git-auth` to mount git/SSH auth read-only (keeping GPG
and AWS masked), `--dry-run` to inspect the exact `bwrap` argv, and
`-- <args>...` to forward flags verbatim. See
[AI agent confinement](../security/README.md#ai-agent-confinement-bubblewrap):

```sh
horneroctl agent list
horneroctl agent status codex --json
horneroctl agent doctor
horneroctl agent usage --json
horneroctl agent default show
horneroctl agent launch codex
horneroctl agent run codex --sandbox --dry-run
horneroctl agent run claude-code --sandbox --no-net --dry-run
horneroctl agent run opencode --sandbox -- --help
horneroctl agent config status
```

## Plugins, GitHub, and Chromatic

`horneroctl plugin` manages static Quickshell extension packages with ownership
receipts under XDG state. Newly installed plugins start disabled, non-official
plugins require explicit `trust` for their current payload hash before
enabling, and Quickshell QML is not sandboxed:

```sh
horneroctl plugin catalog
horneroctl plugin community list --json
horneroctl plugin list --json
horneroctl plugin validate ./my-plugin
horneroctl plugin install-local ./my-plugin --dry-run
horneroctl plugin trust example-clock --dry-run
horneroctl plugin enable example-clock --dry-run
horneroctl plugin action list
```

`horneroctl github` exposes read-only GitHub development activity (Dev Pulse)
through the official `gh` CLI. `gh` owns authentication, no token is logged or
cached, and nothing on GitHub is mutated:

```sh
horneroctl github status
horneroctl github stats --days 30 --json
horneroctl github inbox --json
horneroctl github refresh --json
horneroctl github export --format markdown --output report.md --public-only
```

`horneroctl appearance chromatic` drives Hornero Chromatic to generate
contrast-gated Signal palettes from the wallpaper, an image, or seed colors,
with transactional rollback:

```sh
horneroctl appearance chromatic status
horneroctl appearance chromatic preview --seed "#D98A3A"
horneroctl appearance chromatic apply --dry-run
horneroctl appearance chromatic rollback --yes
horneroctl appearance chromatic off --yes
```

## Personalities, Nests, and Welcome preview

`horneroctl appearance personality` reads and updates `appearance.personality`
atomically in `shell.json` (`cozy` default, `signal`, `kawaii`, `quiet`,
`neo`, `arcade`) without touching your theme palette or other settings. See
[Visual personalities](personalities.md):

```sh
horneroctl appearance personality get
horneroctl appearance personality get --json
horneroctl appearance personality set signal --dry-run
horneroctl appearance personality set kawaii --yes
```

`horneroctl nest` manages data-only `schemaVersion: 1` Hornero Nests with
strict allowlist validation, zero code execution, and an automatic snapshot
backup before `apply` mutates theme, layout, personality, workspace face, or
experience mode. See [Hornero Nests](nests.md):

```sh
horneroctl nest list --json
horneroctl nest show cozy-desktop
horneroctl nest export ./my-nest.json --dry-run
horneroctl nest apply cozy-desktop --dry-run
horneroctl nest apply cozy-desktop --yes
```

`horneroctl welcome preview-tx` is the single-writer transaction interface
for `$XDG_STATE_HOME/hornero/welcome-preview-tx.json`, backing reversible
Welcome previews across theme, personality, wallpaper, layout, and experience
mode (and tolerating pre-2.0.0 recovery payloads):

```sh
horneroctl welcome preview-tx status
horneroctl welcome preview-tx begin --personality cozy --dry-run
horneroctl welcome preview-tx update --personality signal --experience signal --yes
horneroctl welcome preview-tx revert --yes
```

## Studio, hardware rollcall, and WebApp/TUI launchers

`horneroctl studio` provides read-only diagnostics, workload intent recording
(never installs packages), reversible PipeWire Low Latency drop-ins, temporary
power-profile modes, and typed allow-listed render jobs:

```sh
horneroctl studio doctor
horneroctl studio selection show --json
horneroctl studio audio status
horneroctl studio mode show
horneroctl studio jobs list
horneroctl studio app show artcraft-launcher --json
```

`horneroctl hardware rollcall` collects a read-only, redacted hardware report
across ten diagnostic categories (`wifi`, `bluetooth`, `audio-output`,
`audio-input`, `panel`, `backlight`, `touchpad`, `graphics`, `battery`,
`services`), masking MAC addresses and labeled hardware identifiers before
sharing:

```sh
horneroctl hardware rollcall --list
horneroctl hardware rollcall --markdown
horneroctl hardware rollcall wifi graphics --json
```

`horneroctl apps webapp` and `horneroctl apps tui` manage Hornero-owned XDG
`.desktop` entries (`hornero-webapp-<id>.desktop` and
`hornero-tui-<id>.desktop`) under `$XDG_DATA_HOME/applications` (defaulting to
`chromium --app=<url>` for webapps and `kitty` for TUI apps):

```sh
horneroctl apps webapp list
horneroctl apps webapp add github --name GitHub --url https://github.com
horneroctl apps webapp remove github
horneroctl apps tui list
horneroctl apps tui add lazygit --name Lazygit --command lazygit
horneroctl apps tui remove lazygit
```

## Scripting

Prefer structured output and explicit checks over parsing display text:

```sh
horneroctl appearance status --json
horneroctl shell preset current --json
```

Treat non-zero exit status as failure. The CLI verifies live state for
multi-part appearance changes; a partial apply is reported as an error so a
script can stop and recover. The
[HorneroOS/hornero repository](https://github.com/HorneroOS/hornero) owns the
command implementation and detailed contracts.
