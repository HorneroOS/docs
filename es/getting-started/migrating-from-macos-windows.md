# Migrar desde macOS y Windows

Esta guía ayuda a quienes vienen de **macOS** o **Windows 10/11** a probar y
adoptar **HorneroOS (`v0.2.0`, `x86_64`)** sin poner en riesgo sus datos, sin
adivinar pasos de disco ni trabarse con la memoria muscular del teclado.

> **Aviso para Apple Silicon (`M1`–`M4`) — leé antes de descargar:** HorneroOS
> publica **únicamente imágenes `x86_64`**. Las Mac con Apple Silicon no
> pueden virtualizar `x86_64` por hardware mediante `Hypervisor.framework`, así
> que UTM cae a emulación lenta de CPU con QEMU TCG, y ARM64 nativo / Parallels
> FEX no están soportados. Probá en una PC `x86_64` (Live USB o VM local) o
> autoalojá `HorneroOS/playground` en una máquina Linux con `/dev/kvm`.

## 1. Prueba sin riesgo primero (ISO Live o QCOW2 preinstalada)

**No** necesitás borrar macOS ni Windows para probar el escritorio real de
HorneroOS. Elegí la opción más segura en
[Probar sin instalar](try-horneroos.md):

- **QCOW2 preinstalada de Desktop (`1.88 GiB` / `2.0 GB`):** La vía más rápida
  si tenés un host Linux o QEMU/KVM `x86_64` (`libvirt`, `virt-manager`,
  Quickemu) con aceleración VirGL fluida a 60 FPS.
- **VMware Workstation Pro (Windows) o VMware Fusion (Mac Intel):** Gratuito
  para uso personal. Arrancá la ISO de `6.55 GiB` (`7.0 GB`) en una VM **Linux
  64-bit UEFI** con **4 GiB+ de RAM**, **4 núcleos de CPU** y **Accelerate 3D
  graphics** activado.
- **Oracle VirtualBox (alternativa en Windows):** Desmarcá **Enable 3D
  Acceleration** (VMSVGA 3D produce pantallas negras en Hyprland/Niri) y esperá
  renderizado por software más lento.
- **Live USB en hardware `x86_64` real:** Prueba Wi-Fi, Bluetooth, audio y
  pantallas reales en RAM sin tocar tus discos internos salvo que confirmes el
  particionado en Calamares.
  - **Verificación y grabación USB en Windows:** Imprimí el hash SHA-256 en
    PowerShell con `CertUtil -hashfile horneroos-2026.11-x86_64.iso SHA256` y
    comparalo contra el checksum `.sha256` publicado (`f2c6f8b5...`); luego
    grabá con **Rufus** en **modo imagen DD** (nunca modo ISO) o con
    **balenaEtcher**.
  - **Verificación en macOS (Intel):** Imprimí el hash SHA-256 en Terminal con
    `shasum -a 256 horneroos-2026.11-x86_64.iso` y comparalo contra el checksum
    `.sha256` publicado antes de grabar.

Las URLs oficiales, checksums SHA-256 y verificación GPG están en
[Primeros pasos](README.md).

## 2. Memoria muscular de teclado (tecla `Cmd` en macOS y `Win` en Windows)

HorneroOS es un escritorio Wayland orientado al teclado (**Hyprland** por
defecto, o **Niri** como opción de columnas desplazables). En los atajos de
Hornero, **`Super`** equivale a la tecla **Windows** en PC o a **Command
(`⌘`)** en teclados Mac.

<!-- markdownlint-disable MD013 -->

| Acción cotidiana | macOS | Windows | HorneroOS (Hyprland por defecto) |
| --- | --- | --- | --- |
| Copiar / Pegar / Deshacer | `Cmd + C/V/Z` | `Ctrl + C/V/Z` | `Ctrl + C/V/Z` (en apps; `Ctrl+Shift+C/V` en terminal) |
| Spotlight / PowerToys Run | `Cmd + Space` | `Win` / `Alt + Space` | `Ctrl + Space` (Lanzador Hornero) |
| Historial del portapapeles | App de terceros | `Win + V` | `Super + V` |
| Terminal | Spotlight → Terminal | `Win + X` → Terminal | `Super + T` o `Super + Enter` |
| Gestor gráfico de archivos | Finder | `Win + E` | `Super + F` (`Super + E` para Yazi en terminal) |
| Bloquear pantalla | `Ctrl + Cmd + Q` | `Win + L` | `Super + L` |
| Menú de energía / cerrar sesión | Menú Apple | `Alt + F4` / Inicio | `Super + X` |
| Captura de pantalla / región | `Cmd + Shift + 4` | `Win + Shift + S` | `Print` / `Shift + Print` |
| Cerrar ventana activa | `Cmd + Q` / `Cmd + W` | `Alt + F4` | `Super + Shift + Q` |
| Cambiar de espacio de trabajo | `Ctrl + Izq/Der` | `Win + Ctrl + Flechas` | `Super + 1…9, 0` o `Super + Tab` |
| **Ver y editar todos los atajos** | Ajustes del sistema | Guía PowerToys | **`Super + /`** (overlay interactivo con buscador) |

<!-- markdownlint-enable MD013 -->

> **Consejo si venís de macOS:** Dentro de **`Super + /`**, podés resaltar
> cualquier atajo y presionar **`Ctrl + E`** para reasignarlo en el lugar (o
> usar `Centro de control → Atajos` / `horneroctl hardware keyboard rebind`).
> También podés cambiar la distribución de teclado con
> `horneroctl hardware keyboard layout`.

## 3. BitLocker, Secure Boot y cuidados de dual-boot

Antes de arrancar un Live USB o instalar junto a Windows en una PC `x86_64`:

1. **Respaldá primero tu clave de recuperación de BitLocker:** Desactivar Secure
   Boot o cambiar ajustes de almacenamiento en UEFI puede disparar la pantalla
   de recuperación de BitLocker la próxima vez que arranque Windows. Guardá la
   clave de 48 dígitos en tu cuenta Microsoft o en papel antes de tocar el BIOS.
2. **Desactivá el Inicio rápido de Windows:** El Inicio rápido deja el disco del
   sistema en un estado de hibernación en lugar de un apagado limpio.
   Desactivalo desde el Panel de control de Windows (o `powercfg /h off` en una
   terminal como administrador) para que Linux monte discos compartidos sin
   riesgo.
3. **Desactivá Secure Boot en UEFI:** HorneroOS todavía no incluye shims
   firmados para Secure Boot. Tenés que desactivarlo en el firmware para
   arrancar la ISO live y el sistema instalado.
4. **Intel VMD / RST en notebooks:** Si Calamares no detecta tu SSD NVMe en
   una laptop Intel, probablemente la UEFI esté configurada en **Intel VMD /
   RST** en lugar de **AHCI**. Respaldá Windows antes de cambiar el modo de
   almacenamiento (Windows requiere preparar AHCI en modo seguro para no dar
   pantallazo azul).
5. **Preferí un SSD dedicado antes que achicar particiones:** Si tu equipo
   tiene dos ranuras M.2, instalar HorneroOS en su propio disco evita choques de
   Windows Update con el cargador de arranque. Recordá que en `v0.2.0`, la
   **instalación UEFI sin cifrar en Calamares es la ruta validada**; la
   instalación automatizada en Legacy BIOS y el cifrado LUKS siguen como rutas
   sin validar/avanzadas ([Instalar paso a paso](install-step-by-step.md)).

## 4. Discos NTFS y exFAT

- **Pendrives y discos externos (`exFAT` / `NTFS`):** Arch/HorneroOS monta
  `exFAT` (con `exfatprogs`) y `NTFS` (con el driver de kernel `ntfs3`) para
  leer y copiar archivos personales.
- **Advertencia sobre NTFS sucio:** Si Windows hibernó o usó Inicio rápido sobre
  un volumen NTFS, queda marcado como sucio y el driver del kernel (`ntfs3`)
  rechaza la escritura (o monta en solo lectura) para evitar corrupción. Hacé
  siempre un apagado o reinicio completo desde Windows.
- **No pongas bibliotecas Linux de Steam en NTFS:** Los permisos Unix y los
  symlinks de prefijos Proton fallan o se degradan mal en NTFS. Formateá tu
  partición Linux de juegos/datos en `ext4` o `Btrfs`.

## 5. Steam, Proton y compatibilidad de controles

Instalar la edición **Gaming** (o verificar luego una instalación Desktop) te da
una base lista sin wrappers extraños:

- **Chequeá la disponibilidad Gaming (solo lectura) y opciones de lanzamiento:**

  ```sh
  horneroctl gaming doctor
  horneroctl gaming launch-options
  ```

- **Activá el modo Gaming cuando vayas a jugar:**

  ```sh
  horneroctl mode set gaming
  ```

- **Steam y Proton:** Instalá Steam desde **Hornero Apps** (`horneroctl store`)
  y activá Steam Play (Proton) en Parámetros de Steam → Compatibilidad.
- **Controles (joysticks):** Los controles de Xbox (USB/Bluetooth), PlayStation
  DualShock 4 / DualSense y Nintendo Switch Pro funcionan con los drivers HID
  del kernel Linux y reglas de `steam-devices` (`horneroctl gaming doctor`
  verifica la detección).
- **Límite honesto con anti-cheat:** Los sistemas anti-cheat a nivel de kernel
  (como Riot Vanguard, o títulos con EAC/BattlEye donde el estudio no habilitó
  soporte Proton) **no** funcionan en Linux. Revisá compatibilidad antes de
  borrar Windows si algún juego competitivo es indispensable para vos. Mirá
  [Gaming: Proton, GameMode, Gamescope y MangoHud](../applications/gaming-proton-gamemode.md).

## 6. Alternativas creativas de audio y video en Studio

HorneroOS **Studio** reemplaza CoreAudio / ASIO y suites propietarias con
PipeWire y aplicaciones creativas upstream:

<!-- markdownlint-disable MD013 -->

| Flujo | App habitual en macOS / Windows | Camino en HorneroOS Studio / Apps |
| --- | --- | --- |
| Motor de audio y ruteo | CoreAudio / ASIO + Loopback | **PipeWire + WirePlumber** (`pipewire-jack`, `qpwgraph`, `horneroctl studio routing status`) |
| DAW y grabación | Logic Pro, Ableton, Cubase, FL | **REAPER** (nativo en Linux, opt-in propietario), **Ardour**, **Carla**, **Guitarix**, **Audacity** |
| Plugins VST de Windows | `.vst3` nativos | `yabridge` (VSTs propios del usuario, no incluidos) |
| Streaming y captura | OBS Studio | **OBS Studio** (captura nativa PipeWire del compositor) |
| Edición de video | Final Cut Pro, Premiere, CapCut | **Kdenlive** |
| Foto RAW y raster | Lightroom, Photoshop | **darktable**, **RawTherapee**, **GIMP**, **Krita** |
| Vectorial y 3D | Illustrator, Maya / C4D | **Inkscape**, **Blender**, **FreeCAD**, **Godot** |

<!-- markdownlint-enable MD013 -->

> **Límites honestos de Studio:** HorneroOS Studio usa el kernel estándar de
> Arch (sin kernel RT ni hacks de IRQ) y arranca en modo de audio **Balanced**.
> Verificá el estado con `horneroctl studio doctor`; ninguna interfaz de audio
> puntual está precertificada
> ([Configuración de audio Studio](../applications/studio-audio.md),
> [Hardware Studio](../hardware/studio.md)).

## Próximos pasos

- Elegí cómo probar sin instalar en
  [Probar HorneroOS sin instalar](try-horneroos.md).
- Revisá tu clase de hardware en
  [Hardware: probado y no probado](../hardware/tested-and-untested.md).
- Seguí [Instalar HorneroOS paso a paso](install-step-by-step.md) cuando
  decidas instalar.
