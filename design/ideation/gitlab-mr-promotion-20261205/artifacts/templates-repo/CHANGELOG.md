# Changelog

## v1.0.0 — pendiente de publicar y probar

- Pipeline de promoción `feat/*` → `develop` → `main` para KB OKF en GitLab CE 14.x.
- Jobs: `branch-policy`, `yaml-lint`, `kb-validate`, `approval-gate`, `kb-snapshot`, `tag-release` (manual), `nightly-audit`.
- Gate de aprobaciones por carpeta con `ci/approvers.yml` leído desde la rama destino (default deny).
- Carpetas KB: `business`, `requirements`, `architecture`, `testing`, `design`.
- Scripts descargados por API en el tag fijado (`KB_TEMPLATES_REF`).
