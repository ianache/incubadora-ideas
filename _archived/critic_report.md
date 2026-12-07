# Goldfish Review Report (Stage 7, Round 1)

**Target:** `docs/designs/iap-kbm-run-viewer-design.md` (lines 1-281 only; lines 282-553 out of scope)

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-design` | completed (16 raw findings) |
| `egm-structural` | completed (7 raw findings) |
| `egm-style` | completed (17 raw findings) |

No reviewer failed, so no retry was needed. No reviewer is recorded as "not run".

## Prioritized Findings (Blockers -> Major -> Nits)

Duplicate findings across reviewers are merged. The merged-from ids are listed in each entry.

### Blockers

### design-1-1 - Required acceptance state cannot be determined from the rules - Severity: Blocker
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 99-101 (CUJ 1), 174-175 (state table), 183-185 (D1), 75-77 (Q1)
* **Discrepancy Description:** CUJ 1 requires every evidence entry to show `NOT_RECORDED`. D1 and the default-deny rule say a file not on the allowlist is not read and shows `NOT_CHECKED`. Q1 says the allowlist stays empty until Q2 is resolved, so no file is allowlisted. Under the stated rules the real run should show `NOT_CHECKED`, not `NOT_RECORDED`. The document also never defines precedence between these two states.
* **Rationale & Recommendation:** The headline acceptance scenario cannot be tested deterministically because the document contradicts its own state rules. Define the precedence and align CUJ 1 with it.

### Major

### structural-1-2 (merged: design-1-2, style-1-2) - Allowlist format and location status conflict - Severity: Major
* **Reviewer Lens:** `egm-structural`, `egm-design`, `egm-style` (three reviewers agree)
* **Affected Scope:** Lines 75-77 (Q1) vs 183-186 (D1)
* **Discrepancy Description:** Q1 says "Format and location are decided: JSON at the project root." D1 says "The file format and location are still open (Q1)."
* **Rationale & Recommendation:** The owner cannot tell whether the allowlist format is settled, and it is the basis of the security policy. Align the two statements.

### structural-1-3 (merged: style-1-1) - Decisions intro contradicts "Decided" labels - Severity: Major
* **Reviewer Lens:** `egm-structural`, `egm-style`
* **Affected Scope:** Lines 178-181 vs 183, 187, 191
* **Discrepancy Description:** The intro says "Each decision below has more than one defensible answer. The draft does not pick one." D1, D2 and D3 are each labelled "Decided".
* **Rationale & Recommendation:** The section's contract (open, awaiting owner) contradicts its labels. Reword the intro or relabel the items.

### structural-1-1 - No Risks & Mitigations section - Severity: Major
* **Reviewer Lens:** `egm-structural` (partly corroborated by `egm-design` in its standard-compliance note)
* **Affected Scope:** Lines 1-281; risk content is scattered across 73-88, 118-123, 264-279
* **Discrepancy Description:** The feature-spec standard requires Risks & Mitigations, and no heading exists in scope. The performance bullet states "no cache" and "no latency target" with no scalability limit or mitigation.
* **Rationale & Recommendation:** A reader cannot find failure modes, security implications, or scalability limits under a dedicated heading. Add an H2 that consolidates these.

### structural-1-4 (merged: style-1-17) - Cross-reference to brainstorm source is unverified - Severity: Major
* **Reviewer Lens:** `egm-structural`, `egm-style`
* **Affected Scope:** Lines 208-209 (and 250)
* **Discrepancy Description:** The reference `docs/designs/iap-kbm-run-viewer.md` ("Alternatives Weighed") is a plain code span that names a file different from the target. Neither reviewer could open it (scope limited to the target and standard), so existence was not verified.
* **Rationale & Recommendation:** Confirm the path and section, then make it a valid relative link or state that it is an external source.

### style-1-3 (merged: structural-1-7) - Rejected and chosen alternatives carry conflicting status labels - Severity: Major
* **Reviewer Lens:** `egm-style`, `egm-structural`
* **Affected Scope:** Lines 209-210 vs 220, 229, 238, 249, 259
* **Discrepancy Description:** The section says "None was rejected by a maintainer." Alternatives A, C, D and E use a "Reason for Rejection" heading. Alternative B says "Not rejected. This is the chosen design for v1." Alternative D says it is "included in v1" under a rejection heading.
* **Rationale & Recommendation:** The reader cannot tell whether an option was rejected. Use one status field for all five entries (for example "Status: not chosen for v1" with the reason, or "Status: chosen").

### design-1-3 (merged: style-1-5) - Hash states overlap with no precedence - Severity: Major
* **Reviewer Lens:** `egm-design`, `egm-style`
* **Affected Scope:** Lines 167-176 (table), line 168 ("exactly one")
* **Discrepancy Description:** NOT_RECORDED and MISSING both match "any file". NOT_CHECKED matches "third-party or not allowlisted". A non-allowlisted missing file, or a third-party file with no recorded hash, matches more than one row, so "exactly one state" cannot be verified.
* **Rationale & Recommendation:** Add an ordered precedence or make the conditions mutually exclusive.

### design-1-4 - Core decisions D1-D3 have no evaluated alternatives - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 178-195 (D1-D3) vs 206-261 (Alternatives)
* **Discrepancy Description:** Alternatives A-E cover whole-product options only. No rejected option or trade-off is given for the allowlist policy source (D1), rendering model (D2), or format scope (D3).
* **Rationale & Recommendation:** The standard's Alternatives Rule requires evaluated options with concrete trade-offs for each design choice. Add them.

### design-1-5 - No scalability ceiling for per-request re-read and hashing - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 273-275 (Performance), 55-56 (Goals), 165-176 (hash states)
* **Discrepancy Description:** Each request re-reads and re-hashes evidence files with no cache. No bound is given on file count, file size, or hashing cost. Acceptance is deferred to Stage 2 with no quantified threshold.
* **Rationale & Recommendation:** A large evidence file or many runs can make each GET arbitrarily slow. State limits and a measurable target.

### design-1-6 - Torn reads during orchestrator writes are unmitigated - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 150-163 (data flow), 273-275, 111-116 (CUJ 3)
* **Discrepancy Description:** The reader may read a partially written `state.json`, which yields a JSON syntax error. CUJ 3 would then report a broken file that is really a transient race. No retry or atomic-read strategy is stated.
* **Rationale & Recommendation:** Add a retry or consistency strategy and state how transient errors are shown.

### design-1-7 - No schema or format versioning for legacy files - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 82-84 (Q3), 162 (data source), 195-196 (D3)
* **Discrepancy Description:** The reader is built against the legacy file layout, which was read from a repo, and `run_core.py` was not checked (Q3). No version marker or compatibility rule is stated, and there is no way to detect an upstream format change.
* **Rationale & Recommendation:** State the contract, the version check, and the behaviour on mismatch.

### design-1-8 - Path confinement rules are incomplete - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 142-144
* **Discrepancy Description:** The rules do not say whether percent-encoding (for example `%2e%2e`) is decoded before the check. They do not address Windows junctions or reparse points, even though the target is Windows. They do not address the time-of-check to time-of-use gap, or how a request path maps to a file.
* **Rationale & Recommendation:** This is the main exposure of a file-serving GET handler. Specify the canonicalization order and Windows-specific handling.

### design-1-9 (merged: style-1-4, style-1-6) - Third-party classification has no data source but is used as a rule - Severity: Major
* **Reviewer Lens:** `egm-design`, `egm-style`
* **Affected Scope:** Lines 30-35 (blocker 1), 118-123 (CUJ 4), 147-148, 172-175, 219-220 (Alt A)
* **Discrepancy Description:** The design says no third-party source exists. The predicate is still used as a rule in the access and state conditions and is never defined. CUJ 4 then triggers the warning on the literal word "transcripciones", a keyword match that cannot detect third-party content in other fields, languages, or file types. The limit is not stated, and Alt A rejects a classifier that has no data source.
* **Rationale & Recommendation:** Either drop the predicate and rely on the allowlist, or define a bounded heuristic and state its limits.

### design-1-10 - Two of five hash states have no real-data coverage - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 36-37 (blocker 2), 172-174, 55-56
* **Discrepancy Description:** The real run has no recorded hashes, so MATCH and MISMATCH cannot be exercised against it. Acceptance relies on synthetic fixtures, and no MISMATCH test is named. The document does not say how fixtures are validated against real hashing behavior.
* **Rationale & Recommendation:** Name the MISMATCH test and state how fixtures are checked against real hashing.

### style-1-7 - Package root and rollback scope are ambiguous - Severity: Major
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 199-202 (Target Layout), 250, 277 (Rollback)
* **Discrepancy Description:** Target Layout names `src/` and `tests/`. Alt D and Rollout name `iap_kbm_viewer/` as the package. Rollback deletes `iap_kbm_viewer/` and `viewer-allowlist.json` but does not mention `src/` or `tests/`.
* **Rationale & Recommendation:** Clarify whether `src/` is inside the package. If it is separate, add it to the rollback step.

### Nit

### design-1-11 (merged: style-1-10) - Access log location described two ways - Severity: Nit
* **Reviewer Lens:** `egm-design`, `egm-style`
* **Affected Scope:** Lines 145-146 vs 271-272
* **Discrepancy Description:** Line 146 says the access log "goes outside the run folders." Lines 271-272 say it goes to stderr and no log file exists in v1.
* **Rationale & Recommendation:** Align line 146 with the stderr-only rule.

### design-1-12 - Host header rule lacks port source and malformed-header behaviour - Severity: Nit
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 136-139
* **Discrepancy Description:** The port source and default are not stated. The behaviour for a missing or malformed Host header is not stated. The bracketed IPv6 form is not covered. Origin is not checked, and the document does not say whether it needs to be.
* **Rationale & Recommendation:** The DNS-rebinding mitigation depends on these exact rules. Specify them.

### style-1-14 - Goal uses "local" for Host while the Technical Plan gives exact values - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 51, 137-138
* **Discrepancy Description:** The goal says "not local" without definition. The plan defines the accepted values.
* **Rationale & Recommendation:** Point the goal to the definition or name the values.

### design-1-13 - Alternative C rejection rests on attribution rather than trade-off - Severity: Nit
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 236-241 (Alt C), 208-209
* **Discrepancy Description:** The rejection cites what the brief recommended and the owner's acceptance. It does not use the real trade-offs (no refresh, output placement).
* **Rationale & Recommendation:** Restate the rejection in technical or scope terms.

### design-1-14 - CSP claimed without directives - Severity: Nit
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 266-267
* **Discrepancy Description:** The document says the CSP "blocks scripts and external resources", but gives no header or directive set.
* **Rationale & Recommendation:** Specify the CSP directives or drop the claim.

### design-1-15 - No journeys for three stated rules - Severity: Nit
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 92-129 (CUJs)
* **Discrepancy Description:** There is no journey for a non-local Host rejection, for path traversal rejection, or for an allowlisted file absent on disk (MISSING).
* **Rationale & Recommendation:** Add journeys so each rule is testable.

### design-1-16 - Resource footprint not stated - Severity: Nit
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** Lines 273-279
* **Discrepancy Description:** CPU and memory cost of repeated hashing and full re-reads is not stated. Local single-user footprint is implied but not written.
* **Rationale & Recommendation:** State the local-only footprint and that no quota applies.

### structural-1-5 - Heading names differ from standard labels - Severity: Nit
* **Reviewer Lens:** `egm-structural`
* **Affected Scope:** Heading "The Problem" (line 20-ish), "Goals" and "Non-Goals" (41, 58)
* **Discrepancy Description:** The standard lists "Problem Statement" and "Goals & Non-Goals". Content is present; only naming differs.
* **Rationale & Recommendation:** Rename or document the mapping.

### structural-1-6 (merged: style-1-16) - Inconsistent thematic-break style - Severity: Nit
* **Reviewer Lens:** `egm-structural`, `egm-style`
* **Affected Scope:** Lines 7, 90, 204, 262 (80-dash rules) vs 131, 281 ("----")
* **Discrepancy Description:** Two separator styles are used.
* **Rationale & Recommendation:** Use one style throughout.

### style-1-8 - "At a glance" is unmeasurable - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 27-28
* **Discrepancy Description:** "make the state of each run readable at a glance" is a vague requirement.
* **Rationale & Recommendation:** Replace with the concrete items Goals already lists.

### style-1-9 - Unbacked evaluative claims in Alternatives - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 226, 245, 249, 256, 258-259
* **Discrepancy Description:** "Smallest attack surface", "Smallest surface", "it is cheap", "High fragility", and "gives false confidence" are subjective, with no stated measure.
* **Rationale & Recommendation:** Replace with concrete attributes (for example, "parses JSON only; no YAML parser").

### style-1-11 - "Health panel" is undefined - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Line 114
* **Discrepancy Description:** The term is not introduced in lines 1-281.
* **Rationale & Recommendation:** Define it in Goals or name the element.

### style-1-12 - Two labels for the unsupported-layout state - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 108 ("format `unsupported`") vs 192 ("unsupported layout")
* **Discrepancy Description:** Two terms for one state.
* **Rationale & Recommendation:** Use one term.

### style-1-13 - NOT_RECORDED referred to inconsistently - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 167-168 vs 174
* **Discrepancy Description:** The identifier `NOT_RECORDED` is used in the table but plain text "not recorded" is used in the prose.
* **Rationale & Recommendation:** Use the identifier consistently.

### style-1-15 - Redundant non-goal wording - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Lines 66-67
* **Discrepancy Description:** Two clauses restate the same non-goal about visual fidelity.
* **Rationale & Recommendation:** Keep one clause.

## Totals

Raw findings across reviewers: 40 (design 16, structural 7, style 17). After deduplication: 30 unique findings.

| Severity | Count |
| --- | --- |
| Blocker | 1 |
| Major | 14 |
| Nit | 15 |
| **Total** | **30** |

Coverage limits: lines 282-553 were out of scope. The cross-reference to `docs/designs/iap-kbm-run-viewer.md` (structural-1-4) was not opened, because no other project files were in scope. Its existence is unverified.
