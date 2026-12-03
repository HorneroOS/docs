# Gaming: Proton, GameMode, Gamescope y MangoHud

Cómo correr juegos en HorneroOS y cómo distinguir un problema de
juego de uno de sistema. HorneroOS no publica acá claims de
performance ni de frames: medí tu máquina, con tus juegos.

## Revisá primero si está listo

```sh
horneroctl gaming doctor
horneroctl mode set gaming
horneroctl gaming selection show
```

El doctor reporta solo capacidad y registro: Vulkan, loader de
32 bits, Steam, GameMode, Gamescope, MangoHud, audio y controles.
Nunca afirma que un juego va a correr ni a qué velocidad.

![Página Gaming de Settings con resultados del doctor. Un aviso
dice que Gaming no instala nada hasta que confirmes; abajo,
diecinueve de veinte chequeos pasan con detalle en lenguaje
llano.](https://www.horneroos.com/captures/cap-cc-14.png)

*Los mismos chequeos en Settings → Gaming. Reporta preparación,
no instala nada. Captura de la máquina del mantenedor,
19 de noviembre de 2026.*

## Steam y Proton

Steam es opt-in; instalalo solo si lo querés. Proton lo gestiona
Steam: elegí la versión por juego en Propiedades → Compatibilidad
y cambiá una cosa por vez.

- Opciones de lanzamiento en Propiedades → General del juego.
  El patrón oficial es variables primero y `%command%` donde
  corresponde, por ejemplo variables de offload en una laptop
  híbrida (mirá [Gráficos híbridos y NVIDIA](../hardware/hybrid-graphics-nvidia.md)
  en la guía de hardware).
- Leé las opciones registradas por HorneroOS con
  `horneroctl gaming launch-options` antes de inventar flags.
- Activá el pre-caching de shaders de Steam y esperá que termine
  antes de juzgar tirones del primer lanzamiento.
- Para un juego que no arranca, activá el log de Proton desde
  sus opciones y guardá el log que Steam escribe en tu home.

## GameMode, MangoHud y Gamescope: de a uno

- GameMode es parte de la base de plataforma. Sumalo a un solo
  juego y medí ese juego; no apiles todas las herramientas y
  después adivines cuál ayudó o empeoró.
- MangoHud es un overlay para medir frame times. Juzgá la
  fluidez por el gráfico de frame times en tu sesión, no por un
  promedio publicado por otra persona.
- Gamescope corre un juego en su propia sesión anidada, útil
  para límites de resolución y frames que vos definís. Partí
  de su sesión por defecto y agregá una opción por vez.

El modo Gaming automático se elige con
`horneroctl mode set gaming`; cambia el modo de escritorio, no
la compatibilidad de un juego.

## Launchers más allá de Steam

Lutris, Bottles, Wine y Heroic están planificados o son solo
referencia en la [matriz Gaming](gaming.md),
no soporte Gaming instalado. Que un título funcione en un launcher
instalado a mano es tu configuración funcionando, no una
garantía de HorneroOS.

## Límites honestos

- Los títulos competitivos con Easy Anti-Cheat Linux v2 (como Fortnite
  gestionado por Epic Games Launcher) exigen consentimiento propietario
  explícito, cuenta de Epic Games, Secure Boot, TPM 2.0, `linux-cachyos-eac` y
  `systemd-boot-cachyos-signed` con firmas intactas de origen (prohibida la
  re-firma con `sbctl`), cero inyección de overlays y habilitación en los
  servidores de Epic/EAC. La preparación local de `horneroctl gaming doctor` /
  `horneroctl security eac-check` no garantiza aceptación del servidor.
- HorneroOS nunca omite la autenticación de Epic o Steam ni reemplaza por
  defecto sus runtimes soportados de Proton, DXVK o vkd3d-proton.
- EEVDF nativo sigue siendo el planificador por defecto; los perfiles gaming
  con SCX (`gaming`, `competitive-gaming`) son opt-in mediante
  `horneroctl perf set`.
- VRR y HDR son experimentales y necesitan pantalla cualificada.
