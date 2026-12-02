# Use the desktop

Hornero's desktop is built around the Quickshell session. A bar or rail gives
quick access to workspaces and shell actions; the launcher opens apps and
commands; the Dashboard brings together desktop summaries; and the Control
Center contains persistent system and shell settings.

## Find a task

| Task | Guide |
| --- | --- |
| Use the First Flight tour, Explore hub, and What's New | [Hornero Welcome](hornero-welcome.md) |
| Use motion, wallpapers, media and Insights together | [Living Desktop guide](living-desktop.md) |
| Understand the Hornero Signal look | [Hornero Signal](hornero-signal.md) |
| Pick a coordinated look | [Themes and appearance](appearance.md) |
| Adjust corner feel, borders, and surface character | [Visual personalities](personalities.md) |
| Apply or share a complete data-only look preset | [Hornero Nests](nests.md) |
| Colour the desktop from a wallpaper or a colour | [Hornero Chromatic](chromatic.md) |
| Find a setting in the Control Center | [Control Center map](control-center.md) |
| Install, update or remove an extension | [Extensions](extensions.md) |
| Change how the desktop behaves: Focus, Signal, Gaming | [Experience modes](experience-modes.md) |
| Capture, apply, and sync universal workspace configurations | [Profiles and snapshots](profiles-snapshots.md) |
| Change or understand a wallpaper | [Wallpapers](wallpapers.md) |
| Choose or troubleshoot a session compositor | [Wayland compositors](compositors.md) |
| Understand popups, Escape and reduced motion | [Popups, focus and motion](popups-and-motion.md) |
| Move between rails, bars, islands, or docks | [Layouts](layouts.md) |
| Lock, restart, or shut down the desktop session | [Session menu](session-menu.md) |
| Use the keyboard efficiently | [Shortcuts](shortcuts.md) |
| Open files or launch applications | [Everyday apps](everyday-apps.md) |
| Discover, install, and manage applications | [Hornero Apps](hornero-apps.md) |
| Learn how the configured applications fit together | [Apps and workflows](../applications/README.md) |
| Open a Settings page or automate a change | [horneroctl](horneroctl.md) |
| Update the system and understand recovery limits | [Updates and recovery: no system rollback yet](updates-and-rollback.md) |
| Boot a main or fallback kernel | [Kernel and fallback boot](kernel-and-fallback.md) |

## Desktop surfaces

- **Launcher** searches applications and offers shell actions.
- **Dashboard** collects useful desktop information without replacing
  dedicated applications.
- **Control Center** groups connectivity, media, appearance, shell, and system
  controls.
- **Layout Picker** previews bar topology before a layout is selected.
- **Notifications, OSD, and session menu** have different jobs: notifications
  keep actionable events, the OSD echoes short-lived hardware changes, and the
  [session menu](session-menu.md) contains lock and power actions.
- **Companion** is a small shell character, not a source of system activity.

These surfaces are part of the shell package. Their implementation and
keyboard focus contracts live in the [Shell repository](https://github.com/HorneroOS/shell/tree/main/docs).

HorneroOS Desktop is Wayland-first. Hyprland is the default compositor;
[Niri is also supported](compositors.md) as a scrolling Wayland compositor
option with compositor-specific capability boundaries. The same Hornero
Shell identity spans both backends where capabilities are implemented.

## Configuration boundaries

Use Control Center for supported interactive settings and `horneroctl` for
scripts and diagnostics. `horneroctl config paths` reports which user files
are active; `horneroctl config validate` checks the materialized shell config.
The [configuration repository](https://github.com/HorneroOS/config) owns
factory defaults. Keep personal changes under your user configuration rather
than editing packaged files.
