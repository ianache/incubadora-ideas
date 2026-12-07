# Stage 8 Resolution Report

**Target:** `docs/designs/iap-kbm-run-viewer-design.md` (603 lines; Detailed Implementation Plan starts at line 331)
**Source:** `intermediate_zoom_out_report.md` (15 findings, 1 Blocker, 9 Major, 5 Nit)
**Resolver:** Stage 8 resolver. The target was not edited. Nothing has been applied.

## Summary

| Category | Count | Meaning |
| --- | --- | --- |
| PROPOSE FIX | 7 | Valid. Exact old and new text given below. |
| ESCALATE | 7 | Needs an owner decision, or deletes a feature the owner already decided. No edit proposed. |
| CONTEST | 0 | No finding is inaccurate in a way that changes its category. |
| DECLINE | 1 | Nit with no real cost to leave as is. |
| **Total** | **15** | |

**Apply order and overlaps:**

* Finding 1 and finding 8 both touch acceptance test 18 (line 553-557). Apply only the test 18 replacement in finding 8. Its new text already contains the `MISSING` clause that finding 1 requires.
* Findings 2, 3, 5 and 6 each remove a feature. They are ESCALATE, so none of their text is applied in this pass. If the owner accepts them later, they touch the same allowlist, hashing and diagnose text as findings 1 and 12, and the order should be re-checked then.
* Finding 12 renumbers the rows that finding 1 keeps. Apply finding 1 first, then finding 12. The two edits do not share text.

---

## Findings

### Finding 1: Hash-state order not applied to the Detailed section

* **Severity:** Blocker
* **Category:** PROPOSE FIX
* **Justification:** The Feature section (lines 192-201) already gives the four-step order, but the Detailed section (lines 456-461) still says non-allowlisted paths return `NOT_CHECKED` without opening the file, and that `NOT_RECORDED` applies only to allowlisted entries. This edit makes `hashing.py` use the same order as the Feature section: `MISSING`, then `NOT_RECORDED`, then `NOT_CHECKED`, then `MATCH`/`MISMATCH`, with reads only after the allowlist check passes. Tests 16 (line 537-540) get the matching wording; test 18 is covered by finding 8.

**Edit 1a: `hashing.py` (file 8, lines 456-461)**

Old:

```
*   **Proposed Changes**: Returns `NOT_CHECKED` for any path not on the allowlist,
    without opening the file. Returns `MISSING` when the path does not exist.
    Returns `NOT_RECORDED` when the run has no hash for the entry (the real run
    has none, so every allowlisted entry shows this state in v1). Only when a
    recorded hash exists does it read the file in 64 KiB chunks and return
    `MATCH` or `MISMATCH`.
```

New:

```
*   **Proposed Changes**: Applies the states in this order; the first match wins.
    (1) `MISSING` when the path does not exist (stat only, no read). (2)
    `NOT_RECORDED` when the run has no recorded hash for the entry (no read; the
    real run has none, so every entry that exists shows this state in v1). (3)
    `NOT_CHECKED` when a hash is recorded but the path is not on the allowlist (no
    read). (4) Only after the allowlist check passes, reads the file in 64 KiB
    chunks and returns `MATCH` or `MISMATCH` by comparing with the recorded hash.
```

**Edit 1b: test 16 (`tests/test_hashing.py`, line 537-539)**

Old:

```
a missing file returns `MISSING`; an entry without a
```

New:

```
a missing file returns `MISSING`, also when it has no recorded hash; an entry without a
```

**Edit 1c: test 18** is carried by finding 8's replacement (see finding 8). Apply that one replacement only.

---

### Finding 2: Hash-reader machinery is speculative in v1

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The reviewer's core point holds: the real run has no recorded hashes, so `MATCH` and `MISMATCH` cannot occur on it, and the Verification Plan (line 595) pulls the reader into the required test set. The proposed fix deletes the chunked reader, the MISMATCH test requirement and the fixture note, and the owner made the hashing decision in D1 and the Verification Plan. One correction to the finding: the Overview (lines 9-18) does not say v1 "never reads content"; the closest statement is "Metadata by default" (lines 164-165).
* **Owner decision needed:** Keep the chunked reader and the MATCH/MISMATCH tests for v1, or defer them until a run records a hash. If deferred, name the first real run expected to record a hash, and confirm whether test 13, 14, 16 and 17 stay in the required list.
* **Proposed edit:** None.

---

### Finding 3: Allowlist has no v1 consumer and conflicts with `safe_join`

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The allowlist gates content display (removed in v1 per finding 4) and hash reads (not performed in v1 per finding 2), so its only remaining effect is deciding between `NOT_CHECKED` and reads that do not happen. The `safe_join` conflict is real: `safe_join` rejects parts with a separator (line 396-397), while allowlist entries are multi-segment paths resolved with `safe_join` (line 448). Removing the allowlist is a feature deletion that the owner decided in D1 and in the "Allowlist (Q1, format and location): decided" entry (lines 338-342).
* **Owner decision needed:** Remove the allowlist from v1, or keep it and accept a fix to the `safe_join` conflict with an entry format that allows multi-segment paths.
* **Proposed edit:** None.

---

### Finding 4: Content-display goal has no route, no file, and is rejected in Alternative B

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The finding is correct. The Goal at lines 55-56 promises content display, no file in the Target Files list renders content, and Alternative B (line 276) says v1 loses the content view. Deleting the Goal and the "Metadata by default" sentence removes a goal the owner stated, so the owner must confirm the deletion.
* **Owner decision needed:** Confirm that content display is out of v1 and that the Goal (lines 55-56) is deleted. Keep the third-party Non-Goal (lines 65-67).
* **Proposed edit:** None.

---

### Finding 5: Keyword banner reintroduces the classifier that Alternative A was rejected for

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The finding is accurate: Alternative A (line 265-266) is rejected for needing a third-party classifier, the banner at lines 475-485 is a keyword classifier labelled "decided", and it quotes the matching key and value verbatim (lines 478-479). The fix drops a feature the owner recorded as "decided, contradiction 2", so the owner must choose between dropping it and the narrower banner text the finding suggests.
* **Owner decision needed:** Drop the keyword banner from v1, or keep it with the key name and a fixed reason string and no value text.
* **Proposed edit:** None.

---

### Finding 6: Diagnostic CLI is a second entry point added after being rejected as a product

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The inconsistency is real: line 297 says Alternative D is "not chosen for v1 as the product", and lines 298-300 add it to v1 as `diagnose.py`. The "Stage 1 of the brief" reference (line 570-571) is undefined in the document. Removing `diagnose.py` deletes a file the owner added by decision on "contradiction 1", so the owner decides.
* **Owner decision needed:** Keep `diagnose.py` in v1 (and state its justification against the unit tests in one sentence) or remove it and keep Alternative D as not chosen.
* **Proposed edit:** None.

---

### Finding 7: Five dataclasses plus an enum for one supported layout

* **Severity:** Major
* **Category:** PROPOSE FIX
* **Justification:** The model file defines five dataclasses for a single supported layout (D3, lines 235-239), and the stated reason (a later STD-RUN-001 reader) depends on out-of-scope work (lines 68-70, 307-308). Replacing the classes with plain dicts removes no feature, and the `HashState` constants stay because the state table uses them. The reader's mapping sentence must change in the same pass.

**Edit 7a: `model.py` (file 6, lines 437-441)**

Old:

```
*   **Type / Scope**: Plain dataclasses: `Run`, `Gate`, `EvidenceEntry`,
    `TimelineEvent`, `ParseError`, and the enum `HashState` with the five values
    `MATCH`, `MISMATCH`, `NOT_RECORDED`, `NOT_CHECKED`, `MISSING`.
*   **Rationale**: The view layer depends on this model only, so a later STD-RUN-001
    reader can produce the same objects.
```

New:

```
*   **Type / Scope**: Module with only the `HashState` constants: `MATCH`,
    `MISMATCH`, `NOT_RECORDED`, `NOT_CHECKED`, `MISSING`. Run, gate, evidence and
    event data are plain dicts.
*   **Rationale**: One supported layout does not need model classes. Extract a
    model when a second format is approved.
```

**Edit 7b: legacy reader (file 5, line 418)**

Old:

```
Maps them into the model below.
```

New:

```
Returns plain dicts; no model classes.
```

---

### Finding 8: Acceptance test hashes every run file and hard-codes live run values

* **Severity:** Major
* **Category:** PROPOSE FIX
* **Justification:** The test (lines 553-557) digests every file under the run folder, which can include third-party material that the Non-Goals (lines 65-67) forbid hashing. It also asserts `IN_PROGRESS` and `G0`/`G1` approval values that change as the owner advances the run. The replacement uses stat (path, size, mtime) for the read-only check and asserts invariants on the real run. It also carries the `MISSING` clause that finding 1 requires for test 18.

**Edit 8 (also covers finding 1's test 18 change): acceptance test 18 (file 18, lines 553-557)**

Old:

```
Renders the run page and checks that: the status is
    `IN_PROGRESS`; gates G0 and G1 show as approved; G0 shows `CONDITIONAL`; every
    evidence entry shows `NOT_RECORDED` (no hashes exist); the timeline has the
    two dates from `state.json`. Before and after rendering, it records a
    sha256 digest of every file under the run folder and asserts they are equal.
```

New:

```
Renders the run page and checks invariants, not live values: the status is one
    of the values in `state.json`; every gate id in `gate-register.json` appears on
    the page; every evidence entry shows `NOT_RECORDED`, or `MISSING` when its file
    is absent (no hashes exist); the timeline has the two dates from `state.json`.
    Before and after rendering, it records the path, size and mtime of every file
    under the run folder (stat only, no content hash) and asserts they are equal.
    Exact-value assertions go in the synthetic fixture (file 19).
```

---

### Finding 9: Decisions rest on undefined external sources; Q5 is decided but still open

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The inconsistency is real: Q5 (line 99-100) asks whether to drop YAML, but the Non-Goal (lines 69-70) and the stdlib-only goal (line 54) already drop it. The rewrite of the "brief", "contradiction N" and "Stage N" citations needs the content of the brief and the stage list, which only the owner has. Writing that rationale without the owner would invent the authority behind the decisions.
* **Owner decision needed:** (a) Confirm that Q5 is decided (drop YAML) so it can be marked decided. (b) Supply the brief's rationale for each cited decision, or confirm that the rationale in place is sufficient. (c) Confirm whether the stage list should be defined in one line or removed.
* **Proposed edit:** None.

---

### Finding 10: Feature-level implementation weeds; two CSP strings

* **Severity:** Major
* **Category:** ESCALATE
* **Justification:** The CSP mismatch is real: line 315 gives `default-src 'none'; style-src 'self'` and line 380 adds `img-src 'none'`. The rest of the finding deletes the timed read retry, which the goldfish resolution (design-1-6, lines 166-168) accepted as a fix, and rewrites the confinement list that the owner accepted. Deleting the retry and reshaping the confinement rule are design decisions for the owner.
* **Owner decision needed:** (a) Keep or drop the read retry. (b) Accept the one-line confinement rule with `Path.resolve()` and `Path.is_relative_to()` as the mechanism, or keep the five-step list. (c) Pick the single CSP string to use in both places.
* **Proposed edit:** None.

---

### Finding 11: Constants and token values in the Detailed section belong in code

* **Severity:** Nit
* **Category:** DECLINE
* **Justification:** The Detailed section is a design, and it allows pseudocode and interface sketches (line 333-334). The header list, chunk size and colour tokens are the specification the stylesheet and server are built from, so keeping them here costs little. The 64 KiB chunk value also changes if the owner accepts finding 2.

---

### Finding 12: Two rows share order 4 in the hash table

* **Severity:** Nit
* **Category:** PROPOSE FIX
* **Justification:** `MATCH` and `MISMATCH` are both order 4 (lines 200-201), so the "first matching state" rule (line 192-193) cannot order them. Renumbering the rows 1 to 5 is a one-line change to each row and does not depend on finding 2 being accepted. Apply after finding 1.

**Edit 12a: `MATCH` row (line 200)**

Old:

```
| 4 | `MATCH` | A hash is recorded, the file is on the allowlist, and the hashes are equal | Read and compare |
```

New:

```
| 4 | `MATCH` | A hash is recorded, the file is on the allowlist, and the hashes are equal | Read and compare |
```

**Edit 12b: `MISMATCH` row (line 201)**

Old:

```
| 4 | `MISMATCH` | A hash is recorded, the file is on the allowlist, and the hashes differ | Read and compare |
```

New:

```
| 5 | `MISMATCH` | A hash is recorded, the file is on the allowlist, and the hashes differ | Read and compare |
```

---

### Finding 13: One risk mitigation is not a control; risk table repeats other sections

* **Severity:** Nit
* **Category:** PROPOSE FIX
* **Justification:** The mitigation "Not bounded in v1. The owner must set a target" (line 81) is a status note, not a control, and a reader may take it as one. Replacing it with the real controls that exist in v1 (no cache, reads per request) is a one-line change. The row is kept, so the risk stays visible until the owner sets a target under finding 9.

**Edit 13: Risks & Mitigations row (line 81)**

Old:

```
| Re-reads slow the page as runs grow | Not bounded in v1. The owner must set a target (see Non-Functional Requirements). |
```

New:

```
| Re-reads slow the page as runs grow | No cache; reads happen per request only. The latency target is open (see Non-Functional Requirements). |
```

---

### Finding 14: Legacy contract does not define non-object JSON

* **Severity:** Nit
* **Category:** PROPOSE FIX
* **Justification:** The required-key check (lines 169-173) does not say what happens when the top-level JSON value is not an object or when a key has the wrong type. The reader would otherwise have to guess. One clause closes the gap and matches the existing "unsupported layout" term.

**Edit 14: legacy contract (line 172)**

Old:

```
missing key. The legacy files carry no version field, so key presence is the
```

New:

```
missing key. A top-level JSON value that is not an object, or a required key with the wrong type (for example, `gates` not a list), also makes the run an unsupported layout. The legacy files carry no version field, so key presence is the
```

---

### Finding 15: Test name cited in one place but not in the test list

* **Severity:** Nit
* **Category:** PROPOSE FIX
* **Justification:** The state-table note (line 203) names `test_hashing.test_mismatch_synthetic`, but the test list (test 16, lines 534-540) does not name it. Pointing the note to test 16 keeps one authoritative reference. This edit is harmless if finding 2 is later accepted, because the note is removed then.

**Edit 15: state-table note (line 203)**

Old:

```
The `MISMATCH` case is tested by `test_hashing.test_mismatch_synthetic`. Fixture
```

New:

```
The `MISMATCH` case is tested by test 16 in the Detailed Implementation section (`tests/test_hashing.py`). Fixture
```

---

## Items awaiting the owner

* **Findings 2, 3, 4, 5, 6** (feature removals): confirm each deletion, or keep the feature and let the resolver propose the narrower fix the finding describes.
* **Finding 9**: confirm Q5 is decided; supply the brief's rationale for cited decisions; confirm the stage list.
* **Finding 10**: keep or drop the read retry; pick the CSP string; accept or reject the confinement rewrite.
