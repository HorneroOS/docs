# Desarrollo y contribución

HorneroOS se desarrolla entre repositorios. Empezá identificando la capa
dueña del comportamiento y después leé el `AGENTS.md`, el README y las
instrucciones para colaboradores de ese repositorio antes de editar.

## Elegí un camino de contribución

- [Arquitectura](../architecture/README.md) — encontrá al dueño de un
  cambio.
- [PluginKit 4: la plataforma de extensiones](pluginkit-platform.md) —
  recorrido por las superficies de contribución, ajustes tipados y widgets por
  instancia.
- [Lenguaje de diseño](design-language.md) — identidad de producto compartida,
  principios de interfaz y fuentes de diseño autorizadas entre repositorios.
- [Sistema de Movimiento Hornero](motion-system.md) — tokens consolidados de
  movimiento, perfiles, transiciones de fondo, visualizadores, helpers de
  `PluginKit` y compañeros pixel-art.
- [Contrato de interacción](interaction-contract.md),
  [RFC 0002: Hornero Chromatic](rfc-0002-hornero-chromatic.md),
  [estudio Cozy Hackerpunk](signal-cozy-hackerpunk-study.md) y
  [auditoría de calidad visual](visual-quality-audit.md) — páginas de diseño
  en español.
- [Guía de extensiones](extensions.md) — PluginKit 3, manifest v3, glifos y
  widgets de escritorio.
- [Pruebas](testing.md) — elegí chequeos enfocados y aceptación gráfica.
- [Estaciones virtuales, perfiles de pantalla y fábrica de capturas](../contributing/virtual-workstations-and-screenshots.md)
  — VMs QCOW2, matriz de hipervisores, escenarios y niveles CI.
- [Flujo de producción para YouTube y contenido](../studio/youtube-production-workflow.md)
  — Hornero Demo Studio, captura OBS/PipeWire y exportación a Kdenlive.
- [Calidad y releases](quality-and-releases.md) — clases de evidencia,
  aceptación gráfica, firma y cómo se construyen las releases.
- [Contribuir](contributing.md) — expectativas de ramas, revisión y trabajo
  entre repositorios.
- [Internacionalización](i18n.md) — contrato actual de idioma y strings.
- [Wiki de dotfiles histórica](dotfiles-wiki-disposition.md) — cómo se evaluó
  el conocimiento anterior antes de reutilizarlo.
- [Estudio de experiencia](experience-reference-study.md) — patrones de
  producto actuales de proyectos relacionados y las decisiones que HorneroOS
  toma a partir de ellos.
- [Matriz competitiva](competitive-capability-matrix.md) — comparación
  respaldada por evidencia contra referencias de escritorio upstream.
- [Borradores de comunicación externa (sin enviar)](../outreach/README.md) —
  borradores técnicos listos para revisión dirigidos a Epic Games
  (`linux-gaming@epicgames.com`) y mantenedores de CachyOS (`GATE-OUTREACH`).
- [Asistente Hermes](hermes-assistant-architecture.md) — el contrato de diseño
  del asistente opcional de Hornero respaldado por Hermes.
- [Auditoría de backlog](backlog-audit-2026-10-19.md) — hallazgos de la
  auditoría del ecosistema, reconciliación del backlog e índice de issues
  creadas.

## Regla de fuente de verdad

Implementá el comportamiento en el repositorio dueño. Mantené este
manual enfocado en guía para usuarias, usuarios y colaboradores; dejá
los detalles de API y los contratos a nivel código con su implementación.
El sitio web importa este repositorio en un commit revisado y es dueño
de la navegación y la presentación, no de una copia paralela de la
documentación.

## Verdad del producto

HorneroOS se usa a diario en producción en estaciones físicas y está validado
en KVM con UEFI y Legacy BIOS. Aun así, que un entorno de desarrollo funcione
o que exista el paquete de un componente no implica que cada subfunción esté
certificada. Revisá el estado actual de releases e instalación antes de
escribir guías o afirmaciones. Etiquetá explícitamente las funciones
planificadas y las restricciones específicas de paquetes.

## Reportá un bug

Abrí un reporte enfocado en el repositorio dueño del comportamiento que
falla. Incluí la revisión del componente, el resultado esperado y el
real, la reproducción más corta y las primeras líneas de error
relevantes ya sanitizadas. Nunca adjuntés capturas privadas ni logs
personales completos.

- [Shell](https://github.com/HorneroOS/shell/issues) — escritorio y
  Ajustes.
- [Config](https://github.com/HorneroOS/config/issues) — valores por
  defecto y packs de temas.
- [horneroctl](https://github.com/HorneroOS/hornero/issues) —
  comportamiento de la CLI.
- [Website](https://github.com/HorneroOS/website/issues) — páginas
  públicas y presentación de la documentación.
- [Installer](https://github.com/HorneroOS/installer/issues) — arranque
  de la ISO, instalación con Calamares y reportes del primer arranque.
