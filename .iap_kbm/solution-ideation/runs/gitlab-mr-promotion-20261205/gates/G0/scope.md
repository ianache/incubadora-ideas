# G0 — Iniciativa y alcance (borrador, pendiente de revisión humana)

Run: gitlab-mr-promotion-20261205 · Escenario: evolution · Skill orquestador: solution-ideation-orchestrator

## Objetivo
Explorar y comparar alternativas para gestionar la promoción de Merge Requests `feat/*` → `develop` → `main` sobre GitLab (v14.x), usando pipelines y jobs para asegurar consistencia y calidad de la KB gestionada (OKF).

## Contexto y punto de partida
- No existe `.gitlab-ci.yml` ni configuración de GitLab en `ea-bundles-skeleton` (verificado con listado de raíz).
- La KB sigue STD-OKF-001 v0.4.0-stable como perfil objetivo; `scripts/validate_okf.py` existe en el plugin y debe ejecutarse y registrarse.
- Existe otro run no relacionado (`okf-personal-km-20261204`, bloqueado en G2). Este run NO lo reutiliza ni modifica.

## Supuestos (no verificados)
- Instancia GitLab self-hosted v14.x; edición CE/EE desconocida. Funcionalidades como merge trains, approval rules avanzadas o protección de ramas dependen de la edición.
- Los jobs de validación (lint OKF, referencias, IDs) pueden ejecutarse en runners disponibles; no se conoce su configuración.

## Límites
- Solo diseño y evaluación de alternativas. No se modifica GitLab, no se crean ramas, no se abren ni fusionan MR, no se publica nada.
- No se accede a datos de terceros ni a contenido de la KB sin autorización explícita.
- Cualquier cambio en la configuración de CI real queda fuera de este run y requiere una iniciativa separada.

## Autorización solicitada
1. Lectura de la definición actual de la KB y de los scripts de validación del repo.
2. Acceso de solo lectura a la instancia GitLab (versión, edición, configuración de ramas protegidas y runners) SOLO si el usuario lo proporciona; de lo contrario se trabaja con supuestos marcados.

## Preguntas abiertas para el humano
1. ¿La instancia GitLab es self-hosted? ¿Qué edición (CE/EE) y versión exacta (14.x.y)?
2. ¿Qué jobs de calidad existen hoy (validación OKF, enlaces, IDs) y en qué runners corren?
3. ¿Quién aprueba una promoción a `develop` y a `main` (roles, número de aprobaciones)?
4. ¿Se permite proponer cambios en la KB real o solo documentar el diseño?

## Respuestas humanas (registradas; aprobación formal de G0 solicitada por el humano en la sesión)
1. GitLab self-hosted, Community Edition (CE), versión 14.x. Implica: no hay CODEOWNERS con aprobación obligatoria ni approval rules multinivel (funciones EE); la aprobación por carpeta debe hacerse con un job de CI que consulte la API.
2. No hay jobs de calidad existentes. Se diseñan todos y el `.gitlab-ci.yml` completo.
3. Aprobadores por carpeta: archivo de control con usuarios o grupos por carpeta y número de aprobaciones requerido, procesado por los jobs.
4. Alcance: documentar el diseño. No se modifica la KB real ni la configuración de GitLab.
5. (2026-12-05) La plantilla de pipeline final vivirá en un repositorio de plantillas y se importará desde `.gitlab-ci.yml` con `include: project:` fijado a una versión. Esto protege la lógica de gobierno frente a cambios manuales no controlados en cada proyecto.
6. Aprobación de G0 solicitada explícitamente por el humano en la sesión, con el alcance anterior.
