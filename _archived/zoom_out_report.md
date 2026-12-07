# Goldfish Review Report

**Target:** `docs/designs/iap-kbm-run-viewer-design.md` (554 lines)
**Stage:** 5 (Initial Zoom Out Review), Mode: REVIEW

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-zoom-out` | completed |
| `egm-inventive-catalyst` | completed |

## Prioritized Findings (Blockers -> Major -> Nits)

### Blockers

### 1. Content display contradicts the document's own default-deny rule - Severity: Blocker
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Goals, Technical Plan, Views (file 9), CUJ 4
* **Document lines:**
  * Line 53-54: "Show content only when the owner's allowlist names the file and the file is not third-party. Otherwise show metadata only."
  * Line 147-148: "No file content is returned unless the allowlist names it and it is not third-party."
  * Line 376: "Objective and sources: from `execution-plan.json`. Shown as text."
  * Line 425-426: the banner quotes `state.json` `decisions` values verbatim.
* **Discrepancy Description:** The allowlist is empty by decision (line 75-77, 292-293), so the default is no content. The design still displays `execution-plan.json` text and quotes `decisions` values. The document does not define "content" to separate run-state fields from source files. Reviewer reports that the real `execution-plan.json` mentions Meet transcripts; this was not re-verified during consolidation.
* **Rationale & Recommendation:** Define "content" precisely. Either restrict display to the metadata fields the design names, or apply the allowlist and third-party rule to every displayed value. Until that is written, the stated policy is violated by the design's own output.

### 2. Allowlist freeze makes the stated NOT_RECORDED outcomes impossible - Severity: Blocker
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** CUJ 1, Hashing (file 8), Acceptance test (file 18)
* **Document lines:**
  * Line 293: "so the list stays empty until Q2 is resolved."
  * Line 407: "Returns `NOT_CHECKED` for any path not on the allowlist, without opening the file."
  * Line 410-411: "(the real run has none, so every allowlisted entry shows this state in v1)."
  * Line 101: "Every evidence entry shows `NOT_RECORDED`."
  * Line 505-506: "every evidence entry shows `NOT_RECORDED` (no hashes exist)."
* **Discrepancy Description:** With an empty allowlist, every evidence entry hits the `NOT_CHECKED` branch first. The `NOT_RECORDED` outcome that CUJ 1 and the acceptance test require cannot occur on the real run. The design's algorithm and its acceptance criteria contradict each other.
* **Rationale & Recommendation:** Either allowlist the non-Meet evidence now (Q2 only concerns Meet transcripts), or change line 101 and line 505-506 to expect `NOT_CHECKED` under the empty list. Decide which, and make the algorithm and the tests agree.

### Major

### 3. Q2 coupling freezes the whole allowlist and leaves the hash machinery unreachable - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst` and `egm-zoom-out` (merged)
* **Affected Scope:** Open Questions Q1/Q2, Allowlist (file 7), Hashing (file 8), Tests 14 and 16
* **Document lines:**
  * Line 76-77: "the list itself stays empty until the legal basis for Meet transcripts (Q2) is documented."
  * Line 80-81: "Until this is resolved, the viewer follows the stricter rule."
  * Line 175-176 and 404-414: the five-state table, `hashing.py`, and 64 KiB chunked reads.
  * Line 174 and 518: the real run has no hashes, so MATCH and MISMATCH cannot fire.
* **Discrepancy Description:** One open legal question about one file class (Meet transcripts) blocks reads for every evidence file. The allowlist and hash code exist only to gate reads v1 never performs. Tests 14 and 16 cover paths that cannot run against the real data.
* **Rationale & Recommendation:** Apply the stricter rule only to Meet-classified entries, so other entries can proceed. Alternatively, for v1, keep `NOT_RECORDED` and `MISSING` (the only reachable states) and defer the chunked hash reader and its tests until a hash is actually recorded.

### 4. Third-party exclusion has no enforcement path - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Goals, Non-Goals, Allowlist (file 7), Hashing (file 8), D1
* **Document lines:**
  * Line 53-54: "Show content only when the owner's allowlist names the file and the file is not third-party."
  * Line 65: "Recomputing hashes for third-party files."
  * Line 183-185 (D1): "Any file not on the list is not read and shows `NOT_CHECKED`."
  * Line 396-400: the allowlist only names paths and checks them under `.iap_kbm/`.
* **Discrepancy Description:** The allowlist records "may read", not "is not third-party". A Meet transcript placed on the allowlist would be read, hashed, and eligible for display. The Problem section (line 30-34) states that no data source marks third-party items, and the design does not supply one.
* **Rationale & Recommendation:** Add an explicit `third_party` list that is default-deny in both directions. Reads require presence in `allow` and absence from `third_party`.

### 5. Content goal conflicts with Alternative B - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst` and `egm-zoom-out` (merged)
* **Affected Scope:** Goals, Alternatives B, Target Files (views, file 9)
* **Document lines:**
  * Line 53-54: content view listed as a v1 goal.
  * Line 227: "Loses the content view and STD-RUN-001 support until a later stage."
  * Line 421-425: views list contains no content-rendering behaviour.
* **Discrepancy Description:** The goal promises content display, Alternative B says it is lost, and no planned file renders content.
* **Rationale & Recommendation:** Remove the content goal from v1 to match Alternative B and the file plan, or add an explicit content route and file.

### 6. Q1 is both open and decided - Severity: Major
* **Reviewer Lens:** `egm-zoom-out` and `egm-inventive-catalyst` (merged)
* **Affected Scope:** Open Questions Q1, Technical Plan D1, Detailed Implementation
* **Document lines:**
  * Line 75: "**Q1: Allowlist. Partly decided.**"
  * Line 183: "**D1. ... Decided: global allowlist.**"
  * Line 186: "The file format and location are still open (Q1)."
  * Line 289: "**Allowlist (Q1, format and location): decided.**"
* **Discrepancy Description:** Line 186 says format and location are open, line 289 says they are decided. The owner cannot tell which is current.
* **Rationale & Recommendation:** Remove "still open" from line 186 or reference line 289 explicitly.

### 7. Q5 is listed as open but already decided in Non-Goals - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Open Questions Q5, Non-Goals
* **Document lines:**
  * Line 68-69: "Reading STD-RUN-001 (YAML) in v1. This waits for a parser decision and a pinned spec."
  * Line 87-88: "**Q5: YAML.** Drop YAML from v1 ... or accept one named parser dependency?"
  * Line 260: "The brief defers STD support to Stage 4."
* **Discrepancy Description:** The Non-Goals section drops YAML from v1, while Q5 keeps the same decision open.
* **Rationale & Recommendation:** Record Q5 as decided (drop YAML, stdlib-only goal at line 52) and keep only the Stage 4 parser choice open.

### 8. Alternative C rejected on a non-technical basis - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Alternatives Considered, Alternative C
* **Document lines:**
  * Line 236-241: "Not chosen for v1. The brief recommended the live server, and the owner accepted v1..."
  * Line 70: "Live updates ... are a non-goal. The owner reloads the page."
  * Line 137-139, 266-267, 330-333: host, CSP, and header controls that a static export would remove.
* **Discrepancy Description:** The main con of Alternative C ("No live refresh") is already a non-goal, and the rejection rests on what the brief recommended, not on a technical reason.
* **Rationale & Recommendation:** State the technical reason for keeping the server, or reconsider Alternative C.

### 9. Keyword banner reintroduces the rejected classifier and is labelled as decided - Severity: Major
* **Reviewer Lens:** `egm-zoom-out` and `egm-inventive-catalyst` (merged)
* **Affected Scope:** Views (file 9), CUJ 4, Alternative A
* **Document lines:**
  * Line 217: Alternative A is rejected for "a third-party classifier that has no data source."
  * Line 426: "**Keyword banner (decided, contradiction 2)**".
  * Line 428-429: terms "tercero, third, meet, transcripc, transcript, correo, email".
  * Line 435-436: "it can miss wording it does not list, and the banner can fire on a benign entry."
* **Discrepancy Description:** The same defect that rejects Alternative A is shipped in v1. The label "decided" overstates a heuristic that the document itself says is weak. Q2 remains open, so the banner does not resolve the contradiction.
* **Rationale & Recommendation:** Make the banner advisory only, driven by the explicit `third_party` list from Finding 4. Otherwise label it a stopgap, not a decision.

### 10. diagnose.py is a second entry point after being rejected as a product - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Alternatives D, Detailed Implementation file 20
* **Document lines:**
  * Line 246-251: CLI validator rejected, then "included in v1 as a companion tool ... because it is cheap."
  * Line 519-529: second module with its own exit-code contract.
* **Discrepancy Description:** The file duplicates behaviour tests 15 and 16 already cover, and the rejection and inclusion reasons conflict.
* **Rationale & Recommendation:** Drop `diagnose.py` from v1, or justify it against the Alternative D rejection.

### 11. Speculative model layer for a single supported format - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Model (file 6), Technical Plan
* **Document lines:**
  * Line 386-391: five dataclasses plus an enum for one layout.
  * Line 391-392: justified by "a later STD-RUN-001 reader", which is out of scope (line 68-69, 259-260).
* **Discrepancy Description:** The abstraction serves a future format the document puts out of scope.
* **Rationale & Recommendation:** Use a single small record or dict now, and extract the model when a second format exists.

### 12. Altitude drop into implementation detail - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Detailed Implementation Plan (lines 307-535)
* **Document lines:**
  * Line 322-336: per-request pseudocode and route list.
  * Line 330-333: six response headers.
  * Line 343-350: `safe_join` rule list.
  * Line 411-412: 64 KiB chunk size.
  * Line 440-441: hex colour tokens.
* **Discrepancy Description:** Design-level text carries implementation specifics that belong in code or tests, which makes the design harder to review at the right altitude.
* **Rationale & Recommendation:** Keep the behaviour rules, move constants and header lists to the implementation.

### 13. Privacy exposure through banner values and file names - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Non-Goals, Security & Privacy, CUJ 4, Views (file 9)
* **Document lines:**
  * Line 63-64: "Displaying the content of third-party material, including Meet transcripts and synced email, in v1."
  * Line 123: "A warning banner quotes that key and value verbatim."
  * Line 269-271: file names and paths can reveal third-party files; accepted as a single-user tool.
* **Discrepancy Description:** The banner displays verbatim values that may be third-party text, which contradicts the Non-Goal. The file-name exposure is accepted instead of removed.
* **Rationale & Recommendation:** In the banner, show the key and a fixed reason string, not the value. Mask evidence paths that match the `third_party` list.

### Nits

### 14. Reuse of stdlib path resolution - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Paths (file 3)
* **Document lines:** Line 348-350 (rules reimplement confinement).
* **Rationale & Recommendation:** Name `Path.resolve()` and `Path.is_relative_to()` as the base (available on the 3.10 floor at line 294-295) and list only the extra rules.

### 15. Stale section label - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** Decisions the owner must make
* **Document lines:** Line 178-181: "Decisions the owner must make ... The draft does not pick one." Every item D1-D3 is marked "Decided" (line 183, 187, 191).
* **Rationale & Recommendation:** Rename the section.

### 16. Unsupported acceptance claim and mixed rejection wording - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out` and `egm-inventive-catalyst` (merged)
* **Affected Scope:** Alternatives Considered
* **Document lines:** Line 208-210 ("None was rejected by a maintainer ... The owner accepted v1 after reviewing them"); Line 238 and 259 ("Reason for Rejection") against "Not rejected" at line 229.
* **Rationale & Recommendation:** Cite the source of the owner acceptance or remove it; use one consistent rejection vocabulary.

### 17. Duplicate run_core statement - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** D3, Q3
* **Document lines:** Line 194-195 and Line 82-84.
* **Rationale & Recommendation:** Keep one statement.

### 18. Missing-file state ordering - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** State table, Hashing (file 8)
* **Document lines:** Line 176 ("`MISSING` ... Any file") against line 407-408 (`NOT_CHECKED` returned "without opening the file" before any existence check).
* **Rationale & Recommendation:** Check existence with `stat` before the allowlist decision, so a missing non-allowlisted file shows `MISSING`.

### 19. Layout path mismatch - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Target Layout, Detailed Implementation
* **Document lines:** Line 199 (`src/`) against line 307 (`iap_kbm_viewer/__main__.py`).
* **Rationale & Recommendation:** Use one package path.

### 20. Wrong reference path and missing section - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Alternatives Considered intro
* **Document lines:** Line 208: "see `docs/designs/iap-kbm-run-viewer.md`, section 'Alternatives Weighed'".
* **Rationale & Recommendation:** Point to `iap-kbm-run-viewer-design.md` and confirm the section exists.

### 21. `--host` flag referenced but not defined - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** `__main__.py` (file 1)
* **Document lines:** Line 310 (`--project`, `--port` only) against line 313-314 ("Refuses any `--host` value").
* **Rationale & Recommendation:** Define the option or remove the sentence.

### 22. Symlink rule stated three ways - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Technical Plan, paths (file 3), discovery (file 4)
* **Document lines:** Line 143 ("Symlinks that leave that root are rejected"); Line 347-348 ("any component that is a symlink"); Line 357-358 ("skips ... symlinks").
* **Rationale & Recommendation:** Pick one rule and reference it.

### 23. Rollback list incomplete - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Rollout & Rollback
* **Document lines:** Line 277-278 (deletes `iap_kbm_viewer/` and `viewer-allowlist.json`), omitting `viewer-allowlist.example.json` (line 458) and `tests/`.
* **Rationale & Recommendation:** List all created paths.

### 24. Unbounded request handling - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Performance, Server (file 2)
* **Document lines:** Line 273-274 ("Each request re-reads the run files"); Line 320 (`ThreadingHTTPServer`, no bound).
* **Rationale & Recommendation:** State a request, thread, and file-size bound, or accept the risk explicitly.

### 25. Escaping rule has no automated test - Severity: Nit
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** Verification Plan
* **Document lines:** Line 542-544 (manual review checklist for `html.escape`).
* **Rationale & Recommendation:** Add a unit test that feeds hostile values through the view layer.

## Totals

* Blocker: 2
* Major: 12
* Nit: 11
* Total: 25 (after merging duplicate points from both lenses)
