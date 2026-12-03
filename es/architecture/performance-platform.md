# Plataforma de Rendimiento de HorneroOS

La Plataforma de Rendimiento de HorneroOS extiende HorneroOS en selección de
kernel, integración opt-in de CachyOS, perfiles de planificación
`sched-ext` (SCX), slices de recursos systemd para estación de trabajo,
valores sysctl medidos y diagnóstico de solo lectura para Secure Boot, TPM 2.0
y Easy Anti-Cheat Linux v2—sin mantener un fork propio de kernel, sin reemplazar
el userspace de Arch por defecto y sin reiniciar automáticamente.

## Arquitectura multi-proveedor de kernel

El inventario canónico de kernels vive en
[`editions/catalogue.yaml`](https://github.com/HorneroOS/hornero/blob/main/editions/catalogue.yaml)
(`apiVersion: hornero.os/v1`). Tanto `horneroctl kernel` como el instalador
Calamares consumen esa única fuente de verdad:

- **Arch Oficial (`arch-official`, `repositoryLevel: 0`, por defecto):**
  `linux` (por defecto), `linux-lts`, `linux-zen` y `linux-hardened`. Los
  kernels oficiales de Arch siguen siendo opciones de primera clase en todas
  las ediciones.
- **CachyOS Upstream (`cachyos`, `repositoryLevel: 1`, opt-in):**
  `linux-cachyos`, `linux-cachyos-lts`, `linux-cachyos-bore`,
  `linux-cachyos-hardened` y `linux-cachyos-eac` (la variante firmada de
  origen para EAC Linux v2).

Cada entrada declara su paquete `-headers` correspondiente, imagen de arranque,
madurez (`supported`, `preview` o `experimental`), soporte `schedExt`, estado
`eacSigned` y mapeo de módulos NVIDIA (`nvidia-open`, `nvidia-open-dkms` o
precompilados `linux-cachyos*-nvidia-open`).

### Guardas de seguridad del Gestor de Kernels

```sh
horneroctl kernel list --json
horneroctl kernel status --json
horneroctl kernel recommend --mode gaming --json
horneroctl kernel plan install linux-cachyos-eac --json
horneroctl kernel install linux-lts --dry-run
horneroctl kernel switch linux-lts --next-boot --dry-run
horneroctl kernel remove linux-lts --dry-run
horneroctl kernel migrate --target linux-cachyos --dry-run
```

- **Transacciones de sincronización completa:** las instalaciones planifican
  `pkexec pacman -Syu --needed` (nunca actualizaciones parciales `-Sy <pkg>`)
  después de verificar la coherencia ABI entre kernel y userspace de NVIDIA y
  el espacio libre en la partición ESP.
- **Protección del kernel en ejecución y último arrancable:**
  `horneroctl kernel remove` rechaza eliminar el kernel que está corriendo o el
  último kernel arrancable disponible (`kernel.remove_unsafe`).
- **Sin reinicio silencioso:** las instalaciones y cambios de kernel registran
  que se requiere reinicio y dejan que quien administra decida cuándo hacerlo.

## Integración de repositorios CachyOS en tres niveles

HorneroOS integra los repositorios upstream de CachyOS en tres niveles
estrictos opt-in definidos en `config/system/pacman/cachyos-policy.toml` y
aplicados por `horneroctl repo`:

<!-- markdownlint-disable MD013 -->
| Nivel | Alcance | Precedencia | ¿Reemplaza userspace Arch? |
| --- | --- | --- | --- |
| Nivel 1 (`level1`) | Kernels, headers, módulos NVIDIA/ZFS coincidentes, keyring, mirrorlist y artefactos EAC en lista blanca | Debajo de `[core]`, `[extra]`, `[multilib]` | No |
| Nivel 2 (`level2`) | Extiende Nivel 1 con herramientas SCX en lista blanca (`scx-scheds`, `scx-tools`, `cachyos-rate-mirrors`, `ananicy-cpp` validado) | Debajo de `[core]`, `[extra]`, `[multilib]` | No |
| Nivel 3 (`level3`) | Opt-in explícito de userspace optimizado por ISA (`cachyos-v3`, `cachyos-v4`, `cachyos-znver4`) | Encima de `[core]`, `[extra]`, `[multilib]` | Sí (solo opt-in explícito) |
<!-- markdownlint-enable MD013 -->

```sh
horneroctl repo status --json
horneroctl repo plan level1 --isa auto --json
horneroctl repo apply level1 --dry-run
horneroctl repo remove-provider cachyos --dry-run
```

Reglas de integridad y precedencia:

- **Política de firmas:** `SigLevel` debe permanecer en
  `Required DatabaseOptional` (o más estricto). `TrustAll`, `Never` y
  `Optional` fallan cerrado.
- **Ancla de confianza inicial:** antes de habilitar una sección de CachyOS en
  Arch estándar, `cachyos-keyring` se verifica contra la clave de firma
  fijada de CachyOS (`F3B607488DB35A47`, huella
  `882DCFE48E2051D48E2562ABF3B607488DB35A47`).
- **Detección de solapamiento de terceros:** `horneroctl repo status` detecta
  repositorios superpuestos como `[chaotic-aur]` para evitar que paquetes
  competidores oculten en silencio los paquetes de Nivel 1/2.
- **Compuertas de Nivel 3:** el Nivel 3 exige verificación de ISA de CPU
  (`x86-64-v3`, `x86-64-v4` o `znver4`), plan de respaldo/snapshot previo,
  `--yes` y sincronización completa `pacman -Syu`.
- **Remoción segura:** `horneroctl repo remove-provider cachyos` verifica que
  haya un kernel de respaldo oficial de Arch (`linux` o `linux-lts`) activo y
  arrancable antes de retirar el drop-in de CachyOS.

## `sched-ext` (SCX) y los siete perfiles de rendimiento

Los perfiles de rendimiento se declaran en `config/system/scx/profiles.toml` y
se administran con `horneroctl perf` y el Centro de control:

<!-- markdownlint-disable MD013 -->
| ID de perfil | Planificador SCX | Perfil de energía | Slice destino | Modo de experiencia | ¿Requiere kernel EAC? |
| --- | --- | --- | --- | --- | --- |
| `balanced` | EEVDF nativo (u opcional `scx_cosmos` `Auto`) | `balanced` | `user.slice` | `everyday` | No |
| `performance` | `scx_bpfland` (`LowLatency`) | `performance` | `user.slice` | `signal` | No |
| `development` | `scx_rusty` (`Auto`) | `balanced` | `app-agents.slice` | `focus` | No |
| `studio` | `scx_lavd` (`LowLatency`) | `performance` | `app-studio.slice` | `studio` | No |
| `gaming` | `scx_lavd` (`Gaming`) | `performance` | `app-games.slice` | `gaming` | No |
| `competitive-gaming` | `scx_flash` (`Gaming`) | `performance` | `app-games.slice` | `gaming` | Sí (`linux-cachyos-eac`) |
| `battery` | `scx_cosmos` (`PowerSave`) | `power-saver` | `user.slice` | `everyday` | No |
<!-- markdownlint-enable MD013 -->

### Cambios en ejecución vs límites con reinicio

- **En ejecución (sin reinicio):** cambiar de planificador SCX vía
  `scx_loader.service`, actualizar `powerprofilesctl`, aplicar el quantum de
  PipeWire Studio y activar GameMode en Hyprland surte efecto inmediato si
  existe `/sys/kernel/sched_ext`.
- **Requiere reinicio:** pasar a un kernel con soporte `sched-ext` (si falta)
  o arrancar `linux-cachyos-eac` exige un reinicio explícito.
- **Exclusividad de planificador único:** los chequeos previos rechazan
  demonios conflictivos activos (`auto-cpufreq.service`, `tuned.service`,
  `ananicy-cpp.service`, o `scx.service` y `scx_loader.service` juntos).

### Desactivación y vuelta atrás a EEVDF nativo

Cualquier perfil SCX vuelve al planificador nativo EEVDF de Linux con un solo
comando:

```sh
horneroctl perf scheduler disable --dry-run
horneroctl perf scheduler disable --yes
```

O directamente mediante systemd:

```sh
sudo systemctl disable --now scx_loader.service scx.service
```

## Slices de recursos systemd para estación de trabajo

HorneroOS habilita la contabilidad cgroup v2 en
`/usr/lib/systemd/system/user-.slice.d/10-hornero-workstation.conf`
(`CPUAccounting=true`, `IOAccounting=true`, `MemoryAccounting=true`,
`TasksAccounting=true`) y distribuye cuatro slices de usuario para aislar
cargas pesadas sin ahogar al compositor interactivo, el audio ni los juegos:

<!-- markdownlint-disable MD013 -->
| Slice | Carga | `CPUWeight` | `IOWeight` | `MemoryHigh` | Política `systemd-oomd` |
| --- | --- | --- | --- | --- | --- |
| `app-agents.slice` | Sandboxes de agentes de código, builds, contenedores | `50` | `50` | `60%` | `ManagedOOMSwap=kill`, `ManagedOOMMemoryPressure=kill` |
| `app-models.slice` | Inferencia local de LLMs (`ollama`, `llama-server`) | `20` | `20` | `50%` | `ManagedOOMSwap=kill`, `ManagedOOMMemoryPressure=kill` |
| `app-studio.slice` | DAWs, OBS, pipelines creativos de video/3D | `150` | `150` | `75%` | `ManagedOOMSwap=auto`, `ManagedOOMMemoryPressure=auto` |
| `app-games.slice` | Juegos, Wine/Proton, Gamescope | `200` | `200` | Sin límite | `ManagedOOMSwap=auto`, `ManagedOOMMemoryPressure=auto` |
<!-- markdownlint-enable MD013 -->

## Valores sysctl medidos y comandos de restauración

`/usr/lib/sysctl.d/99-hornero-workstation.conf` contiene nueve parámetros
sysctl auditados. Cada uno registra su fundamento, compromiso y comando
exacto de restauración (enmascarable globalmente con
`sudo touch /etc/sysctl.d/99-hornero-workstation.conf && sudo sysctl --system`):

<!-- markdownlint-disable MD013 -->
| Clave | Valor | Default stock | Fundamento y compromiso | Comando de restauración |
| --- | --- | --- | --- | --- |
| `vm.swappiness` | `180` | `60` | Prioriza comprimir páginas anónimas frías en zram antes de descartar caché de páginas activa; mayor trabajo de compresión CPU bajo presión | `sudo sysctl -w vm.swappiness=60` |
| `vm.page-cluster` | `0` | `3` | Desactiva lectura anticipada especulativa 2^N en zram de latencia cero; subóptimo solo en swap sobre HDD rotacional | `sudo sysctl -w vm.page-cluster=3` |
| `vm.watermark_boost_factor` | `0` | `15000` | Evita thrashing prematuro de `kswapd` en asignaciones grandes; compactación apenas menos agresiva para hugepages | `sudo sysctl -w vm.watermark_boost_factor=15000` |
| `vm.watermark_scale_factor` | `125` | `10` | Mantiene ~1,25% de margen de recuperación para evitar bloqueos por direct reclaim | `sudo sysctl -w vm.watermark_scale_factor=10` |
| `vm.max_map_count` | `1048576` | `65530` | Evita `ENOMEM` en juegos Proton/Wine/EAC, IDEs grandes y modelos locales | `sudo sysctl -w vm.max_map_count=65530` |
| `fs.inotify.max_user_watches` | `524288` | `65536` | Evita `ENOSPC` con múltiples editores, recarga de QuickShell y worktrees de agentes | `sudo sysctl -w fs.inotify.max_user_watches=65536` |
| `fs.inotify.max_user_instances` | `1024` | `128` | Soporta LSPs y observadores concurrentes sin alcanzar `EMFILE` | `sudo sysctl -w fs.inotify.max_user_instances=128` |
| `net.core.default_qdisc` | `fq` | `fq_codel` | Pacing Fair Queue requerido por BBR; costo CPU ligeramente mayor a altísimo PPS | `sudo sysctl -w net.core.default_qdisc=fq_codel` |
| `net.ipv4.tcp_congestion_control` | `bbr` | `cubic` | Mantiene rendimiento y bajo RTT interactivo/gaming durante descargas concurrentes; sondeo apenas más agresivo en Wi-Fi de buffer corto | `sudo sysctl -w net.ipv4.tcp_congestion_control=cubic` |
<!-- markdownlint-enable MD013 -->

## Relacionado

- [Benchmarks competitivos y de línea base](competitive-benchmarks.md)
- [Kernel y arranque de respaldo](../desktop/kernel-and-fallback.md)
- [Seguridad, Secure Boot, TPM 2.0 y EAC Linux v2](../security/README.md)
- [Energía y rendimiento](power-performance.md)
- [Aplicaciones de Gaming](../applications/gaming.md)
