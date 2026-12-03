# Security and privacy

HorneroOS is an Arch-based operating-system family used daily in production
across physical workstations. Neither an ISO image nor an AUR package is a
substitute for reviewing the software, update sources, and threat model on a
machine that holds important data.

## Disk encryption (LUKS)

Full-disk encryption is optional and chosen in the Calamares installer during
partitioning. Nothing is preselected.

- **Status on `v0.2.0`:** Unencrypted UEFI and Legacy BIOS installs are
  are validated on physical hardware and KVM; LUKS encryption is available in
  Calamares and should be verified against your target hardware and recovery
  workflow.
- **Session lock is not disk encryption:** Locking the desktop with
  **Super + L** only protects an already-running session. Without LUKS, anyone
  with physical access to the drive can read your files offline.

## Secure Boot, TPM 2.0, and CachyOS EAC Linux v2

HorneroOS keeps Secure Boot optional for standard desktop installs and provides
read-only diagnosis plus authorization-gated planning for Secure Boot, TPM 2.0,
LUKS PCR 7, and upstream CachyOS Easy Anti-Cheat (EAC) Linux v2 readiness:

```sh
horneroctl security status --json
horneroctl security eac-check --json
horneroctl security plan --mode eac --json
horneroctl boot status --json
horneroctl boot eac-plan --dry-run --json
```

Readiness classifies into `ready`, `unsupported`, `firmware-action`,
`reboot-required`, or `unverified`.

### Hard safety prohibitions

- **TPM and key preservation:** HorneroOS **never** clears the TPM
  (`tpm2_clear`), **never** wipes or replaces Microsoft UEFI CA, OEM/ASUS
  firmware keys, or user keys, and **never** mutates EFI firmware variables
  without explicit user authorization.
- **LUKS2 PCR 7 lockout preflight:** when root LUKS2 uses `tpm2` tokens bound
  to PCR 7, `horneroctl security` checks that a fallback passphrase or recovery
  key slot exists before planning any Secure Boot key or bootloader binary
  change.

### Strict no-resign policy & isolated EAC UEFI boot path

- **Upstream-signed artifacts only:** EAC Linux v2 uses upstream
  `linux-cachyos-eac`, `cachyos-eac-signing-key`,
  `systemd-boot-cachyos-signed`, and matching signed kernel modules.
- **No `sbctl` re-signing (fail-closed):** HorneroOS **never** re-signs,
  strips, or registers `linux-cachyos-eac`, `systemd-boot-cachyos-signed`, or
  `/boot/EFI/hornero-eac/systemd-bootx64.efi` in `sbctl`'s auto-signing
  database (`/usr/share/secureboot/files.db`). If detected, `security eac-check`
  fails closed (`unverified`).
- **Separate Competitive Gaming UEFI entry:** `horneroctl boot eac-plan` keeps
  unsigned GRUB chainloading forbidden and leaves `/boot/EFI/BOOT/BOOTX64.EFI`,
  existing GRUB, standard `systemd-boot`, and Windows Boot Manager untouched,
  placing the signed EAC loader at `/boot/EFI/hornero-eac/systemd-bootx64.efi`
  with its own UEFI NVRAM entry (`HorneroOS Competitive Gaming (EAC Linux v2)`).
- **ASUS ROG Strix G16 G615LR (RTX 5070 Ti Blackwell) target notes:**
  diagnostics enforce `nvidia-open >= 570`, check `nvidia_drm.modeset=1` and
  `nvidia_drm.fbdev=1`, and preserve ASUS OEM + Microsoft UEFI CA keys. Live
  physical validation on this laptop remains gated behind explicit hardware
  and Secure Boot authorization.

## Firewall posture

HorneroOS does not silently install or enable an opinionated firewall profile
on top of Arch Linux defaults.

- Review listening sockets with `ss -tulpn` after installation.
- If you connect to untrusted networks, enable and configure a host firewall
  such as `nftables` or `ufw` (see the
  [ArchWiki Firewall guide](https://wiki.archlinux.org/title/Firewalls)).

## Release signing and verification

Official HorneroOS ISOs and release artifacts are signed with the HorneroOS
releases GPG key:

- **Fingerprint:** `FCFBEE43925AB5429362278AE59EAB44AA2498DC`
- **Public key:** `packaging/keys/hornero-release.pub.asc` in
  [`HorneroOS/hornero`](https://github.com/HorneroOS/hornero)

Always verify both the detached `.sig` signature and the `.sha256` checksum
before writing an ISO to USB media. See [Getting started](../getting-started/README.md)
for the exact verification commands.

## AUR trust boundaries

On Arch Linux, packages outside the official Arch repositories come from the
Arch User Repository (AUR), which is community-maintained.

- Read every `PKGBUILD` before building or upgrading with `yay` or `paru`.
- Never run `makepkg` as `root`.
- Official HorneroOS packages (`hornero-shell`, `hornero-config`,
  `horneroctl-bin`, `hornero-greeter`) are built from the repositories under
  `github.com/HorneroOS`. Third-party AUR packages are outside HorneroOS's
  trust boundary.

## Privilege escalation (polkit and sudo)

HorneroOS follows standard Arch Linux privilege boundaries:

- Interactive graphical elevation uses `polkit-gnome` (the polkit
  authentication agent).
- Terminal administration uses `sudo` with explicit user authentication.
- `horneroctl` separates read-only inspection from mutating actions. Mutating
  commands support `--dry-run` and require `--yes` (or interactive
  confirmation) rather than elevating silently.

## Extensions: unsandboxed QML vs PluginKit 6 companions

Hornero Shell supports two distinct extension models with different trust
boundaries:

- **QML shell extensions (unsandboxed):** QML extensions run inside the
  Quickshell / Hornero Shell process with the full permissions of your user
  session. Treat a QML extension with the same caution as any local
  executable code — inspect its source before installing it.
- **PluginKit 6 data-only companions:** Companions installed from the
  PluginKit catalogue are declarative data packages (manifests, metadata, and
  structured actions) rather than arbitrary executable QML. They cannot
  execute arbitrary code inside the shell process on their own.

See [Extensions 2.0 authoring guide](../development/extensions.md) and
[PluginKit platform](../development/pluginkit-platform.md) for the exact
contracts.

## AI agent confinement (bubblewrap)

When HorneroOS runs local AI coding agents or assistant tools through
`horneroctl agent run --sandbox` or `horneroctl assistant`, confinement relies
on `bubblewrap` (`bwrap`) namespaces where supported:

- **Explicit sandbox gate:** `horneroctl agent run <id> --sandbox` refuses to
  launch an agent unsandboxed (use `horneroctl agent launch <id>` for a dry-run
  proposal). It builds a literal, shell-free `bwrap` argv without shell
  interpolation and never adds auto-approve/YOLO flags.
- **Workspace cage & namespaces:** unshares PID, UTS, and IPC namespaces with
  `--die-with-parent`, mounts `/usr`, `/lib`, `/lib64`, `/bin`, `/sbin`, and
  `/etc` read-only, isolates `/tmp` and `$HOME` on empty `tmpfs` mounts, binds
  only `--workspace <dir>` (defaulting to the current directory; `/` and
  `$HOME` or its parents are rejected) and the agent's own config directory
  (when present and safe) read-write, and sets `--chdir` to the workspace.
  If the resolved agent binary lives under `$HOME`, that binary is bound
  read-only.
- **Credential & browser isolation:** masks `~/.ssh`, `~/.gnupg`, `~/.aws`,
  `~/.config/gh`, and browser profile directories (`~/.mozilla`,
  `~/.config/google-chrome`, `~/.config/chromium`, `~/.config/BraveSoftware`)
  with empty `tmpfs` mounts and refuses workspace or bind paths inside them.
- **Explicit opt-ins & dry run:** `--no-net` adds `--unshare-net` to block
  networking; `--allow-git-auth` mounts `~/.ssh`, `~/.config/gh`,
  `~/.config/git`, and `~/.gitconfig` read-only (plus `$SSH_AUTH_SOCK` when
  set) while keeping `~/.gnupg` and `~/.aws` masked; `--dry-run` prints the
  exact `bwrap` command without executing it; and `-- <args>...` forwards
  trailing arguments verbatim.
- **Boundary limits:** never assume an agent sandbox protects against a host
  kernel vulnerability or overly broad workspace paths. Inspect policies and
  status with `horneroctl assistant policy`, `horneroctl agent status`, and
  [Assistant and agents](../desktop/horneroctl.md#assistant-and-agents).

## Location and weather

With no configured location, Weather makes no location request and does not
infer your location from your IP. Entering a city sends that city name to
Open-Meteo's geocoding service, then requests the forecast for its
coordinates. Entering coordinates requests the forecast and uses Nominatim
reverse geocoding to label the location. These requests use HTTPS. The
current provider behavior is implemented in
[Weather.qml](https://github.com/HorneroOS/shell/blob/main/services/Weather.qml);
review it again before enabling any future location-detection feature.

## Lock your session

Use **Super + L** or the session menu to lock the current session. The lock
screen protects access to an already-running session; it does not encrypt a
disk, replace account security, or protect a machine whose session was left
unlocked.

## Themes and files

Hornero theme packs describe appearance. A theme card does not authorize an
unreviewed package or script. Hornero does not silently download arbitrary
wallpaper or icon assets. Use trusted package sources and review custom
configuration changes before applying them.

## Sharing diagnostics

Before publishing logs or screenshots, remove usernames, hostnames, serials,
network names, paths to private files, notification contents, and unrelated
terminal output. Share only the lines needed to reproduce the problem.

## Vulnerability disclosure

Do not report security vulnerabilities in public GitHub issues. Follow the
private reporting process in
[`SECURITY.md`](https://github.com/HorneroOS/.github/blob/main/SECURITY.md)
(or use GitHub Private Vulnerability Reporting on the affected repository
under `HorneroOS`).

For the former dotfiles wiki's machine-specific security-tool recipes, see
the [documentation disposition](../development/dotfiles-wiki-disposition.md).
