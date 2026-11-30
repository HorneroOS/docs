# ADR: Hornero Motion System architecture

- **Status:** Accepted
- **Date:** 2026-11-29
- **Authority:** Extends [RFC 0001 §3.6](../development/rfc-0001-hornero-signal.md#36-motion)
  and [Signal Visual Language §11](../development/signal-visual-language.md#11-motion-choreography)

## Context

HorneroOS already ships a Signal motion foundation in `HorneroOS/shell`:
`config/AppearanceConfig.qml` persists user motion knobs (`curveStyle`,
`trailRatio`, `durations.scale`, `reducedMotion`), `config/Appearance.qml`
derives `Appearance.anim` (`Curves`, `durations`, `effectiveLevel`, `reduced`,
`spatial`), `config/SystemMotion.qml` tracks `org.gnome.desktop.interface
enable-animations`, `components/motion/Choreography.qml` resolves surface
timings and stagger delays, and `PluginKit/Theme` (`Theme.anim`,
`Theme.duration`, `Theme.motionLevel`, `Theme.reducedMotion`) exposes the
same tokens to extensions.

As HorneroOS expands to richer desktop responsiveness (animated wallpaper
transitions with directional reveal origins, tactile feedback layers,
telemetry gauges, media disc visuals, and pixel-art companions), three risks
emerge:

1. **Fragmented animation definitions:** Ad-hoc `NumberAnimation` blocks,
   per-widget timers, or competing motion frameworks bypass `Appearance.anim`
   and break global Reduced Motion and Experience Mode switches.
2. **Idle CPU and GPU drain:** Always-running sub-second timers, un-gated
   `Animation.Infinite` loops, or continuous fragment shaders burn battery and
   CPU when a window or widget is hidden or idle.
3. **License contamination:** Importing external AGPL-3.0 shell widgets,
   shader effects, or animation libraries would conflict with `HorneroOS/shell`
   (`GPL-3.0-only` runtime, `MIT` docs/tests/scripts) and `HorneroOS/plugins`
   (`MIT`-compatible packages).

## Options evaluated

| Option | Architecture | Idle / a11y | License | Verdict |
| --- | --- | --- | --- | --- |
| A: Separate kit | Parallel API | Splits `Appearance` | Clean-room | Rejected |
| B: 3rd-party port | External code | Mixed / unverified | AGPL-3.0 | Rejected |
| C: Signal Motion | Extends Signal | Single gate | Clean-room | **Selected** |

**Why Option A is rejected:** Creating a second animation singleton outside
`Appearance.anim` and `Choreography.qml` would fracture Experience Modes
(`focus`, `everyday`, `signal`, `gaming`, `studio`), break `test_motion_adoption.py`,
and force extension authors to track two competing token contracts.

**Why Option B is rejected:** Importing or adapting AGPL-3.0 shell code, shader
effects, or QML helpers introduces unacceptable license incompatibility across
`HorneroOS/shell` (`GPL-3.0-only`) and `HorneroOS/plugins`.

## Decision

HorneroOS adopts **Option C: the Hornero Motion System**, a single consolidated
motion language extending `Appearance.anim` (`config/Appearance.qml`),
`Choreography` (`components/motion/Choreography.qml`), and `PluginKit/Theme`
(`plugin/qml/Hornero/PluginKit/Theme.qml`), governed by six architectural
contracts.

### 1. Single consolidated motion foundation

All native shell surfaces, wallpaper transitions, visualizers, data displays,
and PluginKit extensions resolve timing, curves, travel distances, and reduced
motion from one pipeline:

```text
appearance.reducedMotion / SystemMotion (gsettings enable-animations)
  + Experience mode (focus | everyday | signal | gaming | studio)
  + Global Motion Profile (Expressive | Balanced | Performance | Reduced Motion)
        │
        ▼
Appearance.anim (config/Appearance.qml)
  ├── effectiveLevel: full | standard | reduced | off
  ├── curves: standard, enter, exit, sweep, settle, settleFast
  └── durations: quick, short, medium, long, scan, settleFast, settle, fade
        │
        ├── Shell surfaces ──▶ Choreography + MotionAnim / FadeAnim / Stagger
        └── Extensions ──────▶ PluginKit/Theme (Theme.anim, Theme.duration)
```

Hardcoded durations and inline custom easing curves are forbidden in shell
surfaces and discouraged in extensions.

### 2. Four global motion profiles

To give users clear control without exposing raw Bezier math, the Motion
System groups global motion behavior into four profiles that configure
`Appearance.anim` levels, curve personalities, shader effects, and expressive
visuals:

| Profile | Level | Curve | Shaders & extras | Use |
| --- | --- | --- | --- | --- |
| `Expressive` | `full` | `lively` | Shaders, vinyl, orbit | High craft |
| `Balanced` | `standard` | `smooth` | Shaders; extras opt-in | Default |
| `Performance` | `reduced` | `snappy` | `crossfade`; no morph | Low power |
| `Reduced Motion` | `off` | `standard` | Loops off; `<= 90 ms` | A11y / Game |

Profile rules preserve existing guardrails:

- Enabling `appearance.reducedMotion` or disabling `org.gnome.desktop.interface
  enable-animations` (`SystemMotion`) forces `Reduced Motion` (`off`) across
  every profile and Experience Mode.
- `Gaming` mode locks `motion` to `off` (`services/experience.js` `LOCKED`).
- Per-knob adjustments in Control Center (`durations.scale`, `curveStyle`,
  `trailRatio`) continue to work on top of the selected profile.

### 3. Signal overshoot ceilings

Spatial settle curves remain bounded by `HorneroOS/shell`'s verified numeric
ceilings in `config/Appearance.qml` and `tests/test_motion_adoption.py`:

- **`smooth` (factory default):** `settleSmooth` (`[0.32, 1.24, 0.42, 1]`,
  `1.9%` overshoot) and `settleFastSmooth` (`[0.34, 1.3, 0.5, 1]`, `3.0%`
  overshoot) MUST stay `<= 4%` (`0.04`).
- **`lively` (instrument-needle spring):** `settleLively` (`[0.3, 1.4, 0.4, 1]`,
  `5.3%` overshoot) and `settleFastLively` (`[0.34, 1.42, 0.5, 1]`, `5.8%`
  overshoot) MUST stay `<= 6%` (`0.06`). Legacy `"bouncy"` values normalize to
  `"lively"`.
- **`snappy`:** Resolves to `standard` (`[0.2, 0, 0, 1]`, `0%` overshoot).
- **Spatial-only invariant:** `settle` and `settleFast` may animate position,
  size, or shape only, never `opacity` or `color`. `AnchoredSurface.qml` caps
  overshoot displacement at `<= 8 px`, and travel above `200 px` uses `enter`
  rather than `settle`.

### 4. Compiled `#version 440` `.frag.qsb` shader pipeline

GPU-accelerated visual effects follow the Qt 6 RHI ShaderEffect pattern already
established in `HorneroOS/shell/assets/shaders/` (`clearinkhalo.frag.qsb`,
`opacitymask.frag.qsb`):

1. **Source format:** Shaders are authored in Vulkan-compatible `#version 440`
   GLSL using explicit uniform buffers (`layout(std140, binding = 0) uniform buf`)
   with `qt_Matrix`, `qt_Opacity`, and `layout(binding = 1+) uniform sampler2D`
   bindings.
2. **Offline compilation:** Sources compile ahead of time with Qt Shader Baker
   (`qsb`) into `.frag.qsb` binaries checked into `assets/shaders/` alongside
   their `.frag` sources. Runtime compilation and inline GLSL strings are never
   used.
3. **Motion System shaders:**
   - `wallpapertransition` (`wallpapertransition.frag` / `.frag.qsb`):
     Transitions between outgoing and incoming wallpaper textures across five
     styles (`circular`, `diagonal`, `aperture`, `crossfade`, `scanline`) and
     three reveal origins (`cursor`, `center`, `thumbnail`).
   - `parallelogrammask` (`parallelogrammask.frag` / `.frag.qsb`): Applies
     clean anti-aliased skewed geometry masks for Signal cards, media frames,
     and reveal wipes without per-frame CPU clipping paths.
   - `liquidwave` (`liquidwave.frag` / `.frag.qsb`): Renders dynamic wave
     level fills for `LiquidGauge` while value changes or active playback are
     visible.
4. **Graceful fallback:** Under `Performance`, `Reduced Motion`, or missing
   hardware shader capability, surfaces fall back to `<= 90 ms` opacity
   crossfades or static Signal fills with zero visual breakage.

### 5. Zero-idle-cost lifecycle rule

Every animated element, shader effect, and frame player must produce zero CPU
and GPU wakeups while idle, hidden, paused, or suppressed:

- **Static enforcement (`tests/test_idle_budget.py`):**
  - Repeating `Timer` blocks with `interval < 1000` ms (or non-literal
    expressions) must gate `running:` on active/visible state; `running: true`
    is forbidden.
  - Every `NumberAnimation`, `SequentialAnimation`, `ParallelAnimation`,
    `ColorAnimation`, and `RotationAnimation` using `Animation.Infinite` must
    bind `running:` to an explicit visibility, activity, and motion gate (never
    `true` or omitted).
  - Hardware polling probes (`gpuUsage`, `sensors`, `storage`) stay behind
    `due()` cadence checks in `services/SystemUsage.qml`.
- **Measured budget:** `scripts/perf-signal-deck.sh --max-cpu` enforces the
  idle CPU threshold on a live compositor.
- **Component & companion lifecycle:** Visualizers (`VinylDisc`, `RadarOrbit`,
  `LiquidGauge`, `AnimatedBarChart`), transition wrappers (`AnimatedNumber`,
  `CrossfadeImage`, `TactileLayer`), and `CompanionFramePlayer` pause timers
  and shaders when `visible` is false, paused, or `Reduced Motion` is active.
  Pixel-art companions declare `canvas.pixelArt: true` so sprite rendering
  sets `smooth: false` for crisp nearest-neighbor edges and holds frame `0`
  (or `reducedMotionFrame`) under `Reduced Motion`.

### 6. Compositor coordination (Hyprland & Niri)

`HorneroOS/shell/services/Compositor.qml` defines the capability boundary
between Shell motion and Wayland compositors (`HorneroOS/config`):

- **Separation of concerns:** Hyprland (`desktop/hypr/hyprland.lua.d/animations*.lua`,
  managed via `horneroctl hypr animations ...`) and Niri
  (`desktop/niri/config.kdl` `animations { ... }`) own window, workspace, and
  column motion. `HorneroOS/shell` owns layer-shell surfaces, popouts, bars,
  notifications, lock reveal, and wallpaper transitions.
- **Fullscreen and gaming suppression:** `Compositor.hasFullscreenOnFocusedOutput()`
  feeds `Experience` policy and `BackgroundConfig.Video` (`pauseOnFullscreen`,
  `pauseOnGameMode`) so background videos, companions, and ambient shaders pause
  during fullscreen or gaming sessions.
- **Honest origin fallback:** On Hyprland, pointer/cursor queries and window
  metadata can seed `cursor` or `thumbnail` reveal origins; on Niri (`niri msg
  --json event-stream`) or CLI-triggered wallpaper swaps where cursor geometry
  is unavailable, `wallpapertransition` degrades cleanly to `center` instead of
  faking compositor-specific APIs.

### 7. Clean-room license boundary

`HorneroOS/shell`'s runtime (`shell.qml`, `modules/`, `services/`, `config/`,
`utils/`, `components/`, `assets/`, `plugin/`, `extras/`, `presets/`) is
licensed under `GPL-3.0-only`, and `HorneroOS/docs`, `tests/`, and `scripts/`
are licensed under `MIT`.

- **No AGPL-3.0 code imported:** Zero AGPL-3.0 shell widgets, QML components,
  animation engines, or GLSL shaders may be copied, vendored, or adapted into
  any HorneroOS repository.
- **Original clean-room implementation:** All `#version 440` shaders
  (`wallpapertransition`, `parallelogrammask`, `liquidwave`), motion helpers,
  and visual components (`AnimatedNumber`, `CrossfadeImage`, `TactileLayer`,
  `LiquidGauge`, `RadarOrbit`, `AnimatedBarChart`, `VinylDisc`) are original
  Hornero code written directly against Qt 6 / Quickshell APIs and Signal
  design tokens, matching the clean-room rule already recorded in
  `HorneroOS/shell/NOTICE`.

## Consequences

- Contributors have one canonical authoring guide
  ([Motion system guide](../development/motion-system.md)) covering tokens,
  profiles, components, shaders, and companion pixel-art rules.
- Static CI gates (`test_motion_adoption.py` and `test_idle_budget.py`) catch
  overshoot regressions, `settle` on opacity/colour, and ungated idle loops
  before code reaches a compositor.
- Adding a new shader requires checking in both the `#version 440` `.frag`
  source and its `qsb`-compiled `.frag.qsb` binary under `assets/shaders/`, plus
  verifying `Reduced Motion` fallback behavior.

## References

- [Motion system & contributor authoring guide](../development/motion-system.md)
- [RFC 0001 — Hornero Signal](../development/rfc-0001-hornero-signal.md)
- [Signal Visual Language](../development/signal-visual-language.md)
- [Interaction contract for extension authors](../development/interaction-contract.md)
- [Companion authoring guide](../development/companion-authoring.md)
- [Shell compositor integration](https://github.com/HorneroOS/shell/blob/main/docs/COMPOSITORS.md)
