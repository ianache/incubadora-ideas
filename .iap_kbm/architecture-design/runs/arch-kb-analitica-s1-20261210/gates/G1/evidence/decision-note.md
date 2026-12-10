---
type: decision-note
id: G1-decision-note
title: "G1 Approval — Context & Evidence"
actor: human:ianache
approved_at: 2026-12-10T05:35:00-05:00
---

# G1 Gate Approval

**Run:** arch-kb-analitica-s1-20261210

## Approval Summary

- **Gate:** G1 — Context & Evidence
- **Task:** T01 — Architecture Context Pack & C4
- **Status:** APPROVED

## Entregables Aprobados

### 1. ACP (Architecture Context Pack)
- **Path:** rchitecture/context/ACP-kb-analitica-s1.md
- **Status:** stable
- **Content:**
  - Stakeholders mapeados (BI Analyst, Business User, Arquitecto, DevOps)
  - Escenarios de calidad definidos (seguridad, disponibilidad, performance, mantenibilidad, versionado)
  - Restricciones tecnicas verificadas (Angular/Atomic Design, BFF NodeJS, FastAPI, MySQL 8.4, Redis, Keycloak v26)
  - Decisiones previas de G0 citadas

### 2. C4 (System Architecture View)
- **Path:** rchitecture/views/c4/C4-kb-analitica-s1.md
- **Status:** stable
- **Content:**
  - **C1 (Contexto):** Sistema, usuarios, servicios externos (Keycloak, Git)
  - **C2 (Contenedores):**
    - Frontend: Angular MFE con Atomic Design
    - BFF: NodeJS (API Gateway, Auth, Transformacion)
    - Microservicios: FastAPI (KPI Service, Query Service, Audit Service)
    - Datos: MySQL 8.4 (KPI definitions, versions, audit log)
    - Cache: Redis (TTL, in-memory)
    - VCS: Git + Log.md
  - Atributos de calidad por contenedor
  - Roadmap de evolucion (G2, G3)

## Checks Completados

- OK ACP contexto verificado
- OK C4 diagrama completo (C1, C2)
- OK Stakeholders identificados (4 roles)
- OK Escenarios de calidad definidos (5 atributos)
- OK Restricciones tecnicas mapeadas (stack completo)
- OK Referencias a G0 scope verificadas

## Unknowns → G2–G3

Identificados y remitidos a siguiente fase:
- Topologia exacta del microfrontend (shells, MFE boundaries)
- Esquema de bases de datos y versionado (strategy)
- Mecanismos de integracion entre servicios
- Patron de comunicacion (sincrono/asincrono)
- Estrategia de cache (invalidacion, TTL)

## Decision

Aprobado el contexto y evidencia del incremento S1. Los artefactos ACP y C4 se promocionan a stable.

Proximos pasos:
1. G2: ASR & Solutions Designer — definir requisitos arquitectonicamente significativos
2. G3: Decision Governor — generar ADR (decisiones arquitectonicas)
3. G6: Development Handoff — consolidar handoff tecnico

## Notes

- C4 incluye referencias a historia de usuarios (US-001, US-003, US-008)
- Versionado integrado en MySQL y Git (double-track)
- Keycloak v26.x con PKCE para OAuth 2.0
- Atomic Design con componentes reutilizables
