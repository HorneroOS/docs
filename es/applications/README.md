# Apps y flujos

Hornero es un producto de escritorio, no una colección fija de
aplicaciones de terceros. Su Shell es dueña de las superficies del
escritorio, Hornero Config provee los valores por defecto del sistema, y
el host decide qué aplicaciones y servicios opcionales están instalados.
Estas guías explican cómo se conectan esas partes y qué revisar cuando
falta una.

## ¿Qué es parte de Hornero?

La composición **Soportada** actual se distribuye en la release firmada `v0.2.0`
(ISO con soporte offline de Desktop, Studio y Gaming con Calamares `3.4.3`,
además de la QCOW2 preinstalada de Desktop). Reúne a Hornero Shell,
`horneroctl` y el paquete `hornero-config`. Config requiere Bash, Git, Python,
`polkit-gnome` y `ttf-ibm-plex`; no instala una estación de trabajo completa
por sí solo.

### Valores por defecto de Hornero para aplicaciones opcionales

> **Estado de release.** Las paletas de tema de abajo describen
> [Hornero Signal](../desktop/hornero-signal.md), incluido en las releases
> vigentes de HorneroOS (ola de paquetes `v0.3.0` y `main`/AUR).

Estos programas siguen siendo paquetes separados del host. Si están
instalados, pueden usar los valores por defecto que provee Hornero
Config:

- **Witty**: terminal predeterminada de HorneroOS (emulador de terminal
  independiente acelerado por GPU escrito en V) con tema `Hornero Dynamic`,
  recarga en vivo por `SIGUSR2` y soporte para el flujo Yazi con **Super + E**.
  Esa acción sigue a la terminal configurada, incluyendo Kitty, Alacritty o
  Ghostty. Ver [Terminal](terminal.md).
- **Kitty**, **Alacritty** y **Ghostty**: alternativas opcionales de terminal
  con fallback nativo de Hornero e integración con la paleta del tema.
  No los instala Hornero Config. Ver
  [Terminal](terminal.md).
- **Thunar** — aceleradores del gestor de archivos, renombrado masivo y
  acciones de contexto. **Super + F** le pide al host que abra su
  FileManager. Ver [Archivos](files.md).
- **CopyQ** — configuración de la UI del historial del portapapeles y
  colores del tema. Ver
  [Portapapeles](clipboard.md).
- **Fastfetch**, **btop** y **Cava** — configuración del resumen de
  terminal, el monitor de recursos y el visualizador. Ver
  [Utilidades del sistema](system-utilities.md).
- **Git** — valores compartidos y reglas de ignore, sin identidad de
  usuario. Sumá tu propio nombre y email antes de crear commits.
- **Fontconfig**, **GTK**, **qt6ct** y **Papirus** — valores por defecto
  de tipografías y apariencia de aplicaciones. Los temas GTK y los
  paquetes de íconos externos pueden faltar; Hornero no los descarga. Ver
  [Apariencia](../desktop/appearance.md).
- **`handlr`** — integración opcional para inspeccionar manejadores de
  archivos y aplicaciones. [`horneroctl`](../desktop/horneroctl.md)
  usa `xdg-mime` para actualizar las asociaciones MIME.

### Servicios y aplicaciones del host

- **Hyprland** ejecuta la sesión de escritorio configurada. Hornero
  Config provee sus valores por defecto; ver
  [atajos](../desktop/shortcuts.md).
- **Quickshell / Hornero Shell** es dueña de las barras, el lanzador, el
  Dashboard, las notificaciones, el OSD y el Centro de control. Ver la
  [guía del escritorio](../desktop/README.md) y la
  [documentación de la Shell](https://github.com/HorneroOS/shell/tree/main/docs).
- **`exo-open` y los helpers XDG** inician la terminal, el gestor de
  archivos, el navegador y los manejadores MIME elegidos por el host. Ver
  [Aplicaciones por defecto](default-apps.md).
- **Yazi** no es una dependencia del paquete Config, pero **Super + E**
  lo abre en la terminal configurada. El perfil de estación de trabajo
  personal puede instalar Yazi y helpers de vista previa. Ver
  [Archivos](files.md).
- **`cliphist` y `wl-clipboard`** pueden recolectar el historial del
  portapapeles de Wayland; **PipeWire**, `pamixer`, `pavucontrol` y
  `playerctl` proveen la integración de audio y medios del host. Ver
  [Portapapeles](clipboard.md) y
  [Medios y audio](media-audio.md).
- **NetworkManager y BlueZ** proveen los servicios de red y Bluetooth del
  host. El Centro de control expone su estado; ver
  [Conectividad](connectivity.md).
- **`sss`, `grim`, `slurp` y GPU Screen Recorder** proveen backends
  opcionales de captura. Ver
  [Capturas y grabación](capture.md).
- **Hyprlock e Hypridle** soportan el bloqueo y el comportamiento en
  reposo. **SDDM y Hornero Greeter** son componentes de login separados,
  configurados para el gestor de sesiones. Ver
  [Bloqueo y login](login-lock.md).

### Aplicaciones opcionales de la estación de trabajo personal

El [repositorio público de dotfiles](https://github.com/ulises-jeremias/dotfiles)
configura una estación de trabajo Arch más amplia. Sus aplicaciones
opcionales incluyen Zen Browser, Zsh, tmux, mpv, sxiv, Xarchiver y
herramientas de audio o estudio. No son valores por defecto de las
releases de Hornero; las páginas de flujos relevantes explican su rol.

Los metadatos exactos de dependencias del paquete de release se mantienen
en [Hornero Config](https://github.com/HorneroOS/config/blob/main/packaging/PKGBUILD).
El [repositorio de dotfiles](https://github.com/ulises-jeremias/dotfiles)
es una configuración de estación de trabajo separada y más amplia. Sirve
para entender el setup de aplicaciones personal, pero el comportamiento
del producto Hornero no depende de ejecutar sus comandos de provisión.

## Seguí un flujo

- [Terminal](terminal.md): Witty, Kitty, Alacritty, Ghostty,
  la shell de la cuenta, Zsh y tmux.
- [Archivos](files.md) — Thunar, Yazi, vistas previas,
  archivos compactados y asociaciones de archivos.
- [Portapapeles](clipboard.md) — CopyQ, historial del
  portapapeles de Wayland y privacidad.
- [Aplicaciones por defecto](default-apps.md) —
  manejadores de apps del host y tipos MIME.
- [Navegación, edición y documentos](browsing-documents.md) —
  navegadores, editores, PDFs y asociaciones de imágenes/archivos.
- [Medios y audio](media-audio.md) — PipeWire,
  controles de volumen, MPRIS y reproductores.
- [Aplicaciones de Studio](studio.md) — matriz
  verificada de origen, licencia y soporte de la edición Studio Supported.
- [Primeros pasos en Studio](studio-getting-started.md) —
  recorrido del primer proyecto para la edición Studio Supported.
- [Audio en Studio](studio-audio.md) — configuración
  de modos, ruteo y recuperación para la edición Studio Supported.
- [Studio: producción creativa asistida por IA](studio-ai-creative.md) —
  integraciones MCP opcionales y trabajos de render tipados.
- [ArtCraft Launcher (experimental)](studio-artcraft.md) —
  aplicación opcional de instalación manual para Studio.
- [Primeros pasos después de instalar](post-install-first-steps.md) —
  doctor, actualizaciones, snapshot de configuración y modo.
- [Gaming: Proton, GameMode, Gamescope y MangoHud](gaming-proton-gamemode.md)
  — correr juegos y leer los límites honestos.
- [Studio: audio de baja latencia](studio-low-latency.md) — Balanced
  primero; quantum no es latencia.
- [Studio: ruteo en vivo](studio-live-routing.md) — configuración
  reversible para mic, guitarra, DAW, Discord, OBS y pista del
  navegador.
- [Aplicaciones de Gaming](gaming.md) — matriz
  verificada de origen, licencia y soporte de la edición Gaming.
- [Capturas y grabación](capture.md) — backends de
  captura de pantalla y grabación.
- [Flujo de producción para YouTube y contenido](../studio/youtube-production-workflow.md)
  — Demo Studio, pistas OBS/PipeWire, 10 escenarios y exportación Kdenlive.
- [Conectividad](connectivity.md) — NetworkManager,
  Bluetooth y proveedores de VPN.
- [Utilidades del sistema](system-utilities.md) — Git,
  Fastfetch, btop, Cava y helpers del host.
- [Bloqueo y login](login-lock.md) — bloqueo de sesión
  versus login de SDDM.

Estas guías describen primero el contrato actual de Hornero. Las
elecciones opcionales de la estación de trabajo personal están
etiquetadas como tales. Los procedimientos históricos de la wiki fueron
revisados y clasificados en
[la disposición de fuentes](../development/dotfiles-wiki-disposition.md);
las rutas viejas y los comandos `dots-*` no son instrucciones actuales.

Para un inventario buscable y con estados etiquetados de aplicaciones y
servicios integrados, ver el
[catálogo de aplicaciones](catalogue.md). Separa los
componentes de Hornero de las apps opcionales del host y del perfil
público de la estación de trabajo personal.

El catálogo se organiza alrededor del trabajo que hace la gente:
[terminal](catalogue.md#terminal-y-línea-de-comandos),
[archivos y documentos](catalogue.md#archivos-navegación-y-documentos),
[portapapeles, captura y medios](catalogue.md#portapapeles-captura-audio-y-conectividad),
y [apariencia y login](catalogue.md#apariencia-login-y-soporte-del-escritorio).
