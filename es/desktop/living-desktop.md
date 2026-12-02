# Guía del Living Desktop

Todo lo que se mueve, se recolorea o te informa en el escritorio Hornero,
en un solo lugar. Esta guía describe únicamente lo mergeado en las ramas
`main` actuales de Shell, `horneroctl` y Config. Donde una capacidad solo
se ejercitó offscreen o en CI, lo dice; acá no se afirma ninguna medición
en hardware real que no se haya hecho.

## Perfiles de Motion

Cuatro perfiles globales definen el nivel, el estilo de curvas y los
extras expresivos de todo el escritorio. Cambialo en
**Ajustes → Apariencia → Animaciones**. La tabla completa de tokens está
en la [guía del Motion System](../development/motion-system.md); el
comportamiento visible de los popups está en
[Popups, foco y movimiento](popups-and-motion.md).

| Perfil | Movimiento | Usalo para |
| --- | --- | --- |
| Expressive | Completo, curvas lively | GPUs capaces, setups de vidriera |
| Balanced | Standard, curvas smooth | Uso diario (default de fábrica) |
| Performance | Reducido, snappy | Equipos de bajo consumo, batería, VMs |
| Reduced Motion | Apagado, fades ≤ 90 ms | Accesibilidad, confort vestibular |

**Ajustes → Accesibilidad → Reducir movimiento** y el ajuste GNOME
`enable-animations` fuerzan Reduced Motion en todos los modos, y el modo
de experiencia Gaming bloquea el movimiento en apagado. Mirá
[Modos de experiencia](experience-modes.md).

### Cara de workspaces: Plate o Morph

El indicador de workspaces tiene dos caras. **Plate** (default) es la
placa Signal estática. **Morph** es opcional: la placa viajera se
mantiene como píldora sobre los workspaces que pasa y sus esquinas
resortan a cápsula al aterrizar. Elegila en
**Centro de control → Barra de tareas** (`bar.workspaces.face`:
`plate` o `morph`).

- El movimiento Full y Standard usa el resorte; Performance usa una
  transición corta; Reduced Motion y `off` cambian al instante, sin morph.
- La urgencia se sigue leyendo sin animación (número, borde, nombre
  accesible), y las superficies ocultas frenan toda animación: no hay
  timers ni loops infinitos detrás.
- Morph se verificó con tests de Shell y CI en `main`. Todavía **no** se
  midió cuadro a cuadro en hardware real, así que no se afirma ningún
  número de frame-time ni de flicker.

## Wallpaper cinematográfico, galería, slideshow y descubrimiento CC0

Abrí la **Galería Cinemática de Fondos** diagonal en paralelogramo
(`WallpaperGalleryWindow`) desde **Ajustes → Apariencia → Fondo**,
escribiendo `>Wallpaper` o `>wallpaper <consulta>` en el Lanzador, mediante
`hornero:wallpaperGallery` o por IPC
(`qs -c hornero ipc call wallpaper toggle`). Los cambios de fondo usan
transiciones con shaders GPU (`circular`, `diagonal`, `aperture`,
`crossfade`, `scanline`) con estabilización **freeze-frame anti-parpadeo**
(`ShaderEffectSource` bloqueado durante dos cuadros de asentamiento o un
respaldo seguro de 80 ms antes de animar) y origen de revelado en el cursor,
el centro o la miniatura; Performance y Reduced Motion caen a un crossfade
simple. Mirá [Fondos](wallpapers.md).

- **Slideshow** rota tu colección o solo tus favoritos, en orden o al
  azar, cada 1, 5, 15, 30 o 60 minutos. Se pausa con batería, sobre
  ventanas en pantalla completa y cuando todas las pantallas están
  ocluidas, y dice por qué se pausó.
- **Descubrimiento opcional (Galería y CLI)** busca en fuentes públicas de
  wallpapers —Wikimedia, Wallhaven y las colecciones CC0 del Art Institute
  of Chicago, la NASA y el Metropolitan Museum of Art— mediante un proxy
  local seguro de miniaturas (`horneroctl wallpaper thumb` sobre CDNs HTTPS
  permitidos) y descarga imágenes completas solo tras una acción explícita:

```sh
horneroctl wallpaper discover "patagonia" --source all --json
horneroctl wallpaper discover "andes" --source nasa --json
```

- **Atribución**: cada resultado trae su creador, fuente y licencia;
  revisalos antes de reutilizar. CC0 significa sin derechos reservados,
  pero el crédito de la fuente se muestra igual.
- **Offline**: `horneroctl wallpaper set` y
  `horneroctl wallpaper current` nunca tocan la red. El descubrimiento,
  la descarga y las miniaturas solo usan la red cuando los invocás, y
  los resultados se cachean localmente en la caché de descubrimiento.

## Chromatic, Light/Dark y temas Signal

[Hornero Chromatic](chromatic.md) construye una paleta Signal desde tu
wallpaper, una imagen o un color, con previews Light y Dark coordinadas
y una preferencia de variante por modo, así dark y light pueden tener
caracteres distintos. El catálogo curado tiene **25 temas**; empezá por
[Apariencia](appearance.md) y [Hornero Signal](hornero-signal.md).

## Shaders Signal y superficies de medios (0 % en reposo)

Tres shaders Signal clean-room dibujan telemetría en vivo, búsqueda de
medios y barrido temporal con bloqueo estricto cuando están en pausa, ocultos
o con Reduced Motion, más respaldos por software completos:

- **Onda portadora del seekbar (`seekbarwave.frag.qsb` / `SignalSeekBar`):**
  Anima una onda sutil mientras el medio suena y la superficie es visible;
  decae a una barra plana al pausar, detiene su `FrameAnimation` y recurre
  a una barra de progreso por software en Reduced Motion o renderizado
  software.
- **Curva de historial de telemetría (`historygraph.frag.qsb` / `SignalHistoryGraph`):**
  Renderiza hasta 64 muestras normalizadas con desplazamiento suave
  `OutCubic` (`<= 700 ms`) solo al llegar una muestra nueva mientras es
  visible (cero timers o loops de cuadros en reposo u oculto), con respaldo
  por software mediante `Shape` `CurveRenderer`.
- **Arco orbital de segundos (`clocksecondarc.frag.qsb` en `OrbitalClockWeather`):**
  Barre un arco radial de segundos con estela de fósforo mediante una
  transición `OutCubic` de `220 ms` sobre `Time.seconds`, habilitado solo
  con visibilidad, modo orbital activo y sin Reduced Motion, con respaldo
  `PathAngleArc` por software.
- **Espectro radial** en las superficies de medios se respalda en valores
  de audio reales (Cava), no en un loop decorativo.
- **Medidores liquid** muestran niveles acotados (volumen, batería) y
  colapsan a un relleno Signal estático en Performance y Reduced Motion.
- **Modo vinyl** gira la tapa del álbum solo mientras el medio suena y
  la superficie es visible; pausar u ocultarla frena la rotación.
- **EQ de 10 bandas** vive en los controles de audio; las **letras** se
  sincronizan con el tema en curso cuando la fuente de medios las
  provee. Sin fuente de letras, no se muestra ninguna en vez de
  inventarla.

## Cajones, Sidebar, pestañas del Dashboard e IPC

Junto con **Dashboard**, **Utilities**, **OSD**, **Session**, **Launcher**
y **Layout Picker**, el cajón **Sidebar** (Centro de notificaciones) agrupa
las notificaciones y se abre con
`qs -c hornero ipc call drawers toggle sidebar`, el atajo
`hornero:sidebar` o deslizando hacia adentro desde el borde derecho.

- **Estabilización hover-resize:** Cambiar entre las pestañas
  `Controls | Tools | Window` en Utilities, cambiar de pestaña en el
  Dashboard o hacer clic dentro de popouts abiertos por hover activa
  temporizadores de gracia por redimensionado y un latch pasivo de clic
  para que la superficie no se cierre al cambiar de tamaño bajo el puntero.
- **Acceso directo a pestañas del Dashboard e IPC de popouts:** Saltá directo
  a pestañas nativas (`dash`, `media`, `performance`, `weather`,
  `workspaces`) o de extensiones del Dashboard, y abrí o inspeccioná
  popouts de barra de forma determinista por IPC:

```sh
qs -c hornero ipc call drawers dashboardTab media
qs -c hornero ipc call popouts list
qs -c hornero ipc call popouts open audio
qs -c hornero ipc call popouts status
```

## Dashboard temporal y privacidad de Insights

El Dashboard reúne la vista temporal (reloj, órbita de clima y contexto
de calendario), workspaces, medios y resúmenes de rendimiento. Los
anillos orbitales de clima se animan solo mientras son visibles y tu
perfil de Motion lo permite; si no, muestran marcas de fase estáticas.

**Workstation Insights** (resúmenes tipo screen-time) es local-first y
está **apagado por default**. Cuando lo activás, guarda únicamente el ID
de la aplicación activa, una categoría derivada, duraciones de sesión y
tiempo de agentes locales, en este equipo. Nunca recolecta pulsaciones,
títulos ni contenido de ventanas, capturas, historial del navegador,
prompts ni telemetría en la nube, y no cuesta nada mientras está
apagado porque sus timers quedan bloqueados. Podés pausarlo, excluir
apps y exportar o borrar el registro local desde sus ajustes.

## Matriz de compositores (honesta)

| Compositor | Estado | Qué existe hoy |
| --- | --- | --- |
| Hyprland | Soportado | Sesión default, backend completo de Shell |
| Niri | Soportado | Sesión de columnas, backend real de Shell |
| MangoWC | Experimental | Config, sesión, detección, CLI de reglas/keybinds |
| Sway | Experimental | Config, sesión, detección, CLI de reglas/keybinds |
| Scroll | Experimental | Config, sesión, detección, CLI de reglas/keybinds |
| Miracle-WM | Experimental | Config, sesión, detección; keybinds solo lectura |
| labwc | Experimental | Config, sesión, detección, CLI de reglas/keybinds |

En las cinco filas Experimentales, HorneroOS provee configuraciones y
sesiones Wayland empaquetadas, detección del compositor y los comandos
de reglas y keybinds de `horneroctl compositor`. **Todavía no se
verificó ninguna sesión viva de esos cinco**: las configs parsean y CI
pasa, pero nadie los booteó de punta a punta con la Shell. No los leas
como paridad soportada con Hyprland o Niri. Detalle:
[Compositores Wayland](compositors.md).

```sh
horneroctl doctor --compositors
horneroctl compositor detect
horneroctl compositor rules list --compositor niri
```

## Extensiones por edición

Las ediciones componen el conjunto de extensiones: Desktop, Studio y
Gaming instalan paquetes de capacidades distintos, y la composición
fusiona el catálogo por edición con lo que instalaste localmente.
Revisala antes de suponer que una extensión debería existir en tu
edición:

```sh
horneroctl plugin composition --json
horneroctl system info
```

Mirá [Extensiones](extensions.md) y [Ediciones](../editions/README.md).

## Actualización por ola de release

Las olas se publican en AUR como `hornero-shell`, `hornero-config` y
`horneroctl-bin`. Actualizá y después verificá qué aterrizó:

```sh
yay -Syu hornero-shell hornero-config horneroctl-bin
pacman -Q hornero-shell hornero-config horneroctl-bin
```

Una ola está en tu equipo recién cuando `pacman -Q` muestra sus
versiones; un release anunciado y un release instalado son afirmaciones
distintas, y esta guía hace solo la primera.

## Límites de esta guía

No se afirma ningún número de rendimiento, frame rate ni batería,
porque ninguno se midió en hardware real para estas superficies. Las
sesiones Wayland vivas de los cinco compositores Experimentales, las
sondas AT-SPI en una sesión real y las verificaciones de deploy en
producción siguen siendo trabajo abierto, y se rotulan así donde
aparecen.
