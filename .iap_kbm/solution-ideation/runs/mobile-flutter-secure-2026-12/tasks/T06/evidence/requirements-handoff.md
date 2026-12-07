---
type: SOL
id: SOL-MOB-RH-001
title: Handoff a requirements engineering — app móvil Flutter segura con mapa, avisos y telemetría mínima
description: Paquete de entrada para requirements engineering con decisiones aprobadas (G0–G5), diseño propuesto, hipótesis y experimentos pendientes, decisiones humanas abiertas y criterios de entrada al Requirements Context Pack. No contiene historias de usuario ni requisitos aprobados. G6 pendiente de selección de concepto por un humano.
version: 0.2.0
status: draft
owner: human:pendiente-asignar
classification: internal
tags: [flutter, mobile, handoff, requirements, offline, privacidad, g6]
ideation_stage: handoff
ideation_run: mobile-flutter-secure-2026-12
generated:
  by: innovation-requirements-handoff/0.4.0
  at: 2026-12-06T15:21:21-05:00
sources:
  - resource: design/ideation/mobile-flutter-secure-2026-12/opportunity-map.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/problem-framing.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/concept-portfolio.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/solution-concepts.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/experiment-plan.md
  - resource: raw_content/acta_de_entrevistas_de_descubrimiento_y_validaci_n.md
  - resource: raw_content/dictamen_legal_sobre_base_de_licitud_y_retenci_n_d5.md
related: [SOL-MOB-OM-001, SOL-MOB-PF-001, SOL-MOB-CP-001, SOL-MOB-SC-001, SOL-MOB-EP-001]
---
# Handoff a requirements engineering

**G6 pendiente.** Este documento no es aceptación de requirements engineering. G6 necesita que un humano seleccione el concepto a transferir. Hasta entonces, el diseño es una propuesta.

## Trazabilidad del proceso

| Gate | Decisión | Estado |
|---|---|---|
| G0 | Alcance y límites éticos | Aprobado por human:ilver |
| G1 | Decisiones D1–D9 (OWASP, MASVS L2, RGPD y norma local, Oracle OKE/OCI, alcance de datos, 20 unidades, 10 s, tiempo real, offline) | Aprobado por human:ilver |
| G2 | Problema, JTBD y pains con entrevistas y dictamen legal | Aprobado por human:ilver |
| G3 | Portafolio C1–C15 | Aprobado por human:ilver |
| G4 | Comparación de conceptos y diseño combinado | Aprobado por human:ilver; selección de conceptos pendiente |
| G5 | Plan de experimentos H1–H12, E1–E10 | Aprobado por human:ilver; ningún experimento ejecutado |
| G6 | Selección de concepto y handoff | Pendiente |

## Concepto propuesto para transferir (pendiente de selección humana)

Diseño combinado de SOL-MOB-SC-001: C1 (BFF con OIDC y PKCE), C2 (mapa servidor-céntrico), C3 (push como aviso), C4 (identificador de instalación App Set ID / IDFV), C6 (caché offline cifrada con sincronización diferida), C7 (telemetría mínima con retención del dictamen), C12 (reconstrucción de trazo marcada como estimada) y C15 (vista ejecutiva secundaria). C5 es opcional. C11 está condicionado a la decisión I2. C8 queda para fase 2. C9 solo si hay más de una app. C10 descartado. C13 fuera de alcance. C14 diferido.

**Selección humana:** `PENDING`.

## Restricciones y datos vigentes

- Plataformas: Android e iOS con Flutter.
- Servicios externos obligatorios: Google Maps Platform (API Key) y Firebase Cloud Messaging. Nube: Oracle OKE y OCI.
- Escala (D6–D8): hasta 20 unidades por cliente final, actualización cada 10 s, visualización en tiempo real.
- Offline (D9): obligatorio para transportistas en zonas sin cobertura celular ni GPS.
- Referencias (D1, D2): OWASP Mobile Top 10 2024 y MASVS 2.1 con MASTG como guía de pruebas; nivel L2 con controles R solo en pinning y atestación.
- Cumplimiento: ISO/IEC 27001:2022 y 27017:2015. Ley N.° 29733 como base, con RGPD como alineación (D3 y dictamen).
- Datos de login (D5 vigente): SDK, versión de SO, marca, modelo, IP e identificador de equipo.
- Retención (dictamen): registro activo de sesión hasta 90 días tras la última sesión; logs de auditoría con IP e identificador hasta 12 meses, luego anonimización o supresión.
- Base legal (dictamen): contrato para SDK, SO e identificador; interés legítimo para marca, modelo e IP; seguridad de la información para IP. No se exige opt-in separado si el uso se limita a fines operativos.
- Condiciones de producción (dictamen): aviso de privacidad en la pantalla de login; identificador reseteable en lugar de IMEI.

## Preguntas abiertas

Bloqueantes para requisitos, con responsable:

1. **Decisión I2 (humano):** ampliar D5 con batería, señal, permisos, operador y GPS en turno. Afecta a C11 y C15.
2. **Decisión I3 (humano):** reducir el identificador a App Set ID / IDFV en lugar de IMEI.
3. **Decisión I4 (humano):** la flota de 45 unidades de una entrevista contradice D6 (hasta 20 por cliente final). Confirmar si D6 cambia.
4. **Decisión I5 (humano):** cierre de jornada como requisito de captura, sin decisión formal.
5. **Umbral de atestación (humano):** tasa aceptable de falsos positivos (H6, E6).
6. **Umbrales de latencia y coste (humano):** para alertas en menos de 1 minuto (H9), visualización de 20 unidades (H10) y coste de Maps y FCM (E8).
7. **Términos de Google Maps (equipo):** permiso para caché de mapas (C6, E8a). No verificado.
8. **Proveedor de identidad OIDC y tipo de sesión (equipo):** pendiente. C1 lo asume sin elegirlo.
9. **Responsabilidad compartida ISO 27017 (equipo de cumplimiento):** acuerdo con Oracle, no verificado.
10. **Experimentos de seguridad (propietario):** E1, E2, E4, E5 y E9 requieren autorización explícita antes de ejecutarse.

## Criterios de entrada al Requirements Context Pack

- Requirements engineering construye su propio RCP a partir de las fuentes trazadas en este documento y valida los requisitos. Este handoff no lo sustituye.
- Ninguna historia de usuario ni regla de negocio se considera aprobada por este documento.
- Los JTBD y pains de entrevistas son muestra de tres personas, una por rol. No tienen frecuencias validadas.
- Los experimentos H1–H12 no están ejecutados. Los requisitos que dependan de ellos deben marcarse como pendientes de validación.
- Antes de especificar la captura de datos de dispositivo, debe resolverse I2 e I3.

## Trazabilidad a controles (propuesta a validar)

| Área | MASVS / Mobile Top 10 2024 | ISO/IEC 27001:2022 Anexo A |
|---|---|---|
| Credenciales y secretos | M1 Improper Credential Usage | 5.17, 8.5 |
| Dependencias | M2 Inadequate Supply Chain Security | 5.19, 8.8 |
| Autenticación y autorización | M3 Insecure Authentication/Authorization | 5.15, 5.18, 8.2 |
| Validación de entrada | M4 Insufficient Input/Output Validation | 8.28 |
| Comunicaciones | M5 Insecure Communication | 8.20, 8.24 |
| Privacidad | M6 Inadequate Privacy Controls | 5.34, 8.11 |
| Protección del binario | M7 Insufficient Binary Protections | 8.9 |
| Configuración | M8 Security Misconfiguration | 8.9 |
| Almacenamiento | M9 Insecure Data Storage | 8.10, 8.24 |
| Criptografía | M10 Insufficient Cryptography | 8.24 |

Los números de controles ISO deben validarse por el equipo de cumplimiento antes de usarlos en auditoría.

## Requisito de firma humana

La selección del concepto y la aprobación de G6 las hace un humano identificado. La identidad declarada en el YAML de evidencia no es autenticación.
