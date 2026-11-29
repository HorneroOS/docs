# Hardware y funciones: probado y no probado

HorneroOS se usa a diario en producción en múltiples estaciones de trabajo
físicas y está validado en KVM. Esa afirmación cubre el sistema en conjunto;
cada clase de equipo y función abajo conserva su nivel honesto de evidencia, y
un sistema de uso diario igual tiene limitaciones concretas y declaradas. Usá
esta página antes de asumir que un dispositivo puntual anda en tu máquina.

> **Enviá tus pruebas de hardware:** Los reportes de la comunidad en hardware
> real o hipervisores amplían esta matriz. Compartí diagnósticos saneados con
> el
> **[formulario de Reporte de compatibilidad de hardware](https://github.com/HorneroOS/hornero/issues/new?template=hardware-report.yml)**.

## Matriz de compatibilidad de hardware

Abajo figuran únicamente equipos y VMs observados de forma directa; las clases
sin validar se indican con honestidad sin extrapolar resultados.

<!-- markdownlint-disable MD013 -->

| Equipo / Clase | CPU | GPU | Wi-Fi/BT | Audio | Firmware/Arranque | Compositor | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **ASUS ROG Strix G16 (`G615LR`)** *(notebook Studio física)* | `x86_64` Intel *(VMD desactivado)* | RTX 5070 Ti (`GB205M`, `615.78.08` manual) + eDP `2560×1600` | Intel BE200 *(Wi-Fi OK; pairing BT sin probar)* | PipeWire + Focusrite Scarlett *(captura HDMI sin probar)* | UEFI (Secure Boot off) + LUKS + Btrfs + `linux-lts` | Hyprland | **USER-VERIFIED** *(uso diario Studio)* |
| **Estación desktop de referencia** *(`gaming-host-nvidia-rtx3060`)* | `x86_64` desktop | RTX 3060 (`GA106`, `615.78.08`, Vulkan 1.4.351) | No registrado en fixture | PipeWire *(base)* | UEFI + fallback `linux-lts` | Hyprland | **AUTOMATED-VERIFIED** *(doctor 11/13)* |
| **Estaciones físicas adicionales en uso diario** *(3+ equipos totales)* | `x86_64` *(SKUs no publicados)* | Drivers Arch upstream | Kernel upstream | PipeWire + WirePlumber | UEFI sin cifrar (ruta soportada `v0.2.0`) | Hyprland y Niri | **USER-VERIFIED** *(uso diario Desktop/Studio/Gaming)* |
| **VM QEMU / KVM UEFI** *(ISO `v0.2.0` y QCOW2 Desktop)* | `x86_64` KVM | `virtio-vga-gl` (VirGL, 60 FPS) | NIC VirtIO | PipeWire / VirtIO | UEFI (`OVMF`), Calamares `3.4.3` sin cifrar y `systemd-boot` | Hyprland y Niri | **AUTOMATED-VERIFIED** *(E2E PASS `v0.2.0`)* |
| **VM QEMU / KVM Legacy BIOS** *(ISO `v0.2.0`)* | `x86_64` KVM | `virtio-vga-gl` / VGA | NIC VirtIO | PipeWire / VirtIO | Menú de arranque live Legacy BIOS *(instalación Calamares BIOS y LUKS sin validar)* | Hyprland | **Menú live PASS** *(instalación auto sin validar)* |
| **VMware Workstation / Fusion** *(host `x86_64`)* | `x86_64` | `vmwgfx` *(3D activado)* | NIC virtual | Audio virtual | UEFI | Hyprland | **Compatible** *(probar `QSG_RHI_BACKEND` si da negro)* |
| **Oracle VirtualBox** *(host `x86_64`)* | `x86_64` | `llvmpipe` *(desactivar 3D)* | NIC virtual | Audio virtual | UEFI | Hyprland | **Fallback por software** *(VMSVGA 3D da pantalla negra)* |
| **Apple Silicon (`M1`–`M4`) y ARM64** | `ARM64` | N/A | N/A | N/A | N/A | N/A | **No soportado** *(solo `x86_64`; UTM TCG es muy lento)* |

## Madurez por función

| Área | Estado hoy | Qué significa |
| --- | --- | --- |
| Escritorio Hyprland | **Soportado** (por defecto) | Sesión Wayland por defecto |
| Sesión Niri | **Soportado** | Opción de compositor Wayland desplazable |
| Instalación UEFI sin cifrar | **Soportado** | Validada en ISO `v0.2.0` (KVM + físico) |
| Calamares Legacy BIOS y LUKS | **Sin validar / avanzado** | Menú live BIOS PASS; instalación auto y LUKS sin probar en `v0.2.0` |
| Rollback de sistema | **Planificado** | Backend `none`; no existe restore completo de SO |
| Launchers extra | **Planificado o referencia** | Lutris, Bottles y Heroic no tienen soporte instalado |
| Handheld y VR | **Planificado o experimental** | Ningún dispositivo cualificado |
| Ediciones Server y Agents | **Planificado** | Sin imagen instalable |

<!-- markdownlint-enable MD013 -->

El detalle de ediciones está en [Ediciones](../editions/README.md); el contrato
de rollback, en
[Actualizaciones y recuperación](../desktop/updates-and-rollback.md).

## No corrido o sin certificar por dispositivo

- Chequeos especializados por dispositivo: grabación OBS NVENC, cargas de
  render Vulkan, suspensión/reanudación, conexión en caliente de monitores
  externos y captura HDMI en combinaciones arbitrarias de hardware.
- Cualquier generación NVIDIA puntual de terceros, cableado híbrido, handheld,
  casco VR, interfaz de audio o pantalla fuera de los equipos probados. Tu
  propio chequeo, reportado con versiones y logs, es la evidencia que vale.

## Reportar tu hardware

1. Corré diagnósticos saneados (nunca pegues usuarios, hostnames, números de
   serie, SSIDs de Wi-Fi ni tokens):

   ```sh
   horneroctl doctor
   lspci -nnk
   journalctl -b -k -p warning --no-pager
   ```

2. Abrí el
   **[formulario de Reporte de compatibilidad de hardware](https://github.com/HorneroOS/hornero/issues/new?template=hardware-report.yml)**
   con tu versión exacta de ISO o paquetes AUR, modo de firmware (`UEFI` o
   `Legacy BIOS`), elección de cifrado, edición y compositor.
3. Para diagnóstico de fallos, mirá
   [Problemas por síntoma](../troubleshooting/by-symptom.md).
