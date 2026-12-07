---
type: SOL
id: SOL-MOB-SC-001
title: Conceptos de solución y diseño recomendado — app móvil Flutter segura con mapa, avisos y telemetría mínima
description: Comparación de conceptos C1–C15 del portafolio con criterios de seguridad, cumplimiento, coste y complejidad, y un diseño recomendado combinado, con escenarios de uso y capacidades. Puntuaciones de juicio del autor, no medidas. Selección humana pendiente (G4). Sin validación ejecutada.
version: 0.2.0
status: draft
owner: human:pendiente-asignar
classification: internal
tags: [flutter, mobile, arquitectura, comparacion, offline, privacidad, g4]
ideation_stage: concept
ideation_run: mobile-flutter-secure-2026-12
generated:
  by: solution-concept-architect/0.4.0
  at: 2026-12-06T13:40:28-05:00
sources:
  - resource: design/ideation/mobile-flutter-secure-2026-12/concept-portfolio.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/problem-framing.md
  - resource: raw_content/acta_de_entrevistas_de_descubrimiento_y_validaci_n.md
  - resource: raw_content/dictamen_legal_sobre_base_de_licitud_y_retenci_n_d5.md
  - resource: https://mas.owasp.org/MASVS/
  - resource: https://owasp.org/www-project-mobile-top-10/
related: [SOL-MOB-CP-001, SOL-MOB-PF-001, SOL-MOB-OM-001]
---
# Conceptos y diseño recomendado (G4)

Las puntuaciones (1 = bajo, 5 = alto) son juicio del autor a partir de las fuentes, no mediciones. Las cifras de coste de Google Maps, latencia de FCM y capacidad de cómputo de C12 no están calculadas.

## Comparación de conceptos

| Concepto | Seguridad | Cumplimiento | Coste | Complejidad | Decisión propuesta |
|---|---|---|---|---|---|
| C1 BFF + OIDC/PKCE | 5 | 4 | 3 | 3 | **Incluir** |
| C2 Mapa servidor-céntrico | 5 | 4 | 3 | 3 | **Incluir** (revisar coste con 20 unidades cada 10 s) |
| C3 Push como aviso | 4 | 4 | 4 | 2 | **Incluir** |
| C4 Identidad por instalación (App Set ID / IDFV) | 4 | 5 | 4 | 2 | **Incluir**, alineado con dictamen |
| C5 Atestación de integridad | 5 | 3 | 3 | 3 | Opción configurable |
| C6 Caché offline cifrada con sincronización diferida | 3 | 3 | 3 | 4 | **Incluir**: requerido por D9 |
| C7 Telemetría mínima con retención acotada | 4 | 5 | 4 | 2 | **Incluir** con D5 actual; ampliar solo si se decide I3 |
| C8 Política de riesgo por dispositivo | 4 | 4 | 3 | 4 | Fase 2 |
| C9 Núcleo interno compartido | 4 | 4 | 3 | 3 | Incluir solo si hay más de una app |
| C10 Cliente sin estado persistente | 5 | 5 | 4 | 2 | **Descartar**: incompatible con D9 |
| C11 Diagnóstico de causa de desconexión | 4 | 4 | 4 | 2 | **Condicionado** a decisión I3 |
| C12 Reconstrucción de trazo en servidor | 4 | 4 | 4 | 3 | **Incluir** como mitigación de trazo recto |
| C13 Dispositivo de rastreo dedicado | 5 | 5 | 2 | 5 | **Fuera de alcance** de esta app; registrar como alternativa estratégica |
| C14 Relevo entre dispositivos cercanos | 2 | 2 | 4 | 5 | **Diferir**: requiere análisis de seguridad y privacidad |
| C15 Vista ejecutiva de solo alertas | 4 | 4 | 4 | 2 | **Incluir** como vista secundaria; depende de I3 para algunos eventos |

Los criterios de C13 y C14 indican por qué no entran en el diseño recomendado: C13 cambia el modelo de despliegue; C14 eleva la superficie de ataque y de exposición de datos de terceros.

## Diseño recomendado (combinación propuesta, no aprobada)

Incluye C1, C2, C3, C4, C6, C7, C12 y C15 (secundaria), con C5 como opción configurable y C11 condicionado a I3.

1. **Cliente Flutter:** OIDC con PKCE mediante navegador del sistema. Tokens en almacenamiento seguro del SO (Keychain / Keystore). Pinning de clave pública con rotación planificada. Compilación ofuscada y sin secretos en código ni en `--dart-define`. Caché local cifrada para D9, con expiración y borrado al cerrar sesión.
2. **Backend (BFF):** autorización por unidad antes de devolver posiciones (P1). Proxy de servicios de Google con clave de servidor. Recepción de posiciones cada 10 s con sincronización diferida desde la caché local. Reconstrucción de trazo en el servidor (C12), marcada como estimada en la interfaz.
3. **Mapa:** SDK de Google Maps con clave restringida por paquete o bundle y por API. Claves separadas por entorno. Cuotas y alertas de facturación. Visualización en tiempo real de hasta 20 unidades por cliente final (D6, D8).
4. **Push:** FCM HTTP v1 enviado solo desde el backend, con credencial de cuenta de servicio en gestor de secretos. Payload mínimo sin datos personales; el detalle se consulta autenticado. Desregistro del token al cerrar sesión. Canal de notificaciones configurado en Android; APNs con clave de autenticación en iOS.
5. **Datos de dispositivo en login (D5, dictamen):** SDK, versión de SO, marca, modelo e identificador reseteable (App Set ID en Android, IDFV en iOS), en lugar de IMEI. IP tomada del servidor mediante cabecera de proxy de confianza, nunca desde el cliente. Captura en cada inicio de sesión. Si se amplía D5 (I3), se añaden batería, señal, permisos, operador y GPS en turno, con cierre de captura al terminar la jornada (I4).
6. **Retención (dictamen):** registro activo de sesión mientras la cuenta esté activa y hasta 90 días después de la última sesión. Logs de auditoría con IP e identificador, máximo 12 meses, luego anonimización o supresión segura.
7. **Información al usuario (condición de producción):** aviso en la pantalla de login y en la política de privacidad que detalle la captura de IP e identificador con sus fines (I7).
8. **Gobierno:** trazabilidad de controles a MASVS L2, OWASP Mobile Top 10 2024 y a ISO 27001:2022 Anexo A. Acuerdo de responsabilidad compartida con el proveedor de nube para ISO 27017.

## Escenarios de uso

- **Operador en Ticlio:** pierde señal y la app muestra "sin cobertura" en lugar de desconexión genérica (C11, si se aprueba I3). Al recuperar 4G, la caché sube en lote y el backend reconstruye el trazo (C6, C12).
- **Administrador con unidad en gris:** la app distingue "sin cobertura" de "GPS apagado" y propone el protocolo de contingencia sin llamadas previas (C11). Las alertas críticas llegan por FCM con identificador de evento y detalle autenticado (C3).
- **Comprador:** recibe alertas de retraso por falta de señal que comprometen una entrega, sin notificaciones operativas (C15). El ETA se recalcula en el backend.

## Mapa de capacidades

| Capacidad | Concepto(s) | Estado en el diseño |
|---|---|---|
| Autenticación y sesión | C1, C4, C5 | Incluida |
| Visualización de unidades | C2, C12 | Incluida |
| Operación offline | C6 | Incluida (D9) |
| Avisos | C3, C15 | Incluida |
| Diagnóstico de desconexión | C11 | Condicionada a I3 |
| Telemetría de dispositivo | C7 | Incluida con D5 actual |
| Política de riesgo | C8 | Fase 2 |
| Núcleo compartido | C9 | Condicionada a varias apps |

## Riesgos y límites

- La clave de Maps es visible en el cliente. Su protección depende de restricciones, no de ocultación.
- El App Set ID y el IDFV cambian al reinstalar. No son identidad fuerte; se usan como identificador de instalación, no como prueba de identidad.
- La atestación no es infalible y puede excluir equipos legítimos (C5).
- La caché de mapas (C6) puede estar limitada por los términos de Google Maps Platform. No está verificado.
- La reconstrucción de trazo (C12) puede parecer real cuando es estimada. Debe marcarse en la interfaz.
- ISO 27017 requiere acuerdo de responsabilidad compartida con el proveedor de nube, que no está verificado.

## Decisiones humanas requeridas
1. Ampliar D5 o no (I3, I4). Condiciona C7, C11 y C15.
2. Confirmar la reducción de IMEI a identificador reseteable (I6).
3. Confirmar si la flota de 45 unidades cambia D6 (I5).
4. Selección de conceptos: incluidos, diferidos, opciones de C5 y C9. La selección la hace un humano; el diseño es una propuesta y no un requisito aprobado.
