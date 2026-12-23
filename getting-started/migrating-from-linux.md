# Migrating from another Linux distribution

This guide helps Linux users move to **HorneroOS (`v0.2.0`, `x86_64`)** from
**Omarchy**, **CachyOS**, **Bazzite**, **Pop!_OS COSMIC**, or
**Ubuntu/Debian** without losing existing workflows or guessing what changed.

> **Choose your entry path:** If you already run upstream Arch Linux (`x86_64`)
> and want to test HorneroOS without wiping your disk, use the
> [AUR adoption path](install-on-arch.md). If you are switching from an
> immutable, Debian-based, or heavily customized derivative, prefer a clean
> [step-by-step ISO install](install-step-by-step.md) or evaluate first in a
> [local VM or Live USB](try-horneroos.md).

## Why HorneroOS stays on pure Arch + composable editions

HorneroOS is not a single-machine dotfiles script, an immutable image, or a
custom-kernel Arch fork:

- **One Arch base, three composable editions:** **Desktop**, **Studio**, and
  **Gaming** resolve from a single declarative catalogue
  ([Editions and package composition](../architecture/editions.md)) on top of
  standard Arch Linux (`core`, `extra`, `multilib`) and `HorneroOS` packages.
- **Factory defaults separate from user overrides:** Packaged Hyprland Lua
  modules load from `/etc/xdg/hypr/hyprland.lua.d/`, while personal overrides
  live in `~/.config/hypr/hyprland.lua.d/*-user.lua`
  ([Wayland compositors](../desktop/compositors.md)). Package updates reach
  the factory layer without overwriting your files.
- **Explicit provenance and reversible user state:** `horneroctl store` stamps
  every app source (`Official`, `Verified`, `Community`, `Web App`), and
  `horneroctl profile` + `horneroctl config snapshot create` protect your
  Hornero configuration.
- **Honest limit vs. immutable distros:** Unlike Bazzite (`rpm-ostree` /
  Silverblue), HorneroOS does **not** provide full OS root rollback today
  (`horneroctl recovery doctor` reports `none`; see
  [Updates and recovery](../desktop/updates-and-rollback.md)). Always keep a
  regular backup of important data before major system updates.

## Distro-by-distro switching summary

<!-- markdownlint-disable MD013 -->

| Coming from | Closest HorneroOS path | Biggest adjustment |
| --- | --- | --- |
| **Omarchy** | Clean ISO or AUR on Arch | `Super + /` overlay; factory/user Lua split |
| **CachyOS** | Clean ISO (or experimental AUR) | Standard Arch kernel; no `cachyos` v3/v4 repos |
| **Bazzite** | Clean **Gaming** or **Desktop** ISO | Mutable `pacman` + AUR; no `rpm-ostree` rollback |
| **Pop!_OS COSMIC** | Clean ISO (**Hyprland** or **Niri**) | Wayland compositor config instead of COSMIC DE |
| **Ubuntu / Debian** | Clean ISO + `horneroctl store` | Rolling Arch updates (`pacman -Syu`), no Snap |

## Package equivalents (`pacman`, AUR, Flatpak, `horneroctl store`)

On HorneroOS, **Hornero Apps** (`horneroctl store gui` or `horneroctl store`)
gives you one search surface across Arch repositories, Flathub, AppImages,
official vendor channels, and opt-in AUR.

| Task | Ubuntu / Debian / Pop!_OS | Bazzite | CachyOS / Omarchy | HorneroOS equivalent |
| --- | --- | --- | --- | --- |
| Full system update | `sudo apt update && sudo apt upgrade` | `ujust update` / `rpm-ostree upgrade` | `yay` / `paru` | `sudo pacman -Syu` (plus `yay -Syu` for AUR) |
| Install repo package | `sudo apt install <pkg>` | `rpm-ostree install <pkg>` | `sudo pacman -S <pkg>` | `horneroctl store install <id>` or `sudo pacman -S <pkg>` |
| Sandboxed desktop app | `flatpak install flathub <app>` | `flatpak install flathub <app>` | `flatpak install` / AUR | `horneroctl store` (Flathub) or `flatpak install` |
| Community recipe (AUR) | PPAs / `.deb` downloads | Distrobox / COPR | `yay -S <pkg>` / `paru -S <pkg>` | Opt-in `yay` after reading `PKGBUILD` |
| Inspect app provenance | `apt-cache policy` | `flatpak info` / `rpm-ostree status` | `pacman -Qi` | `horneroctl store show <id>` / `horneroctl store policy` |
| Install Snap packages | `snap install` | Disabled | Disabled | Disabled (`snapd` excluded) |

<!-- markdownlint-enable MD013 -->

> **Rolling-release habit for Ubuntu/Debian and Bazzite switchers:** Never
> run partial upgrades (`pacman -Sy <pkg>`). Always update the whole host with
> `sudo pacman -Syu` (or `yay -Syu` once you install an AUR helper), and take a
> settings snapshot first with `horneroctl config snapshot create --yes`.

### Notes by origin

- **From Omarchy:** Both ship an opinionated Arch + Hyprland experience, so
  your mental model transfers immediately. Where Omarchy uses its own scripts
  and `omarchy-*` helpers, HorneroOS exposes native CLI subcommands via
  `horneroctl` and supports **both** Hyprland and **Niri**.
- **From CachyOS:** CachyOS enables v3/v4 optimized repos and a custom kernel by
  default. HorneroOS ships standard upstream Arch kernels (`linux`, optional
  `linux-lts` fallback) so hardware behaviour matches upstream Arch Wiki
  guidance. Installing Hornero packages on an existing CachyOS host via AUR is
  possible but treated as experimental; a clean ISO install is cleaner.
- **From Bazzite:** Instead of `rpm-ostree` layering and `ujust` scripts,
  HorneroOS installs standard Arch packages directly to `/` and manages user
  applications through `horneroctl store` (Arch + Flathub + AppImage + Web
  Apps). If you relied on immutable root rollback, keep `/home` backed up and
  use `linux-lts` as a fallback boot entry.
- **From Pop!_OS COSMIC:** You keep a tiling-first Wayland workflow without
  maintaining custom window-manager plumbing. Pick **Hyprland** (default) for
  dynamic/scrolling tiling, or **Niri** for pure scrolling columns similar to
  PaperWM/COSMIC workspaces.
- **From Ubuntu / Debian:** Replace PPAs and `.deb` files with official Arch
  packages (`pacman`), Flathub (`flatpak`), or AppImages managed cleanly via
  Hornero Apps (`horneroctl store`).

## Hyprland and Niri keybind transitions

HorneroOS defaults to **Hyprland** (`Super` = Windows/Meta key) and supports
**Niri** as an alternative scrolling compositor. On Hyprland, press
**`Super + /`** at any time to open the live searchable **Keybinding overlay**,
or list active binds with `horneroctl hardware keyboard keys` (on Niri, binds
live in `~/.config/niri/config.kdl`).

<!-- markdownlint-disable MD013 -->

| Action | Omarchy / Common Hyprland | Pop!_OS COSMIC / GNOME | HorneroOS (Hyprland default) | HorneroOS (Niri) |
| --- | --- | --- | --- | --- |
| App launcher | `Super + Space` | `Super` | `Ctrl + Space` | `Super + D` |
| Dashboard / overview | Custom / Waybar | `Super` / `Super + W` | `Super + D` | `Super + Shift + D` |
| Keybind cheat sheet | `Super + K` (Omarchy) | Settings | `Super + /` | `Niri defaults` |
| Terminal | `Super + Return` | `Super + T` | `Super + T` or `Super + Enter` | `Super + T` |
| Close window | `Super + W` / `Super + Q` | `Super + Q` | `Super + Shift + Q` | `Super + Q` |
| Focus right | `Super + L` | `Super + Right` / `L` | `Super + Right` | `Super + Right` / `L` |
| Lock screen | `Super + Escape` / custom | `Super + Escape` | `Super + L` | `Super + L` |
| Clipboard history | `Super + V` | Clipboard extension | `Super + V` | `Super + V` |
| Power / session menu | `Super + Escape` | Top bar / `Ctrl+Alt+Del` | `Super + X` | `Super + X` |

<!-- markdownlint-enable MD013 -->

> **Coming from Omarchy (`Super + K` cheat sheet, `Super + L` focus)?**
> In HorneroOS, `Super + L` locks the screen so focus moves right with
> `Super + Right`. You can swap any bind live inside **`Super + /`** (press
> `Ctrl + E` on any entry, then `S` to swap) or from the CLI with
> `horneroctl hardware keyboard rebind`, without editing factory files. See
> [Keyboard shortcuts](../desktop/shortcuts.md).

## Migrating or keeping existing dotfiles safely

If you bring `~/.config/hypr`, terminal configs, or shell files from Omarchy,
CachyOS, or an existing Arch install:

1. **Back up before touching anything:**

   ```sh
   dirs=()
   for p in ~/.config/hypr ~/.config/niri ~/.config/kitty \
     ~/.config/ghostty ~/.config/witty ~/.config/environment.d ~/.zshrc; do
     [ -e "$p" ] && dirs+=("$p")
   done
   [ "${#dirs[@]}" -gt 0 ] && \
     tar -czf ~/hornero-pre-adopt-$(date +%F).tar.gz "${dirs[@]}"
   ```

2. **Preview missing-only seeding with `seed-user.sh`:**
   `/usr/share/hornero/seed-user.sh` copies **only** files that do not already
   exist in `$HOME`. It never overwrites your existing `hyprland.lua`,
   terminal config, or `.zshrc`, and refuses system roots or symlinked `$HOME`
   paths:

   ```sh
   /usr/share/hornero/seed-user.sh --dest "$HOME" --dry-run
   /usr/share/hornero/seed-user.sh --dest "$HOME"
   ```

   *(On current `horneroctl` releases, `horneroctl config materialize --dest "$HOME"`
   runs the same missing-only backend.)*

3. **Separate factory modules from your overrides:**
   If you adopt Hornero's factory `~/.config/hypr/hyprland.lua`, keep custom
   bindings, monitors, and window rules inside `~/.config/hypr/hyprland.lua.d/`
   (`keybindings-user.lua`, `monitors-user.lua`, `window-rules-user.lua`). Run
   `horneroctl config refresh-hypr --dry-run` after upgrades to preview new
   factory modules additively, and validate with `horneroctl config validate`.
4. **Watch for duplicate daemons:** If your previous dotfiles autostarted
   Waybar, Dunst, Mako, or SwayNC, disable those lines so they do not compete
   with Hornero Shell (`horneroctl doctor` helps flag conflicts).

## Audio, gaming, and developer toolchains

- **Audio (PipeWire + Studio):** Ubuntu/Debian users moving from PulseAudio or
  manual JACK setups get **PipeWire + WirePlumber** (`pipewire-jack`) out of
  the box. Audio defaults to **Balanced** mode (following your device rate);
  switch to **Low Latency** or reversible live-call/DAW routing via
  [Studio audio setup](../applications/studio-audio.md) and inspect health with
  `horneroctl studio doctor` and `horneroctl studio routing status`. HorneroOS
  never forces an RT kernel or IRQ/governor hacks.
- **Gaming (Bazzite / CachyOS switchers):** Choose the **Gaming** edition in
  Calamares, or check an existing Desktop install with `horneroctl gaming
  doctor` and `horneroctl mode set gaming`. Steam, Proton, GameMode, Gamescope,
  and MangoHud follow upstream Arch behavior (`horneroctl gaming
  launch-options`). Note that Lutris, Heroic, and Bottles are not bundled as
  supported defaults, and kernel-level anti-cheat remains unsupported unless
  the publisher enables Proton support
  ([Gaming: Proton, GameMode, Gamescope and MangoHud](../applications/gaming-proton-gamemode.md)).
- **Developer toolchains:** Install compilers, `git`, `base-devel`, containers
  (`podman`/`docker`), and editors through `pacman` or `horneroctl store
  profiles` (for example `horneroctl store profile-show ai-workstation --json`).
  If you previously relied on Ubuntu `apt` build packages (`build-essential`),
  the Arch equivalent is `base-devel`. For isolated AI agent runs, HorneroOS
  provides bubblewrap confinement via `horneroctl agent run`.

## Next steps

- Ready for a clean installation? Follow
  [Installing HorneroOS step by step](install-step-by-step.md).
- Already on upstream Arch Linux? Use
  [Installing on an existing Arch Linux system](install-on-arch.md).
- Want to verify hardware compatibility first? Check
  [Tested and untested hardware](../hardware/tested-and-untested.md).
