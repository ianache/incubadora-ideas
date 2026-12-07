# Comprehension Report: Stage 6

**Target:** `docs/designs/iap-kbm-run-viewer-design.md` (554 lines)
**Ranges:** FeatureRange 1-281, DetailedRange 282-553
**Reviewer:** `egm-comprehension` (no document standard applied)
**Note:** The subagent could not write files (no write tool). This report was saved by the main session from the subagent's returned text, without changes.

**Findings count:** 31 (Blockers 3, Majors 17, Nits 11)

---

# FeatureRange paraphrase (lines 1-281)

**What this proposes:** A local, read-only web page, run by each user on their own machine, that shows the state of "runs" created by orchestrator plugins under `.iap_kbm/`. For each run it shows status, current gate, approved gates, `next_action`, blocking reasons, each gate's outcome and note, the evidence file paths, a hash state per evidence file, and a timeline. The page never changes anything and makes no call to `run_core`. Third-party material (Meet transcripts, synced email) must not be displayed in v1. Content may be shown only for files that an owner allowlist names and that are not third-party; otherwise only metadata is shown. The server binds to 127.0.0.1, serves GET only, rejects non-local Host headers, uses only the Python standard library, and must pass acceptance tests on the real legacy run `okf-personal-km-20261204` and on synthetic fixtures. YAML (STD-RUN-001) is out of v1.

**How the existing system works, per this document:** Runs are folders of JSON and YAML files. The owner currently opens `state.json`, `gate-register.json` and evidence paths by hand. The document says `state.json` holds a prose rule about third-party content and also contradicts itself on Meet transcripts (lines 33-34, 78-81), but it never quotes that rule or the contradicting keys. The real run has no recorded hashes. Gate outcomes such as `CONDITIONAL` and the meaning of gates G0-G2 are used but never explained.

# DetailedRange paraphrase (lines 282-553)

**What this proposes:** Twenty files in a package `iap_kbm_viewer/` (CLI, HTTP server, path confinement, discovery, legacy JSON reader, model, allowlist, hashing, HTML views, CSS, README, example allowlist, a `diagnose.py` CLI) plus unit, security and acceptance tests. The allowlist is a JSON file `viewer-allowlist.json` at the project root with shape `{"allow": [relative paths under .iap_kbm]}`, empty in v1. Requests are checked for method and Host header, routed to HTML views with strict escaping, and a CSP is applied. Evidence hash states are computed in order: not allowlisted gives NOT_CHECKED without opening the file; absent gives MISSING; no recorded hash gives NOT_RECORDED; otherwise the file is read in 64 KiB chunks for MATCH or MISMATCH.

**How the existing system works, per this document:** Discovery lists plugin folders and their `runs/` children. A run is "legacy-solution-ideation" if it has `execution-plan.json`, `gate-register.json` and `state.json`, otherwise "unsupported". The legacy reader maps those three JSON files into a Run/Gate/Evidence/Timeline model. Acceptance tests render the real run and assert that a sha256 digest of every file under the run folder is unchanged.

---

# Findings

## Blockers

**1. [Blocker] Lines 33-34, 53-54, 147-148, 172, 175, 183-186, 267-268: "third-party" is never defined and is used as two different criteria.**
The document says no file is marked third-party and the classification has no data source (33-34). Goals (53-54) and Non-functional (267-268) say third-party content is not read. The hash table says MATCH applies to a "Non-third-party file" (172), and NOT_CHECKED applies to "Third-party or not allowlisted" (175). Decision D1 (183-185) says only the allowlist matters. A reader cannot tell whether a file that is not allowlisted but is not third-party gets content, a hash, or NOT_CHECKED. The rule that decides "is it third-party" is missing.

**2. [Blocker] Lines 36-37, 174, 407-412: the location and format of a "recorded hash" are never given.**
MATCH and MISMATCH depend on "a recorded hash" (172-173, 411-412). The document never names the run file that holds the hash, its JSON key, its encoding (hex case, `sha256:` prefix), or whether it is per evidence entry or per gate. The real run has none, and test 16 (line 491) needs a fixture with one. An implementer cannot write `hashing.py` or the fixture from this text.

**3. [Blocker] Lines 346-348 vs 292 and 398-400: `safe_join` rejects path separators, but allowlist entries are multi-segment paths.**
`safe_join` "rejects ... parts with a path separator or drive letter" (346-348). The allowlist format is `"<relative path under .iap_kbm>"` (292), and each entry "is resolved with `safe_join` under `.iap_kbm/`" (399-400). An entry such as `solution-ideation/runs/<run>/x.md` cannot pass `safe_join` as written. The two rules conflict.

## Major

**4. [Major] Lines 53-54, 226-227, 264-279: the content view is both a goal and not designed.**
Goal 53-54 says content is shown when allowlisted and not third-party. Alternative B (226-227) says v1 "Loses the content view". The allowlist stays empty (75-77, 293) and Q2 is open. `views.py` (418-425) lists no content view, and there is no route for content. The reader cannot tell whether content display is in v1.

**5. [Major] Lines 78-81: the Q2 contradiction is asserted, not shown.**
Q2 names `decisions.meet_content_access`, `third_party_basis`, and `next_action`, but never quotes their values. Lines 33-34 likewise say the rule "exists only as prose in `state.json`" and never quote it. A reader cannot check the contradiction or know which key the viewer reads.

**6. [Major] Lines 43-45 vs 374-375: gate fields do not match.**
Goals (43-45) say each gate shows "id, label, outcome, and note". Mapping (374-375) lists "id, name, outcome, approved, issues, evidence paths" from `gate-register.json` `gates[]`. The document uses `label` and `name` for the same thing, and `note` appears nowhere in the mapping. The actual JSON key names for gates, `state.json` fields and `execution-plan.json` fields are never given. Only `evidence_paths` appears in code font.

**7. [Major] Lines 383-384 vs 481-483: a missing field is "null shown as 'not in file'" or "KPI not shown"?**
Line 383-384 says a missing field becomes `null` and is shown as "not in file". Test 15 (lines 481-483) says "a KPI is not shown when its source field is absent". The rule for missing KPI sources is contradictory.

**8. [Major] Lines 98-102 and 37-38, 46-47, 26-28: gate and run concepts are never explained.**
"Gate", "current gate", "approved gate", G0/G1/G2, and outcome values `CONDITIONAL` and `IN_PROGRESS` are used throughout with no definition. The reader is not told whether a gate is a step, a review checkpoint, or something else, or what "approved" means. Line 100-101 says G0 is "approved" and also "CONDITIONAL in its issues", which is unclear.

**9. [Major] Lines 11, 17, 60, 88, 138, 231, 259, 521: "orchestrator", "run_core", "the brief", "IAP", "KBM" are undefined.**
The title's acronyms are never expanded. "run_core" is named as something the page must not call (17-18, 60) but is never described. "The brief" is cited as the authority for at least five decisions (88, 137, 231, 259, 521), yet it is not in the document or linked. The same applies to "the brainstorm" (30) and `docs/designs/iap-kbm-run-viewer.md` (208), which the Alternatives section depends on.

**10. [Major] Lines 260, 275, 521, and other references: stage numbering is never defined.**
"Stage 4" (260), "Stage 2 acceptance" (275), "Stage 1 of the brief" (521). The document does not say what the stages are or where they are listed, so "Stage 2 acceptance" cannot be checked. The latency target is blank for the same reason (273-275).

**11. [Major] Lines 75-77 vs 183-186 vs 289-290: allowlist status is stated three ways.**
Q1 says "Partly decided", with format and location decided but the list open (75-77). D1 says "Decided: global allowlist" but then "The file format and location are still open (Q1)" (183-186). The Detailed section says "decided" for format and location (289-293). A reader cannot tell which is current.

**12. [Major] Lines 87-88 vs 52, 68-69: Q5 is open, but YAML is already out of scope.**
Q5 asks whether to "Drop YAML from v1 ... or accept one named parser dependency". Line 52 says "Use only the Python standard library", and non-goal 68-69 says YAML is not read in v1. Q5 is written as open even though the Non-goals treat it as decided.

**13. [Major] Lines 149-151, 340-346 vs 377-378, 176: evidence path base directory is never defined.**
Evidence entries are "each path listed in a gate's `evidence_paths`" (377-378). The document does not say whether these are relative to `.iap_kbm/`, to the run folder, to the project root, or are absolute. MISSING ("absent on disk", 176) and `safe_join` (142-144) both depend on this base. Without it, the hash state cannot be computed.

**14. [Major] Lines 407-411 vs 172-176: hash state precedence is not stated.**
A file that is not allowlisted and absent on disk could be NOT_CHECKED (its rule is "without opening the file") or MISSING ("Any file"). A file that is not allowlisted with no recorded hash could be NOT_CHECKED or NOT_RECORDED. The table (172-176) has no order. The order that matters is only implied by the sequence of sentences in 407-411.

**15. [Major] Lines 372-376 vs 418-425: scenario, objective and sources are mapped but never displayed.**
Scenario (372), objective and sources (376) are read into the model. The view list (418-425) has no place for them. The reader cannot tell whether they must appear on the page.

**16. [Major] Lines 360 vs 192-193: format detection is by file names, not plugin name.**
D3 (192-193) says the reader understands "the `solution-ideation` layout". Discovery (360) labels a run `legacy-solution-ideation` if it contains the three file names, regardless of plugin. A three-file run under another plugin would be read as legacy. The document does not say whether that is intended.

**17. [Major] Lines 366-370 vs 113-116: behavior when a legacy file has valid JSON but wrong shape, or a missing key, is undefined.**
CUJ 3 (113-116) says "the rest of the page still renders" after a syntax error. The reader spec (368-370) covers only `json.JSONDecodeError`. A top-level array, a `gates` key that is not a list, or an absent `gates` key has no defined behavior.

**18. [Major] Lines 508-509, 65, 175, 267-268: the acceptance test digests third-party files.**
The acceptance test records "a sha256 digest of every file under the run folder" (508-509). The run folder may contain Meet transcripts or synced email, which the document says must not be read or hashed (65, 175, 267-268). The test would read third-party content to prove the read-only rule. The document does not exempt this.

**19. [Major] Lines 421-422, 418-419, 441-445, 66-67: the layout is "the design" and "the design canvas", which the reader does not have.**
The views must follow "the layout of the design" (418-419). Colours are given (441-443), but "badge colours" have no values (444). "Gates are labelled as gates, never as tasks" (421-422) implies a design-file label the reader cannot see. Q4 (85-86) asks whether to export the design, so it is not in the repository. An implementer cannot reproduce the layout from this text.

**20. [Major] Lines 226-227 and 228-231: Alternative B and the FeatureRange goals disagree on v1 scope.**
Same concern as item 4, but for the decision record: Alternative B is "chosen" (223) and drops the content view, while Goals (53-54) list it. The Non-functional section (266-272) does not mention content either.

## Nit

**21. [Nit] Lines 145-146 vs 271-272: the access log location.**
Line 145-146 says the log "goes outside the run folders", which implies a file. Line 271-272 says it goes to stderr only and no log file exists in v1.

**22. [Nit] Lines 113 and 116: "the diagnostic" and "health panel" are used before they are introduced.**
They appear in CUJ 3 (113-116) and are first described later (249-251, 423-425, 519-531).

**23. [Nit] Lines 311-315 vs 310: `--host` is refused but not defined as an option.**
Parsing is listed as `--project` and `--port` only (310). The text then says "Refuses any `--host` value other than `127.0.0.1`". The reader cannot tell whether `--host` is an accepted flag, an unknown-argument error, or a rejected value. The exit code for refusal is not stated.

**24. [Nit] Lines 311-312: the port-in-use case is not covered.**
The server binds to a default port of 8765 (311). What happens if the port is busy is not stated.

**25. [Nit] Lines 294-296: the Python 3.10 rationale relies on the project's `__pycache__`.**
"The project's `__pycache__` files are CPython 3.13" is the only evidence given. A reader does not know these files exist or why they matter.

**26. [Nit] Lines 120-123 and 426-433: the keyword banner is named but its term list is in the Detailed section only, and "contradiction 2" is undefined.**
The "decided, contradiction 2" label (426) points to an undefined list. CUJ 4 (120-123) describes only one term. The FeatureRange does not state the banner as a requirement.

**27. [Nit] Lines 521-522: "contradiction 1" is undefined.**
"Added to v1 by owner decision on contradiction 1" refers to a list the reader does not have.

**28. [Nit] Lines 97, 505-507: the acceptance test hard-codes live run values.**
The test asserts `IN_PROGRESS`, current gate G2 and approved G0/G1, so it will fail as soon as the owner advances the run. The document does not say whether the test should skip when the real run is absent.

**29. [Nit] Lines 334-336 and 189-190: the URL scheme for the run page depends on plugin and run names being valid.**
Plugin and run names must match a pattern (350-351), but the route handling for an invalid name (400 or 404) is not stated. Query string handling is also not described.

**30. [Nit] Lines 441-447: "badge colours" have no values.**
See item 19. Listed separately so it can be fixed on its own.

**31. [Nit] Lines 285-289 and 455-458: example allowlist is empty.**
`viewer-allowlist.example.json` is `{"allow": []}` (459-462). Because the entry format is unclear (items 3 and 13), a reader cannot write a sample entry. The valid-entry unit test (476) has no example to test against.

---

Gaps the document does not fill (no outside lookup performed): the brief, the brainstorm file, the design canvas, `run_core.py`, STD-RUN-001, the shape and key names of `state.json`, `gate-register.json` and `execution-plan.json`, the stage plan, and the real run folder contents.
