# G0 — Iniciativa y alcance (borrador, pendiente de revisión humana)

Run: kb-analitica-okf-20261206 · Escenario: greenfield · Skill orquestador: solution-ideation-orchestrator

## Objetivo
Diseñar una base de conocimiento para analítica de datos que mantenga el modelo de negocio: objetivos de negocio vinculados a métricas, mediciones y KPI identificados, diseñados, documentados e instrumentados, con visualizaciones acordes a la naturaleza de cada indicador (p. ej. tendencia, proporción, distribución, comparación, objetivo vs. real), expresada en formato OKF.

## Estándar de referencia
- **Formato de la KB: Google OKF v0.3** (especificación pública, versión 0.3 confirmada en `SPEC.md`, §12 "This document specifies OKF version 0.3"). Fuente: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md (leído por un subagente de fetch; no he verificado el texto de forma independiente). Anuncio: https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3 (18-nov-2026).
- Reglas de v0.3 que afectan al diseño:
  - Único campo obligatorio: `type`. Frontmatter YAML 1.2 entre `---`, sin claves repetidas.
  - Archivos reservados: `index.md` (listado y metadatos; la raíz admite `okf_version`, `title`, `description`, `license`) y `log.md` (historial con fechas `YYYY-MM-DD`). No se usan para conceptos.
  - `okf_version: "0.3"` recomendado en el `index.md` raíz.
  - Confianza calculada solo con eventos `verified` vigentes (`at` ≥ `generated.at`): unverified, machine-confirmed, human-reviewed.
  - Retirada de conceptos con `status: deprecated` y `superseded_by`.
  - Enlaces y rutas: con esquema = absoluta; con `/` = desde la raíz del bundle; resto = relativa al archivo. Los `[[wikilink]]` no son enlaces OKF.
  - Claves de extensión `x-<productor>-<nombre>`; los consumidores no deben rechazar claves desconocidas.
  - Versiones antes de 1.0 pueden tener cambios incompatibles, que deben listarse en §13.
- **Perfil corporativo del plugin**: STD-OKF-001 **v0.4.0-stable** (`standards/STD-OKF-001-v0.4.0-stable.md`). Se aplica como capa de gobierno encima de OKF v0.3. Si entra en conflicto con OKF v0.3, se registra como decisión humana.
- "Greenfield": no hay material previo de analítica en el repositorio (búsqueda de KPI/analytics en `*.md` sin resultados relevantes).

## Contexto y punto de partida
- Repositorio `ea-bundles-skeleton` sin contenido de analítica existente.
- Otros runs existentes (`okf-personal-km-20261204`, `gitlab-mr-promotion-20261205`, `mobile-flutter-secure-2026-12`) no se reutilizan.
- Tipos de salida previstos: documentos `SOL` en `design/ideation/kb-analitica-okf-20261206/`.

## Supuestos (no verificados)
- La audiencia son analistas de datos y responsables de negocio que consumen KPI.
- Las fuentes de datos reales no están disponibles en este run; los KPI se diseñan a nivel conceptual.
- Las visualizaciones se especifican (tipo de gráfico, criterio de elección), no se implementan.

## Límites
- Solo ideación y documentación. No se conectan fuentes de datos, no se crean dashboards, no se publica nada.
- No se aprueban gates de forma automática; la identidad humana en YAML es declaración, no autenticación.

## Respuestas humanas (registradas en la sesión)
1. **Estándar OKF**: Google OKF v0.3 confirmado. STD-OKF-001 v0.4.0-stable queda como capa de gobierno (confirmación explícita pendiente en el acta formal de G0).
2. **Dominio**: se necesita un **modelo genérico de KPI**. Como ejemplo ilustrativo se usa el dominio *Project Management con metodología Scrum* (p. ej. velocidad, burndown, lead time, cycle time, cumulative flow, defectos escapados, ratio de compromiso). Los KPI son reutilizables; el ejemplo Scrum sirve para validar el modelo.
3. **Fuentes**: **fuera de alcance**. `raw_content/` (proyecto GPS en Perú) no se usa. No hay fuentes de datos reales en este run.
4. **Audiencia**: **BI Analysts y Business Users**.
5. **Visualización**: se generarán **aplicaciones web personalizadas en Node.js/JavaScript**. Las visualizaciones se especifican por tipo de indicador y se implementan en ese stack; el diseño no depende de Power BI, Looker ni Tableau.

## Implicaciones para el alcance
- La KB modela: objetivo de negocio → métrica → KPI → medición → visualización, en formato OKF v0.3.
- Las visualizaciones deben elegirse según la naturaleza del indicador (tendencia, proporción, distribución, comparación, objetivo vs. real, flujo acumulado).
- La instrumentación (eventos y fuentes) queda como especificación conceptual; no se implementa conexión a datos.

## Preguntas abiertas para el humano
- Aprobar formalmente G0 con este alcance (la decisión de aprobación es sólo humana).
- Confirmar que el ejemplo Scrum es suficiente como caso de validación o si se quiere un segundo dominio.

## Autorización solicitada
- Lectura de los documentos del repositorio relacionados con el dominio.
- Sin acceso a sistemas de datos ni a información de terceros.
