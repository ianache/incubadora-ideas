# Goldfish Annotated Review Report

**Target:** `docs/designs/iap-kbm-run-viewer-design.md` (FeatureRange, lines 1-281)
**Source:** `critic_report.md` (Stage 7, 30 unique findings)
**Resolver:** main session (Elephant). Nothing has been applied to the target yet.

## Summary

| Category | Count | Meaning |
| --- | --- | --- |
| PROPOSE FIX | 26 | Valid. Edit proposed below. |
| ESCALATE | 1 | Needs a fact or number only the owner has. |
| CONTEST | 1 | Reviewer could not open a file; the file exists. Fix is a link, not a rebuttal. |
| DECLINE | 2 | Nit with no real cost to leave as is. |

**Key consequence of the main fix (design-1-1):** Under the current rules, CUJ 1 cannot happen. The fix defines an order for the hash states. This also resolves design-1-3 and the Stage 5 blocker 2. The order is:

1. `MISSING`: the path is listed but absent on disk (checked with a stat, no read).
2. `NOT_RECORDED`: the run has no recorded hash for this entry (no read).
3. `NOT_CHECKED`: a recorded hash exists, but the file is not on the allowlist (no read).
4. `MATCH` or `MISMATCH`: a recorded hash exists and the file is on the allowlist (read, then compare).

This order also removes the "third-party" predicate from the state rules (design-1-9). The allowlist becomes the only read gate, as D1 already says.

---

## Prioritized Findings & AI Suggestions

### [1] `egm-design` - design-1-1 - Severity: Blocker
* **Affected Scope:** Lines 99-101 (CUJ 1), 165-176 (state table), 183-185 (D1)
* **Discrepancy Description:** CUJ 1 requires `NOT_RECORDED` on every entry. The rules give `NOT_CHECKED` for any file not on the allowlist, and the allowlist is empty. No precedence is defined.
* **Rationale:** The headline acceptance scenario cannot be tested.
* ***AI Suggestion:*** PROPOSE FIX
* ***Justification:*** `NOT_RECORDED` needs no file read, so it does not need the allowlist. The order above keeps every read behind the allowlist.
* ***Proposed Edit:*** Replace the hash-state table with the four-step ordered rule above. Change line 168 to "Each evidence entry shows the first matching state in this order." Keep the table rows.

### [2] `egm-structural`, `egm-design`, `egm-style` - structural-1-2 - Severity: Major
* **Affected Scope:** Lines 75-77 (Q1) and 183-186 (D1)
* **Discrepancy Description:** Q1 says format and location are decided. D1 says they are still open.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** The format and location were decided in the draft (JSON at project root). The list contents are what remain open.
* **Proposed Edit:** In D1, replace "The file format and location are still open (Q1)." with "The file format and location are decided (JSON at the project root). The list contents are still open (Q1)." In Q1, keep "Partly decided."

### [3] `egm-structural`, `egm-style` - structural-1-3 - Severity: Major
* **Affected Scope:** Lines 178-181 vs 183, 187, 191
* **Discrepancy Description:** The intro says the draft does not pick an option. D1 to D3 are labelled "Decided".
* **AI Suggestion:** PROPOSE FIX
* **Justification:** The owner chose each option in the draft session. The intro should say so.
* **Proposed Edit:** Replace lines 178-181 intro with: "Each decision below had more than one defensible answer. The owner chose one option for each, through a single-select choice. Each option that was not chosen is listed in Alternatives Considered or below."

### [4] `egm-structural` - structural-1-1 - Severity: Major
* **Affected Scope:** Lines 1-281 (no Risks & Mitigations heading)
* **Discrepancy Description:** The feature-spec standard requires a Risks & Mitigations section. The content exists but is spread across sections.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** The standard requires it, and a reader cannot find risks in one place.
* **Proposed Edit:** Add a section "Risks & Mitigations" after Non-Goals, with a table. Rows: (a) third-party content read by mistake, mitigated by allowlist-only reads and no content route in v1; (b) hash states misread as a pass, mitigated by the ordered rule and `NOT_RECORDED` display; (c) torn reads, mitigated by one retry (finding 6); (d) unbounded re-reads, mitigated by the Stage 2 bound (finding 5, ESCALATE); (e) path escape, mitigated by confinement (finding 8); (f) legacy format change, mitigated by key-set check (finding 7). Each row links back to its section.

### [5] `egm-structural`, `egm-style` - structural-1-4 - Severity: Major
* **Affected Scope:** Lines 208-209 and 250
* **Discrepancy Description:** The brainstorm reference is a plain code span. Its existence was not verified by the reviewers.
* **AI Suggestion:** CONTEST (existence) and PROPOSE FIX (link form)
* **Justification:** The file exists in the same folder: `docs/designs/iap-kbm-run-viewer.md`, with an "Alternatives Weighed" heading at line 126. The reviewers were not given access to it, so they could not check. The reference should still be a relative link.
* **Proposed Edit:** Replace the code span with `[iap-kbm-run-viewer.md](./iap-kbm-run-viewer.md)` and keep "section Alternatives Weighed" as text.

### [6] `egm-style`, `egm-structural` - style-1-3 - Severity: Major
* **Affected Scope:** Lines 209-210 vs 220, 229, 238, 249, 259
* **Discrepancy Description:** Some alternatives say "Reason for Rejection", one says "Not rejected", and D says "included in v1" under a rejection heading.
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Give each alternative one line, "Status: not chosen for v1 (reason)" or "Status: chosen for v1". Replace the heading "Reason for Rejection" with "Status" in all five entries. Replace "None was rejected by a maintainer" with "No option was rejected by a maintainer."

### [7] `egm-design`, `egm-style` - design-1-3 - Severity: Major
* **Affected Scope:** Lines 167-176 (table), line 168
* **Discrepancy Description:** Two states can match one file. "Exactly one" cannot be verified.
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Covered by finding 1 (ordered rule). Replace "exactly one of these states" with "the first matching state in the order below".

### [8] `egm-design` - design-1-4 - Severity: Major
* **Affected Scope:** Lines 178-195 (D1 to D3) vs 206-261
* **Discrepancy Description:** D1 to D3 have no evaluated alternatives in the document. The options were shown in chat but not written here.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** The standard requires evaluated options for each design choice. The option texts exist in the draft session and can be written down as they were presented.
* **Proposed Edit:** Under each of D1, D2 and D3, add "Options considered" with three bullets each: mechanism, trade-off, and the condition under which it fails. D1: global allowlist (chosen), per-run policy file, metadata only. D2: server-rendered HTML (chosen), JSON with page script, static export. D3: only the `solution-ideation` layout (chosen), the `run_core.py` legacy families, a generic reader.

### [9] `egm-design` - design-1-5 - Severity: Major
* **Affected Scope:** Lines 273-275 (Performance), 55-56 (Goals), 165-176
* **Discrepancy Description:** No ceiling for per-request re-reads and hashing. Acceptance is deferred with no number.
* **AI Suggestion:** ESCALATE
* **Justification:** The bound is a product decision: how large a run may get, and how slow a page may be. The owner has to choose it. The reviewer is right that the design gives no number.
* **Proposed Edit:** None yet. Owner to provide: maximum acceptable page-load time for the real run, and the maximum number of runs the page must show.

### [10] `egm-design` - design-1-6 - Severity: Major
* **Affected Scope:** Lines 150-163 (data flow), 111-116 (CUJ 3), 273-275
* **Discrepancy Description:** A file being written can show as a syntax error.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** A single retry covers a short write. The page should say that a file may be in use, so the owner does not treat it as broken.
* **Proposed Edit:** In the reader spec, add: "On a JSON parse error, the reader retries the file once after a short wait. If the retry also fails, the parse error is shown with the note 'file may be being written; reload the page'." Add a matching line to CUJ 3.

### [11] `egm-design` - design-1-7 - Severity: Major
* **Affected Scope:** Lines 82-84 (Q3), 162, 195-196 (D3)
* **Discrepancy Description:** No version marker or compatibility rule for the legacy files.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** The files carry no version field. The only available contract is the set of keys the reader uses.
* **Proposed Edit:** Add to D3: "The reader checks that each required key exists in each file (required keys listed in the Detailed section). A file missing a required key makes the run `unsupported layout`, with the key named. No version field exists in these files, so key presence is the only check."

### [12] `egm-design` - design-1-8 - Severity: Major
* **Affected Scope:** Lines 142-144
* **Discrepancy Description:** Path confinement does not say how the request path is decoded, how Windows reparse points are handled, or the order of checks.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** This is the main exposure of a file-reading GET handler. The order matters.
* **Proposed Edit:** Replace lines 142-144 with an ordered list: (1) reject any request path containing `%` (no percent-decoding is performed); (2) split on `/` and reject empty, `.` and `..` segments; (3) join under the `.iap_kbm` root; (4) resolve the result and require it to be inside the resolved root; (5) reject any component that is a symbolic link or a Windows reparse point, checked with `lstat` on each component. Note: a file changed between check and read is accepted as a risk for a single-user local tool.

### [13] `egm-design`, `egm-style` - design-1-9 - Severity: Major
* **Affected Scope:** Lines 30-35, 118-123 (CUJ 4), 147-148, 172-175, 219-220
* **Discrepancy Description:** "Third-party" is used as a rule but has no data source.
* **AI Suggestion:** PROPOSE FIX
* **Justification:** D1 already makes the allowlist the only read gate. The third-party predicate is not needed for the state rules. The banner is a keyword heuristic; it should say so.
* **Proposed Edit:** In lines 147-148 and 172-175, remove "and not third-party" and "third-party" from the conditions; the only condition is "on the allowlist". In CUJ 4, add: "This is a keyword check, not a classification. It can miss other wording and can match a benign entry."

### [14] `egm-design` - design-1-10 - Severity: Major
* **Affected Scope:** Lines 36-37, 172-174, 55-56
* **Discrepancy Description:** MISMATCH has no named test; fixtures are not checked against real hashing.
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Name the test: `test_hashing.test_mismatch_synthetic`. Add: "Fixture hashes are computed at test time with `hashlib.sha256` over the fixture bytes, not stored in the repository, so the test uses the same hashing code path as the viewer."

### [15] `egm-style` - style-1-7 - Severity: Major
* **Affected Scope:** Lines 199-202, 250, 277
* **Discrepancy Description:** `src/` in Target Layout conflicts with the `iap_kbm_viewer/` package; rollback omits `tests/`.
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** In Target Layout, replace the `src/` bullet with "`iap_kbm_viewer/`: the package (file list in the Detailed section)." Add `tests/` and `viewer-allowlist.example.json` to the rollback list.

### [16] `egm-design` - design-1-11 - Severity: Nit
* **Affected Scope:** Lines 145-146 vs 271-272
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Line 146: replace "goes outside the run folders" with "goes to stderr only; no log file exists in v1."

### [17] `egm-design` - design-1-12 - Severity: Nit
* **Affected Scope:** Lines 136-139
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Add: "The default port is 8765; the accepted Host values are `127.0.0.1:<port>` and `localhost:<port>`. A missing or malformed Host header returns 400. IPv6 literals are not accepted in v1."

### [18] `egm-style` - style-1-14 - Severity: Nit
* **Affected Scope:** Lines 51, 137-138
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Line 51: replace "not local" with "not one of the accepted Host values (see Technical Plan)."

### [19] `egm-design` - design-1-13 - Severity: Nit
* **Affected Scope:** Lines 236-241
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Replace the rejection sentence with the trade-off: "Static export removes the port and Host check, but the output does not refresh when a run changes, and the output folder must sit outside `.iap_kbm/`."

### [20] `egm-design` - design-1-14 - Severity: Nit
* **Affected Scope:** Lines 266-267
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Replace "The CSP blocks scripts and external resources" with "The response sets `Content-Security-Policy: default-src 'none'; style-src 'self'`."

### [21] `egm-design` - design-1-15 - Severity: Nit
* **Affected Scope:** Lines 92-129
* **AI Suggestion:** DECLINE
* **Justification:** The rules are covered by the security tests in the Detailed section. A CUJ for each would add length without a new decision.

### [22] `egm-design` - design-1-16 - Severity: Nit
* **Affected Scope:** Lines 273-279
* **AI Suggestion:** DECLINE
* **Justification:** A local single-user tool has no quota. The footprint question is covered by finding 9 (ESCALATE).

### [23] `egm-structural` - structural-1-5 - Severity: Nit
* **Affected Scope:** "The Problem", "Goals", "Non-Goals"
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Rename "The Problem" to "Problem Statement", and "Goals" and "Non-Goals" to "Goals & Non-Goals" with two subsections.

### [24] `egm-structural`, `egm-style` - structural-1-6 - Severity: Nit
* **Affected Scope:** Lines 7, 90, 204, 262 (80-dash rules) vs 131, 281 ("----")
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Use one style: the 80-dash rule for every separator.

### [25] `egm-style` - style-1-8 - Severity: Nit
* **Affected Scope:** Lines 27-28
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Replace "readable at a glance" with "shows status, current gate, approved gates, next action, and the hash state of each evidence entry" (the list already in Goals).

### [26] `egm-style` - style-1-9 - Severity: Nit
* **Affected Scope:** Lines 226, 245, 249, 256, 258-259
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Replace subjective words with measurable attributes. "Smallest attack surface" becomes "no write route and no JavaScript." "It is cheap" becomes "it needs no server and no browser." "High fragility" becomes "no real YAML sample exists to test a parser against." "Gives false confidence" is removed.

### [27] `egm-style` - style-1-11 - Severity: Nit
* **Affected Scope:** Line 114
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** On first use, define it: "health panel (a block on each run page that lists the detected format, the file list, and any parse errors)."

### [28] `egm-style` - style-1-12 - Severity: Nit
* **Affected Scope:** Lines 108 and 192
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Use the term `unsupported layout` in both places.

### [29] `egm-style` - style-1-13 - Severity: Nit
* **Affected Scope:** Lines 167-168 vs 174
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** In prose, write `NOT_RECORDED` as the identifier everywhere.

### [30] `egm-style` - style-1-15 - Severity: Nit
* **Affected Scope:** Lines 66-67
* **AI Suggestion:** PROPOSE FIX
* **Proposed Edit:** Keep one clause: "Pixel-level reproduction of the design."

---

## Changes that depend on each other

* Findings 1, 7 and 13 change the same hash-state rules. Apply them together.
* Finding 4 (Risks) refers to findings 6, 9, 12 and 11. Apply it last so the references are right.
* Finding 2 and finding 8 both touch Decisions. Apply finding 2 first.

## Items awaiting the owner

* **Finding 9 (ESCALATE):** the performance target and the maximum run size.
