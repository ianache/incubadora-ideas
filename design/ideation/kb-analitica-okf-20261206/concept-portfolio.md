---
type: SOL
ideation_stage: portfolio
id: "KBA-SOL-003"
title: "Portafolio de conceptos: KB de KPI trazable para analítica de datos"
description: "Diez conceptos divergentes para una KB OKF v0.3 que vincula objetivos, métricas, KPI, mediciones y visualizaciones, a partir del encuadre A (base) y las variantes B y C. Sin validación con usuarios ni datos; no se elige concepto aquí."
version: "0.1.0"
status: draft
owner: "team:bi-analytics"
classification: internal
tags: [ideation, innovation, kpi, okf, portfolio]
product: "KBA"
pack: solution-ideation
skill: creative-concept-explorer
generated:
  by: "creative-concept-explorer/0.1.0"
  at: "2026-12-08T13:00:00-05:00"
sources:
  - resource: "design/ideation/kb-analitica-okf-20261206/opportunity-map.md"
    note: "Oportunidades O1–O5 (T01, G1 aprobado con condiciones)."
  - resource: "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
    note: "Encuadre P1–P5 y encuadres A, B y C (T02, G2 aprobado con condiciones)."
  - resource: ".iap_kbm/solution-ideation/runs/kb-analitica-okf-20261206/gates/G0/scope.md"
    note: "Alcance G0: OKF v0.3, Node/JS, BI Analysts y Business Users, sin fuentes reales."
related:
  - "design/ideation/kb-analitica-okf-20261206/problem-framing.md"
  - "design/ideation/kb-analitica-okf-20261206/opportunity-map.md"
---
# Portafolio de conceptos

## Justificación de creación original y fuentes
Los conceptos parten de O1–O5 y de P1–P5. Son **hipótesis de diseño**, no hallazgos: ninguno ha sido validado con usuarios ni con datos. Se registra originalidad hipotética frente al alcance de este run; no se afirma novedad mundial. Las analogías (sección *Técnicas*) son inspiración, no fuentes de hecho.

## Contexto y problema
Parte del encuadre base **A** (P1: objetivo, medición y visualización no verificables; P2: cambios de definición sin trazabilidad) y de las variantes **B** (P3: elección de gráfico) y **C** (gobierno de cambios). Restricciones vigentes: sin fuentes reales, Node/JS, OKF v0.3 con STD-OKF-001 v0.4.0-stable como gobierno, repo GitLab por producto con métricas separadas por repo, `/spend xhym [yyyy-mm-dd]` para horas.

## Técnicas aplicadas
- **How Might We**: "¿cómo podríamos hacer que cada KPI declare su objetivo sin escribirlo dos veces?" (C02, C06).
- **SCAMPER**: *Sustituir* la hoja de cálculo de definiciones por documentos OKF (C01); *Combinar* definición y prueba (C11); *Eliminar* la elección manual del gráfico (C03).
- **Inversión de supuestos**: "¿y si el KPI no tuviera visualización?" → la ficha de KPI se renderiza sin tablero (C04).
- **Analogías cross-industry**: ficha técnica de producto (farmacia y alimentación) → ficha de KPI (C04); acuerdo de nivel de servicio → meta frente a real (C08); registro de cambios de paquetes → `log.md` con `superseded_by` (C05).

## Portafolio

| ID | Concepto | Encuadre | Tipo | Qué lo distingue |
|---|---|---|---|---|
| C01 | Una definición de KPI por documento OKF, enlazada a objetivo y medición | A | Incremental, bajo coste | Usa solo OKF v0.3 y `index.md`; sin software nuevo |
| C02 | Árbol navegable objetivo → métrica → KPI → medición | A | Incremental | Mismo modelo que C01, visualizado en Node.js |
| C03 | Cada KPI declara su naturaleza y solo admite los tipos de gráfico permitidos por esa naturaleza | B | Incremental | Traslada la regla O2 al modelo, no a la práctica del analista |
| C04 | Ficha de KPI renderizada desde el documento, sin construir tableros | B | Disruptivo moderado | Invierte el supuesto de que todo KPI necesita visualización |
| C05 | Gobierno de cambios: `log.md` por KPI, `superseded_by` y aprobación del equipo BI | C | Incremental | Trazabilidad de versión sin herramientas nuevas |
| C06 | Cada repo GitLab contiene la carpeta de KPI de su producto (contexto de producto) | A | Descentralizado | Cumple la decisión de métricas por repo; cada producto gestiona sus KPI |
| C07 | Mapeo declarativo de labels (`Task`, `User Story`, `Bug`) y milestones a métricas Scrum | A (dominio Scrum) | Incremental | Traduce la convención GitLab a definiciones reutilizables |
| C08 | KPI de cumplimiento de SLA: objetivo frente a real con marcador de meta | A (dominio soporte) | Incremental | Prueba la genericidad con la forma de datos de proporción y objetivo |
| C09 | Esfuerzo desde `/spend`, agregado por equipo por defecto | A | Incremental | Atiende el riesgo de privacidad: sin desglose por colaborador por defecto |
| C10 | Cada KPI incluye ejemplos con valor esperado, validados en integración continua | C | Disruptivo moderado, bajo coste | Convierte la definición en prueba verificable |

### Descripción breve

**C01. Una definición por documento.** Cada KPI es un documento OKF con `type` y enlaces a su objetivo y a su medición. `index.md` lista los conceptos y declara `okf_version: "0.3"`. Coste bajo; riesgo: queda demasiado abstracto para un analista (riesgo de O1).

**C02. Árbol navegable.** Mismo modelo que C01, con una vista de árbol en la aplicación Node.js. Aporta trazabilidad visual de objetivo a visualización. Riesgo: depende de la app, que aún no tiene fuente de datos.

**C03. Naturaleza del indicador como contrato.** Cada KPI declara si es tendencia, proporción, distribución, comparación, objetivo frente a real o flujo acumulado, y solo admite los gráficos de esa lista (O2). Riesgo: la regla puede ser correcta en teoría y fallar con datos reales (ya señalado en O2).

**C04. Ficha de KPI.** La ficha muestra definición, objetivo, medición y visualización recomendada sin construir un tablero. Inversión del supuesto de que todo KPI necesita visualización. Riesgo: el negocio puede pedir tableros igualmente; el concepto no los sustituye.

**C05. Gobierno de cambios.** Cada cambio de definición añade una entrada en `log.md`; los conceptos retirados usan `status: deprecated` y `superseded_by`. El equipo BI aprueba cambios bajo demanda, según la respuesta humana. Riesgo: sin cadencia, las retiradas pueden acumularse.

**C06. KPI en el repo del producto.** Cada repo GitLab tiene su carpeta de KPI. Las definiciones viven junto al código y a su convención de labels. Cumple el alcance por repo. Riesgo: dispersión de criterios entre productos, que el equipo BI debe vigilar.

**C07. Labels y milestones como definiciones.** Un fichero declarativo asigna a cada métrica Scrum los labels y el milestone que la alimentan. Por ejemplo, velocidad sumaría `User Story` por milestone. Riesgo: excepciones reales (issues sin label, milestones reasignados).

**C08. Cumplimiento de SLA.** KPI de proporción con objetivo: porcentaje de tickets dentro del plazo frente a la meta. Es el segundo dominio y prueba que el modelo cubre la forma de datos distinta a Scrum. Riesgo: sin fuente real, solo se puede describir.

**C09. Esfuerzo agregado por equipo.** El esfuerzo se calcula desde `/spend` y se agrega por equipo por defecto. El desglose por colaborador requiere decisión humana explícita. Riesgo: subestima esfuerzo si el registro de horas es irregular.

**C10. KPI con ejemplos verificables.** Cada KPI incluye casos de ejemplo con valor esperado, comprobados en integración continua. Convierte la definición en una prueba. Riesgo: requiere un generador de datos de ejemplo que no sea una fuente real.

## Alternativas descartadas (no seleccionadas para G4)
- **Tablero BI externo (Power BI, Looker, Tableau):** descartado por G0 (stack Node.js/JavaScript).
- **Base de datos central de KPI:** descartada por ahora; contradice la decisión de métricas separadas por repo y exige infraestructura que no está en alcance.
- **Agente que propone KPI automáticamente a partir de issues:** descartado como núcleo; se mantiene como posible extensión opcional. No es requisito.

## Diversidad y cobertura
- Incrementales: C01, C02, C03, C05, C07, C08, C09.
- Disruptivos o cambios de forma: C04 y C10.
- Descentralizados: C06.
- Cobertura de encuadres: A (C01, C02, C06, C07, C08, C09), B (C03, C04), C (C05, C10).
- Cobertura de dominios: Scrum (C07, C09) y soporte con SLA (C08).
- Concepto de bajo coste: C01.

## Supuestos, incertidumbres y riesgos
- Ninguna idea está validada. Se necesita comprobación con BI Analysts y Business Users antes de elegir.
- Seguridad y privacidad: C09 expone horas. Sin agregado por defecto, un tablero para Business Users podría mostrar desglose por colaborador. Se recomienda decisión humana.
- Accesibilidad: C03 y C04 dependen de la elección de color y leyenda; no evaluada.
- Costes: C01 y C05 son los de menor coste; C02 y C04 requieren la aplicación Node.js.
- Contradicción pendiente: C06 y C10 dependen de que cada repo mantenga sus definiciones; no se ha comprobado que los equipos lo acepten.

## Decisión humana posterior: C11 (extracción periódica de horas a DuckDB local)
Propuesta de `human:ianache` tras revisar el portafolio. Se añade como concepto nuevo, sin modificar C01–C10.

| ID | Concepto | Encuadre | Tipo | Qué lo distingue |
|---|---|---|---|---|
| C11 | Proceso periódico que extrae las horas reportadas de cada repo GitLab y las deposita en una base DuckDB local | A (dominio Scrum) | Incremental, bajo coste | Implementa C09 con almacenamiento local; cada repo conserva su contexto |

**Descripción.** Un proceso programado recorre cada repositorio GitLab de producto, lee las horas registradas en los issues (notas y comentarios donde GitLab registra el tiempo imputado con `/spend`) y las carga en una base DuckDB local. Cada registro conserva el repo de origen, el issue, el autor, la duración y la fecha de imputación. Las métricas se calculan después sobre esa base, separadas por repo.

**Relación con las alternativas descartadas.** La alternativa descartada *base de datos central de KPI* rechazaba una base común que agrupa todos los productos. C11 no es central: DuckDB es un fichero local, y el alcance por repo se mantiene en el modelo de datos. La alternativa descartada se mantiene descartada; C11 es otra alternativa.

**Riesgos y puntos a comprobar.**
- Privacidad: la base contiene horas por colaborador. Debe restringirse el acceso al fichero y el desglose debe seguir la condición de C09.
- Fuente: las horas aparecen en notas del sistema de GitLab y en la API de time tracking; qué endpoint o consulta (REST o GraphQL) devuelve el detalle por registro no está verificado en esta sesión.
- Idempotencia: la extracción periódica debe evitar duplicados al reejecutarse; el identificador del registro de GitLab debe usarse como clave.
- Sin fuentes reales en este run (G0): C11 se describe como diseño; no se implementa ni se conecta.
- Reejecutar sobre repos con issues reasignados o eliminados puede cambiar métricas pasadas; el historial debe guardar la fecha de extracción.

## Decisión humana posterior: un único lugar de definiciones (C06 y C05)
Respuesta de `human:ianache` a la pregunta sobre dónde viven las definiciones.

- **C06 (KPI en el repo de cada producto): descartado.** Las definiciones no viven en los repos de producto.
- **Repositorio Git central de definiciones:** contiene todo el conjunto OKF v0.3 (documentos de KPI, `index.md`, `log.md`, etc.). Es el único lugar de definiciones de métricas.
- **Repositorios de producto:** solo son fuentes de medición. De ellos se extraen las mediciones (en este caso, horas, por C11). No contienen definiciones de KPI.
- **C05 (gobierno de cambios): se mantiene**, aplicado al repositorio Git central de definiciones. Los cambios de definición se gestionan ahí, con `log.md` y `superseded_by`.
- **C10 (KPI con ejemplos verificables): se mantiene, pero sus ejemplos viven en el repositorio central**, junto a las definiciones que prueba.
- **C07 y C09, y C11:** no cambian. C11 extrae mediciones de cada repo a DuckDB; las definiciones que las interpretan están en el repo central.

**Distinción con la alternativa descartada.** La alternativa *base de datos central de KPI* se descartó. Un repositorio Git central de definiciones es distinto: guarda documentos OKF versionados, no mediciones. Las mediciones siguen separadas por repo de origen.

**Efecto en el modelo.** Las definiciones son únicas y versionadas. Las mediciones son por repo y se consolidan en DuckDB. Un KPI se calcula combinando una definición del repo central con mediciones de los repos de producto.

## Decisiones humanas de acceso y gobierno
- **Acceso al DuckDB con horas por colaborador (C09 y C11):** en el MVP, solo el patrocinador (`human:ianache`), en su laptop. Es un fichero local sin acceso compartido. Cualquier acceso compartido posterior requiere nueva decisión.
- **Aprobación de cambios en el repo central de definiciones (C05):** mediante Merge Request sobre ramas con flujo git-flow:
  - `develop`: MR de cualquier colaborador.
  - `release`: MR aprobado por `human:ianache`.
  - `main`: MR aprobado por `human:ianache`.

**Efecto.** C09 y C11 quedan con acceso restringido a una persona en el MVP. La condición de privacidad de G3 se cumple para el MVP, pero no para un uso compartido. C05 separa la contribución (cualquier colaborador, vía `develop`) de la publicación (`release` y `main`, solo patrocinador). Las definiciones solo llegan a `main` tras pasar por `release`.

## Evidencias y decisiones
- No se declara ninguna validación con usuarios ni con datos.
- No se selecciona ningún concepto. La selección es decisión humana en G4.
- G3 aprobado con condiciones por `human:ianache` (declaración, no autenticada). Condiciones en `gates/G3/decision-note.md` del run. Este documento no aprueba nada por sí mismo.

## Handoff y trazabilidad
- Trazabilidad: O1–O5 (G1) → P1–P5 (G2) → C01–C10 (G3) → T04 (`solution-concept-architect`, G4: comparación y selección humana).
- Preguntas abiertas alimentan T04.
