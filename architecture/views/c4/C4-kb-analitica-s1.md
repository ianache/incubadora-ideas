---
type: C4
id: "C4-kb-analitica-s1"
title: "C4 — Contexto del Sistema KB de KPI Trazable"
description: "Vistas de contexto (C1) y contenedores (C2) del sistema de KB analítica."
version: "0.1.0"
status: draft
owner: "team:architecture"
skill: architecture-context-and-evidence-designer
generated:
  by: "architecture-context-and-evidence-designer/1.0.0"
  at: "2026-12-10T05:00:00-05:00"
---

# C4 — Contexto del Sistema KB de KPI Trazable

## C1: Contexto del Sistema

```
┌──────────────────────────────────────────────────────────┐
│                     Usuarios Externos                     │
│  (BI Analyst, Business User, Administrador)              │
└───────────────────┬──────────────────────────────────────┘
                    │ HTTPS
                    ▼
┌──────────────────────────────────────────────────────────┐
│          Sistema de KB de KPI Trazable (S1)              │
│  - Consultar definiciones de KPI                        │
│  - Navegar árbol objetivo → KPI                         │
│  - Proponer cambios por MR (git-flow)                   │
│  - Verificar ejemplos y fórmulas                        │
└──────────────────────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
   ┌─────────────┐         ┌──────────────┐
   │  Keycloak   │         │ Repositorio  │
   │  (Authn)    │         │ Git + Log    │
   └─────────────┘         └──────────────┘
```

## C2: Contenedores

```
┌────────────────────────────────────────────────────────────────┐
│                  Cliente Web (Browser)                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Angular App con Atomic Design                          │  │
│  │  - Shell (MFE integrator)                              │  │
│  │  - Componentes reutilizables (Atomic Design)           │  │
│  │  - Microfrontends (US-001, US-003, US-008)             │  │
│  │  - Auth: Keycloak PKCE                                 │  │
│  └──────────────────────────────────────────────────────────┘  │
└───────────────────────┬──────────────────────────────────────┘
                        │ HTTPS + JWT
                        ▼
┌────────────────────────────────────────────────────────────────┐
│                      BFF (NodeJS)                              │
│  - API Gateway                                                │
│  - Autenticación & Autorización                              │
│  - Transformación de datos                                   │
│  - Ruta a microservicios backend                             │
└────────────┬──────────────────────────┬──────────────────────┘
             │                          │
        REST │                          │ REST
             ▼                          ▼
    ┌──────────────────┐       ┌──────────────────┐
    │  Microservicios  │       │  Microservicios  │
    │  (FastAPI)       │       │  (FastAPI)       │
    │  Service: KPI    │       │  Service: Query  │
    │  - CRUD KPI      │       │  - Consultas     │
    │  - Validación    │       │  - Versionado    │
    │  - Fórmulas      │       │  - Auditoría     │
    └────────┬─────────┘       └────────┬─────────┘
             │                          │
             └──────────┬───────────────┘
                        │
                        ▼
            ┌───────────────────────┐
            │   MySQL 8.4           │
            │  - KPI definitions    │
            │  - Change history     │
            │  - Audit trail        │
            │  - Versionado integrado
            └───────────┬───────────┘
                        │
            ┌───────────┴────────────┐
            ▼                        ▼
        ┌─────────┐           ┌──────────┐
        │  Redis  │           │   Git    │
        │ (Cache) │           │  (VCS)   │
        │  TTL    │           │  Log.md  │
        └─────────┘           └──────────┘
```

## C2: Detalles de Contenedores

### Frontend — Angular App

| Aspecto | Descripción |
|---|---|
| Patrón | Shell MFE + Microfrontends |
| Componentes | Atomic Design (atoms, molecules, organisms) |
| Auth | Keycloak PKCE (OAuth 2.0) |
| Estado | NgRx (si es necesario) |
| Performance | Lazy loading, tree-shaking, bundling |
| Seguridad | XSS prevention, CSRF tokens |

### BFF — NodeJS

| Aspecto | Descripción |
|---|---|
| Patrón | API Gateway (Backend for Frontend) |
| Auth | JWT validation, RBAC |
| Rate Limiting | Por usuario, por endpoint |
| Logging | Auditoría de accesos |
| Caching | Redis, TTL por endpoint |

### Backend — Python/FastAPI Microservicios

| Servicio | Responsabilidad | Puertos |
|---|---|---|
| KPI Service | CRUD de KPIs, fórmulas, validación | 8001 |
| Query Service | Consultas, búsquedas, versionado | 8002 |
| Audit Service | Log de cambios, auditoría | 8003 |

### Datos — MySQL 8.4

| Tabla | Propósito |
|---|---|
| kpis | Definiciones de KPI |
| kpi_versions | Histórico de versiones |
| objectives | Objetivos vinculados |
| measurements | Mediciones vinculadas |
| audit_log | Registro de cambios |

## Atributos de Calidad

| Contenedor | Seguridad | Performance | Escalabilidad |
|---|---|---|---|
| Angular App | XSS/CSRF mitigado | Lazy loading | Modular, MFE |
| BFF | Validación JWT, RBAC | Caching Redis | Load balancer |
| Microservicios | Autenticación, RBAC | Indexación DB | Stateless |
| MySQL | Encriptación, backups | Réplicas, índices | Sharding-ready |
| Redis | In-memory, TTL | <1ms latencia | Cluster-ready |

## Evolución esperada

- **G2:** Definir ASR (requisitos arquitectónicamente significativos)
  - Patrón de comunicación (síncrono/async)
  - Estrategia de caché
  - Versionado de API
- **G3:** Decisiones arquitectónicas (ADR)
  - CQRS si es necesario
  - Event sourcing para auditoría
  - Estrategia de sharding
