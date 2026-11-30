# Hornero Motion System and contributor guide

The Hornero Motion System is the single motion language for `HorneroOS/shell`,
desktop backgrounds, visualizers, companions, and `PluginKit` extensions. It
extends [RFC 0001 §3.6](rfc-0001-hornero-signal.md#36-motion) and
[Signal Visual Language §11](signal-visual-language.md#11-motion-choreography)
onto a unified token, profile, shader, and lifecycle contract documented in the
[Hornero Motion System ADR](../architecture/adr-hornero-motion-system.md).

## 1. Token reference

All timings and curves resolve through `Appearance.anim`
(`config/Appearance.qml`), `Choreography`
(`components/motion/Choreography.qml`), and `PluginKit/Theme`
(`plugin/qml/Hornero/PluginKit/Theme.qml`). Never hardcode durations or
bezier arrays inside surfaces or plugins.

### Durations

Values below are base timings in ms at `durations.scale = 1.0`. Under `reduced`
motion, `Choreography.effectiveDuration()` scales timings by `0.5x` and
disables settle morphs (`0 ms`). Under `off` (`Reduced Motion` or `Gaming`
mode), every spatial duration drops to `0 ms` while pure opacity crossfades
stay capped at `90 ms`.

| Shell token | `Theme.duration` | Std | Red | Off | Role |
| --- | --- | --- | --- | --- | --- |
| `quick` | `"quick"` | `90` | `45` | `0` | Hover tint, exit |
| `brief` / `short` | `"short"` | `160` | `80` | `0` | Focus, scan-in |
| `medium` | `"medium"` | `240` | `120` | `0` | Scene fade, OKLab |
| `settleFast` | `"settleFast"` | `220` | `0` / `110`* | `0` | Tabs, hover |
| `settle` | `"settle"` | `320` | `0` / `160`* | `0` | Popout morph |
| `extended` / `long` | `"long"` | `360` | `180` | `0` | Drawer `sweep` |
| `scan` | `"scan"` | `480` | `240` | `0` | Lock clock `sweep` |
| `fade` | `"fade"` | `90` | `90` | `90` | Pure opacity fades |
| `hoverOpenDelay` | — | `120` | `120` | `120` | Hover intent delay |
| `hoverCloseGrace` | — | `240` | `240` | `240` | Trigger-gap grace |

Note: At `reduced`, `Choreography.settle` and `Choreography.settleFast` resolve
to `0 ms` (`morph` is disabled), while `Appearance.anim.durations` and
`Theme.duration` halve them (`160 ms` and `110 ms`) with `standard` curves.
`Choreography.qml` also defines editorial/welcome aliases at scale `1.0`:
`instantMs` (`90`), `microMs` (`160`), `standardMs` (`240`), `sceneMs` (`320`),
`arrivalMs` (`360`), `fadeIn` (`160`, `90` when `off`), and `reducedFadeMs`
(`90`).

### Curves and overshoot ceilings

Curves live in `Appearance.anim.curves.*` and `Theme.anim.curves.*`. Spatial
overshoot is controlled by `appearance.anim.curveStyle` (`"smooth"` default,
`"snappy"`, `"lively"`; legacy `"bouncy"` reads as `"lively"`).

| Curve | Bezier | Style | Overshoot | Allowed on |
| --- | --- | --- | --- | --- |
| `standard` | `[0.2, 0, 0, 1]` | All | `0%` | State, opacity, colour |
| `enter` | `[0.05, 0.7, 0.1, 1]` | All | `0%` | Enter, `> 200 px` |
| `exit` | `[0.3, 0, 1, 1]` | All | `0%` | Exit, popout close |
| `sweep` | `[0.65, 0, 0.35, 1]` | All | `0%` | Wipes, lock clock |
| `settle` | `[0.32, 1.24, 0.42, 1]` | `smooth` | 1.9% (`<=4%`) | Pos, size |
| `settleFast` | `[0.34, 1.3, 0.5, 1]` | `smooth` | 3.0% (`<=4%`) | Controls |
| `settle` | `[0.3, 1.4, 0.4, 1]` | `lively` | 5.3% (`<=6%`) | Pos, size |
| `settleFast` | `[0.34, 1.42, 0.5, 1]` | `lively` | 5.8% (`<=6%`) | Needle |
| `settle*` | `[0.2, 0, 0, 1]` | `snappy` | `0%` | Spatial, 0 bounce |

- **Trailing-edge stretch (`trailRatio`):** Travelling indicators (dashboard
  tabs, workspace plates) move their leading edge over `lead(ms)` (`ms`) and
  their trailing edge over `trail(ms)` (`Math.round(ms * trailRatio)`),
  clamped between `1.0` and `2.5` (default `1.6`). Only active when
  `Choreography.morph` is true (`full` / `standard`).
- **Strict spatial-only rule:** Never bind `settle` or `settleFast` to
  `opacity` or any `*color` property. Keep `settle` displacement overshoot at
  `<= 8 px` (`AnchoredSurface.qml`), and use `enter` instead of `settle` when
  travel exceeds `200 px`.

### Travel distances and stagger intervals

| Token | Std | Reduced | Off | Notes |
| --- | --- | --- | --- | --- |
| `scanTravel` / `exitTravel` | `4 px` | `4 px` | `0 px` | Anchor-side travel |
| Large sheet / notif travel | `6 px` | `4 px` | `0 px` | Drawers, new cards |
| `sceneTravelPx` | `16 px` | `4 px` | `0 px` | Welcome `SceneDeck` |
| `staggerStart` | `60 ms` | `0 ms` | `0 ms` | Pre-row delay |
| `staggerStep` / `Max` | `24 ms` / `8` | `0 ms` | `0 ms` | Popouts, home |
| `staggerStepFine` / `Max` | `16 ms` / `6` | `0 ms` | `0 ms` | Launcher rows |
| `staggerMs` | `40 ms` | `0 ms` | `0 ms` | Welcome scenes |

## 2. Profiles, transitions, origins, and expressive visuals

### Choosing one of the four global motion profiles

Configure motion in **Settings → Appearance → Animations** (and **Look**) or
via `appearance.anim` / `appearance.reducedMotion` in `shell.json`:

| Profile | Level | Curve | Wallpaper & expressive visuals |
| --- | --- | --- | --- |
| **Expressive** | `full` | `lively` | Shaders, `vinylMode`, `orbitalWeather` |
| **Balanced** | `standard` | `smooth` | Shaders on; extras opt-in (default) |
| **Performance** | `reduced` | `snappy` | `crossfade` only; no morph/stagger |
| **Reduced Motion** | `off` | `standard` | `<= 90 ms` fades only; loops off |

- **Expressive:** Best on capable GPUs and Signal showcase setups; enables
  full choreography, optional `lively` springs (`<= 6%`), all wallpaper
  transitions, `vinylMode`, and `orbitalWeather`.
- **Balanced:** Factory baseline for daily Desktop and Studio use; `smooth`
  curves (`<= 4%` overshoot), `trailRatio: 1.6`, shader wallpaper transitions,
  and opt-in ambient extras.
- **Performance:** Built for low-power devices, battery saving, and VMs; drops
  morphs and stagger, keeps `4 px` travel + fade, and forces lightweight
  `crossfade` wallpaper switches.
- **Reduced Motion:** Built for accessibility and vestibular comfort. Turning
  on **Settings → Accessibility → Reduce motion** (`appearance.reducedMotion`)
  or setting GNOME `org.gnome.desktop.interface enable-animations` to `false`
  forces `Reduced Motion` immediately. `Gaming` mode also locks motion to `off`.

### Wallpaper transition styles

When changing wallpapers in **Settings → Appearance → Background** or via
`horneroctl wallpaper set <path> --yes`, the `#version 440` shader
`wallpapertransition.frag.qsb` composites the outgoing and incoming textures
across five styles:

| Style | Visual motion | Performance / Off |
| --- | --- | --- |
| `circular` | Radial iris from reveal origin | `crossfade` (`<= 90 ms`) |
| `diagonal` | La Plata diagonal sweep | `crossfade` (`<= 90 ms`) |
| `aperture` | Shutter blade expansion from origin | `crossfade` (`<= 90 ms`) |
| `crossfade` | Direct opacity blend between images | Kept (`<= 90 ms`) |
| `scanline` | Broadcast horizontal raster wipe | `crossfade` (`<= 90 ms`) |

### Reveal origins

Radial and directional transitions (`circular`, `aperture`, `diagonal`) take a
normalized reveal origin:

- **`cursor`:** Starts at the current pointer coordinates when triggered by a
  live pointer gesture on compositors that expose cursor coordinates.
- **`center`:** Starts from screen center (`0.5, 0.5`). Used as the clean
  default when triggered from the CLI (`horneroctl wallpaper set`) or when the
  active compositor (`Niri` event stream) does not supply pointer coordinates.
- **`thumbnail`:** Starts from the center of the clicked wallpaper card in
  Control Center, connecting selection directly to the desktop behind it.

### Optional expressive visuals (`vinylMode` and `orbitalWeather`)

Two optional visual modes enrich media and weather surfaces when the active
profile permits motion (`Expressive` or explicit opt-in under `Balanced`):

- **`vinylMode`:** Renders spinning album artwork inside `VinylDisc` while
  media playback is active (`playing && visible && !reducedMotion`). Pauses
  rotation immediately on pause, cover occlusion, or `Reduced Motion`.
- **`orbitalWeather`:** Animates orbital telemetry rings in `RadarOrbit` for
  weather/environment views. Automatically falls back to static phase marks
  under `Performance` and `Reduced Motion`, and pauses whenever the surface is
  not visible.

## 3. Authoring shell UI and plugins

### Shell primitives (`qs.components.motion`)

First-party QML under `modules/` and `components/` imports
`qs.components.motion` and binds every animation to `Choreography`:

```qml
import QtQuick
import qs.components.motion

Item {
    id: card

    property real targetOffset: 0
    property bool active: false

    x: targetOffset
    opacity: active ? 1 : 0

    Behavior on x {
        MotionAnim { kind: "settle" }
    }

    Behavior on opacity {
        FadeAnim { leaving: !card.active }
    }
}
```

Use `Stagger` for scan-in row reveals inside anchored surfaces or lists
(pass `step: Choreography.staggerStepFine` and
`maxRows: Choreography.staggerMaxFine` for dense Launcher-style lists):

```qml
Stagger {
    id: rowStagger
    dx: 0
    dy: 1
}

// Call after content loads; returns 0 cleanly when Choreography.stagger is false.
Component.onCompleted: rowStagger.play(contentContainer)
```

### Motion and data-visualization components

Use the Motion System's shared components instead of hand-rolling timers,
opacity loops, or custom shaders:

- **`AnimatedNumber`:** Smoothly interpolates numeric readouts over
  `Choreography.brief` / `standard` with tabular `IBM Plex Mono` digits, and
  snaps directly to the target value when `Choreography.reducedMotion` is true.
  Keep real-time meters faithful to
  [Signal Visual Language §6.2](signal-visual-language.md) where instant
  updates are required.
- **`CrossfadeImage`:** Transitions between image sources (album art, previews,
  wallpapers) using `FadeAnim` (`<= 90 ms` under `Reduced Motion`) and cleans
  up the previous texture on completion.
- **`TactileLayer`:** Provides subtle press/hover feedback layered over
  Signal surfaces (`quick` `90 ms`, `standard` / `enter` curves, never `settle`
  on colour or opacity).
- **`LiquidGauge`:** Displays bounded level metrics using
  `liquidwave.frag.qsb`. Wave motion runs only while visible and transitioning,
  and collapses to a static Signal fill under `Performance` and `Reduced Motion`.
- **`RadarOrbit`:** Renders orbital weather or spatial status rings (`orbitalWeather`)
  with visibility- and reduced-motion-gated rotation.
- **`AnimatedBarChart`:** Animates bar height/width changes with `settle` or
  `enter` spatial transitions (`<= 8 px` overshoot ceiling) while keeping data
  labels crisp and readable from frame 1.
- **`VinylDisc`:** Renders media art in `vinylMode`. Its continuous rotation
  binds strictly to `visible && playing && !Choreography.reducedMotion` so
  pausing playback or hiding the surface yields zero frame wakeups.

### PluginKit (`Hornero.PluginKit` `Theme` helpers)

Third-party extensions must never import internal `qs.*` singletons. Use
`Theme` from `Hornero.PluginKit` (`import Hornero.PluginKit 1.0`):

```qml
import QtQuick
import Hornero.PluginKit 1.0

Item {
    id: widget

    property bool expanded: false
    property bool activeLoop: false

    implicitHeight: expanded ? 120 : 48

    Behavior on implicitHeight {
        NumberAnimation {
            duration: Theme.duration("settle")
            easing.type: Easing.BezierSpline
            easing.bezierCurve: Theme.anim.curves.settle
        }
    }

    RotationAnimation on rotation {
        from: 0
        to: 360
        duration: 4000
        loops: Animation.Infinite
        running: widget.visible && widget.activeLoop && !Theme.reducedMotion
    }
}
```

Key `PluginKit` rules (see [Interaction contract](interaction-contract.md)):

- Always use `Theme.duration("quick" | "short" | "medium" | "long" | "scan" |
  "settleFast" | "settle" | "fade")` and `Theme.anim.curves.<name>`.
- Check `Theme.motionLevel` (`full`, `standard`, `reduced`, `off`) and
  `Theme.reducedMotion` before starting any non-essential motion.
- Use `UiPopover` and `UiTooltip` for popups; never compute screen coordinates
  or animate popup windows manually.
- Read `Theme.glowEnabled` instead of drawing custom glow effects.

### Passing `test_motion_adoption.py` and `test_idle_budget.py`

Before opening a pull request on `HorneroOS/shell`, verify both static and
offscreen contracts:

1. **No `settle` on opacity or colour (`test_motion_adoption.py`):**
   `Behavior on opacity`, `Behavior on color`, and `Behavior on *Color` must
   use `enter`, `exit`, or `standard` (or `FadeAnim`). Using `kind: "settle"`
   or `curves.settle*` on opacity/colour fails `test_settle_never_on_opacity_or_colour`.
2. **Overshoot and `trailRatio` invariants (`test_motion_adoption.py`):**
   Never change `settleSmooth` (`<= 4%`), `settleLively` (`<= 6%`), or
   `trailRatio` clamping (`1.0`–`2.5`) without updating the declared overshoot
   values and running the offscreen render test.
3. **No always-running sub-second timers (`test_idle_budget.py`):**
   Any `Timer` with `repeat: true` and `interval < 1000` (or a dynamic
   expression) must bind `running:` to an explicit condition, never `running: true`.
4. **Gate every `Animation.Infinite` (`test_idle_budget.py`):**
   Every `NumberAnimation`, `SequentialAnimation`, `ParallelAnimation`,
   `ColorAnimation`, or `RotationAnimation` with `loops: Animation.Infinite`
   must declare `running: <visibility && playback && !reducedMotion>`. Omitting
   `running` or setting `running: true` fails `test_infinite_animations_are_gated`.
5. **Run the checks locally:**

```bash
pytest tests/test_motion_adoption.py tests/test_idle_budget.py
```

## 4. Pixel-art companions and Reduced Motion

Data-only companions (`pluginKit: 6`, `dataOnly: true`) declare sprite geometry
and animation reels in `companion.json` without executable QML (see
[Companion authoring guide](companion-authoring.md)).

### Crisp pixel-art scaling (`canvas.pixelArt: true`)

For pixel-art characters, set `"pixelArt": true` inside the `canvas` object in
`companion.json`:

```json
{
  "canvas": {
    "width": 64,
    "height": 64,
    "pixelArt": true,
    "anchors": {
      "ground": [32, 60],
      "center": [32, 34]
    }
  }
}
```

When `canvas.pixelArt` is `true`, the native sprite renderer sets
`smooth: false` on the companion's `Image` layers so sprites scale with crisp
nearest-neighbor pixels instead of bilinear blur. Omit `pixelArt` (or set it
to `false`) for painterly or vector-derived sprites that require `smooth: true`.

### Reduced Motion for companions

Both `CompanionFramePlayer.qml` and legacy `Player.qml` honor global
Reduced Motion automatically:

- When `Appearance.anim.reduced` is `true`, the renderer stops `frameTimer`
  (`running` becomes `false`), holds the sprite on frame `0` (or the reel's
  declared `reducedMotionFrame`), and consumes zero idle CPU.
- Non-looping reaction reels (`greet`, `approve`, `celebrate`) still emit
  `finished()` via `Qt.callLater` so companion state machines return cleanly
  to `idle` without freezing.

## Related documents

- [ADR: Hornero Motion System architecture](../architecture/adr-hornero-motion-system.md)
- [Popups, focus and motion](../desktop/popups-and-motion.md)
- [Interaction contract for extension authors](interaction-contract.md)
- [PluginKit 4: the extension platform](pluginkit-platform.md)
- [Create your own desktop companion](companion-authoring.md)
