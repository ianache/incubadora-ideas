# kb/ci-templates — plantilla central de promoción de MR para la KB

Contenido listo para crear el repositorio `kb/ci-templates` en GitLab CE 14.x.
Estado: pendiente de publicación y prueba en un proyecto de pruebas.

## Estructura

```
kb-promotion.gitlab-ci.yml   plantilla importada por los proyectos KB con include: project:
scripts/approval_gate.py     gate de aprobaciones por carpeta (lee ci/approvers.yml de la rama destino)
scripts/kb_checks.py         frontmatter OKF, ids únicos, referencias y secretos
scripts/validate_okf.py      validador del perfil STD-OKF-001 v0.4.0-stable (copia del plugin)
CHANGELOG.md                 historial de versiones
```

Los scripts se descargan en cada job desde este repositorio, en el tag indicado por `KB_TEMPLATES_REF`.

## Publicar la primera versión

1. Crear el proyecto `kb/ci-templates` (visibilidad interna) y subir este contenido a la rama `main`.
2. Settings > Repository > Protected tags: proteger `v*` (solo Maintainers crean tags).
3. Settings > Repository > Protected branches: `main` sin push directo.
4. Crear el tag `v1.0.0` sobre el commit publicado.
5. Verificar que el ref del include y `KB_TEMPLATES_REF` en cada consumidor son `v1.0.0`.

## Requisitos de la cuenta de servicio

Variable `GITLAB_API_TOKEN` (protegida y enmascarada) de la cuenta de servicio:

- Rol **Reporter** o superior en `kb/ci-templates` (lectura de scripts por API).
- Rol **Reporter** o superior en cada proyecto KB (lectura de `ci/approvers.yml`, MR y aprobaciones).
- Ámbito: `read_api` basta para `approval-gate`, `kb-validate` y `nightly-audit`.
- **Atención**: el job `tag-release` crea etiquetas por API y requiere ámbito `api`. Si se quiere un token de solo lectura, eliminar `tag-release` o usar una variable distinta con ámbito `api`.

## Cambiar la plantilla

Cambios por MR en este repositorio, aprobados según la política de `kb/admins`. Después: nuevo tag (`v1.1.0`, ...), CHANGELOG actualizado y `ref` + `KB_TEMPLATES_REF` actualizados en cada consumidor. Un tag ya publicado no se reescribe.
