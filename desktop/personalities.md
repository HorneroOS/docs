# Visual personalities

A **visual personality** shapes how Hornero Shell surfaces *feel* — corner
softness, border weight, surface framing, atmosphere balance, chip style, and
default motion curve bias — without changing your theme colours, wallpaper, or
bar layout.

> **Release status.** Visual personalities (`appearance.personality`) and the
> **`Cozy + Signal`** factory default arrive with `hornero-shell` `2.0.0+`,
> `hornero-config` `0.12.0+`, and `horneroctl` `0.2.10+` (the `v0.2.1` package
> wave). Earlier `v0.2.0` ISOs used fixed Signal corner radii and borders.

## The six personalities

Hornero defines six closed personality IDs. **`cozy`** is the factory default,
delivering the `Cozy + Signal` look out of the box:

| Id | Surface | Rounding | Border | Curve bias | Suggested face |
| --- | --- | --- | --- | --- | --- |
| `cozy` | `ceramic` | `1.25×` | `1 px` | `smooth` | `morph` |
| `signal` | `instrument` | `1.00×` | `1 px` | `smooth` | `plate` |
| `kawaii` | `pill` | `1.60×` | `1 px` | `lively` | `morph` |
| `quiet` | `minimal` | `1.15×` | `1 px` | `smooth` | `minimal` |
| `neo` | `bezel` | `0.75×` | `1 px` | `snappy` | `trace` |
| `arcade` | `pixel` | `0.50×` | `2 px` | `snappy` | `cockpit` |

What each personality emphasizes:

- **`cozy` (Cozy + Signal, default):** Warm ceramic balance with slightly
  softer corners, rounded chips, gentle lamp warmth, and zero scanlines.
- **`signal`:** Aerospace and Dieter Rams instrument precision — `3 / 5 / 8 px`
  base corners at `1.0×` scale, crisp `1 px` hairlines, bezel chips, and
  restrained ambient lighting.
- **`kawaii`:** Playful warmth with rounder `pill` geometry, `kawaii` chips,
  livelier settle curves, and a stronger mascot and lamp presence.
- **`quiet`:** Calm editorial minimalism with soft corners, light borders,
  `soft` chips, zero grain, zero scanlines, and reduced visual chrome.
- **`neo`:** Sharp geometric frames with tighter corners, strong structural
  outlines, `snappy` motion curves, and subtle scanline readiness.
- **`arcade`:** Tactile retro-instrument geometry with stepped `0.5×` corners,
  `2 px` bezels (dropped to `1 px` in High Contrast), `snappy` curves, and
  phosphor/scanline allowance on dark themes.

## How personalities compose orthogonally

`appearance.personality` is a non-destructive presentation layer on top of
your existing choices:

- **Themes and Chromatic:** All 25 [Signal themes](appearance.md) and
  [Hornero Chromatic](chromatic.md) palettes stay untouched. Switching
  personality never overwrites your palette or wallpaper.
- **Bar layouts and workspace faces:** All 16 [layouts](layouts.md) work with
  every personality. Each personality names a `suggestedWorkspaceFace` (`morph`,
  `plate`, `minimal`, `trace`, or `cockpit`), offered as an optional suggestion
  rather than silently overwriting `bar.workspaces.face`.
- **Experience modes and motion profiles:** Experience modes (`Focus`,
  `Everyday`, `Signal`, `Gaming`, `Studio`) and global motion profiles
  (`Expressive`, `Balanced`, `Performance`, `Reduced Motion`) remain in
  control. Accessibility guardrails still win: **High Contrast** forces crisp
  `1 px` borders and opaque grounds, and **Reduce Motion** forces `snappy`
  curves with `0 ms` spatial transitions.
- **Shaders, plugins, and greeter:** `VisualTokens` feeds the active
  personality to Shell GPU shaders and software fallbacks alike, `PluginKit`
  exposes `Theme.personality` and `Theme.personalityMeta` to all 37 official
  [extensions](extensions.md), and the SDDM/`greetd` greeter mirrors the same
  six personalities via `theme.conf` or `HORNERO_GREETER_PERSONALITY`.

## Choose a personality

You can switch personalities interactively or from a terminal:

- **Control Center:** Open **Settings → Appearance → Visual personality** and
  click any of the six options. If your current workspace indicator differs
  from the personality's suggestion, an inline **Use \<face\> indicator**
  button lets you adopt it in one click.
- **Hornero Welcome:** In **First Flight → Make It Yours**, try personalities
  alone or inside starter [Hornero Nests](nests.md) on the live miniature
  desktop stage, with atomic **Revert** and **Apply & Keep** protection. See
  [Hornero Welcome](hornero-welcome.md).
- **Terminal (`horneroctl`):**

```sh
horneroctl appearance personality get
horneroctl appearance personality get --json
horneroctl appearance personality set signal --dry-run
horneroctl appearance personality set kawaii --yes
```

Mutating calls update `appearance.personality` atomically in `shell.json` while
preserving every other key. Existing `shell.json` files that omit
`appearance.personality` default to `"cozy"` automatically without needing a
config migration.

## Related guides

- [Hornero Nests](nests.md) · [Themes and appearance](appearance.md)
- [Hornero Signal](hornero-signal.md) · [Hornero Welcome](hornero-welcome.md)
- [Living Desktop guide](living-desktop.md) · [`horneroctl`](horneroctl.md)
