---
type: TRM
id: TRM-012
title: "Horas registradas"
version: "0.1.0"
status: stable
owner: "team:bi-analytics"
classification: internal
tags: [business, glossary]
product: "KBA"
pack: business-knowledge
skill: biz-glossary-curator
generated:
  by: "biz-glossary-curator/1.0.0"
  at: "2026-12-08T19:00:00-05:00"
related: []
description: "Horas imputadas a un issue con el comando /spend xhym [yyyy-mm-dd] en sus comentarios."
sources:
- id: src-1
  resource: design/ideation/kb-analitica-okf-20261206/handoff.yaml
  title: Contrato de handoff
- id: src-2
  resource: https://docs.gitlab.com/ee/user/project/time_tracking.html
  title: Time tracking
---
# Horas registradas

- **Tipo:** término
- **Sinónimos:** Tiempo registrado; time tracking
- **Definición:** Horas imputadas a un issue con el comando /spend xhym [yyyy-mm-dd] en sus comentarios.
- **Ámbito:** producto KBA
- **Fuentes:**
  - [N2] Contrato de handoff — design/ideation/kb-analitica-okf-20261206/handoff.yaml — consultada 2026-12-08
  - [N1] Time tracking — https://docs.gitlab.com/ee/user/project/time_tracking.html — consultada 2026-12-08
- **Clasificación:** decision
- **Confianza:** medium
- **Responsable:** human:ianache
- **Relacionados:** [Repositorio de producto](TRM-006-repositorio-de-producto.md)
- **Notas:** Valor negativo resta sin bajar de 0; fecha futura falla (documentación de GitLab). Combinación de valor negativo con fecha no verificada.
