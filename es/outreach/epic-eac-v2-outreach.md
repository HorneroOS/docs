# Borrador de comunicación: Epic Games (`linux-gaming@epicgames.com`)

- **Estado:** Borrador en inglés listo para revisión — NO ENVIAR sin
  autorización humana (`GATE-OUTREACH`)
- **Fuente canónica (en inglés):** [epic-eac-v2-outreach.md](../../outreach/epic-eac-v2-outreach.md)
- **Destinatario:** `<mailto:linux-gaming@epicgames.com>`

El texto destinado al envío permanece en inglés en la fuente canónica enlazada
arriba. Resume los cuatro puntos verificados de HorneroOS Gaming Edition:

1. **Consumo sin re-firma de EAC Linux v2 de CachyOS:** consumo directo de
   `linux-cachyos-eac`, `cachyos-eac-signing-key`,
   `systemd-boot-cachyos-signed` y módulos firmados coincidentes; rechazo
   cerrado (`fail-closed`) si algún artefacto figura en
   `/usr/share/secureboot/files.db` (`sbctl`).
2. **Entrada UEFI aislada sin chainload desde GRUB sin firma:** ruta ESP
   dedicada `/boot/EFI/hornero-eac/systemd-bootx64.efi` y entrada NVRAM
   propia (`HorneroOS Competitive Gaming (EAC Linux v2)`), preservando claves
   Microsoft UEFI CA, claves OEM/de usuario y Windows Boot Manager.
3. **Contrato propietario en `catalog/apps.v1.json`:** consentimiento explícito
   para `epic-games-launcher` y `fortnite` gestionado por el lanzador, sin
   omitir autenticación ni reemplazar el runtime Proton soportado por Epic, y
   distinguiendo preparación local de aceptación en servidores de Epic/EAC.
4. **Cero inyección y solo lectura en plugins:** `hornero-gaming-hud` expone
   telemetría de sistema/sesión sin inyectar overlays ni memoria en juegos
   protegidos, y `hornero-game-library` descubre manifiestos locales sin leer
   ni exponer tokens o credenciales.
