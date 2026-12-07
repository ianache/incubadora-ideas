# Graph Report - ea-bundles-skeleton  (2026-12-05)

## Corpus Check
- Corpus is ~33,685 words - fits in a single context window. You may not need a graph.

## Summary
- 66 nodes · 99 edges · 10 communities (9 shown, 1 thin omitted)
- Extraction: 73% EXTRACTED · 27% INFERRED · 0% AMBIGUOUS · INFERRED: 27 edges (avg confidence: 0.84)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Read-only and content rules
- Acceptance tests and CUJs
- Module plan and decisions
- HTTP server and headers
- Run data and sample content
- Concept and alternatives
- Constraints and upstream source
- Roadmap and test set
- Localhost and path confinement
- Run format scope

## God Nodes (most connected - your core abstractions)
1. `IAP KBM run viewer design document` - 14 edges
2. `IAP KBM run viewer concept brief` - 10 edges
3. `okf-personal-km-20261204 run` - 7 edges
4. `server.py HTTP layer` - 7 edges
5. `Third-party content policy` - 6 edges
6. `Localhost server security` - 6 edges
7. `IAP KBM run viewer brief (designs copy)` - 6 edges
8. `hashing.py` - 6 edges
9. `legacy_reader.py` - 5 edges
10. `diagnose.py CLI diagnostic` - 5 edges

## Surprising Connections (you probably didn't know these)
- `Standard library only constraint` --semantically_similar_to--> `Standard library only constraint`  [INFERRED] [semantically similar]
  docs/designs/iap-kbm-run-viewer.md → concepts_brief.md
- `Third-party content policy` --semantically_similar_to--> `Third-party content policy`  [INFERRED] [semantically similar]
  docs/designs/iap-kbm-run-viewer.md → concepts_brief.md
- `IAP KBM run viewer design document` --references--> `IAP KBM run viewer brief (designs copy)`  [EXTRACTED]
  docs/designs/iap-kbm-run-viewer-design.md → docs/designs/iap-kbm-run-viewer.md

## Hyperedges (group relationships)
- **Localhost security controls (bind, Host check, GET only, CSP, confinement)** — docs_designs_iap_kbm_run_viewer_design_server_py, docs_designs_iap_kbm_run_viewer_design_csp_header, docs_designs_iap_kbm_run_viewer_design_paths_py, docs_designs_iap_kbm_run_viewer_design_server_security_tests [INFERRED 0.75]
- **Hash state pipeline (states, hashing, hashes file, allowlist, tests)** — docs_designs_iap_kbm_run_viewer_design_six_hash_states, docs_designs_iap_kbm_run_viewer_design_hashing_py, docs_designs_iap_kbm_run_viewer_design_viewer_hashes_json, docs_designs_iap_kbm_run_viewer_design_allowlist_py, docs_designs_iap_kbm_run_viewer_design_hashing_tests [INFERRED 0.75]

## Communities (10 total, 1 thin omitted)

### Community 0 - "Read-only and content rules"
Cohesion: 0.20
Nodes (4): Content read access log, Meet transcripts, next_action rendered as plain text, viewer-allowlist.json

### Community 1 - "Acceptance tests and CUJs"
Cohesion: 0.27
Nodes (9): tests/test_acceptance_real_run.py, Alternative E hand-written YAML parser, CUJ 3 broken JSON in a run, CUJ 1 check where a run stands, CUJ 2 run with another layout, IAP KBM run viewer design document, Page latency target (10 seconds), legacy_reader.py (+1 more)

### Community 2 - "Module plan and decisions"
Cohesion: 0.31
Nodes (8): allowlist.py, Build phases A to C, diagnose.py CLI diagnostic, discovery.py plugin and run finder, hashing.py, tests/test_hashing.py, Six hash states, viewer-hashes.json

### Community 3 - "HTTP server and headers"
Cohesion: 0.32
Nodes (7): Content-Security-Policy header, CUJ 4 write attempt returns 405, __main__.py entry point, paths.py path confinement module, server.py HTTP layer, tests/test_server_security.py, views.py HTML rendering and CSS

### Community 4 - "Run data and sample content"
Cohesion: 0.33
Nodes (7): Claude Design canvas, Design sample data demo-1, EGM reviewer panel, Gate outcome values (CONDITIONAL, PENDING), Legacy JSON run format, okf-personal-km-20261204 run, Source disagreements in real run

### Community 5 - "Concept and alternatives"
Cohesion: 0.50
Nodes (5): CLI validator alternative, IAP KBM run viewer concept brief, run_core, Five-state sha256 status, Static HTML export alternative

### Community 6 - "Constraints and upstream source"
Cohesion: 0.60
Nodes (4): IAP KBM run viewer brief (designs copy), Localhost server security, Standard library only constraint, Upstream STD-RUN-001 spec source

### Community 7 - "Roadmap and test set"
Cohesion: 0.50
Nodes (3): Acceptance test set, Staged roadmap (Stages 0-4), Standard library only constraint

### Community 8 - "Localhost and path confinement"
Cohesion: 0.67
Nodes (3): Host header check against DNS rebinding, Localhost server security, Evidence path confinement

## Knowledge Gaps
- **10 isolated node(s):** `Host header check against DNS rebinding`, `Evidence path confinement`, `run_core`, `Claude Design canvas`, `viewer-allowlist.json` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 11 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `IAP KBM run viewer design document` connect `Acceptance tests and CUJs` to `Module plan and decisions`, `HTTP server and headers`, `Constraints and upstream source`?**
  _High betweenness centrality (0.593) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `server.py HTTP layer` (e.g. with `D2 server-rendered HTML decision` and `paths.py path confinement module`) actually correct?**
  _`server.py HTTP layer` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Host header check against DNS rebinding`, `Evidence path confinement`, `run_core` to the rest of the system?**
  _10 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `IAP KBM run viewer brief (designs copy)` connect `Constraints and upstream source` to `Read-only and content rules`, `Acceptance tests and CUJs`?**
  _High betweenness centrality (0.534) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Third-party content policy` (e.g. with `Meet transcripts` and `Five-state sha256 status`) actually correct?**
  _`Third-party content policy` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Third-party content policy` connect `Read-only and content rules` to `Concept and alternatives`?**
  _High betweenness centrality (0.356) - this node is a cross-community bridge._