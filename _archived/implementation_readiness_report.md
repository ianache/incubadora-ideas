# Stage 9 consolidated findings: iap-kbm-run-viewer-design.md

Sources: implementation-readiness reviewer (verdict: not ready; 4 Blockers, 14 Majors, 6 Nits), codebase-details reviewer (20 findings, overlapping), style reviewer (7 Blockers, 17 Majors, 15 Nits). Duplicates are merged below. Values in the run files were not read; key names only.

## Applied in this pass
- `status` -> `current_status` in the state.json mapping and in Goals (real key name verified).
- Gate fields in Goals use real keys: `gate`, `name`, `outcome`, `approved`, `issues`.
- Timeline goal limited to `created_at` and `updated_at` in `state.json` (matches the mapping).
- CUJ 1: G0 outcome is `CONDITIONAL` (`gates[0].outcome`, verified); evidence shows `NOT_RECORDED` or `MISSING`, never MATCH/MISMATCH.
- `--host` note added (open decision below).
- Earlier pass: path-confinement text, legacy contract text, Windows reparse wording, CSP wording, views rationale.

## Owner decisions required (cannot be resolved from the text)

Status after owner reply: 3, 4, 5, 7, 8, 9 applied as proposed. 10: 10 seconds per page, for the current run (applied). 1, 2, 6: the owner accepted the proposals made in the reply. Applied: 1 `viewer-hashes.json` at the project root, six states with `UNSAFE_PATH`; 2 evidence paths relative to the project root; 6 CSS as a constant in `views.py`, served at `/style.css`. Also applied: `paths.py` order (backslash and NUL rejected; `lstat` before `resolve()`).

Pending items applied: test cases for paths (reparse points, `%`, `\`, NUL), legacy reader, hashing (patch target, `UNSAFE_PATH`, malformed hash), server (Host variants, raw request lines, routes, 405 `Allow`), discovery, diagnose exit codes and escaping (new file 21); fixture list (file 19); `__init__.py` files (file 22).
1. **Recorded hashes (readiness #4, style B-hash, codebase #6).** No hash key exists in the real run. Options: (a) v1 reads no hash key; every entry is NOT_RECORDED or MISSING, and MATCH/MISMATCH leave v1; (b) a named viewer file holds recorded hashes (name and JSON shape to be given); (c) a field inside `viewer-allowlist.json` (changes its shape).
2. **Evidence base directory (readiness #3).** Relative to project root, `.iap_kbm/`, or the run folder? Also: a path that fails safe_join needs a state (new `UNSAFE_PATH` or MISSING with a note).
3. **Unsupported-layout decision table (readiness #8).** Proposed: (1) required file name absent -> unsupported, names only; (2) all names present, one file fails JSON parse -> page renders, failed file's fields show "not available", health-panel error; (3) parse succeeds but a required key or type is wrong -> unsupported, key shown. Confirm or change.
4. **Required keys and types per file (readiness #2, codebase #3).** The table can be written from the real key names. Proposed: all listed keys required in v1; no optional fields; a `null` value shows as "not set". Confirm.
5. **Approved-gates source (readiness #7, codebase #5).** Proposed: `gate-register.json gates[].approved` is the only source; `approved_gates` in `state.json` is shown as raw text. Confirm.
6. **Static route root (readiness #12, codebase #7).** Options: (a) embed the CSS in `views.py` and drop the static route; (b) serve one fixed file from the package `static/` folder through a named function, outside safe_join. Confirm.
7. **HTTP status for rejected paths (readiness #10, codebase #9).** Proposed: 404 for any path that fails the confinement checks; 400 only for a bad Host header; `%` and `\` also 404. Confirm.
8. **Phases (readiness #22).** Proposed: Phase A paths, allowlist, discovery, legacy_reader, hashing, model, diagnose and tests 13-16, 18; checkpoint = diagnose exits 0 on the real run. Phase B views, server, `__main__`, style.css, tests 17. Phase C README and example allowlist. Confirm.
9. **Retry wait (readiness/codebase).** Proposed: one retry after 0.2 s on JSON parse error only. Confirm, or add OSError and UnicodeDecodeError.
10. **Performance target (stage 7 finding 9).** Still needs owner data: maximum page-load time and maximum run count.

## Open, mechanical (to apply after the decisions above)
- Static route root and safe_join signature (exception class `UnsafePath`), query-string handling (strip at `?`).
- Backslash and NUL rejection in `paths.py` (style B4), with test cases in `tests/test_paths.py`.
- Reorder confinement: lstat walk before `resolve()` (style B3, readiness #11).
- `views.py`: no `style=` and no `<style>` in output; escaping test (readiness #13, #14).
- Missing test coverage: discovery, diagnose exit codes, server routes, Host missing/IPv6, reparse points, unsupported layout, escaping (codebase #11, readiness #17).
- Fixture file list with contents (readiness #18).
- Add `iap_kbm_viewer/__init__.py` and `tests/__init__.py` to Target Files (readiness #19).
- Mapping of unmapped keys as "shown" or "not shown" (readiness #26).
- Stage terms: define Stage 1/2/4 or replace with a phase table (style M9).
- Alternatives status vocabulary (style M10).
- Test 16 rationale: hashlib in test is not the viewer's code path (style M13).
- Gate-evidence-G1/G2 and other run files: named in the health list, never parsed (codebase #4).
- Evidence path comparison rule with `normcase` (readiness #15).

## Nits
Recorded in the reviewer reports; not listed here.
