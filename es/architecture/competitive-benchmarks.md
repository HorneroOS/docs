# Matriz competitiva y benchmarks de línea base

Esta página resume las capacidades arquitectónicas verificadas en siete
distribuciones Linux para estación de trabajo y gaming junto con mediciones
en vivo sobre hardware real del host de referencia `colibri`, obtenidas de
`HorneroOS/playground`:

- [`distributions/competitive-matrix.json`](https://github.com/HorneroOS/playground/blob/main/distributions/competitive-matrix.json)
- [`distributions/benchmarks/colibri-baseline.json`](https://github.com/HorneroOS/playground/blob/main/distributions/benchmarks/colibri-baseline.json)

**Política de veracidad:** las comparaciones arquitectónicas reflejan
especificaciones públicas verificadas y contratos de repositorio. Los números
de rendimiento en metal se informan **únicamente** cuando se ejecutaron sobre
hardware real; los kernels no arrancados y las distribuciones externas se
marcan explícitamente como `not_measured_on_metal` (`GATE-HOST-BOOT`).

## Línea base en el host de referencia (`colibri`)

Medido en vivo el `2026-12-03T16:20:27Z` en `colibri` (AMD Ryzen 9 5900X de
12 núcleos / 24 CPUs, `x86-64-v2` + `x86-64-v3`, 15878 MiB de RAM, GPU
NVIDIA, Linux `7.3.6-arch1-2`, planificador nativo `eevdf`,
`sched_ext_supported: true` sin herramientas SCX instaladas todavía):

<!-- markdownlint-disable MD013 -->
| Sonda | Muestras | Mediana | p95 | Desv. est. | Estado |
| --- | --- | --- | --- | --- | --- |
| Jitter de despertar en reposo (objetivo 10 ms) | `n=20` | `0.072 ms` | `0.085 ms` | `0.058 ms` | `measured` |
| Jitter bajo carga acotada (`app-agents`: `CPUQuota=400%`, `MemoryHigh=512M`, `CPUWeight=50`) | `n=20` | `0.058 ms` | `0.073 ms` | `0.007 ms` | `measured` (`p95_delta_ms: -0.012`) |
| `horneroctl --json version` | `n=7` | `2.121 ms` | `2.519 ms` | `0.228 ms` | `measured` |
| `horneroctl --json mode status` | `n=7` | `46.792 ms` | `108.31 ms` | `32.194 ms` | `measured` |
| `horneroctl --json gaming doctor` | `n=7` | `3.539 ms` | `53.866 ms` | `26.84 ms` | `measured` |
| `hyprctl -j version` | `n=7` | `3.808 ms` | `19.998 ms` | `8.707 ms` | `measured` |
| `qs ... ipc call debug dump` | `n=7` | `20.382 ms` | `24.672 ms` | `2.44 ms` | `measured` |
<!-- markdownlint-enable MD013 -->

Los nueve sysctl de estación de trabajo en
`/usr/lib/sysctl.d/99-hornero-workstation.conf` (`vm.swappiness=180`,
`vm.page-cluster=0`, `vm.watermark_boost_factor=0`,
`vm.watermark_scale_factor=125`, `vm.max_map_count=1048576`,
`fs.inotify.max_user_watches=524288`, `fs.inotify.max_user_instances=1024`,
`net.core.default_qdisc=fq`, `net.ipv4.tcp_congestion_control=bbr`) se
verificaron activos (`matches_target: true`) en `colibri`.

### Compuertas de kernels y planificadores no arrancados

Los siguientes objetivos **no** están medidos en metal en `colibri` porque
cambiar kernels del host, repositorios de pacman o estado de firmware Secure
Boot / TPM requiere autorización explícita (`GATE-HOST-BOOT` /
`GATE-HOST-SB-TPM`):

- `linux-cachyos`: `not_measured_on_metal` (`GATE-HOST-BOOT`)
- `linux-cachyos-eac`: `not_measured_on_metal` (`GATE-HOST-BOOT`,
  `GATE-HOST-SB-TPM`)
- Perfiles `scx_loader` (`scx_bpfland`, `scx_lavd`, `scx_rusty`, `scx_flash`,
  `scx_cosmos`): `not_measured_on_metal` (`GATE-HOST-BOOT`; los paquetes SCX no
  están instalados en el host de línea base)

## Matriz arquitectónica competitiva de siete distribuciones

<!-- markdownlint-disable MD013 -->
| Distribución | Modelo de proveedor de kernel | Orquestación `sched-ext` / SCX | Postura Secure Boot y EAC Linux v2 | Aislamiento por slices | Estado de benchmark en metal |
| --- | --- | --- | --- | --- | --- |
| **HorneroOS** | `arch-official` por defecto + integración CachyOS opt-in en 3 niveles (sin fork propio) | 7 perfiles canónicos vía `scx_loader`, preflight exclusivo, vuelta atrás a EEVDF en 1 comando | Diagnóstico solo lectura SB/TPM/LUKS PCR 7; consumo sin re-firma de `linux-cachyos-eac` + `systemd-boot-cachyos-signed` aislado | `user-.slice.d` + `app-agents`, `app-models`, `app-studio`, `app-games` | `measured_on_colibri_baseline` |
| **Omarchy** | Arch `linux` estándar | Sin orquestador SCX de 7 perfiles integrado | Secure Boot manual de Arch; sin entrada `systemd-boot` firmada para EAC v2 | `user.slice` estándar | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **CachyOS** | `linux-cachyos` propio + repositorios ISA que reemplazan el userspace de Arch por defecto | Mantenedor upstream de `scx-scheds` / `scx-tools` + `ananicy-cpp` opcional | Publicador upstream de `linux-cachyos-eac`, `cachyos-eac-signing-key`, `systemd-boot-cachyos-signed` | `user.slice` estándar | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Bazzite** | Kernel personalizado inmutable Fedora Atomic por rebase OCI | `scx_lavd` / `scx-scheds` vía `ujust` / Handheld Daemon | `shim-signed` de Fedora + MOK; sin `systemd-boot` CachyOS EAC v2 | `user.slice` estándar de Fedora | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Universal Blue** | Kernel Fedora/UBlue inmutable por etiqueta OCI | Valores por defecto `tuned` de Fedora salvo imagen derivada | Shim de Fedora + flujo MOK UBlue; sin `systemd-boot` CachyOS EAC v2 | Enfoque Podman/devcontainers; sin slices Hornero para agentes/modelos/juegos | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Fedora** | Kernel oficial de Fedora (EEVDF + `sched_ext` mainline) | `tuned` / `tuned-ppd`; SCX vía paquetes/COPR | Shim oficial + Red Hat UEFI CA | `user.slice` + `systemd-oomd` estándar | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
| **Nobara** | Kernel propio `kernel-nobara` como principal | Ajustes gaming/planificador + SCX opcional | Secure Boot desactivado/no soportado por defecto por kernel propio sin firma | Slices estándar de Fedora/KDE | `not_measured_on_metal` (`GATE-HOST-BOOT`) |
<!-- markdownlint-enable MD013 -->

## Relacionado

- [Plataforma de Rendimiento de HorneroOS](performance-platform.md)
- [Energía y rendimiento](power-performance.md)
- [Matriz competitiva de capacidades](../development/competitive-capability-matrix.md)
