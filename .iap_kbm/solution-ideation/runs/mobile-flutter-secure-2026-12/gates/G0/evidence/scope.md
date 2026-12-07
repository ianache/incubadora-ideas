# G0 — Iniciativa y alcance (run mobile-flutter-secure-2026-12)

## Objetivo
Explorar y documentar la arquitectura de una app móvil Flutter para Android e iOS, segura y alineada con ISO/IEC 27001:2022, ISO/IEC 27017 y OWASP (MASVS / Mobile Top 10), que incluya:
- Mapa de unidades con Google Maps y API Key.
- Notificaciones push con FCM.
- Captura de datos del dispositivo (SDK, versión de SO, IP, identificador de equipo).

## Escenario
greenfield (no se describe un producto existente; sin As-Is que recuperar).

## Audiencia
Equipo de arquitectura y seguridad; después, requirements engineering (solo si un humano aprueba G6).

## Fuentes
- Solicitud del usuario (requisitos de alto nivel).
- Búsqueda pública: OWASP Mobile Top 10 (edición vigente 2024; no se encontró edición 2026 en la fuente oficial), OWASP MASVS/MASTG.
- Sin acceso a sistemas, cuentas, API Keys reales ni datos de usuarios.

## Límites éticos y de autorización
- No se realizan pruebas de seguridad sobre sistemas reales ni de terceros.
- Los experimentos E1–E6 (SOL-MOB-EP-001) quedan **pendientes**; requieren autorización explícita del propietario sobre sus propios entornos antes de ejecutarse.
- Ninguna clave real, credencial ni dato personal se incluye en los entregables.
- Identidad humana en este run: declaración, no autenticación.

## Incertidumbres declaradas
Jurisdicción, nivel MASVS objetivo, proveedor de nube, volumen de unidades, necesidad de offline y de tiempo real, edición OWASP "2026", identidad de aprobadores.

## Criterios de innovación
Diversidad (≥8 conceptos en 7 ejes), trazabilidad a fuentes, separación evidencia / hipótesis, ninguna validación inventada.

## Decisión requerida
Un humano debe aprobar G0 con `approve-gate` antes de iniciar las tareas T01–T06.
