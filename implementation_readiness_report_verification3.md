# Stage 9 re-verification (third run): consolidated verdict

Target: `docs/designs/iap-kbm-run-viewer-design.md`, DetailedRange lines 326 to end.
Reviewers: implementation-readiness, codebase-details, style. No file was edited by a reviewer.

## Verdict: NOT READY

- Blockers: 1 (codebase-details and style both report it; readiness reports none).
- Majors: 7 from readiness (the reviewer's summary says "six" but lists seven), 6 from style.
- Minors and nits: listed below.

## Blocker

1. **False runtime claim.** Lines 338-340 say the project's `__pycache__` files are CPython 3.13. The project has no `.py` files and no `__pycache__` directory. Fix: delete the claim. Keep the 3.10 floor only as a chosen value, or record the interpreter actually checked on this machine with its date.

## Major

Readiness (M1 to M6 status: M1, M2, M3, M5, M6 CLOSED; M4 OPEN)
1. M4: lines 119, 540, 545 still say "unsupported layout". Replace with `unsupported-files` and `unsupported-keys`. Give per status the HTTP code for `/runs/<plugin>/<run>`, the blocks rendered, and that no field values are shown. Set `evidence` to `[]` when `fields` is `{}`, because `fields["gates"]` otherwise raises `KeyError`.
2. Lines 519-523 and 540-545: the precedence is undefined when several files fail (for example a `state.json` parse error plus a missing key in `gate-register.json`). State the order that picks the status.
3. Lines 523-524 and 531: `null` on a required key is both "shown as not set" and a type error. State whether `null` passes the type check.
4. Line 519 and the test at 719: no encoding is given. On Windows the default codec does not reject most invalid UTF-8. Specify `encoding="utf-8"` and the BOM rule.
5. Line 600, step (5): no state or health message for a read failure (a directory at the path, a permission error, a locked file). Define one or map it to an existing state.
6. Lines 415-427 and 607, 626: file-level problems from `allowlist.py` and `viewer-hashes.json` have no route to the page. `render_run` and the run dict cannot carry them. Add a `problems` argument.
7. Lines 352-361 and 842-853: test file 21 is in Phase A and Phase B. Split it into two files, one per phase.

Style
8. Line 340: the `__pycache__` claim (same as the Blocker).
9. Lines 465, 505, 517, 568, 601, 624, 638: "(decision N)" labels point to the wrong items or to nothing. Replace each with the D-label it means, or state the rule inline.
10. Line 746: "(M6)" is a review label, not a design term. Delete it.
11. Line 829: "see Decisions recorded" does not cover diagnose. Point to Alternative D or add an entry.
12. Lines 540, 545, 716: "unsupported layout" (same as readiness item 1).
13. Test 21 split across phases (same as readiness item 7).

## Minor (consolidated)

- Lines 482-491: `FileNotFoundError` in the `lstat` walk is not handled. `st_file_attributes` does not exist off Windows; branch on `os.name`.
- Line 491: the name regex covers plugin and run names only. Say whether discovery skips non-matching folders.
- Lines 498-500: discovery skips symlinks but not junctions or reparse points. Add them. Say whether `file_names` counts subfolders; list top-level regular files.
- Lines 448-461: query-string handling (`?`) is not stated. Say 404 or strip.
- Line 698-702 (test 13): no skip rule when `os.name` is not `nt`. Add one.
- Lines 473-474: log timestamp format and how the status code is captured are not stated.
- Lines 436-438: `__main__` exit code and message for a port in use are not stated.
- Line 593: the prefix test's case sensitivity conflicts with the `normcase` rule at 404-405. State that the prefix test is case-sensitive.
- Line 531: `evidence_paths` and `sources_initial` element types are not checked. A non-string breaks `startswith`. Require strings.
- Lines 831-838: diagnose exit codes do not cover malformed hash entries or `encoding` and `io` error kinds.
- Lines 320-322: rollback deletes owner-maintained files. Move them to a backup folder instead.
- Lines 600 and 603-611: the timing of the `load_allowlist` and `load_hashes` calls is not stated (per request is the intent).
- Line 458: "orchestrator list" versus "plugin". Use one term.
- Line 335-337 (style nit): Q2 is still described as open. `state.json` records `meet_content_access` as authorized. Say that access is authorized and the third-party basis is undocumented.
- Line 435 and 439 region: layout sizes are not given (readiness minor).

## Nit

- Line 314: the 25 KB figure is unverified. Measure it or remove it.
- Line 853: the acceptance skip rule belongs under item 18.
- Lines 862-865: items 9 and 10 both say "Create" for `views.py`. Mark item 10 as a section.
- Line 674: "Matches the look without a network request" is vague. Name the values that match.
- Brainstorm file `docs/designs/iap-kbm-run-viewer.md` still says "five" hash states (outside this range).
- Undefined "Stage 4" and "the brief" (outside this range, lines 97 and 300).

## Verified and matched

- The run folder `.iap_kbm/solution-ideation/runs/okf-personal-km-20261204/` exists with the ten file names listed in the design.
- The required-key table matches the real files: types and presence are correct, so the real run is `supported`.
- `current_gate` G2, `current_status` `awaiting_human_review`, dates 2026-12-04 and 2026-12-05.
- Gate outcomes: G0 to G2 CONDITIONAL, G3 to G6 PENDING. Approved: G0 and G1.
- Counts: 2 approved gates, 7 gates total, 6 distinct evidence paths, 1 blocked item.
- No Python files exist; "Modified Files: None" is consistent.

## Not verified

- The local Python runtime version (no runtime check was run).
- The `decisions` and `completed_steps` keys in `state.json`, which the viewer does not read.
- The reviewer count for readiness (six or seven) is not settled: the list above has seven items, which is what is used here.

## Status

Not ready. The blocker is a false factual claim and is the first fix. The readiness majors need specified behaviour (status precedence, encoding, read-failure state, problems argument, test-21 split) before implementation.
