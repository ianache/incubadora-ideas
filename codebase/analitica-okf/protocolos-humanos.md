# Protocolos de experimentos con personas (E0, E1, E2)

Estado: **not-tested**. Estos experimentos requieren participantes reales con consentimiento informado. Ninguna cifra de este documento es un resultado.

## E0 — Línea base de búsqueda de definiciones
- **Participantes:** 5 BI Analysts (consentimiento informado previo).
- **Tarea:** localizar definición, objetivo y medición de 5 KPI en el estado actual (sin la KB), con documentación existente o una hoja ficticia equivalente.
- **Medida:** tiempo en segundos hasta tener los tres datos; registrar si se completó.
- **Registro:** tabla `participante | kpi | segundos | completado` en `results/e0.csv` (pendiente).
- **Ética:** sin datos reales; el participante puede abandonar en cualquier momento.

## E1 — Localización en documento OKF (H1)
- **Requisito previo:** E0 completado con los mismos participantes.
- **Participantes:** los mismos 5 BI Analysts.
- **Tarea:** la misma de E0, usando `kb-central/` (documentos OKF de ejemplo).
- **Medida:** porcentaje de tareas completadas en menos de 2 minutos y tiempo mediano.
- **Umbral H1:** ≥80 % en menos de 2 minutos.
- **Registro:** `results/e1.csv` (pendiente).

## E2 — Comprensión del árbol objetivo → KPI (H2)
- **Participantes:** 5 Business Users.
- **Prototipo:** el visor de árbol de C02 aún no existe en el código. Opciones: maqueta en papel o generar un HTML estático desde `kb-central/`. Esta decisión queda pendiente.
- **Tarea:** 3 preguntas por KPI: a qué objetivo responde, qué medición lo alimenta, si está en meta (solo para cumplimiento-sla).
- **Umbral H2:** al menos 4 de 5 participantes aciertan todas las preguntas.
- **Registro:** `results/e2.csv` (pendiente).

## Antes de ejecutar
1. Confirmar umbrales y tamaños de muestra (pregunta abierta de G5).
2. Reclutar participantes y obtener consentimiento.
3. Decidir el formato del prototipo de E2.
