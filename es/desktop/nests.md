# Hornero Nests

Un **Hornero Nest** es un preset JSON portable y estrictamente **solo de datos**
(`schemaVersion: 1`) que empaqueta una estética y flujo de trabajo completos:
personalidad visual, tema Signal, ajustes de Chromatic, preset de layout de
barra, modo de experiencia, cara de workspaces, fondo opcional y extensiones
recomendadas.

> **Estado de release.** Hornero Nests (`nest.schema.json`, seis Nests
> iniciales y `horneroctl nest`) forman parte de la ola de paquetes `v0.3.0`
> (`hornero-shell` `2.2.0+`, `hornero-config` `0.14.0+` y `horneroctl`
> `0.3.1+`).

## Nests iniciales oficiales

En `HorneroOS/config` bajo `profiles/nests/` se incluyen seis Nests iniciales,
que también aparecen como **Quick Compositions** en
[Hornero Welcome](hornero-welcome.md):

| Id | Personalidad | Tema | Layout |
| --- | --- | --- | --- |
| `cozy-desktop` | `cozy` | `hornero-signal-night` | `hornero-left` |
| `kawaii-desktop` | `kawaii` | `jacaranda` | `dock-bottom` |
| `signal-night` | `signal` | `hornero-signal-night` | `cockpit` |
| `professional-light` | `quiet` | `hornero-signal-day` | `hornero-left` |
| `studio` | `signal` | `hornero-signal-night` | `cockpit` |
| `gaming` | `arcade` | `hornero-signal-night` | `cockpit-clear` |

Modo, cara de workspaces y extensiones recomendadas por cada Nest inicial:

- **`cozy-desktop`:** modo `everyday`, cara `morph`; `hornero-calendar`,
  `hornero-weather`, `hornero-quick-notes`.
- **`kawaii-desktop`:** modo `everyday`, cara `morph`; `hornero-capi`,
  `hornero-emoji`, `hornero-now-playing`.
- **`signal-night`:** modo `signal`, cara `plate`; `hornero-system-insight`,
  `hornero-network-scope`, `hornero-git-board`.
- **`professional-light`:** modo `focus`, cara `minimal`; `hornero-agenda`,
  `hornero-pomodoro`, `hornero-world-clock`.
- **`studio`:** modo `studio`, cara `trace`; `hornero-studio-audio`,
  `hornero-audio-deck`, `hornero-equalizer`, `hornero-metronome`.
- **`gaming`:** modo `gaming`, cara `cockpit`; `hornero-gaming-hud`,
  `hornero-game-library`, `hornero-bitin`.

## Garantías de seguridad y validación

Los Nests están diseñados para poder inspeccionarlos y compartirlos entre
máquinas sin riesgos:

- **Cero ejecución de código:** Un archivo Nest es puro JSON declarativo
  validado contra `nest.schema.json` (`additionalProperties: false`). Se
  rechazan de plano scripts, comandos de shell, fragmentos QML y claves
  desconocidas.
- **Listas permitidas estrictas para rutas y campos:** `id`, `layoutPreset` y
  los IDs de extensiones deben ser slugs `[a-z0-9-]`; `personality`,
  `experienceMode`, `workspaceFace` y `chromatic.variant` deben coincidir con
  enums fijos; y `wallpaper` rechaza rutas absolutas, saltos `..`, esquemas URI
  y metacaracteres de shell.
- **Prevalidación antes de mutar:** `horneroctl nest apply` verifica que el
  `theme` y el `layoutPreset` referenciados existan y carguen bien antes de
  tocar cualquier configuración de usuario.
- **Respaldo atómico con snapshot:** Antes de escribir cambios, `horneroctl
  nest apply` crea una instantánea de configuración (visible con `horneroctl
  config snapshot list` y restaurable con `horneroctl config snapshot
  restore`). Si el `wallpaper` opcional del Nest no está instalado en tu
  equipo, se conserva tu fondo actual con un aviso en lugar de fallar.
- **Extensiones informativas:** `recommendedExtensions` es solo una
  sugerencia; aplicar un Nest nunca descarga, marca como confiable ni activa
  plugins en silencio.

## Esquema (`schemaVersion: 1`)

Un archivo Nest válido contiene únicamente claves permitidas:

```json
{
  "schemaVersion": 1,
  "id": "cozy-desktop",
  "name": "Cozy Desktop",
  "author": "HorneroOS",
  "license": "MIT",
  "description": "Warm ceramic/graphite balance with Cozy personality.",
  "personality": "cozy",
  "theme": "hornero-signal-night",
  "chromatic": { "enabled": false, "variant": "balanced" },
  "layoutPreset": "hornero-left",
  "experienceMode": "everyday",
  "workspaceFace": "morph",
  "wallpaper": "hornero-signal-night/signal-grid-night.png",
  "recommendedExtensions": [
    "hornero-calendar",
    "hornero-weather",
    "hornero-quick-notes"
  ]
}
```

Los Nests se buscan por orden de prioridad: `HORNERO_NESTS_DIR`, luego
`$XDG_CONFIG_HOME/hornero/nests`, `$XDG_DATA_HOME/hornero/nests` y los
directorios del sistema (`/usr/share/hornero/nests`). Si guardás un
`<id>.json` válido en `$XDG_CONFIG_HOME/hornero/nests`, queda disponible por
ID y reemplaza al Nest oficial con el mismo ID.

## Inspeccionar, exportar y aplicar con `horneroctl`

Usá `horneroctl nest` para listar, inspeccionar, exportar y aplicar Nests:

```sh
horneroctl nest list
horneroctl nest list --json
horneroctl nest show cozy-desktop
horneroctl nest apply cozy-desktop --dry-run
horneroctl nest apply cozy-desktop --yes
horneroctl nest apply ./my-nest.json --dry-run
horneroctl nest export ./my-nest.json --id my-nest --name "My Nest" --dry-run
horneroctl nest export ./my-nest.json --id my-nest --name "My Nest" --yes
```

`horneroctl nest export` toma tu tema activo, personalidad, estado de
Chromatic, preset de layout, cara de workspaces, modo de experiencia y la ruta
relativa portable de tu fondo para armar un JSON compartible.

## Crear y compartir un Nest

1. Ajustá el aspecto que querés en Ajustes o mediante `horneroctl`.
2. Exportalo con `horneroctl nest export ./my-nest.json --yes` y revisá los
   campos generados (sumá `recommendedExtensions` si querés).
3. Probalo en local con `horneroctl nest apply ./my-nest.json --dry-run` o
   copialo a `~/.config/hornero/nests/`.
4. Para aportar un Nest al catálogo oficial, abrí un pull request sumando tu
   archivo JSON validado bajo `profiles/nests/` en
   [HorneroOS/config](https://github.com/HorneroOS/config).

## Guías relacionadas

- [Personalidades visuales](personalities.md) · [Temas y apariencia](appearance.md)
- [Layouts](layouts.md) · [Modos de experiencia](experience-modes.md)
- [Hornero Welcome](hornero-welcome.md) · [Perfiles e instantáneas](profiles-snapshots.md)
- [`horneroctl`](horneroctl.md)
