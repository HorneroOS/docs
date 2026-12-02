# Personalidades visuales

Una **personalidad visual** define cómo se *sienten* las superficies de Hornero
Shell —suavidad de esquinas, peso de bordes, marco de superficie, balance de
atmósfera, estilo de chips y sesgo de curvas de movimiento— sin cambiar los
colores de tu tema, el fondo de pantalla ni el layout de barra.

> **Estado de release.** Las personalidades visuales (`appearance.personality`)
> y el valor de fábrica **`Cozy + Signal`** llegan con `hornero-shell`
> `2.0.0+`, `hornero-config` `0.12.0+` y `horneroctl` `0.2.10+` (la ola de
> paquetes `v0.2.1`). Las ISO previas de `v0.2.0` usaban radios y bordes fijos
> de Signal.

## Las seis personalidades

Hornero define seis IDs cerrados de personalidad. **`cozy`** es el valor de
fábrica y entrega la estética `Cozy + Signal` de entrada:

| Id | Superficie | Redondeo | Borde | Sesgo de curva | Cara sugerida |
| --- | --- | --- | --- | --- | --- |
| `cozy` | `ceramic` | `1.25×` | `1 px` | `smooth` | `morph` |
| `signal` | `instrument` | `1.00×` | `1 px` | `smooth` | `plate` |
| `kawaii` | `pill` | `1.60×` | `1 px` | `lively` | `morph` |
| `quiet` | `minimal` | `1.15×` | `1 px` | `smooth` | `minimal` |
| `neo` | `bezel` | `0.75×` | `1 px` | `snappy` | `trace` |
| `arcade` | `pixel` | `0.50×` | `2 px` | `snappy` | `cockpit` |

Qué prioriza cada personalidad:

- **`cozy` (Cozy + Signal, por defecto):** Equilibrio cálido de cerámica con
  esquinas apenas más suaves, chips redondeados, luz de lámpara amable y cero
  scanlines.
- **`signal`:** Precisión de instrumento aeroespacial y Dieter Rams: esquinas
  base `3 / 5 / 8 px` en escala `1.0×`, líneas finas de `1 px`, chips `bezel`
  e iluminación ambiental contenida.
- **`kawaii`:** Calidez lúdica con geometría `pill` más redondeada, chips
  `kawaii`, curvas de asentamiento `lively` y mayor presencia de lámpara y
  mascota.
- **`quiet`:** Minimalismo editorial calmo con esquinas suaves, bordes
  livianos, chips `soft`, cero grano, cero scanlines y menos cromo visual.
- **`neo`:** Marcos geométricos filosos con esquinas ajustadas, contornos
  estructurales marcados, curvas `snappy` y disponibilidad de scanlines
  sutiles.
- **`arcade`:** Geometría táctil de instrumento retro con esquinas escalonadas
  `0.5×`, biseles de `2 px` (bajan a `1 px` en Alto contraste), curvas
  `snappy` y permiso de fósforo/scanlines en temas oscuros.

## Cómo se combinan de forma ortogonal

`appearance.personality` es una capa de presentación no destructiva sobre tus
elecciones actuales:

- **Temas y Chromatic:** Los 25 [temas Signal](appearance.md) y las paletas de
  [Hornero Chromatic](chromatic.md) quedan intactos. Cambiar de personalidad
  nunca pisa tu paleta ni tu fondo.
- **Layouts de barra y caras de workspaces:** Los 16 [layouts](layouts.md)
  funcionan con cualquier personalidad. Cada personalidad nombra un
  `suggestedWorkspaceFace` (`morph`, `plate`, `minimal`, `trace` o `cockpit`),
  ofrecido como sugerencia opcional en vez de pisar en silencio
  `bar.workspaces.face`.
- **Modos de experiencia y perfiles de movimiento:** Los modos de experiencia
  (`Focus`, `Everyday`, `Signal`, `Gaming`, `Studio`) y los perfiles globales de
  movimiento (`Expressive`, `Balanced`, `Performance`, `Reduced Motion`)
  mantienen el control. Las salvaguardas de accesibilidad siguen mandando:
  **Alto contraste** fuerza bordes nítidos de `1 px` y fondos opacos, y
  **Reducir movimiento** fuerza curvas `snappy` con transiciones espaciales de
  `0 ms`.
- **Shaders, plugins y greeter:** `VisualTokens` lleva la personalidad activa
  tanto a los shaders GPU de la Shell como a los respaldos por software,
  `PluginKit` expone `Theme.personality` y `Theme.personalityMeta` a las 37
  [extensiones](extensions.md) oficiales, y el greeter de SDDM/`greetd` refleja
  las mismas seis personalidades vía `theme.conf` o
  `HORNERO_GREETER_PERSONALITY`.

## Elegir una personalidad

Podés cambiar de personalidad de forma interactiva o desde una terminal:

- **Centro de control:** Abrí **Ajustes → Apariencia → Personalidad visual**
  (*Visual personality*) y elegí cualquiera de las seis opciones. Si tu
  indicador de workspaces actual difiere del sugerido por la personalidad, un
  botón en línea te deja adoptarlo en un clic.
- **Hornero Welcome:** En **First Flight → Make It Yours**, probá
  personalidades sueltas o dentro de [Hornero Nests](nests.md) iniciales sobre
  el escenario en miniatura en vivo, con protección atómica **Revert** y
  **Apply & Keep**. Mirá [Hornero Welcome](hornero-welcome.md).
- **Terminal (`horneroctl`):**

```sh
horneroctl appearance personality get
horneroctl appearance personality get --json
horneroctl appearance personality set signal --dry-run
horneroctl appearance personality set kawaii --yes
```

Las llamadas que modifican estado actualizan `appearance.personality` de forma
atómica en `shell.json` conservando el resto de las claves. Los archivos
`shell.json` existentes que omiten `appearance.personality` toman `"cozy"` por
defecto automáticamente sin necesidad de migración.

## Guías relacionadas

- [Hornero Nests](nests.md) · [Temas y apariencia](appearance.md)
- [Hornero Signal](hornero-signal.md) · [Hornero Welcome](hornero-welcome.md)
- [Guía del Living Desktop](living-desktop.md) · [`horneroctl`](horneroctl.md)
