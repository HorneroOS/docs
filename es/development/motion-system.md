# Sistema de Movimiento Hornero y guía para colaboradores

> Traducción al español rioplatense de la
> [versión en inglés](../../development/motion-system.md), que es la canónica.

El Sistema de Movimiento Hornero es el lenguaje único de movimiento para
`HorneroOS/shell`, fondos de escritorio, visualizadores, compañeros y
extensiones `PluginKit`. Extiende la
[RFC 0001 §3.6](rfc-0001-hornero-signal.md#36-movimiento) y
[Signal Visual Language §11](signal-visual-language.md) sobre un contrato
unificado de tokens, perfiles, shaders y ciclo de vida documentado en la
[ADR del Sistema de Movimiento Hornero (en inglés)](../../architecture/adr-hornero-motion-system.md).

## 1. Referencia de tokens

Todos los tiempos y curvas se resuelven mediante `Appearance.anim`
(`config/Appearance.qml`), `Choreography`
(`components/motion/Choreography.qml`) y `PluginKit/Theme`
(`plugin/qml/Hornero/PluginKit/Theme.qml`). Nunca fijes duraciones ni
arreglos Bézier a mano dentro de superficies o plugins.

### Duraciones

Los valores de abajo son tiempos base en ms con `durations.scale = 1.0`. En modo
`reduced`, `Choreography.effectiveDuration()` escala los tiempos a `0.5x` y
desactiva los morphs `settle` (`0 ms`). En `off` (`Reduced Motion` o modo
`Gaming`), todas las duraciones espaciales bajan a `0 ms`, mientras que los
fundidos puros de opacidad quedan acotados a `90 ms`.

| Token | `Theme.duration` | Std | Red | Off | Rol |
| --- | --- | --- | --- | --- | --- |
| `quick` | `"quick"` | `90` | `45` | `0` | Tinte hover, salida |
| `brief` / `short` | `"short"` | `160` | `80` | `0` | Foco, scan-in |
| `medium` | `"medium"` | `240` | `120` | `0` | Fundido, OKLab |
| `settleFast` | `"settleFast"` | `220` | `0` / `110`* | `0` | Pestañas, hover |
| `settle` | `"settle"` | `320` | `0` / `160`* | `0` | Morph de popout |
| `extended` / `long` | `"long"` | `360` | `180` | `0` | Barrido `sweep` |
| `scan` | `"scan"` | `480` | `240` | `0` | Reloj de bloqueo |
| `fade` | `"fade"` | `90` | `90` | `90` | Fundidos opacidad |
| `hoverOpenDelay` | — | `120` | `120` | `120` | Demora de hover |
| `hoverCloseGrace` | — | `240` | `240` | `240` | Gracia al salir |

Nota: En `reduced`, `Choreography.settle` y `Choreography.settleFast` resuelven
a `0 ms` (`morph` desactivado), mientras `Appearance.anim.durations` y
`Theme.duration` los reducen a la mitad (`160 ms` y `110 ms`) con curvas
`standard`. `Choreography.qml` también define alias editoriales y de Welcome a
escala `1.0`: `instantMs` (`90`), `microMs` (`160`), `standardMs` (`240`), `sceneMs`
(`320`), `arrivalMs` (`360`), `fadeIn` (`160`, `90` en `off`) y
`reducedFadeMs` (`90`).

### Curvas y techos de sobreimpulso

Las curvas viven en `Appearance.anim.curves.*` y `Theme.anim.curves.*`. El
sobreimpulso espacial se controla con `appearance.anim.curveStyle` (`"smooth"`
por defecto, `"snappy"`, `"lively"`; el valor legado `"bouncy"` se lee como
`"lively"`).

| Curva | Bézier | Estilo | Sobreimpulso | Permitido en |
| --- | --- | --- | --- | --- |
| `standard` | `[0.2, 0, 0, 1]` | Todos | `0%` | Estado, opacidad, color |
| `enter` | `[0.05, 0.7, 0.1, 1]` | Todos | `0%` | Entrada, `> 200 px` |
| `exit` | `[0.3, 0, 1, 1]` | Todos | `0%` | Salida, cierre popout |
| `sweep` | `[0.65, 0, 0.35, 1]` | Todos | `0%` | Barridos, reloj |
| `settle` | `[0.32, 1.24, 0.42, 1]` | `smooth` | 1.9% (`<=4%`) | Pos, tamaño |
| `settleFast` | `[0.34, 1.3, 0.5, 1]` | `smooth` | 3.0% (`<=4%`) | Controles |
| `settle` | `[0.3, 1.4, 0.4, 1]` | `lively` | `5.3%` (`<= 6%`) | Pos, tamaño |
| `settleFast` | `[0.34, 1.42, 0.5, 1]` | `lively` | `5.8%` (`<= 6%`) | Aguja |
| `settle*` | `[0.2, 0, 0, 1]` | `snappy` | `0%` | Espacial, sin rebote |

- **Estiramiento del borde posterior (`trailRatio`):** Los indicadores que
  viajan (pestañas del dashboard, placa de workspace) mueven su borde
  delantero en `lead(ms)` (`ms`) y su borde posterior en `trail(ms)`
  (`Math.round(ms * trailRatio)`), acotado entre `1.0` y `2.5` (`1.6` por
  defecto). Solo corre cuando `Choreography.morph` está activo (`full` o
  `standard`).
- **Regla estricta solo-espacial:** Nunca enlaces `settle` ni `settleFast` a
  `opacity` ni a ninguna propiedad `*color`. Mantené el sobreimpulso de
  desplazamiento de `settle` en `<= 8 px` (`AnchoredSurface.qml`), y usá
  `enter` en lugar de `settle` cuando el recorrido supere los `200 px`.

### Distancias de viaje e intervalos de escalonado (stagger)

| Token | `standard` | `reduced` | `off` | Notas |
| --- | --- | --- | --- | --- |
| `scanTravel` / `exitTravel` | `4 px` | `4 px` | `0 px` | Viaje al ancla |
| Viaje de hojas / avisos | `6 px` | `4 px` | `0 px` | Cajones, tarjetas |
| `sceneTravelPx` | `16 px` | `4 px` | `0 px` | `SceneDeck` Welcome |
| `staggerStart` | `60 ms` | `0 ms` | `0 ms` | Demora fila 0 |
| `staggerStep` / `Max` | `24 ms` / `8` | `0 ms` | `0 ms` | Popouts, Dashboard |
| `staggerStepFine` / `Max` | `16 ms` / `6` | `0 ms` | `0 ms` | Filas Launcher |
| `staggerMs` | `40 ms` | `0 ms` | `0 ms` | Escenas de Welcome |

## 2. Perfiles, transiciones, orígenes y visuales expresivos

### Cómo elegir uno de los cuatro perfiles globales de movimiento

Configurá el movimiento en **Ajustes → Appearance → Animations** (y **Look**) o
desde `appearance.anim` / `appearance.reducedMotion` en `shell.json`:

| Perfil | Nivel | Curva | Fondos y extras expresivos |
| --- | --- | --- | --- |
| **Expressive** | `full` | `lively` | Shaders, `vinylMode`, `orbitalWeather` |
| **Balanced** | `standard` | `smooth` | Shaders; extras opt-in (defecto) |
| **Performance** | `reduced` | `snappy` | Solo `crossfade`; sin morph |
| **Reduced Motion** | `off` | `standard` | Fundidos `<= 90 ms`; bucles off |

- **Expressive:** Ideal en GPUs capaces y vidrieras Signal; habilita la
  coreografía completa, resorte `lively` opcional (`<= 6%`), todas las
  transiciones de fondo, `vinylMode` y `orbitalWeather`.
- **Balanced:** Base de fábrica para Desktop y Studio diarios; curvas `smooth`
  (`<= 4%` de sobreimpulso), `trailRatio: 1.6`, shaders de fondo activos y
  extras ambientales opt-in.
- **Performance:** Pensado para hardware de bajo consumo, batería o VMs; quita
  morphs y escalonado, deja `4 px` + fundido y fuerza cambios de fondo tipo
  `crossfade`.
- **Reduced Motion:** Pensado para accesibilidad y confort vestibular. Activar
  **Ajustes → Accessibility → Reduce motion** (`appearance.reducedMotion`) o
  fijar `org.gnome.desktop.interface enable-animations` en `false` en GNOME
  fuerza `Reduced Motion` al instante. Modo `Gaming` también bloquea en `off`.

### Estilos de transición de fondo de pantalla

Al cambiar de fondo en **Ajustes → Appearance → Background** o con
`horneroctl wallpaper set <ruta> --yes`, el shader `#version 440`
`wallpapertransition.frag.qsb` compone las texturas saliente y entrante en
cinco estilos:

| Estilo | Movimiento visual | `Performance` / `Off` |
| --- | --- | --- |
| `circular` | Iris radial desde el origen | `crossfade` (`<= 90 ms`) |
| `diagonal` | Barrido en diagonal La Plata | `crossfade` (`<= 90 ms`) |
| `aperture` | Obturador desde el origen | `crossfade` (`<= 90 ms`) |
| `crossfade` | Mezcla directa de opacidad | Se mantiene (`<= 90 ms`) |
| `scanline` | Barrido horizontal tipo raster | `crossfade` (`<= 90 ms`) |

### Orígenes de revelado

Las transiciones radiales y direccionales (`circular`, `aperture`, `diagonal`)
toman un origen normalizado:

- **`cursor`:** Arranca en las coordenadas actuales del puntero cuando se
  dispara con un gesto vivo sobre compositores que exponen esa posición.
- **`center`:** Arranca desde el centro de la pantalla (`0.5, 0.5`). Es el
  respaldo limpio cuando se dispara por CLI (`horneroctl wallpaper set`) o
  cuando el compositor activo (stream de eventos de `Niri`) no entrega
  coordenadas del cursor.
- **`thumbnail`:** Arranca desde el centro de la tarjeta de fondo clickeada en
  el Centro de control, conectando la selección directo con el escritorio.

### Visuales expresivos opcionales (`vinylMode` y `orbitalWeather`)

Dos modos visuales opcionales enriquecen media y clima cuando el perfil activo
habilita movimiento (`Expressive` o activación explícita en `Balanced`):

- **`vinylMode`:** Dibuja la tapa del álbum girando dentro de `VinylDisc`
  mientras la reproducción está activa (`playing && visible && !reducedMotion`).
  Frena el giro al instante al pausar, ocultar la superficie o activar
  `Reduced Motion`.
- **`orbitalWeather`:** Anima anillos orbitales de telemetría en `RadarOrbit`
  para vistas de clima/entorno. Pasa automáticamente a marcas de fase estáticas
  en `Performance` y `Reduced Motion`, y se pausa apenas deja de estar visible.

## 3. Autoría en Shell y plugins

### Primitivas del Shell (`qs.components.motion`)

El código QML propio bajo `modules/` y `components/` importa
`qs.components.motion` y ata toda animación a `Choreography`:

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

Usá `Stagger` para revelados escalonados de filas en superficies ancladas o
listas (pasá `step: Choreography.staggerStepFine` y
`maxRows: Choreography.staggerMaxFine` en listas densas como el Launcher):

```qml
Stagger {
    id: rowStagger
    dx: 0
    dy: 1
}

// Llamalo al cargar; devuelve 0 si Choreography.stagger es false.
Component.onCompleted: rowStagger.play(contentContainer)
```

### Componentes de movimiento y visualización de datos

Usá los componentes compartidos del Sistema de Movimiento en lugar de armar
temporizadores manuales, bucles de opacidad o shaders sueltos:

- **`AnimatedNumber`:** Interpola lecturas numéricas sobre
  `Choreography.brief` / `standard` con dígitos tabulares en `IBM Plex Mono`,
  y salta directo al valor final cuando `Choreography.reducedMotion` es
  verdadero. Mantené actualizaciones instantáneas en medidores en vivo según
  [Signal Visual Language §6.2](signal-visual-language.md).
- **`CrossfadeImage`:** Cambia entre fuentes de imagen (tapas, vistas previas,
  fondos) usando `FadeAnim` (`<= 90 ms` en `Reduced Motion`) y libera la
  textura anterior al terminar.
- **`TactileLayer`:** Da feedback sutil de presión y hover sobre superficies
  Signal (`quick` `90 ms`, curvas `standard` / `enter`, nunca `settle` sobre
  color u opacidad).
- **`LiquidGauge`:** Muestra métricas acotadas con `liquidwave.frag.qsb`. El
  oleaje corre solo mientras está visible y en transición, y colapsa a un
  relleno estático Signal en `Performance` y `Reduced Motion`.
- **`RadarOrbit`:** Renderiza anillos orbitales de clima o estado espacial
  (`orbitalWeather`) con rotación condicionada por visibilidad y movimiento
  reducido.
- **`AnimatedBarChart`:** Anima cambios de ancho o altura de barras con
  transiciones espaciales `settle` o `enter` (tope de `<= 8 px` de
  sobreimpulso) manteniendo las etiquetas nítidas desde el primer cuadro.
- **`VinylDisc`:** Renderiza arte multimedia en `vinylMode`. Su rotación
  continua se enlaza a `visible && playing && !Choreography.reducedMotion`
  para que pausar u ocultar la vista genere cero despertares.

### PluginKit (helpers de movimiento de `Hornero.PluginKit` `Theme`)

Las extensiones de terceros nunca deben importar singletons internos `qs.*`.
Usá `Theme` desde `Hornero.PluginKit` (`import Hornero.PluginKit 1.0`):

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

Reglas clave de `PluginKit` (mirá el
[Contrato de interacción](interaction-contract.md)):

- Usá siempre `Theme.duration("quick" | "short" | "medium" | "long" | "scan" |
  "settleFast" | "settle" | "fade")` y `Theme.anim.curves.<nombre>`.
- Consultá `Theme.motionLevel` (`full`, `standard`, `reduced`, `off`) y
  `Theme.reducedMotion` antes de iniciar movimiento no esencial.
- Usá `UiPopover` y `UiTooltip` para popups; nunca calcules coordenadas de
  pantalla ni animes ventanas popover manualmente.
- Leé `Theme.glowEnabled` en vez de dibujar efectos de brillo a mano.

### Cómo pasar `test_motion_adoption.py` y `test_idle_budget.py`

Antes de abrir un PR en `HorneroOS/shell`, verificá ambos contratos estáticos
y offscreen:

1. **Nunca `settle` en opacidad o color (`test_motion_adoption.py`):**
   `Behavior on opacity`, `Behavior on color` y `Behavior on *Color` deben
   usar `enter`, `exit` o `standard` (o `FadeAnim`). Usar `kind: "settle"` o
   `curves.settle*` en opacidad o color hace fallar
   `test_settle_never_on_opacity_or_colour`.
2. **Invariantes de sobreimpulso y `trailRatio` (`test_motion_adoption.py`):**
   No cambies `settleSmooth` (`<= 4%`), `settleLively` (`<= 6%`) ni el acotado
   de `trailRatio` (`1.0`–`2.5`) sin actualizar los valores declarados y
   correr la prueba de render offscreen.
3. **Sin temporizadores sub-segundo siempre encendidos (`test_idle_budget.py`):**
   Cualquier `Timer` con `repeat: true` e `interval < 1000` (o una expresión
   dinámica) tiene que atar `running:` a una condición explícita, nunca
   `running: true`.
4. **Controlá cada `Animation.Infinite` (`test_idle_budget.py`):**
   Todo `NumberAnimation`, `SequentialAnimation`, `ParallelAnimation`,
   `ColorAnimation` o `RotationAnimation` con `loops: Animation.Infinite` debe
   declarar `running: <visibilidad && reproducción && !reducedMotion>`. Omitir
   `running` o fijar `running: true` hace fallar
   `test_infinite_animations_are_gated`.
5. **Corré los chequeos en local:**

```bash
pytest tests/test_motion_adoption.py tests/test_idle_budget.py
```

## 4. Compañeros pixel-art y movimiento reducido

Los compañeros solo-datos (`pluginKit: 6`, `dataOnly: true`) declaran la
geometría de sus sprites y tiras de animación en `companion.json` sin QML
ejecutable (mirá la [guía de compañeros](companion-authoring.md)).

### Escalado nítido pixel-art (`canvas.pixelArt: true`)

Para personajes pixel-art, definí `"pixelArt": true` dentro del objeto
`canvas` en `companion.json`:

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

Cuando `canvas.pixelArt` es `true`, el renderizador nativo fija
`smooth: false` sobre las capas `Image` del compañero para escalar con
píxeles nítidos por vecino más cercano en lugar de desenfoque bilineal. Omití
`pixelArt` (o dejalo en `false`) para sprites pictóricos o vectoriales que
necesiten `smooth: true`.

### Movimiento reducido en compañeros

Tanto `CompanionFramePlayer.qml` como el `Player.qml` legado respetan el
movimiento reducido global automáticamente:

- Cuando `Appearance.anim.reduced` es `true`, el renderizador detiene
  `frameTimer` (`running` pasa a `false`), mantiene el sprite en el cuadro
  `0` (o en el `reducedMotionFrame` declarado de la tira) y consume cero CPU en
  reposo.
- Las tiras de reacción de una sola pasada (`greet`, `approve`, `celebrate`)
  siguen emitiendo `finished()` vía `Qt.callLater` para que la máquina de
  estados vuelva limpia a `idle` sin quedar trabada.

## Documentos relacionados

- [ADR: arquitectura del Sistema de Movimiento Hornero (en inglés)](../../architecture/adr-hornero-motion-system.md)
- [Popups, foco y movimiento](../desktop/popups-and-motion.md)
- [Contrato de interacción para autores de extensiones](interaction-contract.md)
- [PluginKit 4: la plataforma de extensiones](pluginkit-platform.md)
- [Creá tu propio compañero de escritorio](companion-authoring.md)
