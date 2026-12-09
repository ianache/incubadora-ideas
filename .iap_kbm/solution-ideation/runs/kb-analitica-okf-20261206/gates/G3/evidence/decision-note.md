# Decisión G3 — kb-analitica-okf-20261206

- Decisión: APROBADO CON CONDICIONES
- Actor: human:ianache (declaración, no autenticada)
- Entregable: design/ideation/kb-analitica-okf-20261206/concept-portfolio.md (T03)
- Encuadre base: A, con B y C como variantes (supuesto del orquestador; el humano no lo rechazó al aprobar).

## Condiciones abiertas (riesgos para T04)
1. Ninguna idea validada con usuarios ni datos.
2. Privacidad: horas por colaborador (C09, C11). Acceso restringido al almacén; desglose por colaborador requiere decisión humana explícita.
3. Dependencia de que cada repo mantenga sus definiciones (C06, C10) no comprobada con los equipos.
4. Accesibilidad de visualizaciones (C03, C04) no evaluada.
5. C11: qué endpoint o consulta de GitLab devuelve el detalle de horas por registro no verificado; idempotencia y fecha de extracción por definir.

## Decisiones humanas incorporadas
- C11 (extracción periódica por repo de horas de GitLab a DuckDB local) añadido al portafolio.
- Alcance de métricas por repo (decidido antes).
