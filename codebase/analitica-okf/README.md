# Experimentos S1 — analitica-okf

Implementación de los experimentos del plan `design/ideation/kb-analitica-okf-20261206/experiment-plan.md` (T05, G5 aprobado con condiciones) para el incremento S1 (C01, C02, C05, C10).

## Alcance y límites
- **Datos sintéticos.** No hay fuentes reales ni conexión a GitLab. Los ejemplos de `kb-central/` son inventados y sirven para probar el mecanismo.
- **Sin dashboards.** No hay visor de árbol todavía (C02).
- **Ningún resultado de personas.** E0, E1 y E2 requieren participantes y están en `not-tested`.
- **Alcance de G0.** El alcance aprobado en G0 excluía implementar código y conectar datos. Este código es una extensión pedida para ejecutar los experimentos; conviene registrarla como addendum de G0 antes de usarlo con datos reales.

## Estructura
| Ruta | Contenido |
|---|---|
| `kb-central/` | Repositorio de definiciones de ejemplo (OKF v0.3: index, log, kpi, objetivos, mediciones) |
| `tools/okf_check.py` | Validador: frontmatter, `type`, enlaces, `superseded_by` y ejemplos verificables (C10) |
| `experiments/e3_gobierno_mr.py` | E3: tres cambios por flujo develop → release → main en un repo temporal |
| `experiments/e4_ejemplos_verificables.py` | E4: 15 errores sembrados (5 KPI × 3 tipos) y control |
| `protocolos-humanos.md` | Protocolos de E0, E1 y E2 (not-tested) |
| `results/` | Salidas JSON de E3 y E4 |

## Cómo reproducir
```
python tools/okf_check.py kb-central
python experiments/e4_ejemplos_verificables.py
python experiments/e3_gobierno_mr.py
```
Requiere Python 3 con PyYAML y git.

## Resultados (ejecutados aquí)

| Experimento | Hipótesis | Resultado | Estado |
|---|---|---|---|
| E4 | H4: 100 % de errores sembrados detectados | 15 de 15 detectados; control sin falsos positivos | Cumplida en datos sintéticos |
| E3 | H3: 3 de 3 cambios completan el flujo | 3 de 3 completados | Cumplida en repo local |
| E0 | Línea base | — | not-tested |
| E1 | H1: ≥80 % en <2 min | — | not-tested |
| E2 | H2: ≥4 de 5 aciertan | — | not-tested |

## Limitaciones honestas
- **E4:** los errores los siembra el mismo equipo que escribió el validador. Es un sesgo de confirmación posible. Además, las siembras son fáciles de detectar (cambios de valor esperado y enlaces rotos); no prueban errores sutiles.
- **E3:** son merges locales. No hay MR de GitLab ni aprobación real. La regla "solo `human:ianache` aprueba `release` y `main`" queda en el mensaje del merge, no se impone. La comprobación del log es por palabra clave.
- **E4 y E3** no dicen nada sobre adopción por el equipo.
- Ninguna cifra de estos experimentos sustituye la validación con usuarios.

## Pendiente
- Ejecutar E0, E1 y E2 con participantes reales (ver `protocolos-humanos.md`).
- Decidir el prototipo de E2 (maqueta o HTML estático).
- Confirmar umbrales de E1–E4.
