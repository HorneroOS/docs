# Instalar HorneroOS paso a paso

HorneroOS es un sistema operativo para uso diario: se usa y se
mantiene todos los días, con limitaciones concretas y declaradas.
Esta guía instala la ISO publicada `v0.2.0` con soporte offline en una
máquina real o virtual.

## Antes de empezar

- Respaldá todo lo que quieras conservar del disco destino.
  Confirmar una operación de particionado en el instalador puede
  borrar datos.
- **Alcance validado (ISO `v0.2.0`):** Están validados el **arranque live
  UEFI**, la **instalación Calamares UEFI sin cifrar (KVM y hardware físico)**
  y el **menú de arranque live en Legacy BIOS (KVM)**. La **instalación
  automatizada de Calamares en Legacy BIOS y el cifrado completo LUKS siguen
  como rutas sin validar / avanzadas**: si tu equipo depende de eso, probalo
  primero en una VM o en un equipo que puedas reinstalar. Preferí UEFI en
  hardware moderno cuando esté disponible. Mirá
  [Hardware: probado y no probado](../hardware/tested-and-untested.md).
- El cifrado completo con LUKS y copy-to-RAM se pueden elegir en el
  instalador; probá siempre tu equipo en modo Live primero antes de confirmar
  cambios en el disco.

## Descargar y verificar

Seguí [Primeros pasos](README.md) para descargar y verificar
SHA-256 y GPG. No te saltees la verificación: escribí solo una
imagen cuyo checksum y firma pasen los dos.

## Escribir el pendrive y arrancar

Usá un escritor gráfico en el que confíes, o `dd` como muestra
[Primeros pasos](README.md). Confirmá antes el dispositivo de
disco completo con `lsblk`; escribir en el dispositivo equivocado
destruye sus datos.

Arrancá desde el pendrive, desactivá Secure Boot si tu firmware
bloquea el sistema live y confirmá que el instalador ve tu disco.
Si falta un NVMe interno en una laptop Intel, mirá la nota VMD/RST
en [Solución de problemas](../troubleshooting/README.md).

## Qué elegir en el instalador

Calamares (`3.4.3`) expone las elecciones declarativas de
`editions/catalogue.yaml` y `system-allowlist.yaml` con recomendaciones
conscientes del hardware y límites honestos de instalación offline / primer
arranque:

1. **Idioma, teclado y zona horaria:** elegí tu configuración real; podés
   cambiar la distribución de teclado después desde el escritorio.
2. **Edición y capacidades:** Desktop, Studio, Gaming (experiencia integrada
   insignia para juegos), además de la capacidad Developer y definiciones
   planificadas de Server/Agents desde la misma ISO.
3. **Compositor, personalidad visual y Starter Nest:** Hyprland (por defecto) o
   Niri, una de seis personalidades visuales (`signal`, `cozy`, `kawaii`,
   `quiet`, `neo`, `arcade`) y su Starter Nest (`signal-night`,
   `cozy-desktop`, `kawaii-desktop`, `professional-light`, `studio`, `gaming`).
4. **Proveedor de kernel y kernel de respaldo:** kernels oficiales de Arch
   (`linux` por defecto, `linux-lts`, `linux-zen`, `linux-hardened`) o
   variantes upstream opt-in de CachyOS (`linux-cachyos`, `linux-cachyos-lts`,
   `linux-cachyos-bore`, `linux-cachyos-hardened`, `linux-cachyos-eac`), con
   recomendación según hardware, selección de respaldo y chequeo de MiB libres
   en la ESP. Las instalaciones offline usan los artefactos incluidos y
   aclaran qué opt-ins de red requieren sincronización tras el primer arranque.
5. **Perfil de rendimiento y preset `sched-ext`:** elegí uno de los siete
   perfiles canónicos (`balanced` por defecto, `performance`, `development`,
   `studio`, `gaming`, `competitive-gaming`, `battery`).
6. **Gestor de arranque, almacenamiento y preparación Secure Boot / EAC:**
   elegí GRUB o `systemd-boot` UEFI, subvolúmenes Btrfs opcionales
   (preparación `/@snapshots`), cifrado LUKS opcional, preservación de
   dual-boot y preparación explícita opt-in de Competitive Gaming / EAC Linux
   v2 (sin borrar ni modificar claves del firmware en silencio). Preferí todo
   el disco o un esquema UEFI claro y probá rutas LUKS en una VM primero.
7. **Apps, extensiones y lanzadores gaming:** elegí composiciones de
   extensiones (`base-graphical`, `developer`, `studio`, `gaming`, `optional`)
   y lanzadores (`steam`, `lutris`, `heroic-games-launcher` o instalación
   guiada de `epic-games-launcher` con consentimiento propietario explícito).
8. **Cuenta de usuario:** creá tu cuenta diaria y una contraseña fuerte.

Si Calamares falla, reiniciá antes de reintentar y reportá el fallo en el
[selector de issues del instalador](https://github.com/HorneroOS/installer/issues/new/choose)
con nombre de ISO, firmware, elección de cifrado y paso exacto.

## Primer arranque

Retirá el pendrive y arrancá el sistema instalado. Después seguí
[Primeros pasos después de instalar](../applications/post-install-first-steps.md).
Si la máquina no arranca, mirá
[Solución de problemas por síntoma](../troubleshooting/by-symptom.md).
