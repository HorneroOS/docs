# Living Desktop guide

Everything that moves, recolours or informs on the Hornero desktop, in one
place. This guide only describes what is merged on the current `main`
branches of Shell, `horneroctl` and Config. Where a capability has only
been exercised offscreen or in CI, it says so; nothing here claims a live
hardware measurement that was not made.

## Motion profiles

Four global profiles set the level, curve style and expressive extras for
the whole desktop. Change yours in **Settings → Appearance → Animations**.
The full token table lives in the
[Motion System guide](../development/motion-system.md); the user-visible
behaviour of popups is in [Popups, focus and motion](popups-and-motion.md).

| Profile | Motion | Use it for |
| --- | --- | --- |
| Expressive | Full, lively curves | Capable GPUs, showcase setups |
| Balanced | Standard, smooth curves | Daily use (factory default) |
| Performance | Reduced, snappy | Low-power devices, battery, VMs |
| Reduced Motion | Off, fades up to 90 ms | Accessibility, vestibular comfort |

**Settings → Accessibility → Reduce motion** and the GNOME
`enable-animations` setting force Reduced Motion in every mode, and the
Gaming experience mode locks motion off. See
[Experience modes](experience-modes.md).

### Workspace face: Plate or Morph

The workspace indicator has two faces. **Plate** (default) is the static
Signal plate. **Morph** is optional: the travelling plate stays a pill
across passed workspaces and its corners spring to a capsule on landing.
Select it in **Control Center → Taskbar** (`bar.workspaces.face`:
`plate` or `morph`).

- Full and Standard motion use the spring; Performance uses a short
  transition; Reduced Motion and `off` switch instantly, with no morph.
- Urgency stays legible without animation (numeral, border, accessible
  name), and hidden surfaces stop every animation: there are no timers
  or infinite loops behind it.
- Morph was verified by Shell tests and CI on `main`. It has **not** been
  measured frame-by-frame on real hardware yet, so no frame-time or
  flicker number is claimed for it.

## Cinematic wallpaper, gallery, slideshow and CC0 discovery

Open the diagonal parallelogram **Cinematic Wallpaper Gallery**
(`WallpaperGalleryWindow`) from **Settings → Appearance → Background**, by
typing `>Wallpaper` or `>wallpaper <query>` in the Launcher, via
`hornero:wallpaperGallery`, or via IPC
(`qs -c hornero ipc call wallpaper toggle`).
Wallpaper changes use GPU shader transitions (`circular`, `diagonal`,
`aperture`, `crossfade`, `scanline`) with **freeze-frame anti-flicker**
settling (`ShaderEffectSource` locks across two settle frames or an 80 ms
safety fallback before animating) and cursor, centre or thumbnail reveal
origins; Performance and Reduced Motion fall back to a plain crossfade. See
[Wallpapers](wallpapers.md).

- **Slideshow** rotates your collection or only your favourites,
  sequentially or at random, at 1, 5, 15, 30 or 60 minute intervals. It
  pauses on battery, over fullscreen windows and when every screen is
  occluded, and says why it is paused.
- **Opt-in discovery (Gallery & CLI)** searches public wallpaper sources —
  Wikimedia, Wallhaven and the CC0 collections of the Art Institute of
  Chicago, NASA and the Metropolitan Museum of Art — using a safe local
  thumbnail proxy (`horneroctl wallpaper thumb` over allowlisted HTTPS CDNs)
  and only downloads full images after explicit user action:

```sh
horneroctl wallpaper discover "patagonia" --source all --json
horneroctl wallpaper discover "andes" --source nasa --json
```

- **Attribution**: every result carries its creator, source and licence;
  check them before reuse. CC0 means no rights reserved, but the source
  credit is still shown.
- **Offline**: `horneroctl wallpaper set` and
  `horneroctl wallpaper current` never touch the network. Discovery,
  download and thumbnails only use the network when you invoke them, and
  results are cached locally under the wallpaper discovery cache.

## Chromatic, Light/Dark and Signal themes

[Hornero Chromatic](chromatic.md) builds a Signal palette from your
wallpaper, an image or a colour, with coordinated Light and Dark
previews and a per-mode variant preference, so dark and light can keep
different characters. The curated catalogue has **25 themes**; start
from [Appearance](appearance.md) and [Hornero Signal](hornero-signal.md).

## Signal shaders and media surfaces (0% idle)

Three clean-room Signal shaders render live telemetry, media scrubbing and
temporal sweep with strict pause/hidden/Reduced-Motion gating and full
software fallbacks:

- **Seekbar carrier wave (`seekbarwave.frag.qsb` / `SignalSeekBar`):**
  Animates a subtle carrier wave while media is playing and the surface is
  visible; decays to a crisp flat bar when paused, stops its
  `FrameAnimation`, and falls back to a software progress bar under
  Reduced Motion or software rendering.
- **Telemetry history curve (`historygraph.frag.qsb` / `SignalHistoryGraph`):**
  Renders up to 64 normalized samples with a `<= 700 ms` `OutCubic` shift
  only when a new sample arrives while visible (zero timers or frame loops
  when settled or hidden), with a `Shape` `CurveRenderer` software fallback.
- **Orbital seconds arc (`clocksecondarc.frag.qsb` in `OrbitalClockWeather`):**
  Sweeps a radial seconds arc with trailing phosphor glow via a `220 ms`
  `OutCubic` transition on `Time.seconds`, gated on visibility, active
  orbital mode and `!reducedMotion`, with a `PathAngleArc` software fallback.
- **Radial spectrum** in the media surfaces is backed by real audio
  values (Cava), not a decorative loop.
- **Liquid gauges** show bounded levels (volume, battery-style meters)
  and collapse to a static Signal fill under Performance and Reduced
  Motion.
- **Vinyl mode** spins album artwork only while media is playing and the
  surface is visible; pausing or hiding it stops the rotation at once.
- **10-band EQ** lives in the audio controls; **lyrics** sync to the
  playing track when the media source provides them. Without a lyrics
  source, no lyrics are shown rather than invented ones.

## Drawers, Sidebar, Dashboard tabs and IPC

Alongside **Dashboard**, **Utilities**, **OSD**, **Session**, **Launcher**
and **Layout Picker**, the **Sidebar** (Notification Center) drawer holds
grouped notifications and can be opened via
`qs -c hornero ipc call drawers toggle sidebar`, the `hornero:sidebar`
shortcut, or an inward drag from the right screen edge.

- **Hover-resize stabilization:** Switching `Controls | Tools | Window`
  tabs in Utilities, changing Dashboard tabs or clicking inside
  hover-opened popouts engages resize grace timers and a passive click
  latch so surfaces never dismiss while resizing under the pointer.
- **Dashboard tab deep-linking & popout IPC:** Jump directly to native
  (`dash`, `media`, `performance`, `weather`, `workspaces`) or extension
  Dashboard tabs, and open or inspect bar popouts deterministically over IPC:

```sh
qs -c hornero ipc call drawers dashboardTab media
qs -c hornero ipc call popouts list
qs -c hornero ipc call popouts open audio
qs -c hornero ipc call popouts status
```

## Temporal dashboard and Insights privacy

The Dashboard gathers the temporal view (clock, weather orbit and
calendar context), workspaces, media and performance summaries. Orbital
weather rings animate only while visible and permitted by your motion
profile; otherwise they show static phase marks.

**Workstation Insights** (screen-time style summaries) is local-first
and **off by default**. When you enable it, it stores only the active
application ID, a derived category, session durations and local agent
run time, on this device. It never collects keystrokes, window titles or
content, screenshots, browser history, prompts or cloud telemetry, and
it costs nothing while disabled because its timers stay gated. You can
pause it, exclude apps and export or delete the local ledger from its
settings.

## Compositor matrix (honest)

| Compositor | Status | What exists today |
| --- | --- | --- |
| Hyprland | Supported | Default session, full Shell backend |
| Niri | Supported | Scrolling session, real Shell backend |
| MangoWC | Experimental | Config, session, detection, rules/keybinds CLI |
| Sway | Experimental | Config, session, detection, rules/keybinds CLI |
| Scroll | Experimental | Config, session, detection, rules/keybinds CLI |
| Miracle-WM | Experimental | Config, session, detection; keybinds list-only |
| labwc | Experimental | Config, session, detection, rules/keybinds CLI |

For the five Experimental rows, HorneroOS provides packaged
configurations and Wayland sessions, compositor detection and the
`horneroctl compositor` rules and keybinds commands. **No live session
of those five has been verified yet**: configs parse and CI passes, but
nobody has booted them end-to-end with the Shell. Do not read them as
supported parity with Hyprland or Niri. Details:
[Wayland compositors](compositors.md).

```sh
horneroctl doctor --compositors
horneroctl compositor detect
horneroctl compositor rules list --compositor niri
```

## Extensions by edition

Editions compose the extension set: Desktop, Studio and Gaming install
different capability bundles, and the composition merges the
edition-scoped catalogue with what you installed locally. Inspect it
before assuming an extension should exist on your edition:

```sh
horneroctl plugin composition --json
horneroctl system info
```

See [Extensions](extensions.md) and [Editions](../editions/README.md).

## Updating by release wave

Waves publish to the AUR as `hornero-shell`, `hornero-config` and
`horneroctl-bin`. Update and then check what actually landed:

```sh
yay -Syu hornero-shell hornero-config horneroctl-bin
pacman -Q hornero-shell hornero-config horneroctl-bin
```

A wave is only on your machine once `pacman -Q` shows its versions; an
announced release and an installed release are different claims, and
this guide makes only the first one.

## Limits of this guide

No performance number, frame rate or battery figure is stated here,
because none was measured on real hardware for these surfaces. Live
Wayland sessions of the five Experimental compositors, AT-SPI probes on
a real session and production deployment checks remain open work, and
are labelled as such wherever they appear.
