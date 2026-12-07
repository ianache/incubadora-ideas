---
type: SOL
id: SOL-MOB-CP-001
title: Portafolio de conceptos — app móvil Flutter segura con mapa de unidades, avisos y telemetría mínima
description: Quince conceptos divergentes (C1–C15) para mapa de hasta 20 unidades por cliente final, actualización cada 10 s, operación offline, FCM, captura de datos de login y controles OWASP MASVS L2. Sin validación ejecutada. Pendiente de revisión humana (G3).
version: 0.2.0
status: draft
owner: human:pendiente-asignar
classification: internal
tags: [flutter, mobile, conceptos, diversidad, offline, privacidad, g3]
ideation_stage: portfolio
ideation_run: mobile-flutter-secure-2026-12
generated:
  by: creative-concept-explorer/0.4.0
  at: 2026-12-06T13:38:22-05:00
sources:
  - resource: design/ideation/mobile-flutter-secure-2026-12/problem-framing.md
  - resource: design/ideation/mobile-flutter-secure-2026-12/opportunity-map.md
  - resource: raw_content/acta_de_entrevistas_de_descubrimiento_y_validaci_n.md
  - resource: raw_content/dictamen_legal_sobre_base_de_licitud_y_retenci_n_d5.md
related: [SOL-MOB-PF-001, SOL-MOB-OM-001]
---
# Portafolio de conceptos (G3)

Restricciones vigentes (G1, G2): hasta 20 unidades por cliente final (D6), posición cada 10 s (D7), visualización en tiempo real (D8), operación offline para zonas sin cobertura (D9), captura en login de SDK, SO, marca, modelo, IP e identificador (D5), OWASP MASVS L2, Oracle OKE/OCI con Google Maps y FCM.

Ningún concepto exige IA. Ningún concepto está validado; todos son alternativas para G4.

Técnicas aplicadas: SCAMPER (sustituir el teléfono personal por un dispositivo dedicado; combinar alerta y mapa), inversión de supuestos ("¿qué pasa si no hay datos durante horas?"), analogía cross-industry (registro local con subida diferida, como una caja negra o tacógrafo; analogía, no verificada en Perú) y How Might We sobre los problemas de las entrevistas.

## Portafolio

| ID | Concepto | Eje | Tipo | Idea central | Riesgo principal |
|---|---|---|---|---|---|
| C1 | BFF dedicado con OIDC + PKCE | Topología | Incremental | La app solo habla con un BFF; autenticación con navegador del sistema y tokens cortos. | Complejidad de operación del BFF. |
| C2 | Mapa servidor-céntrico | Datos | Incremental | El backend filtra unidades por autorización y hace de proxy de geocodificación y rutas; la app usa el SDK de mapa con clave restringida. | Latencia y coste de backend con 20 unidades cada 10 s. |
| C3 | Push como aviso, no como dato | Entrega | Incremental | FCM envía solo un identificador de evento; el contenido se consulta autenticado. | El detalle requiere conexión; la latencia de FCM no está medida. |
| C4 | Identidad por instalación | Identidad | Incremental | Identificador de instalación reseteable (App Set ID / IDFV), guardado cifrado y vinculado a sesión en servidor. | Reinstalar cambia el identificador. |
| C5 | Atestación de integridad | Confianza | Incremental | Play Integrity (Android) y App Attest (iOS) como condición para emitir sesión. | Falsos positivos y exclusión de equipos antiguos. |
| C6 | Caché offline cifrada con sincronización diferida | Datos | Disruptivo | Registro local cifrado de posiciones que se sube en lote al recuperar señal, con marca de tiempo del dispositivo. | Exposición en dispositivo comprometido; reglas de conflicto. |
| C7 | Telemetría mínima con retención acotada | Privacidad | Incremental | Captura de D5 con los plazos del dictamen (90 días sesión; 12 meses logs). | Choca con lo que piden los entrevistados (I3). |
| C8 | Política de riesgo por dispositivo | Confianza | Incremental | Motor que limita funciones según versión de SO, root/jailbreak y atestación. | Complejidad de reglas. |
| C9 | Núcleo interno compartido | Plataforma | Incremental | Paquete interno con auth, red con pinning, almacenamiento seguro y logging sin datos personales. | Coste de mantener el paquete. |
| C10 | Cliente sin estado persistente | Privacidad | Contraste | La app no guarda datos de unidades; todo es en línea. | **Incompatible con D9.** Se mantiene solo como contraste. |
| C11 | Diagnóstico de causa de desconexión | Experiencia | Bajo costo | Clasificar la desconexión como "sin cobertura", "GPS apagado o bloqueado", "app cerrada" o "sin permiso", con datos ya previstos en D5 o en el dictamen. | Requiere ampliar D5 (I3) o limitarse a señal y permisos. |
| C12 | Reconstrucción de trazo en servidor | Datos | Bajo costo | Map-matching sobre la red vial en el servidor para unir los puntos recibidos tras un corte, en lugar de dibujar una línea recta. | Coste de cómputo; depende de la calidad de la red vial usada. |
| C13 | Dispositivo de rastreo dedicado | Hardware | Disruptivo | Un equipo de rastreo propio en cada unidad, en lugar del teléfono personal del conductor. Evita captura de datos del teléfono personal. | Compra, instalación y mantenimiento; fuera de alcance actual. |
| C14 | Relevo entre dispositivos cercanos | Red | Disruptivo | Un equipo de la caravana reenvía posiciones de otros por Bluetooth o Wi-Fi directo cuando no hay señal (entrevista: caravanas). | Riesgo de seguridad y privacidad alto; complejidad de MASVS. |
| C15 | Vista ejecutiva de solo alertas | Experiencia | Bajo costo | Para el comprador, una pantalla sin mapa con alertas por evento y resumen de retrasos. | Duplica vistas si no se separa bien el modelo de datos. |

## Detalle de conceptos nuevos (C11–C15)

**C11 — Diagnóstico de causa de desconexión.** Responde al dolor más citado: el administrador y el comprador no distinguen "zona sin señal" de "GPS apagado" o "app cerrada". Valor: reduce llamadas de seguimiento y el protocolo de 20 minutos. Contraargumento: diagnosticar la causa exige datos de señal y permisos que D5 no contempla. Requiere decisión sobre I3.

**C12 — Reconstrucción de trazo en servidor.** Responde al trazo en línea recta tras reconectar, citado por el administrador y el operador. Valor: corrige el mapa sin cambiar el cliente. Contraargumento: un trazo reconstruido puede parecer real cuando es estimado; debe marcarse como tal en la interfaz.

**C13 — Dispositivo de rastreo dedicado.** Elimina la captura de datos del teléfono personal, que los entrevistados rechazan. Valor: separa la privacidad del conductor de la telemetría de la flota. Contraargumento: cambia el modelo de negocio y de despliegue; no es alcanzable en el plazo de la app.

**C14 — Relevo entre dispositivos cercanos.** Responde a la comunicación en caravana por WhatsApp o radio. Valor: mantiene la posición en zonas sin cobertura. Contraargumento: aumenta la superficie de ataque y puede exponer datos de otros conductores. No debe pasar a G4 sin análisis de seguridad.

**C15 — Vista ejecutiva de solo alertas.** Responde a que el comprador no quiere notificaciones operativas, solo alertas críticas de 2 a 5 minutos. Valor: menos datos en pantalla y menos ruido. Contraargumento: depende de que los eventos estén bien clasificados en el backend.

## Concepto descartado para contraste
- **WebView híbrida:** delega controles de seguridad al navegador embebido. Se mantiene solo como contraste.

## Supuestos y validaciones pendientes (no ejecutadas)
- Latencia de FCM para alertas en menos de 1 minuto (C3, C15): no medida.
- Coste de llamadas a Google Maps con 20 unidades cada 10 s (C2): no calculado.
- Términos de uso de Google Maps Platform para cualquier caché de mapas (C6): no verificados. No se asume permitido.
- Exclusión de equipos antiguos por atestación (C5): no medida.
- Límites de cómputo y calidad de la red vial para C12: no evaluados.

## Diversidad
Se cubren 8 ejes: topología, datos, entrega, identidad, confianza, privacidad, plataforma y red, además de experiencia y hardware. Hay un concepto incremental (C1), uno disruptivo (C13), uno de bajo costo (C11) y dos conceptos que responden a la entrevista del comprador (C15) y a la del operador (C14). Cumple el mínimo de ocho conceptos diferenciados.

## Trazabilidad
- Problemas P1–P5 y decisiones D5–D9 de SOL-MOB-PF-001.
- Hallazgos de entrevistas de descubrimiento (6/12/2026) y dictamen legal de D5 (6/12/2026).
- Cada concepto se relaciona con una oportunidad de SOL-MOB-OM-001.
