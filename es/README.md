# Documentación de Hornero OS

[![lint](https://github.com/HorneroOS/docs/actions/workflows/lint.yml/badge.svg)](https://github.com/HorneroOS/docs/actions/workflows/lint.yml)
[![Licencia: MIT](https://img.shields.io/github/license/HorneroOS/docs)](../LICENSE)

Buscá una guía según la tarea que querés completar. Este repositorio es el
manual de usuarias, usuarios y colaboradores; los contratos de
implementación quedan en los repositorios de la
[Shell](https://github.com/HorneroOS/shell), la
[CLI](https://github.com/HorneroOS/hornero) y la
[configuración](https://github.com/HorneroOS/config).

> HorneroOS es una familia de sistemas operativos basada en Arch y pensada
> primero para Wayland, usada a diario en producción en múltiples máquinas
> físicas y validada en KVM con UEFI (live e instalación sin cifrar) y menú
> live en Legacy BIOS. **Desktop**, **Studio** y **Gaming** son ediciones
> **Soportadas**, con **Hyprland** (por defecto) y **Niri** como compositores
> Wayland soportados. La release firmada **`v0.2.0`** publica tanto una ISO
> live e instalable con soporte offline como una imagen QCOW2 preinstalada de
> Desktop; **Server**, **Agents**, **Labwc** y el rollback completo de raíz del
> SO siguen **Planificados**. La
> [página de releases](https://horneroos.com/releases) y el
> [estado de instalación](https://horneroos.com/install) muestran la
> disponibilidad vigente.

## Elegí un camino

| Si querés… | Empezá acá |
| --- | --- |
| Entender el estado de releases e instalación | [Primeros pasos](getting-started/README.md) |
| Seguir la guía externa de inicio, lanzamiento y diagnóstico | [Guía de lanzamiento público](getting-started/public-preview-launch-guide.md) |
| Migrar desde Omarchy, CachyOS, Bazzite, COSMIC o Ubuntu | [Migrar desde Linux](getting-started/migrating-from-linux.md) |
| Migrar desde macOS o Windows | [Migrar desde macOS y Windows](getting-started/migrating-from-macos-windows.md) |
| Revisar el anuncio de v0.2.0 y checklist de YouTube | [Anuncio de lanzamiento v0.2.0](releases/v0.2.0-announcement.md) |
| Probar HorneroOS en navegador, VM o Live USB | [Probar sin instalar](getting-started/try-horneroos.md) |
| Adoptar HorneroOS en un equipo u organización | [HorneroOS para Organizaciones](organizations/README.md) · [Resumen web](https://www.horneroos.com/organizations/) |
| Evaluar hosting cloud del Playground o desplegarlo | [Infraestructura](infrastructure/README.md) · [Kit de decisión cloud](infrastructure/cloud-provider-decision-kit.md) |
| Grabar demos y videos de HorneroOS para YouTube | [Studio y producción](studio/README.md) · [Flujo YouTube](studio/youtube-production-workflow.md) |
| Armar VMs QCOW2, capturas o entender los niveles CI | [Infraestructura para contribuir](contributing/README.md) · [Estaciones virtuales](contributing/virtual-workstations-and-screenshots.md) |
| Instalar y dar los primeros pasos | [Instalar paso a paso](getting-started/install-step-by-step.md) · [Primeros pasos post-instalación](applications/post-install-first-steps.md) |
| Instalar sobre un Arch Linux existente | [Instalar en Arch](getting-started/install-on-arch.md) |
| Arrancar un kernel de respaldo, configurar niveles CachyOS, SCX o benchmarks | [Kernel y respaldo](desktop/kernel-and-fallback.md) · [Plataforma de Rendimiento](architecture/performance-platform.md) · [Benchmarks competitivos](architecture/competitive-benchmarks.md) |
| Conocer qué está probado y qué no | [Probado y no probado](hardware/tested-and-untested.md) · [Problemas por síntoma](troubleshooting/by-symptom.md) |
| Usar el escritorio, las apps y el Centro de control | [Desktop](desktop/README.md) · [Apps y flujos](applications/README.md) |
| Conocer el aspecto Hornero Signal: temas, tipografía, accesibilidad | [Hornero Signal](desktop/hornero-signal.md) |
| Cambiar temas, colores o el fondo | [Apariencia](desktop/appearance.md) · [Personalidades](desktop/personalities.md) · [Nests](desktop/nests.md) · [Fondos](desktop/wallpapers.md) |
| Elegir una disposición de barra | [Layouts](desktop/layouts.md) |
| Bloquear, reiniciar o apagar la sesión | [Menú de sesión](desktop/session-menu.md) |
| Buscar un atajo de teclado | [Atajos](desktop/shortcuts.md) |
| Automatizar o inspeccionar el sistema desde una terminal | [horneroctl](desktop/horneroctl.md) |
| Actualizar el sistema y entender los límites de recuperación | [Actualizaciones y recuperación: todavía no hay vuelta atrás del sistema](desktop/updates-and-rollback.md) |
| Entender seguridad, cifrado y límites de confianza | [Seguridad y privacidad](security/README.md) |
| Diagnosticar problemas de gráficos o dispositivos | [Hardware](hardware/README.md) · [Solución de problemas](troubleshooting/README.md) |
| Entender las ediciones y los límites del sistema | [Arquitectura](architecture/README.md) |
| Compilar, probar o contribuir | [Desarrollo](development/README.md) |
| Crear animaciones, shaders o compañeros en Hornero | [Sistema de movimiento](development/motion-system.md) · [ADR de movimiento (en inglés)](../architecture/adr-hornero-motion-system.md) |
| Diseñar una interfaz para HorneroOS | [Lenguaje de diseño](development/design-language.md) |

![Overlay de atajos de teclado con los binds vivos de Hyprland y
buscador, grupo Essential Applications expandido.](https://www.horneroos.com/captures/cap-shell-08.png)

*El overlay de atajos, leído en vivo desde Hyprland — ver
[Atajos](desktop/shortcuts.md). Captura real; se reutiliza
intencionalmente la misma captura de esa guía, no es una copia nueva.*

## Cómo se mantiene precisa esta documentación

Los pasos describen comportamiento disponible en el producto publicado,
salvo que estén marcados como **Planificado** o **Development**. La
disponibilidad de paquetes, instalador y releases puede cambiar; revisá
las páginas vivas de releases e instalación antes de seguir notas viejas.
Los comandos salen de la ayuda de `horneroctl` y de la configuración
actual del producto. Los ejemplos de máquinas personales de la antigua
wiki de dotfiles no son requisitos del sistema.

El sitio web importa estas páginas Markdown en un commit revisado y suma
su propia navegación, búsqueda y presentación responsive. Este
repositorio es dueño del contenido; el sitio no mantiene una segunda
copia.

## Áreas

- [Primeros pasos](getting-started/README.md) — estado de releases y una
  primera mirada segura.
- [HorneroOS para Organizaciones](organizations/README.md) — adoptá el upstream
  compartido de HorneroOS con un overlay organizacional, políticas, manifiestos
  por equipo y perfiles.
- [Desktop](desktop/README.md) — apariencia, fondos, layouts, compositores
  y atajos.
- [Hornero Signal](desktop/hornero-signal.md) — el lenguaje visual de
  HorneroOS: temas, tipografía IBM Plex, glifos, alto contraste y
  movimiento reducido.
- [Apps y flujos](applications/README.md) — el catálogo de aplicaciones
  configurado y los caminos que conectan esas herramientas con Hornero.
- [horneroctl](desktop/horneroctl.md) — puntos de entrada de línea de
  comandos soportados.
- [Hardware](hardware/README.md) — diagnóstico de dispositivos y guía de
  gráficos.
- [Seguridad y privacidad](security/README.md) — cifrado de disco, Secure
  Boot, firewall, firma de releases y límites de confianza.
- [Solución de problemas](troubleshooting/README.md) — recuperate de los
  fallos comunes.
- [Arquitectura](architecture/README.md) — ediciones, propiedad y flujo de
  datos.
- [Infraestructura](infrastructure/README.md) — kit de decisión de proveedores
  cloud, latencia, presupuestos y runbook de despliegue en 19 pasos.
- [Studio y producción multimedia](studio/README.md) — Hornero Demo Studio,
  OBS/PipeWire, 10 escenarios de YouTube y exportación a Kdenlive.
- [Infraestructura para contribuir](contributing/README.md) — estaciones
  virtuales QCOW2, perfiles de pantalla, hipervisores y niveles CI.
- [Desarrollo](development/README.md) — código, QA y caminos de
  contribución.
- [Lenguaje de diseño](development/design-language.md) — identidad del
  producto, principios de UI, mapa de fuentes de verdad y guía para quien
  contribuye al instalador. La autoridad de diseño es la
  [RFC 0001 — Hornero Signal](development/rfc-0001-hornero-signal.md).

## Licencia

[MIT](../LICENSE).

---

[Sitio web](https://www.horneroos.com) ·
[Docs](https://www.horneroos.com/docs) ·
[`HorneroOS/shell`](https://github.com/HorneroOS/shell) ·
[`HorneroOS/hornero`](https://github.com/HorneroOS/hornero) ·
[`HorneroOS/config`](https://github.com/HorneroOS/config) ·
[Issues](https://github.com/HorneroOS/docs/issues) ·
[Licencia](../LICENSE)
