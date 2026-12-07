# Encuadre del problema — okf-personal-km-20261204 (G2)

Estado: **CONDITIONAL**, pendiente de revisión humana. Documento operativo, **no es propuesta SOL**. Va en el directorio operativo hasta que exista una propuesta de solución.

## Problema (sin fijar solución)

Quien participa en conversaciones de grupos de interés (correo y reuniones de Meet) no puede recuperar de forma fiable las decisiones, acuerdos y compromisos de esas conversaciones, ni relacionarlos con su fuente original.

## Muestra y límites de la evidencia

- Se leyó **una** transcripción de Meet (archivo de unos 15 KB, febrero de 2024), de un total de al menos 8 encontradas en Drive.
- **N = 1**: los hallazgos sobre calidad son indicativos, no representativos.
- Gmail reconectado, pero **no se ha leído el correo** en G2; el problema se encuadra solo sobre reuniones.
- Los participantes son terceros. No se registran nombres en este documento.

## Evidencia observada

| ID | Observación | Tipo | Confianza |
|---|---|---|---|
| E-01 | El texto está fragmentado en bloques de pocos segundos, con frases cortadas y sin puntuación. | Observación directa de la muestra | Alta (N=1) |
| E-02 | Aparecen errores típicos de reconocimiento automático: nombres propios y términos técnicos transcritos de forma incorrecta. | Observación directa | Alta (N=1) |
| E-03 | Hay varios hablantes identificados por nombre en la transcripción. Atribuir decisiones a una persona exige revisar el contexto. | Observación directa | Media |
| E-04 | Los archivos se llaman por fecha y hora (`GMT2024…_Recording.transcript.vtt`), sin título de reunión ni grupo. | Metadatos | Alta |
| E-05 | El conector de Drive no lee `.vtt` como texto: solo lo devuelve como binario descargado. | Límite técnico | Alta |

## Actores

| Rol | Quién | Relación con el problema |
|---|---|---|
| Usuario (propietario del espacio) | Persona que quiere recuperar lo acordado | Consume el conocimiento y decide qué se publica. |
| Participantes de grupos de interés | Terceros en las conversaciones | Generan los datos; no son usuarios del espacio. Tienen intereses de privacidad. |
| Operador del espacio | El propio usuario, en el rol de mantener el bundle | Revisa, corrige y publica conceptos. |

## Trabajo a realizar (JTBD)

Cuando repaso lo que se acordó en un grupo de interés, quiero encontrar las decisiones y acciones con su fuente, para actuar sin reabrir toda la conversación y sin depender de una transcripción que no entiendo bien.

## Problemas priorizados

| ID | Problema | Evidencia | Prioridad |
|---|---|---|---|
| P1 | Recuperar decisiones y acciones con trazabilidad a su fuente. | E-03, E-04 | Alta |
| P2 | La calidad de la transcripción automática no basta para extraer conceptos sin corrección humana. | E-01, E-02 | Alta |
| P3 | El tratamiento de datos de terceros no está documentado (base y alcance). | Restricción de G0 | Alta, bloqueante para ingesta |
| P4 | El correo no está evaluado como fuente. | Sin evidencia (Gmail sin leer en G2) | Media, pendiente |

## As-Is y métricas base

- **As-Is:** las transcripciones están en Drive como archivos `.vtt` sin procesar, nombrados por fecha. No hay índice, resumen ni trazabilidad.
- **Métricas base:** ninguna medida todavía. Se propone medirlas en G5: tasa de decisiones con fuente trazable y tasa de conceptos aceptados sin reescritura (ver H2).

## Hipótesis nuevas

- **H5:** Con la calidad actual de transcripción, un concepto extraído de forma automática necesita corrección humana en la mayoría de los casos. Falsable si, en una muestra revisada de cinco reuniones, al menos la mitad de los conceptos se aceptan sin cambios.

Las hipótesis H1–H4 de `hypotheses.json` siguen sin evidencia.

## Criterios de éxito propuestos (para validar en G5)

1. Cada decisión o acción del espacio enlaza a una fuente (fecha, reunión o hilo).
2. Los conceptos sin revisión humana se marcan con confianza baja y no se publican como verificados.
3. No se almacena contenido en bruto de terceros en el repositorio.

## Supuestos

- Las transcripciones son representativas de las reuniones de grupos de interés. No está verificado.
- Google OKF v0.3 permite concepto con solo `type` y `index.md` raíz con frontmatter opcional (ver evidencia de especificación abajo).

## Verificación de la especificación OKF v0.3

Lectura canónica (`open-knowledge-format/open-knowledge-format`, SPEC.md, Versión 0.3), leída parcialmente:

- El `index.md` raíz puede tener frontmatter con `okf_version`, `title`, `description` y `license`, todos opcionales. Los archivos `index.md` de subcarpetas no tienen frontmatter.
- Un concepto solo necesita `type` (no vacío) en su frontmatter.
- Solo la clave `human:` da el grado de revisión humana. Los equipos (`team:`) dan verificación de máquina.
- Consumidores que no reconozcan la versión declarada no deben rechazar el bundle.

Limitaciones: el texto se obtuvo truncado. Las secciones 12 y 13 se leyeron solo en resumen. El repositorio de GoogleCloudPlatform está obsoleto y su SPEC es la versión 0.2.

## Preguntas abiertas

1. ¿Cuántas reuniones y de qué grupos debe cubrir la muestra para G5?
2. ¿Se autoriza leer más transcripciones, o basta con la muestra de una reunión?
3. ¿Qué base de tratamiento se documenta para datos de terceros (P3)?
4. ¿Se revisa el correo en G2 o se pospone a G3?

## Actualización de evidencia (2026-12-05)

Respuesta del usuario: leer más transcripciones y revisar el correo en G2.

**Transcripciones (N=3).** Se leyeron dos más, de 60 KB y 75 KB, y se buscaron líneas con palabras de decisión o acción.

| ID | Fecha (nombre) | Naturaleza observada | Hallazgo |
|---|---|---|---|
| T-1 | 2024-02-09 | Conversación entre varias personas | Texto muy fragmentado y con errores de reconocimiento. |
| T-2 | 2024-02-20 | Monólogo de un instructor de una sesión técnica (framework de microservicios) | No es una reunión de grupo de interés de negocio. Sin decisiones. |
| T-3 | 2024-05-03 | Conversación técnica con errores de reconocimiento frecuentes y mezcla de idiomas | Sin líneas de decisión o acción identificables. |

Consecuencias:
- **E-06:** al menos una de las tres grabaciones es una formación, no una reunión con grupo de interés. El supuesto de que las transcripciones son representativas de grupos de interés queda **debilitado**.
- **E-07:** en la búsqueda por palabras clave no aparecieron decisiones ni acciones explícitas en las tres muestras. La hipótesis H3 queda **sin apoyo** por ahora.
- **E-08:** la calidad de reconocimiento sigue siendo baja en las tres, lo que respalda H5.

**Correo (metadatos de 25 hilos de los últimos 90 días, de unos 9.900 estimados).**
- Los remitentes y destinatarios pertenecen a varias organizaciones externas, incluidas entidades financieras, de logística y de proveedores. El correo tiene un volumen y una exposición a terceros muy superiores a las reuniones.
- No se leyeron asuntos ni cuerpos. Sin contenido de correo en este documento.
- Implicación para P4: el correo no puede ingerirse sin un filtro previo por tema, grupo y base de tratamiento. Sin ese filtro, el riesgo para terceros es alto.

**Pregunta abierta nueva:** ¿qué reuniones corresponden a grupos de interés? Las tres muestras no lo confirman.

**Decisiones del usuario (2026-12-05):**
- Datos de terceros: opción **C**. El contenido completo solo se procesa con base de consentimiento o contractual documentada para cada grupo de interés. Sin esa documentación, no se ingiere nada.
- Grupos de interés y reuniones: **pendiente**.
- Búsqueda dirigida de correo por grupo: **no**.

Efecto: P3 pasa a ser un **bloqueo explícito** para cualquier ingesta. Sin documentación por grupo, G2 no puede aprobarse. Antes de ingerir correo, habrá que comprobar también si la política de la organización de origen permite usarlo en un espacio personal.
