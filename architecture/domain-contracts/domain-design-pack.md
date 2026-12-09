# Domain Design Pack — KBA, incremento S1

Run `ddd-kb-analitica-s1-20261209` · generado el 2026-12-09 por el orquestador `ddd-design-orchestrator` (T07) · alcance DSP-001.

> Artefacto operativo (sin `type` OKF). Consolida las salidas de T01 a T06. No aprueba nada: las aprobaciones son las registradas en `gates.yaml` (declaraciones `human:ianache`, no autenticadas).

## 1. Resumen
Modelo de dominio del incremento S1 de la KB de KPI trazable: **4 bounded contexts**, **6 relaciones** del context map (más 2 sistemas externos), **4 aggregates**, **7 value objects** y **6 domain events**. No hay candidatos de contrato de integración. Contrato: [domain-design-contract.yaml](domain-design-contract.yaml). Conformidad: [CFR-domain-validation.md](CFR-domain-validation.md).

| Contexto | Clase propuesta | Aggregates | Eventos |
|---|---|---|---|
| KBA-BC-001 Catálogo de Definiciones de KPI | Core | DefinicionDeKpi, ObjetivoDeNegocio (supuesto) | DefinicionDeKpiRetirada |
| KBA-BC-002 Gobierno de Cambios de Definiciones | Core | CambioDeDefinicion | Propuesto, AprobadoParaRelease, PublicadoEnMain, CerradoSinAprobar |
| KBA-BC-003 Verificación de Integridad | Supporting | InformeDeVerificacion | VerificacionDeIntegridadRegistrada |
| KBA-BC-004 Consulta y Navegación | Supporting | — (modelo de lectura) | — |

Relaciones: 001→004 Conformist; 001→003 Conformist; 003→002 Customer/Supplier; 002→001 Customer/Supplier; GitLab→002 ACL; repos de producto→001 Separate Ways (S1).

## 2. Artefactos
| Ruta (bajo `architecture/`) | Estado | sha256 (12) |
|---|---|---|
| `domain-discovery\domain-discovery.md` | stable | `6a7d3419bbef` |
| `bounded-contexts\KBA-BC-001-catalogo-definiciones-kpi.md` | draft | `74464afa9fce` |
| `bounded-contexts\KBA-BC-002-gobierno-cambios-definiciones.md` | draft | `b6d6b970ea15` |
| `bounded-contexts\KBA-BC-003-verificacion-integridad.md` | draft | `4f6bb947fe4e` |
| `bounded-contexts\KBA-BC-004-consulta-navegacion.md` | draft | `2d388dbc3d5d` |
| `bounded-contexts\bounded-contexts.md` | stable | `1710faac55a7` |
| `context-maps\context-map.md` | stable | `74bae045f14e` |
| `domain-model\aggregates\KBA-AGG-001-definicion-de-kpi.md` | draft | `1ba4cba19034` |
| `domain-model\aggregates\KBA-AGG-002-objetivo-de-negocio.md` | draft | `7351a4ee7114` |
| `domain-model\aggregates\KBA-AGG-003-cambio-de-definicion.md` | draft | `f477060e2614` |
| `domain-model\aggregates\KBA-AGG-004-informe-de-verificacion.md` | draft | `690ec03166ed` |
| `domain-model\tactical-model.md` | stable | `21b169150f4e` |
| `domain-model\value-objects\KBA-VO-001-referencia-a-objetivo.md` | draft | `3270018aecc2` |
| `domain-model\value-objects\KBA-VO-002-referencia-a-medicion.md` | draft | `8a42c7ede145` |
| `domain-model\value-objects\KBA-VO-003-sustituto.md` | draft | `496cb1c3a020` |
| `domain-model\value-objects\KBA-VO-004-ejemplo-verificable.md` | draft | `821d23398f20` |
| `domain-model\value-objects\KBA-VO-005-aprobacion-del-patrocinador.md` | draft | `96b172316027` |
| `domain-model\value-objects\KBA-VO-006-entrada-de-log.md` | draft | `38991adc9dea` |
| `domain-model\value-objects\KBA-VO-007-hallazgo-de-verificacion.md` | draft | `7e47a1bc50e1` |
| `domain-events\KBA-EVT-001-definicion-de-kpi-retirada.md` | draft | `3736e73fb207` |
| `domain-events\KBA-EVT-002-cambio-de-definicion-propuesto.md` | draft | `a97e0c4d772b` |
| `domain-events\KBA-EVT-003-cambio-aprobado-para-release.md` | draft | `ebc6f16ed313` |
| `domain-events\KBA-EVT-004-cambio-publicado-en-main.md` | draft | `68864536398b` |
| `domain-events\KBA-EVT-005-cambio-cerrado-sin-aprobar.md` | draft | `1e386a65e0f6` |
| `domain-events\KBA-EVT-006-verificacion-de-integridad-registrada.md` | draft | `26f5ec155eed` |
| `domain-events\domain-events.md` | stable | `a29ddfc025ef` |
| `domain-contracts\CFR-domain-validation.md` | stable | `0a270f6888a7` |
| `domain-contracts\domain-design-contract.yaml` | operativo | `7ace3b446357` |

## 3. Gates (declarados por human:ianache)
| Gate | Alcance | Estado |
|---|---|---|
| G0 | Plan, con riesgos aceptados (DSP-001 en DRAFT, 11 fuentes draft) | Aprobado |
| G1 | Límites: descubrimiento, BC y context map | Aprobado |
| G2 | Modelo táctico y eventos | Aprobado |
| G3 | Contrato y CFR | Aprobado |
| G4 | Handoff (este pack) | Pendiente de decisión humana |

Los BC, AGG, VO y EVT individuales siguen en `draft`: el script de gates solo promueve los archivos que el plan declara como salida (catálogos, context map, descubrimiento, CFR).

## 4. Handoff a Microservice/API Design
- Un bounded context no es un microservicio: la agrupación en servicios es una decisión de ese pack. En S1 el repositorio central es Git, no hay base de datos ni servicio.
- Los 6 eventos son **domain events internos**; cualquier evento de integración se define allí, a partir de los candidatos (hoy vacíos).
- Los puntos de integración reales de S1 son GitLab (merge requests y aprobaciones, vía ACL) y el validador de ejemplos y enlaces (KBA-BC-003).
- Dependencias abiertas: ADR-KBA-002 (imposición de la aprobación) y ADR-KBA-003 (formato de `log.md`), ambos Propuesto.

## 5. Handoff a Data Design
- Aggregates y value objects son límites de consistencia, no tablas. El almacén de S1 son documentos OKF versionados en Git.
- Cardinalidad decidida en HIL 1: un KPI tiene 1 objetivo y 1 medición; un objetivo agrupa N KPI. Aplicada a IMD-001 el 2026-12-09 (HIL 2): R-01, R-04 y R-16 pasan a FACT.
- `EntradaDeLog` y `ObjetivoDeNegocio` son supuestos; no modelar su persistencia hasta confirmarlos.

## 6. Decisiones y supuestos
- Estados del ciclo (EN_CAMBIO, EN_RELEASE, VIGENTE) modelados en `CambioDeDefinicion`, no en la definición como IMD-001. Divergencia deliberada (H-2 del CFR).
- Decisiones HIL 1 del run `KBQ-ACP-001-QR-2026-12-09` (HIL 2 aplicada el 2026-12-09): IM-Q2, RQ-06 (cierre terminal), RQ-05 (sin delegación), IM-Q4 (crear TRM-020), D2 Core, D3 separada. Se aplicaron a la KB el 2026-12-09; los 9 documentos `stable` afectados volvieron a `draft` y requieren nueva aprobación en sus runs.

## 7. Preguntas abiertas
1. I-13: formato de la entrada de `log.md`.
2. ADR-KBA-002: cómo se impone la aprobación en GitLab.
3. ¿`ObjetivoDeNegocio` es un aggregate o una referencia a la KB de negocio? (H-1)
4. Consulta de un KPI retirado (US-001, US-006).
5. Canal de reporte del hallazgo de verificación.
6. BOQ-03: línea base y meta de KPI.

## 8. Limitaciones
- Los artefactos de `architecture/` de este run **no están commiteados**.
- El contrato se valida en estructura, no en semántica; no hay verificación de drift (greenfield).
- No se publicó nada a la KB, ni commit ni push.
