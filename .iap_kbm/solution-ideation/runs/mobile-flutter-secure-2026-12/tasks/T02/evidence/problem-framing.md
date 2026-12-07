---
type: SOL
id: SOL-MOB-PF-001
title: Problem framing — arquitectura segura para app móvil Flutter con mapa, push y telemetría de dispositivo
description: Separación entre problema, restricciones, actores y criterios de éxito antes de proponer soluciones, para una app Flutter Android/iOS alineada con ISO 27001/27017 y OWASP MASVS. Pendiente de revisión humana (G2).
version: 0.2.0
status: draft
owner: human:pendiente-asignar
classification: internal
tags: [flutter, mobile, problema, actores, restricciones, g2]
ideation_stage: problem
ideation_run: mobile-flutter-secure-2026-12
generated:
  by: problem-framing-researcher/0.4.0
  at: 2026-12-06T12:09:37-05:00
sources:
  - resource: design/ideation/mobile-flutter-secure-2026-12/opportunity-map.md
related: [SOL-MOB-OM-001]
---
# Problem framing

## Problema (sin solución)
Una organización necesita una app móvil multiplataforma (Android e iOS) que muestre unidades en un mapa, reciba avisos push y registre datos del dispositivo, **sin que la app sea un vector de fuga de datos, de suplantación ni de abuso de APIs de terceros**, y demostrando cumplimiento con ISO/IEC 27001 y 27017.

## Hechos vs. hipótesis
- **Hecho:** el cliente móvil es un entorno no confiable (binario extraíble, dispositivo posiblemente comprometido).
- **Hecho:** cualquier secreto incluido en la app (incluida una API Key) puede extraerse.
- **Hipótesis H-P1:** el riesgo principal no es la lógica de la app sino el backend que sirve datos de unidades sin control de autorización por unidad.
- **Hipótesis H-P2:** el consentimiento y la minimización de datos de dispositivo son el punto más sensible para cumplimiento.

## Alcance vigente (nota para el ejecutor de T02)
G1 fue aprobado por human:ilver el 2026-12-06 con estas decisiones. Este documento debe reflejarlas:
- **Unidades:** hasta 20 por cliente final.
- **Posiciones:** actualización cada 10 segundos y visualización en tiempo real en el mapa.
- **Offline:** requerido para transportistas que atraviesan zonas sin cobertura celular ni GPS.
- **Datos de dispositivo, capturados durante el login:** SDK, versión de SO, marca, modelo, IP e identificador de equipo.
- **Referencias:** OWASP Mobile Top 10 2024 + MASVS 2.1 (L2), RGPD como base común, Oracle OKE/OCI con Google Maps y FCM.

## Escenario y baseline
- **Escenario:** greenfield (G0). No existe producto ni proceso As-Is que recuperar.
- **Baseline:** no aplica. No hay métricas actuales de coste, latencia, incidentes ni de uso de APIs. Gap declarado: si existe un sistema previo de seguimiento de unidades, sus métricas deben aportarse antes de G5.

## Jobs-to-be-Done (hipótesis, a validar con usuarios)
- Cuando estoy en ruta con una unidad, quiero ver su posición actualizada para decidir y coordinar sin llamar por teléfono.
- Cuando una unidad entra en una zona sin cobertura, quiero seguir registrando su estado para no perder el seguimiento.
- Cuando se produce un evento relevante, quiero recibir un aviso para actuar a tiempo, sin que el aviso exponga datos sensibles.
- Cuando el equipo de seguridad audita la app, quiero evidencias de controles para demostrar cumplimiento ISO 27001/27017.

## Segmentos y separación de roles
- **Usuario** (operador de unidad o transportista): usa la app en el terreno; puede tener dispositivo personal o corporativo.
- **Comprador / patrocinador:** decide presupuesto y nivel de riesgo aceptable; no consume la app a diario.
- **Operador de plataforma:** administra cuentas, unidades y accesos en el backend.
- Hipótesis: los tres roles pueden tener permisos distintos sobre las mismas unidades; no está definido aún.

## Problemas priorizados
1. **P1 — Autorización por unidad en backend:** riesgo de exponer posiciones de unidades no asignadas al usuario. Prioridad alta. Base: hipótesis H-P1.
2. **P2 — Secretos y claves en el cliente:** la API Key de Maps y cualquier credencial de servidor pueden extraerse del binario. Prioridad alta. Base: hecho técnico (S5 en el mapa de oportunidades).
3. **P3 — Minimización y base legal de datos de dispositivo:** SDK, SO, marca, modelo, IP e ID de equipo se capturan en el login. Prioridad alta por cumplimiento. Base: H-P2 y decisión D5.
4. **P4 — Operación sin cobertura:** el requisito offline (D9) obliga a decidir qué datos se almacenan localmente, cómo se cifran y cómo se sincronizan. Prioridad media-alta.
5. **P5 — Dependencia multi-nube:** OCI/OKE con servicios de Google (Maps, FCM) añade latencia, salida de datos y federación de identidad por validar. Prioridad media; se valida en G5.

## Pains y gains (hipótesis, no observados)
| Actor | Pain (hipótesis) | Gain esperado (hipótesis) |
|---|---|---|
| Usuario | Pérdida de posición o de avisos en zonas sin cobertura (D9) | Seguimiento continuo y avisos fiables |
| Usuario | Latencia alta en el mapa con hasta 20 unidades a la vez (D6, D7, D8) | Actualización fluida y legible |
| Administrador | Asignación de unidades y accesos difícil de auditar | Trazabilidad de accesos por usuario y unidad |
| Seguridad / cumplimiento | Controles no demostrables ante auditoría | Evidencias mapeadas a MASVS y a ISO 27001:2022 Anexo A |
| Comprador | Coste imprevisto de APIs de Google | Cuotas y restricciones de clave acotadas |

## Actores
| Actor | Interés | Riesgo que aporta |
|---|---|---|
| Usuario final (operador de unidades) | Ver unidades y recibir avisos con rapidez | Dispositivo comprometido, phishing |
| Administrador de la organización | Control de accesos y auditoría | Privilegio excesivo |
| Equipo de seguridad / cumplimiento | Evidencias ISO y auditoría | Controles no demostrables |
| Proveedor de Google Maps / FCM | Servicio | Dependencia y cuota |
| Atacante externo | Extraer datos o abusar de claves | Ingeniería inversa, abuso de API |

## Restricciones
- Plataformas: Android e iOS mediante Flutter.
- Servicios externos obligatorios: Google Maps Platform y Firebase Cloud Messaging.
- Cumplimiento: ISO/IEC 27001:2022, ISO/IEC 27017:2015 y OWASP MASVS.
- Datos de dispositivo, capturados durante el login del usuario: SDK, SO, marca, modelo, IP e ID de equipo.
- Pendiente: presupuesto, volumen de usuarios y unidades.

## Decisiones tomadas en G1 (aprobado por human:ilver, 2026-12-06)
- **Referencia OWASP:** Mobile Top 10 2024 + MASVS 2.1, con MASTG como guía de pruebas. No se usa una edición "2026" no verificada.
- **Nivel MASVS objetivo:** L2, con controles R solo en pinning y atestación de integridad.
- **Jurisdicción:** RGPD como base común, con la norma local encima. La base legal para IP e identificadores la confirma el equipo jurídico.
- **Nube:** Oracle OKE y OCI. Google Maps y FCM siguen siendo servicios externos de Google, así que la arquitectura es multi-nube.
- **Supuestos vigentes:** no hay señales externas de mercado; el certificado ISO/IEC 27017 de Oracle y su matriz de responsabilidad compartida no están verificados; latencia, salida de datos y federación de identidad entre OCI y Google quedan para G5.

## Criterios de éxito (propuestos, a validar)
1. Ninguna credencial de servicio de servidor incluida en el binario.
2. Clave de Maps con restricciones de aplicación y de API verificables.
3. Ninguna unidad visible sin autorización explícita (prueba de autorización por unidad).
4. Payload de FCM sin datos personales ni datos operativos sensibles.
5. IP tomada en servidor y registrada con base legal y retención definidas.
6. Cada control trazado a MASVS y a ISO 27001:2022 Anexo A.

## Preguntas abiertas
- Respuestas de alcance (human:ilver): hasta 20 unidades por cliente final; posiciones actualizadas cada 10 segundos; visualización en tiempo real en el mapa; modo offline requerido para transportistas que atraviesan zonas sin cobertura celular ni GPS.
- ¿Qué grado de detección de dispositivo comprometido es aceptable (falsos positivos)?
- ¿Qué base legal aplica a IP e identificadores de equipo bajo el RGPD? (pendiente de equipo jurídico)
- ¿Cómo se federa la identidad entre OCI y los servicios de Google (Maps, FCM)?
