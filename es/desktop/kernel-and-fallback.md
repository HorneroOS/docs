# Kernel y arranque de respaldo

HorneroOS **no** mantiene un fork propio del kernel. Los kernels oficiales de
Arch Linux (`linux` por defecto, `linux-lts`, `linux-zen`, `linux-hardened`)
siguen siendo opciones de primera clase junto con las variantes upstream opt-in
de CachyOS (`linux-cachyos`, `linux-cachyos-lts`, `linux-cachyos-bore`,
`linux-cachyos-hardened`, `linux-cachyos-eac`) declaradas en
`editions/catalogue.yaml`.

## Ver qué corre y qué hay instalado

```sh
horneroctl kernel status --json
horneroctl kernel list --json
uname -r
```

`uname -r` muestra el kernel en ejecución. `horneroctl kernel status` también
informa si hace falta reiniciar, el tipo de cargador (`systemd-boot` o `grub`),
la presencia de kernel de respaldo y la coherencia de módulos NVIDIA/DKMS.

## Administrar kernels con `horneroctl kernel`

```sh
horneroctl kernel recommend --mode gaming --json
horneroctl kernel plan install linux-lts --json
horneroctl kernel install linux-lts --dry-run
horneroctl kernel switch linux-lts --next-boot --dry-run
horneroctl kernel remove linux-lts --dry-run
horneroctl kernel migrate --target linux-cachyos --dry-run
```

Invariantes de seguridad aplicados por `horneroctl kernel`:

- **Solo sincronización completa:** `install` usa `pkexec pacman -Syu --needed`,
  nunca actualizaciones parciales.
- **Preflight de NVIDIA y ESP:** `plan` verifica la alineación ABI entre
  kernel y userspace de NVIDIA y el espacio libre en la partición ESP antes de
  tocar paquetes.
- **Sin borrado inseguro:** `remove` rechaza desinstalar el kernel en
  ejecución o el último kernel arrancable (`kernel.remove_unsafe`).
- **Sin reinicio automático:** las instalaciones y cambios dejan registrado el
  estado pendiente y esperan a que quien administra reinicie.

## Repositorios opt-in de CachyOS Nivel 1

Instalar kernels de CachyOS requiere habilitar la integración Nivel 1
(`horneroctl repo plan level1`), que ubica `[cachyos]` debajo de `[core]`,
`[extra]` y `[multilib]`, mantiene `SigLevel = Required DatabaseOptional`,
verifica `cachyos-keyring` (`F3B607488DB35A47`) y nunca reemplaza el userspace
de Arch. Para volver a kernels solo de Arch:

```sh
horneroctl kernel switch linux --yes
horneroctl repo remove-provider cachyos --dry-run
```

Mirá [Plataforma de Rendimiento de HorneroOS](../architecture/performance-platform.md)
para la política de repositorios en 3 niveles y
[Seguridad y privacidad](../security/README.md) para la ruta UEFI sin re-firma
de `linux-cachyos-eac`.

## Guardá un kernel de respaldo antes de necesitarlo

Un kernel de repuesto solo ayuda si está instalado y tiene entrada de arranque
antes de que una actualización rompa el principal. Mantené `linux-lts` (o
`linux`) instalado junto a cualquier kernel preview o experimental, confirmá su
entrada con `horneroctl boot entries` y probá arrancarlo una vez con el sistema
sano.

No trates un kernel de respaldo como rollback completo del sistema operativo:
cambia solo el kernel que arrancás, no los paquetes ni archivos de `/etc`. Mirá
[Actualizaciones y recuperación](updates-and-rollback.md).

## Arrancar un kernel de respaldo

- **systemd-boot (UEFI):** usá
  `horneroctl kernel switch linux-lts --next-boot --yes` (vía
  `bootctl set-oneshot`) o mantené `Space` al inicio para elegir la entrada de
  respaldo.
- **GRUB:** mostrá el menú de GRUB al iniciar, abrí **Opciones avanzadas de
  HorneroOS** y elegí la entrada del kernel de respaldo.

Confirmá que aterrizaste en ese kernel:

```sh
uname -r
horneroctl doctor
```

Si la máquina queda estable en el respaldo, seguí ahí y guardá ambas versiones
de kernel junto a `horneroctl doctor --json` para tu reporte. Si fallan ambos
kernels, mirá [Solución de problemas por síntoma](../troubleshooting/by-symptom.md).

## Después de actualizar el kernel

- Reiniciá pronto cuando una actualización reemplaza el kernel para que
  coincidan kernel y módulos.
- Los módulos gráficos por kernel (`nvidia-open-dkms` o
  `linux-cachyos*-nvidia-open`) deben coincidir con el kernel destino y con
  `nvidia-utils`. Mirá
  [Gráficos híbridos y NVIDIA](../hardware/hybrid-graphics-nvidia.md).
- Las entradas GRUB de snapshots Btrfs no son recuperación de sistema probada;
  rigen los límites manuales de
  [Actualizaciones y recuperación](updates-and-rollback.md).
