# Pantalla de bloqueo y login

La pantalla de bloqueo y la pantalla de login corren en momentos distintos de
una sesión. Hyprlock bloquea una sesión activa de Hyprland. SDDM
(`hornero-greeter`) o `greetd` (`hornero-greeter-greetd`) muestran la pantalla
de login antes de que empiece una sesión.

## Bloquear la sesión

Presioná **Super + L** para pedir un bloqueo a Hornero Shell. Hypridle maneja
los temporizadores de inactividad en la sesión configurada y puede pedir un
bloqueo antes de acciones de energía de pantalla o suspensión. El host debe
tener instaladas las herramientas de Hyprland y los servicios de sistema
correspondientes.

![La pantalla de sesión bloqueada: un reloj grande y fecha sobre un fondo
oscuro, un campo de contraseña en un panel chico y una tarjeta de
notificaciones que queda ilegible hasta desbloquear.](https://www.horneroos.com/captures/cap-lock-01.png)

*La pantalla de bloqueo de sesión (Hyprlock) en el equipo del maintainer — el
nombre de usuario mostrado es el suyo. Esta es la pantalla de bloqueo, no el
greeter de login. Captura, 19 de noviembre de 2026.*

Si la pantalla no se bloquea, revisá primero la Shell y la sesión de Hyprland:

```sh
horneroctl doctor
horneroctl shell logs --lines 100
```

No corras un segundo bloqueador en paralelo con el bloqueador activo de la
sesión.

![Ajustes, página Pantalla de bloqueo con interruptores para ocultar
notificaciones al bloquear, recolorear el logo, desbloqueo con huella digital
con contador de intentos, la línea de marca, reloj de 12 horas y ancho del
panel de bloqueo.](https://www.horneroos.com/captures/cap-cc-12.png)

*Ajustes → Pantalla de bloqueo: privacidad, huella digital y apariencia del
próximo bloqueo. Captura de escritorio en vivo en el equipo del maintainer,
19 de noviembre de 2026.*

## Hornero Greeter

[HorneroOS/greeter](https://github.com/HorneroOS/greeter) publica la pantalla
de login de Hornero Signal en dos paquetes separados de AUR que pueden convivir
en el mismo sistema:

- **`hornero-greeter` (`1.6.0+`):** Tema Qt 6 para SDDM (`sddm.service`).
- **`hornero-greeter-greetd` (`0.5.0+`):** Greeter Wayland nativo en Qt 6/QML
  (`hornero-greetd-greeter`) para `greetd` (`greetd.service`) ejecutado a
  pantalla completa bajo `cage`.

Ambos comparten la misma paleta Hornero Signal, el saludo de Javi, el selector
de cuentas por canales y el contrato de teclado y accesibilidad. No reinicies
un gestor de pantalla activo (`sddm` o `greetd`) desde una sesión gráfica en
curso.

### SDDM (`hornero-greeter`)

Las instalaciones desde la ISO de HorneroOS traen SDDM con `hornero-greeter`
habilitado. En un sistema Arch existente, instalá `hornero-greeter`
(`yay -S hornero-greeter`); instala `/etc/sddm.conf.d/10-hornero.conf` para
elegir el tema `hornero` sin sobrescribir `/etc/sddm.conf`.

Guardá tus ajustes locales en `/usr/share/sddm/themes/hornero/theme.conf.user`.
Para previsualizar cambios sin cerrar sesión:

```sh
sddm-greeter-qt6 --test-mode --theme /usr/share/sddm/themes/hornero
```

### `greetd` (`hornero-greeter-greetd`)

`hornero-greeter-greetd` habla directamente el protocolo `greetd-ipc(7)` y
corre a pantalla completa bajo `cage` (con `-s` activado para conservar el
cambio de consola virtual).

1. **Instalá el paquete** (trae `greetd`, `cage`, `qt6-base`,
   `qt6-declarative`, `qt6-wayland` y `ttf-ibm-plex`):

   ```sh
   yay -S hornero-greeter-greetd
   ```

2. **Instalá el stack PAM del greeter** para que `cage` obtenga una sesión de
   seat en `logind` mediante `pam_systemd.so` (el paquete `greetd` de Arch
   solo incluye `/etc/pam.d/greetd`, no `/etc/pam.d/greetd-greeter`):

   ```sh
   sudo install -m644 \
     /usr/share/doc/hornero-greeter-greetd/greetd-greeter.pam.example \
     /etc/pam.d/greetd-greeter
   ```

3. **Configurá `/etc/greetd/config.toml`** apuntando a
   `/usr/bin/hornero-greetd-session` como usuario `greeter`. Ese wrapper crea
   un `XDG_RUNTIME_DIR` y `XDG_CACHE_HOME` privados y luego lanza
   `cage -s -- env QT_QPA_PLATFORM=wayland /usr/bin/hornero-greetd-greeter`:

   ```toml
   [terminal]
   vt = 1

   [default_session]
   command = "/usr/bin/hornero-greetd-session"
   user = "greeter"
   ```

   Mirá `/usr/share/doc/hornero-greetd-greeter/config.toml.example` para ver
   la plantilla comentada completa.

#### Descubrimiento y prioridad de sesiones (`greetd`)

`hornero-greetd-greeter` lee las sesiones desde
`<datadir>/wayland-sessions/*.desktop` (y `xsessions` cuando está habilitado).
Las sesiones estables siempre aparecen antes que las experimentales, y una
sesión experimental nunca queda elegida por defecto:

1. HorneroOS Desktop
2. HorneroOS Hyprland, luego HorneroOS Niri, luego HorneroOS Gaming y
   HorneroOS Competitive Gaming
3. Hyprland independiente, Niri, Gaming/`gamescope` en Wayland, otras sesiones
   Wayland y sesiones X11
4. Cualquier sesión marcada como `experimental` (al final y con chip
   `EXPERIMENTAL`)

#### Cambiar entre SDDM y `greetd`

Como `hornero-greeter` y `hornero-greeter-greetd` instalan archivos disjuntos,
ambos paquetes pueden quedar instalados al mismo tiempo mientras `systemd`
define qué gestor de pantalla arranca al iniciar.

Para pasar de SDDM a `greetd` (verificá primero `/etc/pam.d/greetd-greeter` y
`/etc/greetd/config.toml`, y hacé el cambio desde una TTY o reiniciá para
aplicar):

```sh
sudo systemctl disable sddm.service
sudo systemctl enable greetd.service
```

Para volver de `greetd` a SDDM:

```sh
sudo systemctl disable greetd.service
sudo systemctl enable sddm.service
```

#### Solución de problemas con `greetd`

- **`No backend was able to open a seat`:** falta `/etc/pam.d/greetd-greeter` o
  no incluye `pam_systemd.so`. Copiá `greetd-greeter.pam.example` como se
  muestra arriba.
- **`XDG_RUNTIME_DIR is not set`:** `/etc/greetd/config.toml` está llamando a
  `cage` o `hornero-greetd-greeter` directo en lugar de
  `/usr/bin/hornero-greetd-session`.
- **Estado desconectado (falta `GREETD_SOCK`):** `hornero-greetd-greeter` se
  ejecutó fuera de `greetd`.
- **Pantalla en blanco o fallo de login:** presioná **Ctrl + Alt + F2**
  (habilitado por `cage -s`) para abrir una TTY y revisá
  `journalctl -b -u greetd --no-pager`.

Mirá [estado de releases](https://horneroos.com/releases),
[estado de instalación](https://horneroos.com/install) y el
[repositorio del greeter](https://github.com/HorneroOS/greeter) antes de
instalar o actualizar componentes de login.
