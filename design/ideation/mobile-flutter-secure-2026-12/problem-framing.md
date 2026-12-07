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

## Contexto de cobertura en Perú (hecho documentado)
La falta de cobertura móvil en zonas remotas del Perú es un hecho conocido y documentado por el regulador:
- A junio de 2023, el 49,4 % de los centros poblados (CCPP) tenía cobertura móvil, sobre 108 115 CCPP. Cifra basada en la infraestructura reportada por las operadoras ([presentación OSIPTEL ante el Congreso](https://www.congreso.gob.pe/Docs/comisiones2023/Transportes/files/presentaciones/20-11_osiptel.pdf); [listado de CCPP con cobertura](https://www.gob.pe/institucion/osiptel/informes-publicaciones/5683634-lista-de-centros-poblados-con-cobertura-en-la-web-del-osiptel)).
- Según OSIPTEL, la cobertura reportada a nivel de CCPP bajó desde 2017, aunque la infraestructura siguió creciendo ([informe 328-OAJ-2022](https://www.osiptel.gob.pe/media/g3obasmt/informe328-oaj-2022.pdf)).
- Al cierre del tercer trimestre de 2025, el 76,72 % del área poblada tenía cobertura móvil 4G garantizada ([El Peruano](https://elperuano.pe/noticia/295698-que-empresa-operadora-brindo-mayor-cobertura-movil-garantizada-al-cierre-de-2025)).
- El 55,46 % de las localidades con internet móvil solo tiene un operador ([informe 095-DPRC-2023](https://www.osiptel.gob.pe/media/oaxlfcun/informe095-dprc-2023.pdf)).

**Alcance de este hecho:** confirma que la falta de cobertura existe en el contexto de Perú (D9 es necesario). No confirma qué porcentaje de unidades o rutas de este cliente caen en zonas sin señal, ni cómo lo viven los usuarios. Esa parte sigue siendo hipótesis. Las cifras de área poblada y de CCPP son métricas distintas y no deben mezclarse.

## Evidencia de entrevistas de descubrimiento (2026-12-06)
Fuente: `raw_content/acta_de_entrevistas_de_descubrimiento_y_validaci_n.md`. Tres entrevistas semiestructuradas, una por rol: operador o transportista (Ruta Carretera Central y Sierra Sur), administrador de flota (flota de 45 unidades en Sierra Sur) y comprador o decisor (operador logístico agroindustrial costa-sierra). Los nombres de los entrevistados no se reproducen aquí.

**Límite de la muestra:** tres personas, una por rol. Sirve para confirmar que los problemas existen y cómo los describen. No permite estimar frecuencias ni porcentajes. Las cifras de frecuencia que dieron los entrevistados ("4 a 6 veces por viaje", "8 o 10 unidades al día") son observaciones individuales.

Hallazgos que confirman o matizan las hipótesis:
- **Pérdida de señal en ruta:** confirmada por los tres roles. Puntos citados: Ticlio, San Mateo–Morococha, Carpapata, Imata–Juliaca, Espinar, Callejón de Huaylas, Pallasca, Cajamarca.
- **Ambigüedad entre "sin cobertura" y "GPS apagado o bloqueado":** el administrador y el comprador lo describen como el dolor principal. Cambia la necesidad de avisos y de diagnóstico de la app (ver preguntas abiertas).
- **Trazo en línea recta tras reconectar:** citado por el administrador y el operador. Confirma que la sincronización offline (P4) es necesaria.
- **Protocolo ante unidad sin señal:** el administrador espera 20 minutos antes de escalar a la policía de carreteras. Es un proceso operativo real que la app debe soportar.
- **Avisos críticos:** el operador pide alertas de desvío, zonas de asalto y botón de pánico. El administrador pide alertas en menos de 1 minuto. El comprador pide alertas ejecutivas de 2 a 5 minutos, sin saturación.
- **Telemetría aceptada:** los tres roles aceptan telemetría técnica del dispositivo siempre que haya cierre de jornada y no se capture contenido personal. Rechazan fotos, contactos, mensajes, historial de navegación y audio ambiental.

## Base legal y retención de datos de login (dictamen legal, 2026-12-06)
Fuente: `raw_content/dictamen_legal_sobre_base_de_licitud_y_retenci_n_d5.md`, del Área Legal y Protección de Datos, estado "Aprobado con condiciones".
- **Marco:** Ley N.° 29733 y su Reglamento (D.S. 003-2013-JUS), alineados con el RGPD. Con esto se confirma la jerarquía de D3: la norma peruana es la base, con el RGPD como referencia de alineación.
- **Calificación:** IP e identificador de equipo son datos personales. Marca, modelo, SDK y SO son técnicos no personales cuando van aislados.
- **Base legal por dato:** SDK y SO, ejecución de relación contractual. Marca y modelo, interés legítimo o ejecución contractual. IP, interés legítimo y seguridad de la información (Art. 14.9 Ley 29733). Identificador de equipo, ejecución contractual e interés legítimo.
- **Consentimiento adicional:** no se exige opt-in separado, siempre que el tratamiento se limite a fines operativos, soporte, diagnóstico de conectividad y seguridad.
- **Actualización en cada login:** aceptable y recomendada (principio de calidad).
- **Retención (subsana D5):** registro activo de sesión, mientras la cuenta esté activa y hasta 90 días después de la última sesión. Logs de auditoría con IP e ID de equipo, máximo 12 meses, luego anonimización o supresión segura.
- **Condiciones para cerrar en producción:**
  1. Identificador: priorizar identificadores reseteables o a nivel de aplicación (App Set ID en Android, IDFV en iOS) frente al IMEI. Esto afecta a la redacción de D5 y necesita decisión humana.
  2. Información al usuario: la Política de Privacidad y el aviso en la pantalla de login deben detallar la captura de estos datos, incluidos IP e identificador, con sus fines.

## Jobs-to-be-Done (validados parcialmente con 3 entrevistas; ver evidencia)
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

## Pains y gains (confirmados por entrevistas en la muestra; frecuencia no validada)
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
- Base legal de IP e identificadores: **resuelta** por el dictamen legal, con dos condiciones (identificador reseteable y aviso de login). Ver sección correspondiente.
- ¿Cómo se federa la identidad entre OCI y los servicios de Google (Maps, FCM)?
- **Desfase entre D5 y lo que aceptan los entrevistados:** los entrevistados aceptan y piden además batería, intensidad de señal, permisos de ubicación, operador telefónico y GPS durante el turno. D5 no los incluye. Hay que decidir si se amplía D5 (nueva decisión de G1) o no.
- **Cierre de jornada:** los tres roles exigen que la captura de GPS y telemetría se detenga al terminar la jornada. Requisito nuevo sin decisión formal.
- **Tamaño de flota:** un administrador opera 45 unidades; D6 fija hasta 20 por cliente final. Hay que confirmar si 45 es un caso de dos clientes o si D6 debe cambiar.
- **Marco legal local:** los entrevistados citan la Ley N.° 29733 (Perú), y D3 dice "RGPD como base común, con norma local encima". La base legal sigue siendo una pregunta para jurídico.
