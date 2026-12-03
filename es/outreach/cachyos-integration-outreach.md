# Borrador de comunicación: Mantenedores de CachyOS

- **Estado:** Borrador en inglés listo para revisión — NO ENVIAR sin
  autorización humana (`GATE-OUTREACH`)
- **Fuente canónica (en inglés):** [cachyos-integration-outreach.md](../../outreach/cachyos-integration-outreach.md)
- **Destinatario:** Mantenedores de CachyOS (`https://github.com/CachyOS`)

El texto destinado al envío permanece en inglés en la fuente canónica enlazada
arriba. Resume los puntos clave para el equipo de CachyOS:

1. **Atribución y postura sin fork propio:** HorneroOS mantiene los kernels
   oficiales de Arch (`linux`, `linux-lts`, `linux-zen`, `linux-hardened`) como
   opción principal e integra los paquetes upstream de CachyOS de manera
   opt-in con atribución explícita.
2. **Política de repositorios en tres niveles sin reemplazo por defecto:**
   Nivel 1 (kernels, headers, módulos coincidentes y artefactos EAC debajo de
   `[core]`/`[extra]`/`[multilib]`), Nivel 2 (herramientas `scx-scheds` /
   `scx-tools` en lista blanca con exclusividad de planificador único) y
   Nivel 3 (userspace ISA `v3`/`v4`/`znver4` únicamente por opt-in explícito,
   con verificación de ISA, snapshot previo y `pacman -Syu` completo).
3. **Integridad criptográfica y detección de solapamientos:** `SigLevel`
   obligatorio en `Required DatabaseOptional`, verificación de `cachyos-keyring`
   contra `F3B607488DB35A47` (`882DCFE48E2051D48E2562ABF3B607488DB35A47`) y
   detección de repositorios superpuestos como `[chaotic-aur]`.
4. **Consumo sin re-firma de EAC Linux v2:** uso intacto de
   `linux-cachyos-eac`, `cachyos-eac-signing-key` y
   `systemd-boot-cachyos-signed` en ruta ESP aislada, fallando cerrado ante
   cualquier entrada en `sbctl`.
