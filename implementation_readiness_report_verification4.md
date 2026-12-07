# Stage 9 re-verification (fourth run): consolidated verdict

Target: `docs/designs/iap-kbm-run-viewer-design.md`, DetailedRange lines 326 to end.
Reviewers: implementation-readiness, codebase-details, style. No reviewer edited a file.

## Verdict: NOT READY

- Blockers: 0. The `__pycache__` blocker from the previous run is closed.
- Majors: 8 distinct items (listed below). They merge the readiness open items and new majors, the codebase major, and the two new style majors.
- Minors and nits: listed below.

## Previous open items: status

| Item | Status |
|---|---|
| Blocker: `__pycache__` / CPython 3.13 claim | CLOSED |
| "unsupported layout" label | CLOSED (no hit in range) |
| Test 21 split across phases | CLOSED (Phase A only) |
| "see Decisions recorded", "(M6)", decision N labels | CLOSED, except "(D3)" at line 509 (style, partial) |
| Discovery format versus status tokens | CLOSED |
| Parse-error at layout case 2 (JSON) | CLOSED |
| M4: HTTP code and blocks rendered per status | OPEN |
| `evidence` is `[]` when `fields` is `{}` | OPEN (line 422 still reads `fields["gates"]`) |
| Status precedence when several files fail | OPEN |
| `null` on a required key: type check or not | OPEN (raised by style too) |
| Encoding: `encoding="utf-8"` and BOM rule | OPEN |
| Read-failure state (hash read and `io` error) | OPEN |
| `problems` argument for `render_run` | OPEN |

## Major (distinct items)

1. **`null` rule.** Lines 522, 529-532, 564 and 722 say null is "shown as not set" and also require a type. Fix: one sentence, "null passes the type check and renders 'not set'" or "null fails the type check". Pick one.
2. **Encoding and `io` errors have no status.** Lines 517 and 539. Case 2 covers only JSON failures, but test 15 (lines 717-718) expects `parse-error`. Fix: add "`encoding` and `io` errors also give `parse-error`" to case 2, and set the encoding to `utf-8` with the BOM rule.
3. **Read-failure state.** Hash read (step 5, lines 597-598) has no failure state. Define one (for example `MISSING` or a health message) or map it to an existing state.
4. **`problems` argument.** `render_run` (lines 420-421) does not take the `problems` lists from `allowlist.py` and `viewer-hashes.json` (lines 401-402, 407-408). The health panel cannot show them. Add the argument.
5. **Run dict and health panel.** The panel (line 620) needs format, file size and load time; the run dict (lines 420-423) has no keys for them. `render_run` also needs `status` on each sidebar run (lines 424, 626). Add the keys, and state the handler inputs for `route.handler(...)` (line 450).
6. **Error kind for a missing or wrong-type key.** Lines 394-395 and 515-520 say "the page names the key" for `unsupported-keys`, but the error kinds are `json`, `encoding`, `io` and `layout` only. Add a kind (for example `missing-key` and `wrong-type`) with `file`, `line` and `column` values.
7. **Test 15 mechanism.** Line 720 needs a fixture "whose content changes between reads" with no stated method. Specify the mechanism (patched `json.load`, or a writer thread).
8. **Test 21 fixtures.** Lines 840-847 need a plugin with no `runs/` folder, a project root with no `.iap_kbm/`, and an unknown `--run`. File 19 (lines 793-822) defines none of them. Add fixtures, or state that the test builds them in `tempfile.TemporaryDirectory()` as test 16 does.

## Minor (consolidated)

- Line 591: the `.iap_kbm/` prefix test is case-sensitive; it conflicts with the `normcase` rule at 404-405. State it.
- Lines 483-489: `FileNotFoundError` in the lstat walk (MISSING, lines 372-373). `st_file_attributes` is Windows-only; say so, and state what non-Windows systems do.
- Lines 499-504: discovery does not say whether it skips folders that fail the name pattern (line 490), or junctions and reparse points. It does not say whether `file_names` counts subfolders.
- Lines 448-461: query strings (`?`) are not stated. Say 404 or strip.
- Lines 472-473: log timestamp format and status capture are not stated.
- Lines 433-437: port-in-use exit code and message are not stated.
- Line 457: "orchestrator list" against "plugin". Use one term.
- Line 529: `evidence_paths` and `sources_initial` element types are not checked. Require strings.
- Lines 698-702 (test 13): no skip rule for `os.name != "nt"`.
- Lines 829-836: diagnose exit codes do not cover encoding, io or malformed hash entries.
- Lines 422-423 and 553-561: `evidence` comes from `fields["gates"]`, but KPI counts distinct paths. State the flattening and dedupe rule.
- Line 605: `<kind>` is undefined here. Name the four kinds. Also state what happens when `viewer-hashes.json` has no `hashes` key.
- Line 570: "HashState" and "event data" are undefined. Say "`model.py` defines the six string constants `MATCH` to `UNSAFE_PATH`" and delete "and event".
- Line 738: "which has its own test" points to no listed test. Add a `sha256_file` case to test 16, or delete the claim.
- Lines 776-777 and 783-785: test checks the exact ten file names of the real run, but the test states invariants. Assert presence or drop the exact-set check.
- Lines 671-672: "Matches the look" cannot be verified (canvas not in repo, Q4 open). Calibrate: "uses the design's colour and font tokens; visual match not verified".
- Line 670: "so it works offline". Calibrate: "loads no font from the network".
- Lines 521-522: redundant wording. Say "All keys in the table are required in v1."
- Lines 855 and 856: `python -m iap_kbm_viewer` needs `__main__.py` (Phase B), so it cannot run at the Phase A checkpoint. Say "after Phase B", or move `__main__.py` to Phase A. The `compileall` line gives no phase order.

## Nit

- Line 335: over-long line. Rewrap.
- Line 356: "tests 13, 14, 15, 16, and test 21" has a stray comma. Use "tests 13-16 and 21".
- Line 475: "CSP" is undefined at first use in the range. Write "Content-Security-Policy (CSP)".
- Lines 848-849: the acceptance skip rule sits under test 21; it belongs under item 18.
- Lines 333-337: Q2 is still described as open. `state.json` records the access as authorized; say the third-party basis is undocumented.
- Line 509: "(D3)" label remains.

## Verified and matched (codebase-details)

- The run folder has the ten files listed in the design.
- `state.json` has all required keys; `current_gate` G2; `current_status` `awaiting_human_review` (fixture-invented at line 805, marked as such); `approved_gates` G0 and G1; `blocked_by` has one entry; dates 2026-12-04 and 2026-12-05.
- `gate-register.json`: six gates G0 to G6; G0 and G1 approved, G2 to G6 not; outcomes match the colour table.
- `execution-plan.json` keys and types match.
- No `.py` files, no `__pycache__`, no `viewer-*.json` at the project root.
- Phase assignment covers files 1 to 22 once each.
- Broken-JSON fixture gives line 4, column 1, as stated.

## Status

Not ready. Eight distinct majors remain, all of them specifications the implementer would otherwise decide. Items 1, 2, 4, 6 and 8 need a choice between options; items 3, 5 and 7 need a stated mechanism.
