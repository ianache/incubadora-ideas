---
type: SOL
id: SOL-MOB-EP-001
title: Plan de experimentos, matriz de validación y riesgos — app móvil Flutter segura (G5)
description: Hipótesis falsables sobre el diseño combinado de SOL-MOB-SC-001, experimentos de bajo costo y de seguridad con métricas y umbrales, controles éticos y de autorización, y riesgos residuales. Ningún experimento ejecutado; no hay resultados.
version: 0.2.0
status: draft
owner: human:pendiente-asignar
classification: internal
tags: [flutter, mobile, experimentos, riesgos, offline, privacidad, g5]
ideation_stage: experiment
ideation_run: mobile-flutter-secure-2026-12
generated:
  by: innovation-experiment-designer/0.4.0
  at: 2026-12-06T14:51:57-05:00
sources:
  - resource: design/ideation/mobile-flutter-secure-2026-12/solution-concepts.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/concept-portfolio.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/problem-framing.md
  - resource: raw_content/acta_de_entrevistas_de_descubrimiento_y_validaci_n.md
  - resource: raw_content/dictamen_legal_sobre_base_de_licitud_y_retenci_n_d5.md
related: [SOL-MOB-SC-001, SOL-MOB-CP-001, SOL-MOB-PF-001]
---
# Plan de experimentos y riesgos (G5)

**Estado: ningún experimento ejecutado. No hay resultados. Nada de lo descrito aquí está validado.**

Este plan diseña validaciones. No autoriza ejecutarlas. Los experimentos de seguridad (E1, E2, E4, E5, E9) requieren autorización explícita del propietario sobre sus propios entornos antes de ejecutarse, tal como fija G0. Ningún experimento usa datos personales reales, claves reales ni sistemas de terceros.

## Matriz deseabilidad / viabilidad / factibilidad

| Eje | Pregunta | Supuesto más riesgoso | Experimento |
|---|---|---|---|
| Deseabilidad | ¿Los operadores y administradores usan la vista de diagnóstico y el trazo reconstruido? | Que distinguir "sin cobertura" de "GPS apagado" reduce llamadas (C11) | E7 |
| Deseabilidad | ¿El comprador prefiere alertas sin mapa? | Que la vista solo de alertas (C15) sea suficiente | E7 |
| Viabilidad | ¿El modelo de negocio sostiene el coste de Maps y de FCM? | Coste por unidad y por aviso dentro del presupuesto | E8 |
| Viabilidad | ¿Los términos de Google Maps permiten la caché de mapas (C6)? | Que la caché esté permitida para el uso previsto | E8 (revisión documental) |
| Factibilidad | ¿El backend soporta 20 unidades por cliente final actualizadas cada 10 s? | Latencia y carga dentro de umbral | E9 |
| Factibilidad | ¿La seguridad del diseño se sostiene? | Autorización por unidad, claves, pinning, atestación | E1–E6 |

## Hipótesis

| ID | Hipótesis (falsable) | Criterio de rechazo |
|---|---|---|
| H1 | Una clave de Maps restringida por paquete/bundle y API no puede usarse desde otra app ni para APIs no permitidas. | Una petición desde un cliente no autorizado o a una API no incluida devuelve éxito. |
| H2 | El backend nunca devuelve posiciones de unidades fuera de la autorización del usuario. | Un usuario sin permiso recibe al menos una unidad no autorizada. |
| H3 | Los payloads de FCM no contienen datos personales ni operativos sensibles. | El análisis de payloads de muestra encuentra PII o datos de unidad. |
| H4 | El pinning con dos claves activas no causa caídas al rotar el certificado. | Errores de conexión tras la rotación en staging. |
| H5 | La IP obtenida en servidor coincide con la IP de referencia tras el proxy o CDN. | Discrepancia sistemática en la cadena de cabeceras de confianza. |
| H6 | La atestación de integridad no excluye más de un umbral aceptable de dispositivos legítimos. | Tasa de fallo en dispositivos de prueba por encima del umbral. El umbral aún no está fijado (ver decisiones). |
| H7 | El App Set ID (Android) y el IDFV (iOS) cumplen como identificador de instalación sin IMEI, y su cambio tras reinstalación se registra sin duplicar sesiones. | Sesiones duplicadas o pérdida de trazabilidad tras reinstalación en prueba controlada. |
| H8 | La caché offline con sincronización diferida recupera el trazo sin saltos en línea recta. | Un trazo reconstruido o sincronizado presenta saltos no explicados en más del umbral de casos de prueba. |
| H9 | Las alertas críticas llegan en menos de 1 minuto desde el evento (C3, C15). | Mediana de latencia extremo a extremo por encima de 60 s en pruebas controladas. |
| H10 | 20 unidades actualizadas cada 10 s se muestran en tiempo real con latencia aceptable en el backend y en el cliente. | Latencia de visualización por encima del umbral del equipo en la prueba de carga. |
| H11 | El diagnóstico de causa de desconexión (C11) clasifica correctamente "sin cobertura", "GPS apagado" y "app cerrada". | Clasificación incorrecta por encima del umbral en casos de prueba etiquetados. Depende de la decisión I2 sobre D5. |
| H12 | El trazo reconstruido en servidor (C12) se distingue en la interfaz como estimado en el 100 % de los casos. | Cualquier caso reconstruido presentado como registrado. |

## Experimentos

| ID | Para | Método | Métrica de éxito | Autorización / ética | Estado |
|---|---|---|---|---|---|
| E1 | H1 | Prueba de restricciones de la clave con app de prueba no autorizada y llamadas a APIs no permitidas, en entorno propio. | 100 % de rechazos esperados | Autorización del propietario de la clave; clave de prueba, no de producción. | Pendiente |
| E2 | H2 | Pruebas de autorización por unidad con tres perfiles de usuario, en staging. | 0 unidades no autorizadas | Datos sintéticos; sin unidades reales. | Pendiente |
| E3 | H3 | Revisión automatizada de payloads de FCM en entorno de prueba. | 0 campos personales | Mensajes de prueba. | Pendiente |
| E4 | H4 | Ensayo de rotación de certificado en staging con el procedimiento documentado. | 0 errores de conexión | Entorno propio. | Pendiente |
| E5 | H5 | Comparación de IP en servidor frente a IP de referencia en red controlada. | Coincidencia en 100 % de casos | Red de prueba propia. | Pendiente |
| E6 | H6 | Medición de atestación en parque de dispositivos reales (Android/iOS, versiones antiguas y recientes). | Umbral por definir (decisión humana) | Dispositivos propios; sin datos personales. | Pendiente |
| E7 | H11, H12, deseabilidad | Entrevistas de validación con prototipo de papel o mockup en tres roles, con consentimiento informado. Mínimo 5 personas por rol para observar patrones, no para estimar frecuencias. | Al menos 3 de 5 personas por rol identifican el diagnóstico como útil; ninguna reporta confusión en la vista de alertas. | Consentimiento informado; sin grabación de datos personales; anonimización en el informe. | Pendiente |
| E8 | Viabilidad | (a) Revisión documental de los términos de Google Maps Platform para caché. (b) Modelo de coste con 20 unidades cada 10 s y avisos por FCM, usando tarifas públicas vigentes. | (a) Permiso documentado para el uso previsto. (b) Coste mensual por cliente dentro del presupuesto. | Solo fuentes públicas y tarifas vigentes. | Pendiente |
| E9 | H10 | Prueba de carga con 20 unidades simuladas actualizándose cada 10 s, en entorno propio. | Latencia de visualización por debajo del umbral del equipo | Entorno propio; unidades simuladas. | Pendiente |
| E10 | H7, H8, H9 | Prueba controlada de reinstalación, caché offline con corte de red y medición de alertas en entorno de prueba. | Criterios de H7–H9 | Dispositivos propios; cortes simulados. | Pendiente |

## Decision log

| ID | Decisión / pendiente | Estado | Efecto en los experimentos |
|---|---|---|---|
| I2 | Ampliar D5 (batería, señal, permisos, operador, GPS en turno) | Pendiente humano | Condiciona H11 y C15 |
| I3 | Reducir IMEI a App Set ID / IDFV | Pendiente humano | Condiciona H7 |
| I4 | Confirmar si la flota de 45 unidades cambia D6 | Pendiente humano | Condiciona la escala de E9 |
| I5 | Umbral de atestación para H6 | Pendiente humano | Condiciona E6 |
| I6 | Umbrales de latencia y de coste para H9, H10, E8 | Pendiente humano | Condiciona E8, E9, E10 |

## Riesgos residuales

| ID | Riesgo | Probabilidad | Impacto | Mitigación propuesta |
|---|---|---|---|---|
| R1 | Uso indebido de la clave de Maps y coste inesperado. | Media | Alta | Restricciones, cuotas, alertas de facturación (E1, E8). |
| R2 | Exposición de unidades por autorización incompleta en backend. | Media | Alta | Pruebas de autorización por unidad (E2) y revisión de diseño. |
| R3 | Incumplimiento de minimización de datos de dispositivo. | Media | Alta | Lista de campos aprobada; revisión de privacidad; decisión I2. |
| R4 | Falso positivo de atestación que bloquea usuarios. | Media | Media | Modo de advertencia antes de bloqueo (E6). |
| R5 | Ruptura por rotación de certificado de pinning. | Baja | Alta | Dos claves activas (E4). |
| R6 | Alcance de ISO 27017 sin acuerdo con el proveedor de nube. | Media | Media | Matriz de responsabilidad compartida (pendiente). |
| R7 | Términos de Google Maps que impidan la caché (C6). | Media | Alta | Revisión documental (E8a) antes de diseñar la caché. |
| R8 | Trazo reconstruido percibido como real. | Media | Media | Marca de "estimado" en la interfaz (H12). |
| R9 | Expectativa de trabajadores sobre captura de datos en su teléfono personal. | Alta | Alta | Decisión I2 y consentimiento en E7; alternativa C13 fuera de alcance. |

## Criterio de salida
Los experimentos E1–E10 se ejecutan antes de G6, o su omisión la aprueba un humano como riesgo aceptado. Las decisiones I2–I6 deben tomarse antes de ejecutar los experimentos que dependen de ellas.
