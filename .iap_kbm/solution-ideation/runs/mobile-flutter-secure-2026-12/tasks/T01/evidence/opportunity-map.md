---
type: SOL
id: SOL-MOB-OM-001
title: Mapa de oportunidades — app móvil Flutter segura (Android/iOS) con mapa de unidades, FCM y telemetría de dispositivo
description: Señales y oportunidades para una app móvil Flutter (Android e iOS) alineada con ISO/IEC 27001:2022, ISO/IEC 27017 y OWASP MASVS/Mobile Top 10. Incluye mapa de unidades con Google Maps, notificaciones push con FCM y captura de datos de dispositivo. Evidencia separada de hipótesis. Pendiente de revisión humana (G1).
version: 0.1.0
status: draft
owner: human:pendiente-asignar
classification: internal
tags: [flutter, mobile, seguridad, iso27001, iso27017, owasp, masvs, google-maps, fcm, g1]
ideation_stage: opportunity
ideation_run: mobile-flutter-secure-2026-12
generated:
  by: innovation-opportunity-scout/0.4.0
  at: 2026-12-05T21:50:00-05:00
sources:
  - resource: https://owasp.org/www-project-mobile-top-10/
  - resource: https://github.com/OWASP/mastg/releases
related: []
---
# Mapa de oportunidades

## Justificación y fuentes
Fuentes de referencia de seguridad: OWASP Mobile Top 10 2024 y OWASP MASVS/MASTG. La solicitud menciona "OWASP 2026"; **no existe evidencia de una edición 2026 del Mobile Top 10** en la fuente oficial consultada. Este documento usa la edición vigente y deja la referencia "2026" como punto a confirmar por el equipo.

## Señales (evidencia)
| ID | Señal | Tipo | Certeza |
|---|---|---|---|
| S1 | Requisito explícito de cumplimiento ISO/IEC 27001 y 27017 para la app. | Requisito del solicitante | Alta |
| S2 | Requisito de visualizar unidades en mapa con Google Maps y API Key. | Requisito del solicitante | Alta |
| S3 | Requisito de notificaciones push con FCM. | Requisito del solicitante | Alta |
| S4 | Requisito de capturar SDK, versión de SO, IP e ID de equipo. | Requisito del solicitante | Alta |
| S5 | Una API Key de Google Maps embebida en una app móvil es extraíble del binario por ingeniería inversa. | Hecho técnico documentado | Alta |
| S6 | La IP y los identificadores de equipo son datos personales en la mayoría de marcos de protección de datos. | Marco normativo general | Media (depende de jurisdicción) |

## Oportunidades
- **O1 — Clave de Maps sin valor explotable:** restringir la clave por paquete/bundle y SHA-1/ID de app, limitarla a los SDK de mapas y topar cuotas; la lógica sensible se mueve al backend.
- **O2 — Datos de unidades filtrados en servidor:** la app recibe solo las unidades autorizadas al usuario, reduciendo fuga de datos y coste de API.
- **O3 — Push sin datos sensibles:** FCM como canal de aviso; el contenido real se consulta autenticado.
- **O4 — Telemetría de dispositivo minimizada:** capturar lo necesario para seguridad (versión de SO, integridad) y tomar la IP en servidor, no del cliente.
- **O5 — Alineación de controles:** mapear MASVS y OWASP Mobile Top 10 a controles ISO 27001:2022 (Anexo A) y a controles de nube de ISO/IEC 27017.

## Incertidumbres
- Jurisdicción de usuarios y base legal para IP e identificadores de equipo.
- Plataforma de backend (nube y proveedor) no especificada.
- Número de unidades, frecuencia de actualización de posiciones y si existe tiempo real.
- Si existe alcance offline requerido.
- Nivel de seguridad objetivo (MASVS L1, L2 o L2+R).

## Handoff
Pasa a G2 (problem framing). No constituye requisito aprobado.
