# Stage 9 final verification: consolidated

Verdict: NOT READY. No Blocker in the readiness review. 6 Majors.

## Readiness review (implementation-readiness persona)
- M1 `send_error` rule: a blanket override turns 400 and 404 into 405. State: in `send_error`, if `self.command` is not GET and the code is 501, send 405 with `Allow: GET`; otherwise send the code the caller passed. Say where the Host 400 is raised and what a non-GET request with a bad Host returns.
- M2 Colours: badge colours have no values; MISMATCH has no background; sidebar, KPI cards and health panel have no colour values. Remove the dependency on the canvas, which is not in the repo (Q4).
- M3 Signatures: `render_index` and `render_plugin` are not signatures; the `run` dict and the `read_run` `fields`/`errors` keys are not listed; `discover` value types are not stated.
- M4 Unsupported and parse-error runs: the HTTP code, the blocks rendered and the exact text shown are not stated per status. Missing-key runs must say "no field values are shown".
- M5 Allowlist stored form: `load_allowlist` returns raw strings or resolved paths? The comparison rule decides MATCH versus NOT_CHECKED.
- M6 Test 16 files: MATCH and MISMATCH need `viewer-allowlist.json` and `viewer-hashes.json` at a project root. No fixture or temporary-directory setup defines them.

Minor (m1–m12) and nits (n1–n3): platform branch for `st_file_attributes`; retry mechanism for test 15; `sha256_file` test; skip rules (symlink and Windows MATCH case); load-time measurement point; port errors in `__main__`; test 21 split across two phases; README checklist missing from item 11; discovery must skip junctions; item types and fixture values; "Metadata by default" wording; repository-relative paths; "orchestrator list" vs "plugin"; stale "(decision N)" labels.

## Codebase review (egm-codebase-details)
- All names, types and CUJ 1 values match the real run (`current_status` `awaiting_human_review`, gate G2, G0 CONDITIONAL, ten file names).
- Fixed in this session: the "__pycache__" claim for the Python floor (the project has no Python files).
- Open: "(decision N)" labels; "four lines" wording (the fixture has three); the `parse-error` page behaviour; the 25 KB figure is not verified.

## Style review (egm-style, final)
Majors (8):
1. "unsupported layout" is a display label that no status defines. Use the status tokens: `unsupported-keys` for line 503, `unsupported-files` for line 498.
2. Reader status for a JSON parse failure with the page still rendering is not stated. It should be `parse-error`.
3. Discovery format `unsupported-files` and reader status `unsupported-files` share a token with different meanings. Map them or rename the discovery value.
4. "decision N" labels point to the wrong items (D1–D3) or to nothing. Remove the numbers and name the section.
5. "see Decisions recorded" does not cover the diagnostic. Point to Alternative D or record the decision.
6. Test 21 is split across two phases, which breaks the one-phase rule. Split the file.
7. UNSAFE_PATH row says "No stat", but `safe_join`'s lstat walk stats. Fix the row wording.
8. Hashing must strip the `.iap_kbm/` prefix before calling `safe_join`.

Nits (14): fixture line count ("four" vs three); letter-case MATCH test needs a `win32` skip and exact-match hash lookup; `st_file_attributes` platform branch; diagnose exit codes for malformed hash entries and encoding/io kinds; acceptance skip rule belongs to item 18; fixture paths under `tests/fixtures/`; valid-run fixture must name the gate for `hypotheses.json`; fixture approved-gate counts in state.json and gate-register.json should differ (KPI source test); brainstorm file still says "five" hash states (outside the target); undefined "Stage 4" and "the brief"; canvas-token dependency; example file path; rollback may delete owner data (move to backup instead); three wording calibrations (lines 267, 288, 435).

## Status
Not ready. The remaining Majors need several design decisions and several hundred words of specification. Recommended: a new session that starts from this file, the design document and `implementation_readiness_report_pass2.md`.
