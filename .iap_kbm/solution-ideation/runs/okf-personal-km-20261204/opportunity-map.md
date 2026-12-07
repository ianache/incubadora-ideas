# Mapa de oportunidades — okf-personal-km-20261204 (G1)

Estado: **CONDITIONAL**, pendiente de revisión humana. Documento operativo de exploración, **no es propuesta SOL**, por lo que no va a `design/ideation/`. Se usará como evidencia de G1 y se referenciará desde el SOL final.

## Alcance de esta exploración

- No se leyó el contenido de ningún correo ni de ninguna transcripción.
- Solo se inventariaron metadatos y se consultó documentación pública de OKF v0.3.

## Fuentes consultadas

| ID | Fuente | Resultado | Procedencia |
|---|---|---|---|
| S1 | Gmail, búsqueda `newer_than:90d` | Sin datos: el conector pide volver a autenticarse (`/mcp`). | Llamada a Gmail, fallida |
| S2 | Google Drive, búsqueda por nombre (`Meet`, `Notes`, `transcript`) | Metadatos de transcripciones `.vtt` de Meet (`GMT2024…_Recording.transcript.vtt`), primera página de resultados. Contenido no leído. | Llamada a Drive |
| S3 | WebSearch, "Google OKF v0.3 index.md okf_version" | Resúmenes de prensa y de la documentación de v0.3 (ver enlaces abajo). SPEC v0.3 no leído directamente. | Búsqueda pública |
| S4 | Repositorio local `ea-bundles/README.md` | Convenciones del esqueleto y marcadores pendientes de verificar. | Archivo local |

Enlaces de S3:
- [Anuncio de Google: Introducing OKF v0.3](https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3)
- [IT Brief: Google updates Open Knowledge Format with v0.3 rules](https://itbrief.com.au/story/google-updates-open-knowledge-format-with-v0-3-rules)
- [Taskade: Open Knowledge Format explained (2026)](https://www.taskade.com/blog/open-knowledge-format-explained.md)
- [SPEC.md de v0.3 en el repositorio de GoogleCloudPlatform (raw)](https://raw.githubusercontent.com/GoogleCloudPlatform/open-knowledge-format/main/SPEC.md), el repositorio ya se movió a una organización propia (ver S-04)

## Inventario de señales

| ID | Señal | Tipo | Confianza | Nota |
|---|---|---|---|---|
| S-01 | Existen al menos 8 transcripciones de Meet en Drive, fechadas entre 2024-02-07 y 2024-05-05, de 15 KB a 77 KB. | Hecho (metadatos) | Alta | Indica volumen de reuniones registradas. No demuestra valor ni calidad del contenido. Hay más páginas sin revisar. |
| S-02 | Las transcripciones `.vtt` de Meet son la fuente más estructurada disponible hoy. | Observación | Media | Comparación con correo impedida por S1. |
| S-03 | En v0.3, el `index.md` raíz puede llevar frontmatter propio (`okf_version`, `title`, `description`, `licence`); en v0.2 solo podía declarar la versión. | Documentación pública | Media | Fuentes secundarias; falta el SPEC v0.3 literal. |
| S-04 | v0.3 añade el esquema de productor `team:` y solo las identidades `human:` pueden obtener grado de revisión humana. | Documentación pública | Media | Relevante para el gobierno de revisión humana. Viene de un resumen en coreano. |
| S-05 | La especificación se movió a una organización GitHub propia. | Documentación pública | Media | Hay que apuntar al repositorio canónico, no al de Google Cloud. |

## Oportunidades (sin priorizar)

| ID | Oportunidad | Evidencia | Falta para validarla |
|---|---|---|---|
| O1 | Convertir transcripciones de Meet en decisiones, acuerdos y acciones por grupo de interés. | S-01, S-02 | Leer muestra de contenido (requiere autorización, ver preguntas). |
| O2 | Usar el `index.md` raíz con frontmatter v0.3 como catálogo del espacio personal. | S-03, S-05 | Verificar el SPEC v0.3 en el repositorio canónico. |
| O3 | Exigir revisión humana antes de publicar conceptos y registrar identidades `human:`. | S-04 | Confirmar que el esquema `human:` aplica a este espacio personal. |
| O4 | Incorporar correo sincronizado como fuente secundaria. | Ninguna (S1 fallida) | Reautenticar Gmail. |

## Capacidades existentes

- Esqueleto `ea-bundles/` con cinco bundles, `_templates/` y convenciones `x-comsatel-*`. Sin validador oficial de v0.3 (según su README).
- Acceso a Drive desde el conector, con metadatos legibles.

## Restricciones

- Las transcripciones contienen voces y datos de terceros (grupos de interés). Se aplica minimización y no se almacena contenido en bruto en el repositorio.
- Gmail no disponible hasta reautenticar.
- No está decidido si el espacio personal vive en `ea-bundles-skeleton` (con convenciones EA y `x-comsatel-*`) o en un repositorio separado.

## Incertidumbres y preguntas abiertas

1. ¿Reautenticas Gmail para incluir correo en G1?
2. ¿Autorizas leer el contenido de las transcripciones de Meet en G2, y de qué reuniones y grupos de interés?
3. ¿El espacio personal vive dentro de `ea-bundles-skeleton` o en un repositorio aparte?
4. Verificar el SPEC v0.3 canónico y los valores válidos de `okf_version` y `licence`.

## Gaps declarados

- Sin contenido leído de ninguna fuente.
- Hipótesis H1–H4 sin cambios: ninguna tiene evidencia nueva.
- Mapa limitado a metadatos de Drive y documentación pública.
