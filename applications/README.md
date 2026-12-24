# Apps and workflows

Hornero is a desktop product, not a fixed collection of third-party apps. Its
Shell owns desktop surfaces, Hornero Config supplies system defaults, and the
host decides which optional applications and services are installed. These
guides explain how those parts connect and what to check when one is missing.

## What is part of Hornero?

The current **Supported** composition ships in the signed `v0.2.0` release
(offline-capable Desktop, Studio and Gaming ISO with Calamares `3.4.3`, plus
the preinstalled Desktop QCOW2). It brings together Hornero Shell, `horneroctl`,
and the `hornero-config` package. On `main`, Config requires Bash, Git,
Python, `polkit-gnome`, and `ttf-ibm-plex`; it does not install a complete
workstation by itself.

### Hornero defaults for optional applications

> **Release status.** Theme palettes below describe
> [Hornero Signal](../desktop/hornero-signal.md), shipped across current
> HorneroOS releases (`v0.3.0` package wave and `main`/AUR).

These programs remain separate host packages. If installed, they can use
defaults supplied by Hornero Config:

- **Witty**: default HorneroOS terminal emulator (independent, GPU-accelerated
  terminal written in V) with a `Hornero Dynamic` theme, `SIGUSR2` live reload,
  and **Super + E** Yazi workflow support. That action follows the configured
  terminal, including Kitty, Alacritty, or Ghostty. See [Terminal](terminal.md).
- **Kitty**, **Alacritty**, and **Ghostty**: optional terminal alternatives
  with native Hornero fallback and theme palette integration. They are not
  installed by Hornero Config. See [Terminal](terminal.md).
- **Thunar** — file-manager accelerators, bulk rename, and context actions.
  **Super + F** asks the host to open its FileManager. See [Files](files.md).
- **CopyQ** — clipboard history UI configuration and theme colors.
  See [Clipboard](clipboard.md).
- **Fastfetch**, **btop**, and **Cava** — terminal summary, resource monitor,
  and visualizer configuration. See [System utilities](system-utilities.md).
- **Git** — shared defaults and ignore rules, with no user identity. Add your
  own name and email before creating commits.
- **Fontconfig**, **GTK**, **qt6ct**, and **Papirus** — font and application
  appearance defaults. GTK themes and external icon packages can be missing;
  Hornero does not download them. See [Appearance](../desktop/appearance.md).
- **`handlr`** — optional integration for inspecting file and app handlers.
  [`horneroctl`](../desktop/horneroctl.md) uses `xdg-mime` to update MIME
  associations.

### Host services and applications

- **Hyprland** runs the configured desktop session. Hornero Config supplies
  its defaults; see [shortcuts](../desktop/shortcuts.md).
- **Quickshell / Hornero Shell** owns bars, Launcher, Dashboard, notifications,
  OSD, and Control Center. See the [desktop guide](../desktop/README.md) and
  [Shell documentation](https://github.com/HorneroOS/shell/tree/main/docs).
- **`exo-open` and XDG helpers** start the host's selected terminal, file
  manager, browser, and MIME handlers. See [Default applications](default-apps.md).
- **Yazi** is not a Config package dependency, but **Super + E** opens it in
  the configured terminal. The personal workstation profile can install Yazi
  and preview helpers. See [Files](files.md).
- **`cliphist` and `wl-clipboard`** can collect Wayland clipboard history;
  **PipeWire**, `pamixer`, `pavucontrol`, and `playerctl` provide host audio
  and media integration. See [Clipboard](clipboard.md) and
  [Media and audio](media-audio.md).
- **NetworkManager and BlueZ** provide host network and Bluetooth services.
  Control Center exposes their state; see [Connectivity](connectivity.md).
- **`sss`, `grim`, `slurp`, and GPU Screen Recorder** provide optional capture
  backends. See [Screenshots and recording](capture.md).
- **Hyprlock and Hypridle** support lock and idle behavior. **SDDM and Hornero
  Greeter** are separate login components configured for the display manager.
  See [Lock and login](login-lock.md).

### Optional personal workstation applications

The public [dotfiles repository](https://github.com/ulises-jeremias/dotfiles)
configures a broader Arch workstation. Its optional applications include Zen
Browser, Zsh, tmux, mpv, sxiv, Xarchiver, and audio or studio tools. They are
not Hornero release defaults; the relevant workflow pages explain their role.

The release package's exact dependency metadata is maintained in
[Hornero Config](https://github.com/HorneroOS/config/blob/main/packaging/PKGBUILD).
The [dotfiles repository](https://github.com/ulises-jeremias/dotfiles) is a
separate, broader workstation configuration. It is useful to understand the
personal application setup, but Hornero's product behavior does not depend on
running its provisioning commands.

## Follow a workflow

- [Terminal](terminal.md): Witty, Kitty, Alacritty, Ghostty, the account
  shell, Zsh, and tmux.
- [Files](files.md) — Thunar, Yazi, previews, archives, and file associations.
- [Clipboard](clipboard.md) — CopyQ, Wayland clipboard history, and privacy.
- [Default applications](default-apps.md) — host app handlers and MIME types.
- [Browsing, editing, and documents](browsing-documents.md) — browsers,
  editors, PDFs, and image/file associations.
- [Media and audio](media-audio.md) — PipeWire, volume controls, MPRIS, and players.
- [Studio applications](studio.md) — verified source, license, and
  support matrix for the Studio edition.
- [Studio getting started](studio-getting-started.md) — first
  project walkthrough for the Studio Supported edition.
- [Studio audio](studio-audio.md) — mode setup, routing, and
  recovery for the Studio Supported edition.
- [ArtCraft Launcher](studio-artcraft.md) — experimental, manual
  opt-in launcher for the Craft applications.
- [Studio: AI-assisted creative production](studio-ai-creative.md) —
  optional Agent Toolkit Creative Studio integration, render jobs,
  security notes, and uninstall.
- [Gaming applications](gaming.md) — verified source, license, and
  support matrix for the Gaming Supported edition.
- [Post-install: your first session](post-install-first-steps.md) —
  doctor, updates, config snapshot, mode, and Control Center.
- [Gaming: Proton, GameMode, Gamescope and MangoHud](gaming-proton-gamemode.md)
  — run games, measure frame times, and read the honest limits.
- [Studio: low-latency audio](studio-low-latency.md) — Balanced first,
  quantum is not latency, and how to revert safely.
- [Studio: live routing](studio-live-routing.md) — reversible mic,
  guitar, DAW, Discord, OBS, and browser backing setup.
- [Screenshots and recording](capture.md) — screenshot and recording backends.
- [YouTube and content production workflow](../studio/youtube-production-workflow.md)
  — Demo Studio, OBS/PipeWire tracks, 10 scenarios, and Kdenlive export.
- [Connectivity](connectivity.md) — NetworkManager, Bluetooth, and VPN providers.
- [System utilities](system-utilities.md) — Git, Fastfetch, btop, Cava, and
  host helpers.
- [Lock and login](login-lock.md) — session lock versus SDDM login.

These guides describe the current Hornero contract first. Optional personal
workstation choices are labelled as such. Historical wiki procedures were
reviewed and classified in [the source disposition](../development/dotfiles-wiki-disposition.md);
old paths and `dots-*` commands are not current instructions.

For a searchable, status-labelled inventory of applications and integrated
services, see the [application catalogue](catalogue.md). It separates Hornero
components from optional host apps and the public personal workstation
profile.

The catalogue is organized around the work people do:
[terminal](catalogue.md#terminal-and-command-line),
[files and documents](catalogue.md#files-browsing-and-documents),
[clipboard, capture, and media](catalogue.md#clipboard-capture-audio-and-connectivity),
and [appearance and login](catalogue.md#appearance-login-and-desktop-support).
