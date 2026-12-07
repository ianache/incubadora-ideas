# Stage 9 verification (fifth run): consolidated verdict

Target: `docs/designs/iap-kbm-run-viewer-design.md`, DetailedRange = "## Detailed Implementation Plan" to the end.
Reviewers: implementation-readiness (NOT READY, 7 Majors), codebase-details (REVISE before build, 3 Majors), style (NOT CLEAN, 2 new Majors). No reviewer edited a file. No edits were made to the design in this round.

## Verdict: NOT READY

- Blockers: 0.
- Majors: 7 distinct items below (the reviewers overlap; duplicates merged).

## Majors

1. **Encoding and BOM.** `legacy_reader` says `json.load` but sets no encoding. On Windows the default codec is cp1252, which does not reject most invalid UTF-8, so the `encoding` case cannot be tested reliably. Fix: `open(path, encoding="utf-8")`, and state whether a BOM is an error (kind `json`) or stripped (`utf-8-sig`). (readiness, codebase, style)
2. **Precedence versus case 1.** The worst-status rule says `parse-error` beats `unsupported-files`, but case 1 says a missing file gives `unsupported-files` with no parse. A run with a missing file and broken JSON has two answers. Fix: state that case 1 runs first, and no parse runs when a file is missing. (readiness, codebase)
3. **Run dict and reader inputs.** The run dict and `read_run` have no keys for format, per-file size and mtime, or load time. The health panel needs them (decision G2). `file_names` is "copied from discovery", but `read_run(run_dir)` takes no discovery input. Fix: add `files` (list of `{name, size, mtime}`), `format` and `load_seconds`; state that the reader lists the directory itself. (readiness, codebase)
4. **Request sequence not stated.** Fix: list it in order: `load_allowlist`, `load_hashes`, `discover`, `read_run`, build the run dict, `hash_state` per evidence path, `render_run`. (readiness)
5. **Blocks, KPIs and HTTP code per status.** Not stated for `unsupported-files`, `unsupported-keys`, `parse-error`, and for a run with no gates. This is the open M4 item. Fix: a table of status by block, with the HTTP code and the KPI values. (readiness, style)
6. **`evidence` rule.** The rule says `[]` only when `fields` is `{}`. A parse-error in `gate-register.json` leaves `fields` without a `gates` key, so the rule gives a `KeyError`. Fix: "`[]` when `fields` has no `gates` key". (readiness)
7. **Test fixtures and cases missing.** (a) Test 15 needs fixtures for invalid UTF-8, a non-object top level and a null required key; file 19 defines none. Either add `encoding-run/`, `non-object-run/`, `null-key-run/` to file 19, or state that the test builds them in `TemporaryDirectory()`. (b) No test for the `UNREADABLE` state; add a case to test 16 that patches `open` to raise `PermissionError`. (c) The 0.2 s retry sleep is not specified for the test; patch `time.sleep`. (readiness, codebase, style)

## Minor (consolidated)

- Line 194: heading "Six hash states"; the table has seven. (all three)
- Lines 486 and 665: "orchestrator list" against "plugin list". Use one term, "plugin". Glossary line 139 matches.
- Line 541: "(D3)" label. Delete it.
- Line 611: "and event data". Delete it.
- Lines 644-648: `<kind>` undefined for the hash file; state the kinds (invalid JSON, top level not an object, `hashes` not an object) and what a missing `hashes` key means.
- Lines 781-783: "which has its own test" claims a test no listed case provides. Add a `sha256_file` case to test 16, or delete the clause.
- Lines 711-714: "Matches the look" and "so it works offline" are not verifiable. Use "uses the design's colour and font tokens; visual match not verified" and "loads no font from the network".
- Lines 557-558: redundant wording. Use "All keys in the table below are required in v1."
- Lines 899-900: the acceptance skip rule sits under test 21. Move it to item 18 (line 816 onward).
- Lines 379-380: stray comma. Use "tests 13-16 and 21".
- Line 359: over-long line. Rewrap.
- Lines 739-742 (test 13): no skip rule for non-Windows.
- Lines 565 and 568: element types of `evidence_paths`, `issues` and `sources_initial` are not checked. Require strings and lists.
- Lines 529-537: discovery does not say whether it skips folders that fail the name pattern, junctions or reparse points, or whether `file_names` counts subfolders.
- Lines 462-466: port-in-use exit code and message not stated.
- Line 489: query string (`?`) handling not stated. Say 404.
- Lines 501-502: log timestamp format and status capture not stated.
- Line 519: `st_file_attributes` is Windows-only. Say so, and state the non-Windows branch.
- Lines 846-847 (test 19): "every `.json` evidence file holds `{}`" conflicts with `execution-plan.json`, which must hold `objective` and `sources_initial` if it is cited as evidence. Exclude it from the rule.
- Lines 884-886: diagnose exit codes do not cover malformed hash entries, `encoding` or `io`.
- Test 21 omits the unknown `--run` exit-2 case, which file 19 requires. Add it.
- Lines 138-147 (glossary): STD-RUN-001 and `run_core` are not in the repository. Mark both as external and unverified; the claim that `run_core` "writes runs" is unverified (Q3).
- Line 701 region: `views.py` is listed as a separate Create item beside file 9. Mark it as a section of file 9.
- Lines 482-485: no `Content-Type` for HTML pages stated.
- Line 338 region: "about 25 KB" is unverified. Measure it or remove it.

## Nit

- Line 147: the allowlist glossary says "read" only; D1 says "read and hash". Not yet applied.

## Verified and matched

- Run folder: ten files, matching the list in the design.
- `state.json`: all required keys present with the right types; `current_gate` G2; `current_status` `awaiting_human_review`; `approved_gates` G0 and G1; `blocked_by` one entry; dates 2026-12-04 and 2026-12-05.
- `gate-register.json`: seven gates G0 to G6; approved G0 and G1 only; G0 to G2 CONDITIONAL, G3 to G6 PENDING; six distinct evidence paths, all present on disk, so every entry is `NOT_RECORDED`.
- `execution-plan.json`: `objective` string, `sources_initial` array.
- No `.py` files and no `__pycache__`.
- Phase assignment covers files 1 to 22 once each.

## Owner decisions applied after this report

- Major 1 (encoding): UTF-8 strict with `encoding="utf-8"`; a leading BOM is an error of kind `encoding`, line and column `null`, not retried.
- Major 2 (precedence): file names are checked first; if one is missing, no file is parsed and the status is `unsupported-files`. Otherwise the worst status wins (`parse-error`, then `unsupported-keys`, then `supported`).
- Major 5 (page content): `supported` and `parse-error` render the full page. `unsupported-files` and `unsupported-keys` return 200 with the top bar, sidebar and health panel only; the main area gives the reason in plain text.

Majors 3, 4, 6 and 7 and the Minor list remain open.

## Status

Not ready. The seven Majors are specifications: encoding, precedence, run-dict keys, request order, per-status page content, the `evidence` rule and test fixtures. Items 1, 2 and 5 need the owner's choice between options; items 3, 4, 6 and 7 are mechanical once the choices are made. The Minor list is mechanical.
