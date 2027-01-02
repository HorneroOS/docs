# Primeros pasos

Guía de instalación en orden:
[Instalar HorneroOS paso a paso](install-step-by-step.md), y después
[Primeros pasos después de instalar](../applications/post-install-first-steps.md).

## Sabé qué hay disponible

HorneroOS se usa a diario en producción en múltiples estaciones de trabajo
físicas y está validado en KVM. **`v0.3.0`** es la **ola de paquetes** vigente
(entregada vía actualizaciones de paquetes y AUR), mientras que la release
firmada **`v0.2.0`** (`x86_64`) sigue siendo el medio de instalación
descargable vigente hasta que se complete la compilación y publicación de
VM/ISO de `v0.3.0`, con dos artefactos oficiales firmados en
[horneroos.com/install](https://www.horneroos.com/install) y en la
[release v0.2.0](https://github.com/HorneroOS/hornero/releases/tag/v0.2.0):

- **ISO oficial Live e instalable con soporte offline (`6.55 GiB` / `7.0 GB`,
  UEFI validado en hardware físico y KVM; menú de arranque live Legacy BIOS
  validado en KVM):** Instala HorneroOS **Desktop**, **Studio** o **Gaming** con
  especializaciones creativas
  a elección, el repositorio `offline-repo` de 1.107 paquetes, **Hornero
  Signal**, **Hornero Apps**, **Signal Flight Welcome (`v1.6.0`)** y **Calamares
  `3.4.3`** (branding `v0.2.0`).
  - URL:
    `https://apvhgc6x8t0o0dzm.public.blob.vercel-storage.com/iso/horneroos-2026.11-x86_64.iso`
  - SHA-256:
    `f2c6f8b5bf01efcdec9330cc8bb2a2851807bf9ccfd7612df7d599c7d4302f17`
- **QCOW2 oficial preinstalada de Desktop (`1.88 GiB` / `2.0 GB`):** Compilada
  en entorno limpio, saneada y validada punta a punta en KVM UEFI para arranque
  inmediato en VM local.
  - URL:
    `https://apvhgc6x8t0o0dzm.public.blob.vercel-storage.com/vm/horneroos-0.2.0-desktop-qemu-x86_64.qcow2.zst`
  - SHA-256:
    `3d548aa017e1ff7acb04144ce244f0d9009f172667aa8304652046281bf458fc`
- **Firma:** Firma GPG desacoplada (`.sig`), `.sha256` y `.manifest.json` de la
  clave de releases de HorneroOS `FCFBEE43925AB5429362278AE59EAB44AA2498DC`.
  La clave pública está en `packaging/keys/hornero-release.pub.asc` dentro de
  `HorneroOS/hornero`.

Verificá cada copia antes de escribirla en un medio o arrancar una VM:

La clave pública viene directo del tag de la release, sin checkout:

```sh
key_base="https://raw.githubusercontent.com/HorneroOS/hornero"
curl -fsSL \
  "$key_base/v0.2.0/packaging/keys/hornero-release.pub.asc" \
  | gpg --import
gpg --verify horneroos-2026.11-x86_64.iso.sig \
  horneroos-2026.11-x86_64.iso
sha256sum -c horneroos-2026.11-x86_64.iso.sha256
```

## Requisitos y límites

- Máquina o VM `x86_64`; firmware UEFI (preferido) o Legacy BIOS.
- La ISO instala con **Calamares 3.4.3** (estética Signal Night). El esquema de
  disco y el cifrado (LUKS) se eligen durante la instalación; nada viene
  preseleccionado, y confirmar una operación de particiones puede borrar datos.
- **Ediciones y compositores soportados:** **Desktop**, **Studio** y **Gaming**
  son ediciones **Soportadas** de uso diario. **Hyprland** es el compositor por
  defecto y **Niri** está soportado como opción de compositor Wayland con
  columnas desplazables (mirá [Compositores Wayland](../desktop/compositors.md)
  para las diferencias puntuales de capacidades). **Server**, **Agents** y
  **Labwc** siguen **Planificados** sin imágenes booteables.
- **Alcance validado:** HorneroOS corre a diario en producción en múltiples
  estaciones físicas. En `v0.2.0` están validados el **arranque live UEFI**, la
  **instalación Calamares UEFI sin cifrar (KVM y hardware físico)** y el
  **menú de arranque live Legacy BIOS (KVM)** (junto con la validación E2E en
  KVM UEFI de la QCOW2 preinstalada de Desktop). La **instalación automatizada
  de Calamares en Legacy BIOS y el cifrado completo LUKS siguen como rutas sin
  validar / avanzadas**: probalo primero en VM o en un equipo que puedas
  reinstalar. Las pruebas específicas por dispositivo (GPU/audio/handheld
  puntuales) se siguen en
  [Probado y no probado](../hardware/tested-and-untested.md); el rollback
  completo de raíz del SO sigue **Planificado**
  ([Actualizaciones y recuperación](../desktop/updates-and-rollback.md)).

Escribí la ISO en un pendrive USB con un escritor gráfico de confianza, o
con `dd`. Con `dd`, primero confirmá el dispositivo de disco completo
con `lsblk` (escribir al dispositivo equivocado destruye sus datos) y
después ejecutalo con privilegios:

```sh
sudo dd if=horneroos-2026.11-x86_64.iso of=/dev/sdX bs=4M \
  status=progress conv=fsync
```

Arrancá desde el pendrive y seguí los pasos de Calamares. Reportá los
problemas de instalación en el
[selector de issues de HorneroOS/installer](https://github.com/HorneroOS/installer/issues/new/choose)
con el nombre de la ISO, tu firmware (UEFI o BIOS), si el disco está
cifrado y el paso donde falló.

Los componentes individuales también están empaquetados para quien ya
usa Arch Linux y Hyprland. Ese camino AUR es una alternativa soportada
para un sistema Arch existente: seguí [Instalar HorneroOS sobre un Arch
Linux existente](install-on-arch.md) para los paquetes, la
configuración inicial que nunca sobrescribe y el camino de vuelta. No
trates una lista pelada de paquetes, un checkout de dotfiles ni una
página vieja de wiki como si fueran un instalador.

## Explorá y migrá antes de instalar

- Empezá por la
  [Guía de lanzamiento público](public-preview-launch-guide.md)
  para caminos en Windows, macOS (advertencias de Apple Silicon) y Arch Linux,
  limitaciones honestas, diagnóstico práctico y reportes de hardware/seguridad.
- **Si venís de otra distribución Linux:** Leé
  [Migrar desde otra distribución Linux](migrating-from-linux.md) con
  equivalencias de paquetes para Omarchy, CachyOS, Bazzite, Pop!_OS COSMIC y
  Ubuntu/Debian, atajos Hyprland/Niri y sembrado seguro de dotfiles con
  `/usr/share/hornero/seed-user.sh`.
- **Si venís de macOS o Windows:** Leé
  [Migrar desde macOS y Windows](migrating-from-macos-windows.md) con memoria
  muscular de la tecla `Super`, cuidados con BitLocker/Secure Boot/dual-boot,
  discos NTFS/exFAT, Steam/Proton y alternativas creativas Studio.
- Seguí [Probá HorneroOS sin instalar](try-horneroos.md) para sesiones en el
  navegador, máquinas virtuales locales, Live USB y modo presentador.
- **Si adoptás HorneroOS en un equipo u organización:** Leé
  [HorneroOS para Organizaciones](../organizations/README.md) (y el
  [resumen web](https://www.horneroos.com/organizations/)) para desplegar el
  upstream compartido con `HorneroOS/org-template` sin mantener un fork privado
  del SO.
- Revisá el
  [Anuncio de lanzamiento v0.2.0](../releases/v0.2.0-announcement.md)
  con lo más destacado del lanzamiento, artefactos verificados y el checklist
  de video para YouTube.
- Mirá capturas reales del producto en el [Showroom](https://horneroos.com/showroom/).
- Compará los [temas](https://horneroos.com/themes/)
  y los [layouts de barra](https://horneroos.com/layouts/)
  disponibles.
- Leé los [fundamentos del escritorio](../desktop/README.md), los
  [atajos](../desktop/shortcuts.md) y la
  [apariencia](../desktop/appearance.md).

## Después de instalar

Seguí las notas de release para los cambios en la disponibilidad de paquetes.
Usá el
[selector de issues de HorneroOS/installer](https://github.com/HorneroOS/installer/issues/new/choose)
para fallos de instalación, el
[formulario de Reporte de compatibilidad de hardware](https://github.com/HorneroOS/hornero/issues/new?template=hardware-report.yml)
para resultados en equipos reales y el tracker del repositorio dueño para
problemas post-instalación.

## Actualizaciones históricas / pre-release heredadas

Solo necesario si mantenés una instalación previa a `v0.2.0`:

- Los sistemas instalados desde `v0.2.0-preview24` necesitan una migración
  manual única antes de que las actualizaciones normales funcionen:
  [Actualizar una instalación preview24 existente](upgrading-from-preview24.md).
- Sistemas que pasan de preview25–preview28 (o tras migrar desde preview24) a
  `v0.2.0-preview29`:
  [Actualizar una instalación existente a preview29](upgrading-to-preview29.md).
