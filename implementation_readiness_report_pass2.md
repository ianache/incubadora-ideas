# Stage 9, second pass: consolidated findings

Sources: implementation-readiness re-audit (verdict NOT READY: 1 Blocker, 11 Majors, 10 Nits), codebase-details re-audit (1 Blocker in CUJ 1, verified and fixed), style re-audit (3 Blockers, 13 Majors, 10 Nits). This is the last automatic pass the flow allows; remaining items need owner decisions or a new review.

## Fixed in this session
- CUJ 1 expects `current_status` `awaiting_human_review` (verified in `state.json`), not `IN_PROGRESS`. Fixture value marked as invented.
- Prueba 18 asserts the ten file names of the real run folder.
- D1: a file outside the allowlist is never read; state is `NOT_RECORDED` or `NOT_CHECKED` depending on whether a hash is recorded.
- Path base: allowlist entries use the project-root form `.iap_kbm/<path>`, the same as evidence paths. `safe_join` root is the `.iap_kbm/` directory.
- `model.py` lists six constants including `UNSAFE_PATH`.
- Data-flow label corrected to plain dicts.
- Diagnose exit codes: 0 all runs parsed; 1 run file, allowlist or hashes parse error; 2 missing `.iap_kbm/`, unknown `--run`, or argparse error.
- `--host` sentence corrected (no option exists).
- CSP and DNS rebinding wording calibrated.
- `static` pseudocode corrected to the CSS constant.
- Owner-decision and "contradiction 1" references removed.
- Duplicate CSS colour bullet removed; legacy retry sentence merged.

## Owner decisions needed
1. **Layout and colours (M11).** The design canvas is not in the repository (Q4 open). Options: (a) export the canvas into the repo and resolve Q4; (b) write the block order, fields and a colour value for each of the six hash states and gate outcomes into the design now. My recommendation: (b), so the implementer does not depend on the canvas.
2. **Status vocabulary for runs (M4).** Discovery and the reader give different labels for the same run. Proposed: one status per run, values `supported`, `unsupported-files`, `unsupported-keys`, `parse-error`, computed by `legacy_reader.py`; discovery returns only the file-name check. Confirm.
3. **Error kinds for the reader (M6).** Proposed: `JSONDecodeError` retried once; `UnicodeDecodeError` and `OSError` not retried; non-object top-level is a layout failure. Each becomes a record `{file, kind, line, column, message}`. Confirm.
4. **Display strings (M5).** Proposed: missing required key shows unsupported layout with the key named, no field values; failed file shows `not available`; null shows `not set`. Remove the unreachable `not in file`. Confirm.
5. **Method handling (M10).** `http.server` returns 501 for unknown methods. Proposed: override `send_error` so every non-GET method returns 405 with `Allow: GET`; add tests for HEAD, OPTIONS, TRACE and an unknown verb. Confirm.
6. **`viewer-hashes.json` loader (M3).** Proposed: a loader in `hashing.py` with the exact schema, malformed-file and malformed-value rules, a health-panel message, and a rollback entry. The example file is omitted (the real run has no hashes). Confirm, or ask for an example file.

## Mechanical (apply after the decisions above)
- `allowlist.py` entry: state the procedure (prefix check, then `safe_join` under `.iap_kbm/`, then compare resolved paths with `os.path.normcase`).
- `safe_join` return and raise behaviour for missing components; state that the prefix check is string-only (M1); platform branch for the reparse check (M1).
- Add `UNSAFE_PATH` value and export module (M2).
- Phase table: assign each file and test to exactly one phase; move test 18 to Phase B; add `__init__.py` and fixtures to Phase A (M7).
- Fixture tree: every file path, project-root folder for each fixture, exact bytes of the truncated file, expected line and column, and a MISSING fixture (M8).
- One signature per public function and class; name `UnsafePath` in `paths.py` and `sha256_file` in `hashing.py` (M9).
- Test 16: a test for `sha256_file`; name the retry mechanism for the reader test; skip rule for the Windows-only MATCH case (M12).
- Test IDs: define them or name tests by file (N8).
- `mklink /J` through `cmd /c` with an exact skip message (N7).
- Response bodies for 400, 404, 405; measurement points for the load-time field (N9).
- Risk row 4 and the latency scope (N2); the run-count scope for the 10-second target is still unset (M12d).
- Remove the duplicate `views.py` entries and the `canonical model` label (N1, N3, N4).
- Rollback: add `viewer-hashes.json` (N10).
- Routes: state that `safe_join` validates plugin and run segments only (N6).

## Status (update)
Decisions 1–6 applied. Mechanical items applied: phase table (each file in one phase), public interfaces section, fixture tree with exact broken-JSON content and a MISSING fixture, mklink through `cmd /c`, test-ID convention, error response bodies and log format, latency scope (current run) and test 18 timing assertion, risk row, manual checklist wording. No third automatic pass has run.

## Status (original)
The design was not ready for implementation before the decisions above. The next step is for you to answer decisions 1–6. After that I apply the mechanical items. A third automatic pass would be outside the flow's limit of one re-audit; if you want one, it needs your approval.
