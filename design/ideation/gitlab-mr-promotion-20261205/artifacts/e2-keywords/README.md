# E2 — keywords en GitLab 14.0.0 (S-B)

Plantilla mínima para el experimento E2 de `experiment-plan.md`. Sin datos reales.

## Procedimiento
1. En el proyecto de pruebas CE 14.0.0, crear una rama `e2-probe` con este `.gitlab-ci.yml`.
2. Comprobar que el YAML se acepta: el pipeline aparece y no hay error de validación de CI.
3. Lanzar un primer pipeline con un push a `e2-probe`.
4. Antes de que termine (el job dura ~120 s), hacer un segundo push a la misma rama.
5. Observar si el primer pipeline pasa a `canceled` por `interruptible`.

## Criterio de paso
- YAML aceptado (sí/no).
- Primer pipeline cancelado por el segundo (sí/no).
- Ambas condiciones se cumplen para considerar S-B validado en 14.0.0.

## Registro
Anotar en `experiment-plan.md` (E2) la versión exacta de GitLab (`GET /version`), la fecha y el resultado. No dar por validado sin esa ejecución.
