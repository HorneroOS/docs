# Wallpapers

Open the **Cinematic Wallpaper Gallery** from the Launcher with
`>wallpaper` or `>Wallpaper` (or `>wallpaper <query>` to filter right away),
from **Settings → Appearance → Background**, via the
`hornero:wallpaperGallery` shortcut, or through IPC
(`qs -c hornero ipc call wallpaper toggle`). A wallpaper is only the image
behind your windows: by default it never changes interface colours. Colours
come from the selected [theme](appearance.md), so you can pair any image
with any theme. To derive colours from a wallpaper on purpose, use
[Hornero Chromatic](chromatic.md).

> **Release status.** Wallpaper-independent colours arrived with
> [Hornero Signal](hornero-signal.md) and ship in `v0.2.0` (ISO and Desktop
> QCOW2) as well as `main`/AUR. Earlier ISOs up to `v0.2.0-preview32` generated
> shell colours from the wallpaper.

## Cinematic Wallpaper Gallery and GPU reveals

The unified `WallpaperGalleryWindow` renders a diagonal parallelogram
carousel (plus grid and list views) over the live desktop so reveal
transitions remain visible behind it:

- **Tabs and filters:** Switch between **Local**, **Favorites**, and
  **Discover**, filter by text or resolution (`All`, `1080p`, `4K`), target a
  specific monitor or all screens, and toggle slideshow playback.
- **Freeze-frame anti-flicker reveals:** Switching wallpapers uses GPU shader
  transitions (`circular`, `diagonal`, `aperture`, `crossfade`, `scanline`).
  Before starting the reveal, the shell freezes source and destination
  `ShaderEffectSource` frames across two settle frames (with an 80 ms safety
  fallback) so loading or scaling the next image never flickers mid-sweep.
  Reduced Motion falls back to a 90 ms fade.
- **Launcher and IPC:** Typing `>wallpaper` or `>Wallpaper` (or
  `>wallpaper <query>`) in the Launcher opens the gallery directly rather than
  embedding a duplicate strip. Script or bind actions with
  `qs -c hornero ipc call wallpaper open` (or `close`, `toggle`, `next`,
  `prev`, `random`, and `status`).

## Set a local wallpaper

The CLI applies an image already present on your machine. Preview the action
first, then confirm it:

```sh
horneroctl wallpaper current
horneroctl wallpaper set "$HOME/Pictures/Wallpapers/night.jpg" --dry-run
horneroctl wallpaper set "$HOME/Pictures/Wallpapers/night.jpg" --yes
```

`horneroctl wallpaper current` prints the resolved current image. `set`
replaces the wallpaper pointer that the shell watches and refreshes the lock
screen backdrop; it never changes a colour. The path can be any readable
file.

## Wallpapers that ship with HorneroOS

- **Signal Night and Signal Day** use procedural wallpapers drawn from the
  theme colours — a drafting grid, the La Plata diagonal and registration
  marks — rendered on your machine from SVG sources under the project's MIT
  license. Signal High Contrast reuses the Night wallpaper.
- **Hornero Originals** each ship one licensed photograph of the place they
  are named after: Buenos Aires Nocturno, Cuyo, Fin del Mundo, Iberá,
  Iguazú, Pampa, Patagonia, Quebrada and Sierras. They are Wikimedia Commons
  images under CC BY 2.0 or CC BY-SA 4.0; creator, source and license are
  recorded in Config's
  [wallpaper credits](https://github.com/HorneroOS/config/blob/main/profiles/themes/WALLPAPER-CREDITS.md)
  and installed under `/usr/share/licenses/hornero-config/`.
- **Community ports** name an optional wallpaper collection, looked up in
  `~/Pictures/Wallpapers/<collection>/` or
  `~/.local/share/hornero/wallpapers/<collection>/`; they do not bundle
  images.

Packaged wallpapers install under `/usr/share/hornero/wallpapers/`.

![An empty desktop over the Patagonia wallpaper: snow peaks and a
glacier above a still lake at dusk, with the top and bottom shell bars
visible.](https://www.horneroos.com/captures/cap-theme-05.png)

*The Patagonia Original applied. The photograph's creator, source and
licence are recorded in Config's wallpaper credits, linked above.
Running-desktop capture from the maintainer's machine,
19 November 2026.*

The retired Hornero Dark, Light and 199X artwork is no longer shipped.

## Optional and personal wallpaper collections

The public [dotfiles repository](https://github.com/ulises-jeremias/dotfiles/tree/main/home/dot_local/share/hornero/wallpapers)
contains optional wallpaper artwork for personal Arch workstations. When the
optional wallpaper profile is applied, images are linked under
`~/Pictures/Wallpapers/<collection>/`. They remain user media and are not
redistributed by the Hornero Config package.

The website keeps these collections distinct: browse the
[theme catalogue](https://horneroos.com/themes), the
[photographic wallpaper gallery](https://horneroos.com/wallpapers) and the
[Showroom](https://horneroos.com/showroom). Captions identify photographs,
original artwork, concept renders and running-desktop screenshots by their
actual provenance; desktop captures taken before Hornero Signal are labelled
as showing the previous appearance.

## Opt-in CC0 and open discovery

By default, Hornero stays offline and never downloads wallpapers in the
background (`horneroctl wallpaper set` and `horneroctl wallpaper current` make
zero network requests). When you explicitly search via
`horneroctl wallpaper discover` or open the **Discover** tab in the
Wallpaper Gallery, you can browse public sources — **Wikimedia**,
**Wallhaven**, and the CC0/Public Domain collections of the **Art Institute
of Chicago**, **NASA**, and **The Met**:

```sh
horneroctl wallpaper discover "patagonia" --source all --json
```

- **Safe local thumbnail proxy:** Remote thumbnails are fetched on demand by
  `horneroctl wallpaper thumb` only from allowlisted HTTPS CDNs and cached
  locally before display.
- **Explicit download only:** No full-resolution image is downloaded until you
  explicitly choose and confirm it in the gallery or run
  `horneroctl wallpaper download`.

## When a theme wallpaper is unavailable

A theme's manifest can name a default image and a wallpaper collection
without shipping the image. If that media is not present, the theme still
applies; choose an installed image, point the CLI at a local file, or use
the opt-in **Discover** tab to fetch one yourself.

To inspect wallpaper metadata for every installed theme:

```sh
horneroctl appearance theme list --full
horneroctl appearance theme show hornero-signal-night
```

The theme and wallpaper manifests are maintained in
[HorneroOS/config](https://github.com/HorneroOS/config/tree/main/profiles/themes).
