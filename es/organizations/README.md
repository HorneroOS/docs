# HorneroOS para Organizaciones

Adoptá el **upstream compartido de HorneroOS** en toda tu organización sin
armar ni mantener un fork privado de Linux. Ya sea que manejes un equipo de
ingeniería de software, un grupo AI-native, un estudio creativo o audiovisual,
una sala de producción musical, un laboratorio de datos e investigación o
estaciones corporativas generales, podés estandarizar políticas de confianza,
conjuntos de aplicaciones por rol, ajustes base de energía/extensiones y
extensiones internas de la shell mediante un overlay liviano en Git
([`HorneroOS/org-template`](https://github.com/HorneroOS/org-template)),
dejando que cada persona elija su compositor, tema, disposición de barra y apps
personales.

Mirá también el [resumen de HorneroOS para Organizaciones](https://www.horneroos.com/organizations/)
en el sitio web, o leé la versión canónica en [inglés](../../organizations/README.md).

> **Estado honesto hoy:** HorneroOS se usa a diario en producción en múltiples
> estaciones de trabajo físicas y está validado en KVM UEFI (live e instalación
> sin cifrar) y arranque live Legacy BIOS. **`v0.2.0`** (`x86_64`) publica
> **Desktop**, **Studio** y **Gaming** como ediciones **Soportadas**, con
> **Hyprland** (por defecto) y **Niri** como compositores Wayland
> **Soportados**. **Server**, **Agents**, **Labwc** y el rollback completo de
> raíz del SO siguen **Planificados**
> ([Actualizaciones y recuperación](../desktop/updates-and-rollback.md)).

---

## Upstream compartido vs. un fork privado del SO

HorneroOS es código abierto (MIT y las licencias upstream de cada paquete), así
que hacer un fork siempre está permitido bajo sus licencias. Sin embargo, para
casi cualquier organización, mantener un fork privado del sistema operativo
genera una carga operativa pesada sin mejorar la seguridad ni la experiencia de
desarrollo.

- **Carga de mantenimiento:** Un fork privado obliga a recompilar ISOs,
  rebasear paquetes y depurar parches propios. Un overlay organizacional usa
  manifiestos JSON simples, un perfil base y un script idempotente.
- **Seguridad y actualizaciones:** Los forks internos demoran los arreglos
  upstream detrás de merges y builds propios. El upstream compartido recibe
  las actualizaciones de HorneroOS y Arch de forma directa.
- **Libertad de cada persona:** Las imágenes cerradas suelen imponer un único
  escritorio rígido. Con un overlay, cada persona elige **Hyprland** o
  **Niri**, cualquier tema Signal, cualquier preset de barra y sus apps
  personales.
- **Onboarding y deriva:** En lugar de reinstalar equipos o mantener scripts
  imperativos pesados, usás comandos `horneroctl` repetibles y vistas previas
  con `--dry-run`.
- **Colaboración upstream:** Un fork interno hace que las mejoras diverjan. Un
  overlay permite aportar altas al catálogo, reportes de hardware y extensiones
  directo al upstream.

Con [`HorneroOS/org-template`](https://github.com/HorneroOS/org-template), tu
organización mantiene únicamente su **política**, sus **manifiestos por rol**,
su **perfil base de espacio de trabajo**, **extensiones PluginKit internas
opcionales** y su **script de onboarding**—nunca un kernel propio ni una
distribución de escritorio bifurcada.

---

## Equipos más allá de ingeniería de software

Las ediciones de HorneroOS y las herramientas declarativas de `horneroctl` se
adaptan de forma directa a equipos técnicos, creativos, científicos y
corporativos:

### Ingeniería de software

- **Edición y compositor:** HorneroOS **Desktop** con **Hyprland** (por defecto)
  o **Niri** con columnas desplazables.
- **Stack típico:** Editores e IDEs (`zed`, `vscodium`, `neovim`), contenedores
  (`podman-desktop`), herramientas de terminal y pulso de GitHub de solo
  lectura (`horneroctl github status`).
- **Higiene del espacio de trabajo:** El sembrado no destructivo con
  `/usr/share/hornero/seed-user.sh` y los hooks `load_user` de Hyprland
  (`*-user.lua`) permiten que cada persona personalice atajos y monitores sin
  perder las actualizaciones de los módulos de fábrica.

### Organizaciones AI-native

- **CLIs de programación con IA en sandbox:** `horneroctl agent` registra
  herramientas locales de programación con IA (`javi-hermes`, `codex`,
  `claude-code`, `muse`, `cursor`, `opencode`, `veasel`). Ejecutar con
  `horneroctl agent run <id> --sandbox` encierra la CLI dentro de una jaula
  `bubblewrap` con `$HOME` en `tmpfs` aislado, credenciales y perfiles de
  navegador enmascarados, `--no-net` opcional y habilitación explícita
  `--allow-git-auth`
  ([Confinamiento de agentes de IA](../security/README.md#confinamiento-de-agentes-de-ia-bubblewrap)).
- **Asistente local opcional y orquestación:** El asistente Hermes opcional
  (`horneroctl assistant`, deshabilitado por defecto) solo habla con el gateway
  local bajo políticas ABAC, y los equipos pueden sumar flujos de
  [Agent Toolkit](https://github.com/ulises-jeremias/agent-toolkit) o motores
  locales (`ollama`, `jan`) mediante manifiestos.
- **Límite de política:** `horneroctl store policy` impide que asistentes de IA
  propongan fuentes de paquetes no permitidas, como repos comunitarios sin
  verificar.

### Estudios creativos y agencias

- **Edición:** HorneroOS **Studio** (edición **Soportada**) incluye
  especializaciones creativas curadas sin imponer relleno de gaming ni de
  oficina no relacionado ([Aplicaciones Studio](../applications/studio.md)).
- **Herramientas de pipeline:** Blender, Kdenlive, OBS Studio, FFmpeg/MLT y
  renders en segundo plano tipados y con lista permitida vía
  `horneroctl studio jobs` (`blender-render`, `ffmpeg-export`,
  `kdenlive-render`, `melt-render`), que nunca sobrescriben salidas existentes
  ni modifican archivos fuente.
- **Edición asistida por IA opcional:** Los equipos que usan Kdenlive o
  Blender pueden habilitar integraciones MCP de
  [Agent Toolkit Creative Studio](https://github.com/ulises-jeremias/agent-toolkit/blob/main/docs/creative-studio/README.md)
  sobre copias de sus directorios de proyecto
  ([Producción creativa asistida por IA](../applications/studio-ai-creative.md)).

### Equipos de diseño, arte y audiovisual

- **Herramientas principales:** Krita, GIMP, Inkscape, darktable, RawTherapee y
  Scribus desde repositorios oficiales de Arch mediante manifiestos
  declarativos.
- **Disciplina visual y de color:** El sistema
  [Hornero Signal](../desktop/hornero-signal.md) ofrece 25 paletas con
  contraste verificado (incluyendo Signal High Contrast, Signal Day y Signal
  Night) además de [Hornero Chromatic](../desktop/chromatic.md) con rollback
  transaccional, dejando que cada diseñador elija tiling o columnas
  desplazables.

### Producción musical y audio

- **PipeWire de baja latencia sin kernel RT propio:** `horneroctl studio audio`
  aplica y revierte drop-ins de quantum y reloj para PipeWire/JACK en espacio
  de usuario sin tocar permisos de root
  ([Audio de baja latencia Studio](../applications/studio-low-latency.md)).
- **Kits reversibles de ruteo:** `horneroctl studio routing` habilita kits
  virtuales en un clic (`live-call`, `browser-backing`, `reaper-low-latency`)
  y ruteo por flujo junto con `qpwgraph`.
- **DAWs y plugins:** Ardour, Carla, Guitarix, Audacity y MuseScore Studio desde
  Arch `extra`; el software propietario **REAPER** (`LicenseRef-EULA`) y el
  puente VST de Windows (`yabridge`) quedan como selección explícita opt-in
  cuando el estudio cuenta con licencia.
- **Cambio instantáneo de perfil:** Capturá un setup musical en
  `horneroctl profile` (Experiencia, Audio y Enrutamiento, Energía, Extensiones,
  Aplicaciones Compañeras) y volvé al modo cotidiano con barra de seguridad de
  15 segundos ([Perfiles e Instantáneas](../desktop/profiles-snapshots.md)).

### Ciencia de datos e investigación

- **Conjuntos reproducibles:** Manifiestos declarativos para JupyterLab, R, GNU
  Octave, QGIS, Zotero, Calibre, Kiwix y runtimes locales Ollama/Jan.
- **Confianza y procedencia:** Fijá `horneroctl store policy` a fuentes
  oficiales de Arch y Flathub verificado para mantener estaciones auditables sin
  depender de `PKGBUILD`s manuales.

### Estaciones de trabajo corporativas generales

- **Edición:** HorneroOS **Desktop** con el layout por defecto **Cockpit** o
  los presets **Classic Top / Classic Bottom / Dock Bottom** para una ergonomía
  tradicional.
- **Stack diario y Web Apps aisladas:** Navegador, LibreOffice/ofimática,
  correo, gestor de contraseñas, VPN y accesos internos SaaS/intranet aislados
  vía `horneroctl store webapp add` (`--user-data-dir` separado por app para
  aislar cookies y sesiones).
- **Disciplina de respaldo de configuración:** `horneroctl backup create` y
  `horneroctl config snapshot create` resguardan la configuración de Hornero de
  forma limpia.

---

## Estandarización sin uniformidad

La mayoría de las herramientas de flota te obligan a elegir entre anarquía
total o un escritorio bloqueado. HorneroOS separa los **invariantes de la
organización** de la **ergonomía personal**:

- **Qué estandariza la organización:**
  - Límites de confianza de fuentes de software (`horneroctl store policy`)
  - Software base y por rol (`horneroctl store manifest apply`)
  - Estado base de energía/reposo y extensiones revisadas
    (`horneroctl profile apply --domains power,extensions`)
  - Enlaces internos o tarjetas de estado opcionales (`extensions/org-links` vía
    PluginKit)
- **Qué elige libremente cada persona:**
  - **Compositor:** **Hyprland** (por defecto) o **Niri** con columnas
    desplazables ([Compositores Wayland](../desktop/compositors.md))
  - **Tema:** Cualquiera de los 25 temas **Hornero Signal** o paletas de
    **Hornero Chromatic** ([Apariencia](../desktop/appearance.md))
  - **Layout de barra:** Cualquiera de los 16 presets de **Hornero Shell** como
    Cockpit, Hornero Left, Hornero Right, Horizon o Minimal Top
    ([Layouts](../desktop/layouts.md))
  - **Apps personales:** Cualquier aplicación personal permitida por la
    `store policy` activa de la organización

Como `horneroctl profile apply <id> --domains power,extensions` omite
explícitamente el dominio `experience` (`mode`, `theme`, `layout_preset`),
volver a correr el onboarding nunca pisa el tema, el fondo de pantalla ni el
layout de nadie.

---

## Arquitectura técnica de adopción

Cada patrón de abajo usa capacidades que ya existen hoy en `HorneroOS/hornero`,
`HorneroOS/shell`, `HorneroOS/config` y
[`HorneroOS/org-template`](https://github.com/HorneroOS/org-template).

### 1. Hornero Apps y manifiestos declarativos (`horneroctl store manifest`)

[Hornero Apps](../desktop/hornero-apps.md) unifica repositorios nativos de Arch,
Flathub, AppImages, canales oficiales de proveedores y Web Apps aisladas detrás
de un catálogo declarativo firmado (`catalog/apps.v1.json`) con un modelo de
procedencia de 8 niveles (`arch_official`, `hornero_official`,
`vendor_official_repo`, `vendor_official_binary`, `flathub_verified`,
`flathub_community`, `community_package`, `official_web_app`).

Exportá una máquina de referencia o aplicá manifiestos versionados de equipo
de forma idempotente:

```sh
# Exportar apps gestionadas y política desde un host de referencia
horneroctl store manifest export ./estacion-equipo.json --yes

# Previsualizar qué instalaría un manifiesto sin cambiar nada
horneroctl store manifest apply ./manifests/engineering-ai.json --dry-run

# Importar y aplicar un manifiesto de rol con confirmación explícita
horneroctl store manifest import ./manifests/engineering-ai.json --yes
horneroctl store manifest apply ./manifests/engineering-ai.json --yes
```

Cada mutación de la tienda (`install`, `remove`, `update`, `policy`,
`manifest`, `sources`) escribe una entrada JSON estructurada en el registro de
auditoría del usuario en `~/.local/state/hornero/store/audit.jsonl`.

### 2. Políticas de fuentes de software (`horneroctl store policy`)

Definí qué niveles de procedencia y formatos están permitidos antes de que
corra cualquier instalación:

```sh
# Inspeccionar la política activa
horneroctl store policy show --json

# Restringir a entradas Oficial y Flathub Verificado
horneroctl store policy set --verified-only true --yes

# Restringir a licencias de código abierto aprobadas por OSI/FSF
horneroctl store policy set --open-source-only true --yes

# Permitir solo fuentes explícitas (bloquea AUR y Flathub sin verificar)
horneroctl store policy set \
  --allowed-sources arch_official,hornero_official,flathub_verified --yes
```

La validación de política corre dentro de `horneroctl store` antes de ejecutar
cualquier transacción y también bloquea que asistentes de IA de Hornero
propongan fuentes no permitidas.

### 3. Perfiles de estación de trabajo (`horneroctl profile`)

[Perfiles e Instantáneas](../desktop/profiles-snapshots.md) empaquetan 5
dominios composables en espacio de usuario (`experience`, `audio`, `power`,
`extensions`, `companion_apps`) con instantánea `baseline` inmutable, respaldo
automático `previous` y barra de confirmación de 15 segundos en Quickshell:

```sh
# Importar un perfil base portable de la organización
horneroctl profile import ./profiles/org-base.json --id org-base --yes

# Aplicar solo energía y extensiones preservando tema y layout personales
horneroctl profile apply org-base --domains power,extensions --yes

# Inspeccionar deriva o revertir si hace falta
horneroctl profile diff org-base --json
horneroctl profile revert --to previous --yes
```

### 4. Sembrado no destructivo, temas y layouts

Al provisionar un Arch Linux existente o actualizar valores de fábrica para una
cuenta de usuario existente, `/usr/share/hornero/seed-user.sh` (también
expuesto vía `horneroctl config materialize --dest "$HOME"`) copia **únicamente
archivos faltantes** y nunca sobrescribe configuraciones personales:

```sh
/usr/share/hornero/seed-user.sh --dest "$HOME" --dry-run
/usr/share/hornero/seed-user.sh --dest "$HOME"
horneroctl config refresh-hypr --dry-run
```

Cada persona puede cambiar temas y layouts de barra en cualquier momento:

```sh
horneroctl appearance theme list
horneroctl appearance theme apply patagonia --yes
horneroctl shell preset list
horneroctl shell preset apply hornero-left --yes
```

### 5. Extensiones de Hornero Shell de la organización (PluginKit)

Las organizaciones pueden distribuir widgets internos livianos—como una tarjeta
y botón de barra con enlaces a la intranet (`extensions/org-links/` en
`HorneroOS/org-template`)—sin bifurcar `HorneroOS/shell`:

```sh
horneroctl plugin validate ./extensions/org-links
horneroctl plugin install-local ./extensions/org-links --dry-run
horneroctl plugin trust org-links --yes
horneroctl plugin enable org-links --yes
horneroctl plugin action list
```

> **Límite de confianza de extensiones:** Las extensiones QML de Hornero Shell
> corren **en proceso dentro de Quickshell con los permisos del usuario
> autenticado** y no tienen sandbox de sistema operativo. Los plugins recién
> instalados arrancan deshabilitados, los no oficiales requieren `trust`
> explícito sobre el hash del paquete antes de habilitarse, y las acciones
> tipadas del broker en `horneroctl plugin action` pasan por política ABAC y
> registro de auditoría. Revisá el código QML en code review antes de confiarlo
> en todo un equipo ([Guía de autoría de extensiones](../development/extensions.md),
> [Plataforma PluginKit](../development/pluginkit-platform.md)).

### 6. Flujos Studio, Agent Toolkit y harnesses de IA

- **Diagnóstico Studio y herramientas de audio/render:**

```sh
horneroctl studio doctor
horneroctl studio audio status
horneroctl studio routing enable live-call --yes
horneroctl studio jobs list
```

- **Agentes de programación con IA en sandbox y asistente opcional:**

```sh
horneroctl agent list
horneroctl agent doctor
horneroctl agent run codex --sandbox --dry-run
horneroctl assistant status
horneroctl assistant policy
```

Para orquestación multi-repositorio e integraciones MCP de Creative Studio,
los equipos pueden sumar
[Agent Toolkit](https://github.com/ulises-jeremias/agent-toolkit) encima sin
empotrar un runtime de agentes dentro de la imagen base del SO.

### 7. Actualizaciones, postura de recuperación y límites honestos

Mantené explícitos los límites operativos al planificar un despliegue
organizacional:

- **Hoy no hay rollback del SO:** HorneroOS informa actualmente su backend de
  instantáneas como `none`. `horneroctl package check` es de solo lectura y
  `horneroctl package upgrade --yes` ejecuta una actualización completa
  `pkexec pacman -Syu` **sin** crear un punto de restauración automático del SO
  ([Actualizaciones y recuperación: todavía no hay vuelta atrás del sistema](../desktop/updates-and-rollback.md)).
- **Verificá la preparación de recuperación explícitamente:** Corré
  `horneroctl recovery doctor` para inspeccionar la plomería local; no tomes
  el esquema Btrfs ni la presencia de `snapper` como una función de
  restauración soportada de HorneroOS.
- **Qué *sí* es reversible hoy:** Configuraciones de Hornero en espacio de
  usuario (`horneroctl config snapshot create --yes`,
  `horneroctl backup create --yes`), perfiles de estación
  (`horneroctl profile revert`), aplicaciones de temas Chromatic
  (`horneroctl appearance chromatic rollback --yes`) y remoción de Flatpaks o
  Web Apps.
- **Práctica recomendada de actualización en organizaciones:** Creá primero una
  instantánea de configuración, probá las actualizaciones completas de Arch/Hornero
  en 1–2 máquinas piloto antes de pasarlas al resto del equipo y mantené la
  verificación de LUKS/Secure Boot en tu checklist piloto (en `v0.2.0`, están
  validados la instalación Calamares UEFI sin cifrar y la QCOW2 de Desktop,
  mientras que el cifrado completo LUKS y Calamares en Legacy BIOS siguen como
  rutas sin validar/avanzadas; `Server`, `Agents` y `Labwc` siguen
  **Planificados**). Mirá [Seguridad y privacidad](../security/README.md) y
  [Ediciones](../architecture/editions.md).

---

## Playbook paso a paso para el despliegue

1. **Evaluá de forma segura sin borrar equipos:**
   - Descargá la **QCOW2 preinstalada de Desktop** o la **ISO Live e
     instalable** firmada de `v0.2.0`, verificá tanto `.sig` como `.sha256`
     contra la clave GPG de releases de HorneroOS
     (`FCFBEE43925AB5429362278AE59EAB44AA2498DC`) y probala localmente en KVM o
     en hardware de prueba ([Primeros pasos](../getting-started/README.md),
     [Probá HorneroOS sin instalar](../getting-started/try-horneroos.md)).
   - Nunca cargues secretos corporativos ni credenciales productivas en una
     sesión pública efímera del Browser Playground.
2. **Creá el overlay de tu organización desde `HorneroOS/org-template`:**
   - Usá [`HorneroOS/org-template`](https://github.com/HorneroOS/org-template)
     para crear un repositorio interno (por ejemplo, `tu-org/hornero-overlay`).
   - Adaptá `policy/hornero-apps-policy.json`, los manifiestos de rol en
     `manifests/`, `profiles/org-base.json` y `extensions/org-links/`.
3. **Hacé un piloto con 2–3 estaciones de trabajo:**
   - Corré `horneroctl system info --json` y
     `horneroctl hardware rollcall --markdown` para registrar el estado base de
     hardware y edición.
   - Previsualizá el onboarding de forma segura antes de mutar el estado:

     ```sh
     ./scripts/onboard.sh --team engineering --dry-run
     ```

   - Inspeccioná `horneroctl doctor`, `horneroctl store doctor` y
     `horneroctl store policy show --json`.
4. **Desplegá perfiles de equipo:**
   - Corré `./scripts/onboard.sh --team <base|engineering|studio|research> --yes`
     en estaciones nuevas (o agregá `--with-agent-toolkit` en equipos de
     ingeniería AI-native).
   - Invitá a cada persona a personalizar su compositor (`Hyprland` o `Niri`),
     tema Hornero Signal y preset de barra inmediatamente después del
     onboarding.
   - Definí una cadencia liviana de actualizaciones (probando
     `horneroctl package check` y `horneroctl package upgrade` en hosts piloto
     luego de correr `horneroctl config snapshot create --yes`).
5. **Contribuí y colaborá upstream:**
   - Mantené chico tu repositorio interno. Enviá altas verificadas al catálogo
     de Hornero Apps, reportá compatibilidad de hardware redactada y compartí
     extensiones PluginKit o mejoras de documentación upstream para que tu
     equipo nunca quede atrapado manteniendo un fork privado.

---

## Colaboración directa con mantenedores y GitHub Sponsors voluntario

HorneroOS es código abierto y gratuito para adoptar. **El patrocinio es
completamente voluntario y nunca es requisito para usar, desplegar, personalizar
o bifurcar HorneroOS.**

Las organizaciones que dependen de HorneroOS y quieren sostener el desarrollo
upstream o colaborar directamente con los mantenedores pueden apoyar el
proyecto a través de
[GitHub Sponsors (`https://github.com/sponsors/ulises-jeremias`)](https://github.com/sponsors/ulises-jeremias).

Sujeto a disponibilidad de los mantenedores y a un alcance acordado de mutuo
acuerdo, la colaboración directa con los mantenedores de HorneroOS puede ayudar
a las organizaciones con:

- **Guía de adopción y planificación de despliegue:** Evaluar el encaje en
  flotas de ingeniería, equipos AI-native, estudios creativos, investigación o
  escritorios generales sin construir un fork privado.
- **Repositorios de setup organizacional:** Estructurar y revisar tu
  repositorio overlay basado en `HorneroOS/org-template`.
- **Perfiles, colecciones de apps y extensiones a medida:** Diseñar paquetes
  verificados `ApplicationManifest`, líneas base `SoftwarePolicy`, perfiles
  portables y extensiones internas PluginKit.
- **Integraciones internas, de IA y Studio:** Integrar portales internos como
  Web Apps aisladas, configurar harnesses de programación con IA en sandbox
  (`horneroctl agent` y
  [Agent Toolkit](https://github.com/ulises-jeremias/agent-toolkit)) o ajustar
  flujos de audio/render de Creative Studio.
- **Diagnóstico y resolución de problemas:** Revisar salidas redactadas de
  `horneroctl doctor` y `horneroctl hardware rollcall` en hardware o flujos
  específicos.
- **Priorización upstream:** Alinear mejoras compartidas en el upstream y altas
  al catálogo que beneficien tanto a tu organización como a la comunidad de
  HorneroOS.

Acá no se ofrece ni implica ningún SLA comercial, tiempo de respuesta
garantizado, certificación ni plan de soporte pago: cualquier colaboración
directa se coordina con transparencia según disponibilidad y alcance acordado.

---

## Guías relacionadas

- [Plantilla de Overlay Organizacional (`HorneroOS/org-template`)](https://github.com/HorneroOS/org-template)
- [Hornero Apps](../desktop/hornero-apps.md)
- [Resumen CLI de `horneroctl`](../desktop/horneroctl.md)
- [Perfiles e Instantáneas](../desktop/profiles-snapshots.md)
- [Compositores Wayland](../desktop/compositors.md)
- [Actualizaciones y recuperación: todavía no hay vuelta atrás del sistema](../desktop/updates-and-rollback.md)
- [Seguridad y privacidad](../security/README.md)
- [Aplicaciones Studio](../applications/studio.md)
- [Primeros pasos](../getting-started/README.md)
