# Migrar desde otra distribución Linux

Esta guía ayuda a quienes vienen de **Omarchy**, **CachyOS**, **Bazzite**,
**Pop!_OS COSMIC** o **Ubuntu/Debian** a pasarse a **HorneroOS (`v0.2.0`,
`x86_64`)** sin perder sus flujos de trabajo ni adivinar qué cambió.

> **Elegí tu camino de entrada:** Si ya corrés Arch Linux puro (`x86_64`) y
> querés probar HorneroOS sin reinstalar ni reparticionar el disco, usá el
> [camino AUR sobre Arch existente](install-on-arch.md). Si venís de una
> distro inmutable, basada en Debian o muy modificada, preferí una
> [instalación limpia paso a paso desde la ISO](install-step-by-step.md) o
> probá primero en [VM local o Live USB](try-horneroos.md).

## Por qué HorneroOS se mantiene en Arch puro + ediciones componibles

HorneroOS no es un script personal de dotfiles, una imagen inmutable ni un
fork de Arch con kernel modificado:

- **Una sola base Arch, tres ediciones componibles:** **Desktop**, **Studio** y
  **Gaming** se resuelven desde un único catálogo declarativo
  ([Ediciones y composición de paquetes](../architecture/editions.md)) sobre
  Arch Linux estándar (`core`, `extra`, `multilib`) y paquetes de `HorneroOS`.
- **Defaults de fábrica separados de tus overrides:** Los módulos Lua de
  Hyprland empaquetados se cargan desde `/etc/xdg/hypr/hyprland.lua.d/`,
  mientras tus ajustes personales quedan en
  `~/.config/hypr/hyprland.lua.d/*-user.lua`
  ([Compositores Wayland](../desktop/compositors.md)). Así las
  actualizaciones llegan sin pisar tus archivos.
- **Procedencia explícita y estado de usuario reversible:** `horneroctl store`
  etiqueta cada fuente (`Official`, `Verified`, `Community`, `Web App`), y
  `horneroctl profile` junto con `horneroctl config snapshot create` resguardan
  tu configuración de Hornero.
- **Límite honesto frente a distros inmutables:** A diferencia de Bazzite
  (`rpm-ostree` / Silverblue), HorneroOS **todavía no** ofrece rollback
  completo de la raíz del sistema (`horneroctl recovery doctor` reporta `none`;
  mirá [Actualizaciones y recuperación](../desktop/updates-and-rollback.md)).
  Mantené siempre un respaldo de tus datos antes de actualizaciones grandes.

## Resumen según tu distro de origen

<!-- markdownlint-disable MD013 -->

| Si venís de | Camino recomendado en HorneroOS | Principal ajuste |
| --- | --- | --- |
| **Omarchy** | ISO limpia o AUR sobre Arch | Overlay `Super + /`; capa fábrica/usuario Lua |
| **CachyOS** | ISO limpia (o AUR experimental) | Kernel Arch estándar; sin repos `cachyos` v3/v4 |
| **Bazzite** | ISO limpia **Gaming** o **Desktop** | `pacman` + AUR mutables; sin rollback `rpm-ostree` |
| **Pop!_OS COSMIC** | ISO limpia (**Hyprland** o **Niri**) | Config de compositor Wayland en vez de COSMIC DE |
| **Ubuntu / Debian** | ISO limpia + `horneroctl store` | Updates rolling (`pacman -Syu`), sin Snap |

## Equivalencias de paquetes (`pacman`, AUR, Flatpak, `horneroctl store`)

En HorneroOS, **Hornero Apps** (`horneroctl store gui` o `horneroctl store`)
unifica la búsqueda entre repositorios de Arch, Flathub, AppImages, canales
oficiales de proveedores y AUR opcional.

| Tarea | Ubuntu / Debian / Pop!_OS | Bazzite | CachyOS / Omarchy | Equivalente en HorneroOS |
| --- | --- | --- | --- | --- |
| Actualizar todo el sistema | `sudo apt update && sudo apt upgrade` | `ujust update` / `rpm-ostree upgrade` | `yay` / `paru` | `sudo pacman -Syu` (y `yay -Syu` para AUR) |
| Instalar paquete de repo | `sudo apt install <pkg>` | `rpm-ostree install <pkg>` | `sudo pacman -S <pkg>` | `horneroctl store install <id>` o `sudo pacman -S <pkg>` |
| App aislada en sandbox | `flatpak install flathub <app>` | `flatpak install flathub <app>` | `flatpak install` / AUR | `horneroctl store` (Flathub) o `flatpak install` |
| Receta comunitaria (AUR) | PPAs / `.deb` descargados | Distrobox / COPR | `yay -S <pkg>` / `paru -S <pkg>` | `yay` opcional tras revisar el `PKGBUILD` |
| Ver procedencia del paquete | `apt-cache policy` | `flatpak info` / `rpm-ostree status` | `pacman -Qi` | `horneroctl store show <id>` / `horneroctl store policy` |
| Instalar paquetes Snap | `snap install` | Deshabilitado | Deshabilitado | Deshabilitado (`snapd` excluido) |

<!-- markdownlint-enable MD013 -->

> **Hábito rolling-release si venís de Ubuntu/Debian o Bazzite:** Nunca hagas
> actualizaciones parciales (`pacman -Sy <pkg>`). Actualizá siempre el sistema
> completo con `sudo pacman -Syu` (o `yay -Syu` si instalaste un helper de AUR)
> y sacá un snapshot de configuración antes con
> `horneroctl config snapshot create --yes`.

### Notas por distribución de origen

- **Desde Omarchy:** Ambos proponen un escritorio Arch + Hyprland con criterio
  definido, así que tu flujo pasa directo. Donde Omarchy usa sus scripts y
  helpers `omarchy-*`, HorneroOS expone subcomandos nativos vía `horneroctl` y
  soporta **tanto** Hyprland como **Niri**.
- **Desde CachyOS:** CachyOS activa repositorios compilados con v3/v4 y un
  kernel propio por defecto. HorneroOS usa los kernels estándar de Arch
  (`linux`, con `linux-lts` opcional de respaldo) para que todo coincida con la
  Arch Wiki. Instalar paquetes de Hornero por AUR sobre CachyOS funciona pero
  se considera experimental; una instalación limpia desde la ISO es más sana.
- **Desde Bazzite:** En lugar de capas `rpm-ostree` y scripts `ujust`,
  HorneroOS instala paquetes estándar de Arch en `/` y gestiona apps con
  `horneroctl store` (Arch + Flathub + AppImage + Web Apps). Si dependías del
  rollback inmutable, respaldá `/home` y mantené `linux-lts` como entrada de
  arranque de respaldo.
- **Desde Pop!_OS COSMIC:** Conservás un flujo tiling-first en Wayland sin
  mantener scripts propios. Elegí **Hyprland** (por defecto) para tiling
  dinámico/desplazable, o **Niri** para columnas desplazables puras similares
  a PaperWM/COSMIC.
- **Desde Ubuntu / Debian:** Reemplazá PPAs y archivos `.deb` por paquetes
  oficiales de Arch (`pacman`), Flathub (`flatpak`) o AppImages gestionadas
  limpiamente desde Hornero Apps (`horneroctl store`).

## Transición de atajos en Hyprland y Niri

HorneroOS arranca por defecto en **Hyprland** (`Super` = tecla Windows/Meta) y
soporta **Niri** como alternativa de columnas desplazables. En Hyprland,
presioná **`Super + /`** en cualquier momento para abrir el **overlay
interactivo de atajos**, o listalos con `horneroctl hardware keyboard keys` (en
Niri, los atajos viven en `~/.config/niri/config.kdl`).

<!-- markdownlint-disable MD013 -->

| Acción | Omarchy / Hyprland común | Pop!_OS COSMIC / GNOME | HorneroOS (Hyprland) | HorneroOS (Niri) |
| --- | --- | --- | --- | --- |
| Lanzador de apps | `Super + Space` | `Super` | `Ctrl + Space` | `Super + D` |
| Dashboard / vista general | Propio / Waybar | `Super` / `Super + W` | `Super + D` | `Super + Shift + D` |
| Guía de atajos | `Super + K` (Omarchy) | Ajustes | `Super + /` | `Defaults de Niri` |
| Terminal | `Super + Return` | `Super + T` | `Super + T` o `Super + Enter` | `Super + T` |
| Cerrar ventana | `Super + W` / `Super + Q` | `Super + Q` | `Super + Shift + Q` | `Super + Q` |
| Foco a la derecha | `Super + L` | `Super + Derecha` / `L` | `Super + Derecha` | `Super + Derecha` / `L` |
| Bloquear sesión | `Super + Escape` / propio | `Super + Escape` | `Super + L` | `Super + L` |
| Historial portapapeles | `Super + V` | Extensión portapapeles | `Super + V` | `Super + V` |
| Menú de energía/sesión | `Super + Escape` | Barra / `Ctrl+Alt+Del` | `Super + X` | `Super + X` |

<!-- markdownlint-enable MD013 -->

> **¿Venís de Omarchy (`Super + K` para atajos, `Super + L` para foco)?**
> En HorneroOS, `Super + L` bloquea la sesión y el foco a la derecha usa
> `Super + Derecha`. Podés cambiar cualquier atajo en vivo desde **`Super + /`**
> (presioná `Ctrl + E` sobre la entrada y luego `S` para intercambiar) o por CLI
> con `horneroctl hardware keyboard rebind`, sin editar archivos de fábrica.
> Mirá [Atajos de teclado](../desktop/shortcuts.md).

## Migrar o conservar tus dotfiles de forma segura

Si traés `~/.config/hypr`, configuraciones de terminal o archivos de shell de
Omarchy, CachyOS o un Arch previo:

1. **Hacé un respaldo antes de tocar nada:**

   ```sh
   dirs=()
   for p in ~/.config/hypr ~/.config/niri ~/.config/kitty \
     ~/.config/ghostty ~/.config/witty ~/.config/environment.d ~/.zshrc; do
     [ -e "$p" ] && dirs+=("$p")
   done
   [ "${#dirs[@]}" -gt 0 ] && \
     tar -czf ~/hornero-pre-adopt-$(date +%F).tar.gz "${dirs[@]}"
   ```

2. **Previsualizá el sembrado solo de faltantes con `seed-user.sh`:**
   `/usr/share/hornero/seed-user.sh` copia **únicamente** los archivos que no
   existen en `$HOME`. Nunca sobrescribe tu `hyprland.lua`, tu terminal ni tu
   `.zshrc`, y rechaza rutas de sistema o un `$HOME` que sea symlink:

   ```sh
   /usr/share/hornero/seed-user.sh --dest "$HOME" --dry-run
   /usr/share/hornero/seed-user.sh --dest "$HOME"
   ```

   *(En versiones actuales de `horneroctl`,
   `horneroctl config materialize --dest "$HOME"` ejecuta el mismo backend no
   destructivo.)*

3. **Separá módulos de fábrica de tus overrides:**
   Si adoptás el entrypoint de fábrica `~/.config/hypr/hyprland.lua`, poné tus
   atajos, monitores y reglas de ventana en `~/.config/hypr/hyprland.lua.d/`
   (`keybindings-user.lua`, `monitors-user.lua`, `window-rules-user.lua`).
   Corré `horneroctl config refresh-hypr --dry-run` tras actualizar para
   previsualizar módulos nuevos de forma aditiva y validá con
   `horneroctl config validate`.
4. **Cuidá los daemons duplicados:** Si tus dotfiles anteriores iniciaban
   Waybar, Dunst, Mako o SwayNC al arranque, desactivá esas líneas para que no
   compitan con Hornero Shell (`horneroctl doctor` ayuda a detectar choques).

## Audio, gaming y herramientas de desarrollo

- **Audio (PipeWire + Studio):** Quienes vienen de Ubuntu/Debian con
  PulseAudio o configuraciones manuales de JACK reciben **PipeWire +
  WirePlumber** (`pipewire-jack`) listo para usar. El audio arranca en modo
  **Balanced** (respetando la frecuencia del dispositivo); podés pasar a **Low
  Latency** o usar kits reversibles de ruteo en vivo desde
  [Configuración de audio Studio](../applications/studio-audio.md) y revisar
  salud con `horneroctl studio doctor` y `horneroctl studio routing status`.
  HorneroOS nunca impone un kernel RT ni retoques forzados de IRQ/governor.
- **Gaming (quienes vienen de Bazzite / CachyOS):** Elegí la edición
  **Gaming** en Calamares, o verificá una instalación Desktop existente con
  `horneroctl gaming doctor` y `horneroctl mode set gaming`. Steam, Proton,
  GameMode, Gamescope y MangoHud siguen el comportamiento upstream de Arch
  (`horneroctl gaming launch-options`). Tené en cuenta que Lutris, Heroic y
  Bottles no vienen preconfigurados como soporte oficial, y el anti-cheat a
  nivel de kernel no está soportado salvo que el estudio habilite Proton
  ([Gaming: Proton, GameMode, Gamescope y MangoHud](../applications/gaming-proton-gamemode.md)).
- **Toolchains de desarrollo:** Instalá compiladores, `git`, `base-devel`,
  contenedores (`podman`/`docker`) y editores desde `pacman` o
  `horneroctl store profiles` (por ejemplo
  `horneroctl store profile-show ai-workstation --json`). Si en Ubuntu usabas
  `build-essential`, el equivalente en Arch es `base-devel`. Para ejecutar
  agentes de IA aislados, HorneroOS incluye confinamiento con bubblewrap en
  `horneroctl agent run`.

## Próximos pasos

- ¿Listo para instalar en limpio? Seguí
  [Instalar HorneroOS paso a paso](install-step-by-step.md).
- ¿Ya usás Arch Linux? Probá el camino de paquetes en
  [Instalar HorneroOS sobre un Arch Linux existente](install-on-arch.md).
- ¿Querés chequear compatibilidad antes? Mirá
  [Hardware: probado y no probado](../hardware/tested-and-untested.md).
