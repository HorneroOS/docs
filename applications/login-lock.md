# Lock screen and login

The lock screen and login screen run at different points in a session.
Hyprlock locks an active Hyprland session. SDDM (`hornero-greeter`) or
`greetd` (`hornero-greeter-greetd`) displays the login screen before a
session starts.

## Lock the session

Press **Super + L** to request a lock from Hornero Shell. Hypridle handles
idle timers in the configured session and may request a lock before display
power or sleep actions. The host must have the corresponding Hyprland tools
and system services installed.

![The locked session screen: a large clock and date over a dark
background, a password field in a small panel, and a notifications
card that stays unreadable until unlock.](https://www.horneroos.com/captures/cap-lock-01.png)

*The session lock screen (Hyprlock) on the maintainer's machine —
their username is the one shown. This is the lock screen, not the
login greeter. Capture, 19 November 2026.*

If the screen does not lock, check the Shell and Hyprland session first:

```sh
horneroctl doctor
horneroctl shell logs --lines 100
```

Do not run a second locker in parallel with the active session locker.

![Settings, Lock screen page with switches for hiding notifications
while locked, recolouring the logo, fingerprint unlock with an attempt
count, the brand hairline, the 12-hour clock and the lock panel
width.](https://www.horneroos.com/captures/cap-cc-12.png)

*Settings → Lock Screen: privacy, fingerprint and appearance of the
next lock. Running-desktop capture from the maintainer's machine,
19 November 2026.*

## Hornero Greeter

[HorneroOS/greeter](https://github.com/HorneroOS/greeter) ships the Hornero
Signal login screen as two separate AUR packages that can coexist on the same
system:

- **`hornero-greeter` (`1.6.0+`):** An SDDM Qt 6 theme (`sddm.service`).
- **`hornero-greeter-greetd` (`0.5.0+`):** A native Qt 6/QML Wayland greeter
  (`hornero-greetd-greeter`) for `greetd` (`greetd.service`) running fullscreen
  under `cage`.

Both share the same Hornero Signal palette, Javi greeting, channel-based
account picker, and keyboard/accessibility contract. Do not restart an active
display manager (`sddm` or `greetd`) from inside a running graphical session.

### SDDM (`hornero-greeter`)

HorneroOS ISO installations ship SDDM with `hornero-greeter` enabled. On an
existing Arch system, install `hornero-greeter` (`yay -S hornero-greeter`);
it installs `/etc/sddm.conf.d/10-hornero.conf` to select the `hornero` theme
without overwriting `/etc/sddm.conf`.

Put local overrides in `/usr/share/sddm/themes/hornero/theme.conf.user`. To
preview theme changes without logging out:

```sh
sddm-greeter-qt6 --test-mode --theme /usr/share/sddm/themes/hornero
```

### `greetd` (`hornero-greeter-greetd`)

`hornero-greeter-greetd` speaks the `greetd-ipc(7)` protocol directly and
runs fullscreen under `cage` (`-s` enabled so VT switching stays available).

1. **Install the package** (pulls in `greetd`, `cage`, `qt6-base`,
   `qt6-declarative`, `qt6-wayland`, and `ttf-ibm-plex`):

   ```sh
   yay -S hornero-greeter-greetd
   ```

2. **Install the greeter PAM stack** so `cage` receives a `logind` seat
   session via `pam_systemd.so` (Arch's `greetd` package only ships
   `/etc/pam.d/greetd`, not `/etc/pam.d/greetd-greeter`):

   ```sh
   sudo install -m644 \
     /usr/share/doc/hornero-greeter-greetd/greetd-greeter.pam.example \
     /etc/pam.d/greetd-greeter
   ```

3. **Configure `/etc/greetd/config.toml`** to invoke
   `/usr/bin/hornero-greetd-session` as the `greeter` user. That wrapper
   creates a private `XDG_RUNTIME_DIR` and `XDG_CACHE_HOME`, then starts
   `cage -s -- env QT_QPA_PLATFORM=wayland /usr/bin/hornero-greetd-greeter`:

   ```toml
   [terminal]
   vt = 1

   [default_session]
   command = "/usr/bin/hornero-greetd-session"
   user = "greeter"
   ```

   See `/usr/share/doc/hornero-greetd-greeter/config.toml.example` for the
   annotated template.

#### Session discovery and priority (`greetd`)

`hornero-greetd-greeter` discovers sessions from
`<datadir>/wayland-sessions/*.desktop` (plus `xsessions` when enabled). Stable
sessions always appear before experimental ones, and an experimental session is
never chosen as the default:

1. HorneroOS Desktop
2. HorneroOS Hyprland, then HorneroOS Niri, then HorneroOS Gaming and
   HorneroOS Competitive Gaming
3. Standalone Hyprland, Niri, Wayland gaming/`gamescope`, other Wayland
   sessions, and X11 sessions
4. Any session marked `experimental` (shown last with an `EXPERIMENTAL` chip)

#### Switching between SDDM and `greetd`

Because `hornero-greeter` and `hornero-greeter-greetd` install disjoint files,
both packages can stay installed together while `systemd` controls which
display manager starts at boot.

To switch from SDDM to `greetd` (verify `/etc/pam.d/greetd-greeter` and
`/etc/greetd/config.toml` first, then run from a TTY or reboot to apply):

```sh
sudo systemctl disable sddm.service
sudo systemctl enable greetd.service
```

To switch back from `greetd` to SDDM:

```sh
sudo systemctl disable greetd.service
sudo systemctl enable sddm.service
```

#### Troubleshooting `greetd`

- **`No backend was able to open a seat`:** `/etc/pam.d/greetd-greeter` is
  missing or lacks `pam_systemd.so`. Install `greetd-greeter.pam.example` as
  shown above.
- **`XDG_RUNTIME_DIR is not set`:** `/etc/greetd/config.toml` is invoking
  `cage` or `hornero-greetd-greeter` directly instead of
  `/usr/bin/hornero-greetd-session`.
- **Disconnected state (`GREETD_SOCK` missing):** `hornero-greetd-greeter`
  was launched outside `greetd`.
- **Blank screen or login failure:** Press **Ctrl + Alt + F2** (enabled by
  `cage -s`) to open a TTY and check `journalctl -b -u greetd --no-pager`.

See [release status](https://horneroos.com/releases),
[installation status](https://horneroos.com/install), and the
[greeter repository](https://github.com/HorneroOS/greeter) before installing
or upgrading login components.
