# Intermediate Zoom-Out Report

**Target:** `docs/designs/iap-kbm-run-viewer-design.md` (full file; reviewer reports 603 lines)
**Scope:** Audit of the Stage 6 (comprehension) and Stage 7 (critic) additions as applied in the target. Checked against `zoom-out-standard.md` sections 0-4 and the Skeptical Architect audit vectors. Stage 5 zoom-out findings and items recorded as resolved in `goldfish_review_report.md` were not re-raised unless the target still shows the problem.
**Inputs read by reviewer:** `zoom_out_report.md`, `comprehension_report.md`, `critic_report.md`, `goldfish_review_report.md`, the target, the persona and the standard.

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-zoom-out` | completed (first attempt; no retry needed) |

## Prioritized Findings (Blockers -> Major -> Nits)

### 1. Hash-state ordering fix applied only to the Feature section - Severity: Blocker
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 193-201 (ordered table) vs Lines 456-459 (hashing.py); Lines 111-112 (CUJ 1); Lines 553-557 (acceptance test)
* **Discrepancy Description:** Line 193 says the first matching state in table order wins (MISSING, then NOT_RECORDED). Lines 456-459 say any path not on the allowlist returns NOT_CHECKED "without opening the file", that MISSING is checked afterwards, and that NOT_RECORDED applies only to allowlisted entries. The allowlist is empty (lines 341-342), so the detailed algorithm returns NOT_CHECKED for every evidence entry on the real run. CUJ 1 and the acceptance test both require NOT_RECORDED. The design contradicts itself, and the headline acceptance scenario cannot pass.
* **Rationale & Recommendation:** Make hashing.py follow the same four-step order as the table: stat for MISSING, recorded-hash check for NOT_RECORDED, allowlist check for NOT_CHECKED, then read-and-compare for MATCH/MISMATCH. Remove "without opening the file" and the allowlisted-only wording at lines 458-459. If Finding 2 is accepted, reduce the table to MISSING and NOT_RECORDED.

### 2. Hash-reader machinery is speculative in v1 and cannot run on real data - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 190-206 (state table and MISMATCH note); Lines 453-463 (hashing.py, 64 KiB chunked reader); Lines 534-540 (test_hashing.py); Lines 595-596 (Verification Plan)
* **Discrepancy Description:** The real run has no recorded hashes (reviewer confirmed by searching the run folder). MATCH and MISMATCH therefore cannot occur on the real run. Their only v1 coverage is synthetic fixtures with hashes computed at test time. The design's own Overview says v1 shows metadata only and never reads content, yet the Verification Plan requires security cases 13, 14, 16 and 17, which pull this path into the required test surface.
* **Rationale & Recommendation:** Implement MISSING and NOT_RECORDED for v1. Keep the other state names as reserved vocabulary and state that MATCH and MISMATCH are unreachable until a run records a hash. Delete the chunked reader, the MISMATCH test requirement and the fixture note at lines 203-206. If the owner wants the reader now, name the first real run expected to produce a recorded hash.

### 3. Allowlist has no v1 consumer, is coupled to open question Q2, and conflicts with safe_join - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 87-89 (Q1); Lines 214-224 (D1); Lines 338-342 (allowlist decision); Lines 443-451 (allowlist.py); Lines 446-449 vs Lines 395-397 (safe_join); Lines 325-327 and 507-512 (rollback and example file); Lines 521-525 (test 14)
* **Discrepancy Description:** The allowlist gates content display (not implemented in v1, see Finding 4) and hash reads (not performed in v1, see Finding 2). Its only remaining effect is to choose between NOT_CHECKED and reads that never happen. It must stay empty until Q2 is closed. Also, safe_join rejects parts containing a path separator (lines 395-397), but each allowlist entry is a multi-segment relative path resolved with safe_join (lines 446-449), so an entry such as `solution-ideation/runs/x/a.md` cannot pass as written.
* **Rationale & Recommendation:** Remove the allowlist from v1. Revisit it when a real hash or content requirement exists, and close Q2 for that scope only. If it is kept, fix the safe_join conflict and state the entry format so multi-segment paths are valid.

### 4. Content-display goal has no route, no file, and is rejected in Alternative B - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 55-56 (Goal); Lines 164-165 (Metadata by default); Line 276 (Alternative B cons); Lines 383-385 (route list); Lines 465-485 (views.py); Lines 63-66 (Non-Goals)
* **Discrepancy Description:** The Goal promises content display when the allowlist names a file and it is "not third-party". Alternative B says v1 "loses the content view". No file in the Target Files list renders content and no route serves it. The "not third-party" predicate was removed from the state rules by the Stage 7 fix but survives in the Goal.
* **Rationale & Recommendation:** Delete the content goal and the "Metadata by default" sentence for v1. Keep the Non-Goal on third-party content. Content display, if wanted later, is its own design with its own route, file and policy source.

### 5. Keyword banner reintroduces the classifier that Alternative A was rejected for - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 475-485 (keyword banner in views.py); Lines 265-268 (Alternative A cons); Lines 63-66 (Non-Goal); Lines 116-118 (CUJ 4)
* **Discrepancy Description:** Alternative A is rejected for needing "a third-party classifier that has no data source". The keyword banner is a classifier of that kind and is labelled "decided", while the design's own text says it can miss wording and can fire on benign entries. It also quotes the matching decisions key and value verbatim (lines 478-479), which can display third-party text despite the Non-Goal.
* **Rationale & Recommendation:** Drop the banner from v1. If a warning is wanted, show only the key name and a fixed reason string, with no value text, and label it a stopgap rather than a decision.

### 6. Diagnostic CLI is a second entry point added after being rejected as a product - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 297-300 (Alternative D status); Lines 568-580 (diagnose.py); Lines 570-571 ("Stage 1 of the brief"); Lines 586-590 (Verification Plan)
* **Discrepancy Description:** Alternative D is "not chosen for v1 as the product" (line 297), yet the same entry says it is "included in v1 as a companion tool" (lines 298-300). The reason given is that it is cheap and tests the reader, but tests 15-17 already cover the reader, allowlist and hashing, and the CLI reuses the same modules. It adds its own parser, exit-code contract (0/1/2) and output format. It cites "Stage 1 of the brief", which the document does not define.
* **Rationale & Recommendation:** Remove diagnose.py from v1 and keep Alternative D as rejected. If it stays, justify it against the unit tests in one sentence and remove the undefined reference.

### 7. Five dataclasses plus an enum for one supported layout - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 435-441 (model.py), including the rationale at lines 440-441; Lines 68-70 and 307-308 (STD-RUN-001 out of scope); Lines 235-239 (D3, single layout)
* **Discrepancy Description:** The model defines Run, Gate, EvidenceEntry, TimelineEvent, ParseError and HashState. The stated purpose is that "a later STD-RUN-001 reader can produce the same objects", but STD-RUN-001 is out of v1 scope and the reader supports one layout. This is an abstraction for a future format.
* **Rationale & Recommendation:** Use plain records or dicts in the legacy reader and views for v1. Extract a model when a second format is approved. The HashState constants can remain, since the state table needs them.

### 8. Acceptance test hashes every run file and hard-codes live run values - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 549-560 (acceptance test); Lines 556-557 (digest of every file); Lines 551-553 (IN_PROGRESS, gate G2, G0/G1 approval); Lines 63-67 (Non-Goals on hashing third-party material)
* **Discrepancy Description:** The test records a sha256 digest of every file under the run folder before and after rendering. The run folder can hold third-party material that the Non-Goals forbid hashing. It also asserts live status and gate values that change as soon as the owner advances the run, so the test will fail in normal use.
* **Rationale & Recommendation:** Snapshot with stat (path, size, mtime) instead of hashing; this still proves read-only behaviour. Assert invariants (for example, evidence shows NOT_RECORDED, gate ids exist) on the real run, and put exact-value assertions on the synthetic fixture (file 19).

### 9. Decisions rest on undefined external sources and stage numbers; Q5 is decided but still open - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 99-100 (Q5 and "the brief's recommendation"); Lines 68-70 (Non-Goal); Line 52 (stdlib-only goal); Lines 146 and 307-308 ("the brief"); Line 323 ("Stage 2 acceptance"); Lines 475 and 570-571 ("contradiction 1", "contradiction 2", "Stage 1 of the brief")
* **Discrepancy Description:** Q5 asks whether to drop YAML, but the Non-Goal and the stdlib-only goal already drop it. Several decisions cite "the brief", stage numbers, or "contradiction N", none of which are defined in the document. The objective is clear (section 0 passes), but the authority behind several scope decisions is not.
* **Rationale & Recommendation:** Mark Q5 as decided and keep only the Stage 4 parser choice open. Replace each brief or contradiction citation with the rationale written in place, and either define the stage list in one line or remove stage numbers.

### 10. Feature-level sections carry implementation weeds; two CSP strings - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 155-161 (path confinement); Lines 166-168 (read retry); Line 315 (CSP in Non-Functional) vs Line 380 (CSP in server headers); Lines 294-295 (3.10 floor)
* **Discrepancy Description:** The five-step confinement list includes per-component lstat, Windows reparse-point handling and percent-decoding rules. This re-implements what Path.resolve() and Path.is_relative_to() already provide on the 3.10 floor, which standard section 4 asks to reuse. The timed read retry (lines 166-168) hides a race, which standard section 3 disfavours. The CSP string differs between line 315 (no img-src) and line 380 (img-src 'none').
* **Rationale & Recommendation:** In the Feature section, state the confinement rule in one line (request path must resolve inside the root, no symlinks, no percent-decoding), name Path.resolve() and Path.is_relative_to() as the mechanism, and list only the extra rules. Drop the timed retry unless evidence shows the race occurs. Define one CSP string in the Detailed section and reference it from line 315.

### 11. Constants and token values in the Detailed section belong in code - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 379-382 (header list); Line 461 (64 KiB chunk); Lines 489-496 (colour and font tokens); Lines 383-385 (route list)
* **Discrepancy Description:** The Detailed section allows pseudocode, so this is minor. The header values, chunk size and colour and font tokens will change in code without a design change.
* **Rationale & Recommendation:** Keep headers as one line naming the policy goals. Move the chunk size and colour tokens to code or the stylesheet.

### 12. Two rows share order 4 in the hash table - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 197-201 (hash table); Line 193 (first match wins)
* **Discrepancy Description:** MATCH and MISMATCH are both order 4, so the "first match wins" rule cannot order them.
* **Rationale & Recommendation:** Number rows 1 to 5, or merge into one "MATCH or MISMATCH" row once Finding 2 is resolved.

### 13. One risk mitigation is not a control; risk table repeats other sections - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 74-83 (Risks & Mitigations)
* **Discrepancy Description:** The row "Re-reads slow the page as runs grow" gives as mitigation "Not bounded in v1. The owner must set a target", which is not a control. Other rows repeat content from the Technical Plan and Non-Functional sections.
* **Rationale & Recommendation:** Drop the row or state a real control (for example, no cache, reads on request only, target set in Stage 2). Link each row to its section.

### 14. Legacy contract does not define non-object JSON - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 169-173 (legacy contract)
* **Discrepancy Description:** The required-key check does not say what happens when the top-level JSON value is an array, or when the gates field is not a list. The check itself is a reasonable answer to the missing-version-field risk, so this is a clarity gap, not a scope problem.
* **Rationale & Recommendation:** Add one clause: a top-level value that is not an object, or a key of the wrong type, makes the run an unsupported layout.

### 15. Test name cited in one place but not in the test list - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Lines 203-206 (state-table note naming test_mismatch_synthetic) vs Lines 534-540 (test 16)
* **Discrepancy Description:** The state-table note names `test_hashing.test_mismatch_synthetic`, but test 16 does not. Two references to one test can drift apart.
* **Rationale & Recommendation:** Name the test once, in the test list. Remove it from the note or have the note point to test 16. (Moot if Finding 2 is accepted.)

## Totals

| Severity | Count |
| --- | --- |
| Blocker | 1 |
| Major | 9 |
| Nit | 5 |
| **Total** | **15** |

**Correction to reviewer totals:** The reviewer's hand-back stated Major 10 and Total 16. Counting its own findings gives 9 Majors (Findings 2-10) and 15 in total. The counts above use the corrected figures.

## Notes
* Reviewer checks recorded as resolved and not re-raised: Q1 vs D1 status conflict; "Decisions" intro; Alternative C trade-off; rollback list; src/ layout; ordered hash table present in the Feature section; risk section present; brainstorm link is relative and resolves.
* Reuse check: no Python source exists in the project, and the run folder contains no hash or digest strings, which supports Finding 2.
* Line numbers are as reported by the reviewer against the 603-line target. The target was not edited.
