# Concepts Brief: Read-only local HTTP viewer for IAP KBM runs

**Author:** ianache (from `user.name` in the global git config; the project itself is not a git repo)
**Date:** 2026-12-05
**Mode:** BRAINSTORM
**Feature concept:** Local, read-only HTTP server, standard library only, run by each user on their own machine, that reads `.iap_kbm/<plugin>/runs/<run>/` in two formats (STD-RUN-001 v0.1.0 and legacy JSON) and reproduces the Claude Design layout (orchestrator/run sidebar, KPIs, task list, detail, gates, evidence with sha256 status, timeline).

## Reviewer Status

| Reviewer | Status | Notes |
| --- | --- | --- |
| `egm-design` | completed | Persona file named in the brief does not exist; reviewer used `design_critic.md` |
| `egm-codebase-details` | completed | Persona read from `codebase_details.md` |
| `egm-zoom-out` | completed | Persona read from `zoom_out.md` |
| `egm-comprehension` | completed | Persona read from `comprehension.md` (as its own file) |
| `egm-implementation-readiness` | completed | Persona read from `implementation_readiness.md` |
| `egm-structural` | completed | Persona read from `structural.md` |
| `egm-inventive-catalyst` | completed | Persona read from `inventive_catalyst.md` |

No reviewer failed, so no retries were needed. The persona file names in the brief did not match the plugin files; each reviewer used the equivalent canonical file.

## Overview

The concept is clear about what it wants to show (run status, gates, evidence, sha256 status) but is not buildable as written. Three things block it:

1. **The "show evidence content only for non-third-party files" rule has no data source.** No file in the real run marks an item as third-party. `state.json` states the policy in prose only, and that prose forbids reading third-party content until a legal basis is documented.
2. **Verifying sha256 reads the bytes of the file.** For third-party evidence, that is itself a read the policy forbids. The real legacy run also has no recorded hashes at all, so there is nothing to verify against.
3. **The STD-RUN-001 branch cannot be built as specified.** The concept requires a standard-library-only stack, but STD-RUN-001 uses YAML, and the standard library has no YAML parser. There is also no YAML sample in the project to test against.

The strongest recommendation from the reviewers: a v1 that is **metadata-only, legacy-JSON-only, localhost-only, GET-only, and default-deny for content**. Everything else becomes a later stage gated by explicit decisions (listed in Key Decisions).

## Analysis

Findings are grouped by theme. Lens names show which reviewers raised each point.

### A. Third-party content and hashing (Blocker)

- **No classifier exists.** `gate-register.json` lists evidence paths as plain strings. `gate-evidence-G1/G2.json` and `state.json` carry no per-file third-party field. Any "non-third-party" rule would need an invented classifier. (design, codebase-details, zoom-out, structural, implementation-readiness, inventive-catalyst)
- **Recommended fix: default-deny.** Show content only for paths on an allowlist the owner writes in a documented config file. Everything else is metadata-only. (structural, implementation-readiness, inventive-catalyst)
- **Derived files are not clean.** `problem-framing.md` and `gate-evidence-G2.json` summarise third-party material (external organisations, Gmail threads). Filename-based classification would be wrong. (design, inventive-catalyst)
- **Hashing reads content.** Recomputing sha256 on third-party files breaks the stated policy even when the content is hidden. For those files, show the declared hash (if any) as "declared, integrity not verified", and never recompute. (zoom-out, inventive-catalyst, implementation-readiness)
- **`state.json` contradicts itself.** `decisions.meet_content_access` authorises reading Meet `.vtt` transcripts, while `decisions.third_party_basis` (option C) and `next_action` forbid reading third-party content until a basis is documented. The UI should follow the stricter rule and show the conflict as a visible banner, not resolve it silently. (inventive-catalyst, structural)
- **Meet transcripts should be treated as third-party by default.** (structural)

### B. Sha256 status in the real run (Blocker for the verification panel)

- The real legacy run has no sha256 fields and no `ledger.yaml` or `tasks/`. Any "verified" state would be fake. (codebase-details, implementation-readiness, inventive-catalyst)
- **Use five distinct states:** `verified`, `mismatch`, `not_recorded` (legacy), `missing_file`, `unreadable`. Show "not recorded" as neutral, never as a pass. (codebase-details)
- Do not compute hashes to fill the gap. (inventive-catalyst)

### C. Stdlib-only versus YAML (Blocker)

- STD-RUN-001 operational records are YAML (`run.yaml`, `plan.yaml`, `ledger.yaml`, `gates.yaml`). Python's standard library has no YAML parser; `tomllib` reads TOML only. (structural, codebase-details, implementation-readiness)
- The real run has no YAML files, so a YAML branch would have no test data here. (implementation-readiness)
- Options: a fail-closed YAML subset parser with fixtures from the pinned spec, or drop YAML from v1 and say so. The reviewers favour dropping it from v1.

### D. Read-only versus action buttons (Major)

- The design shows Iniciar, Enviar a revisión, and Completar. Its footer says read-only. The user chose read-only. (all reviewers)
- **Remove the buttons from the markup, not just disable them.** Serve GET only and add a test that no POST/PUT/PATCH route exists. (design, codebase-details, inventive-catalyst)
- The real `state.json` already contains a `next_action` text. Render it verbatim as "siguiente paso" text instead of any button. (inventive-catalyst)

### E. Localhost server security (Blocker)

- Bind to `127.0.0.1` only, not `0.0.0.0`. (design, codebase-details, implementation-readiness, structural, inventive-catalyst)
- Reject requests whose `Host` header is not `localhost` or `127.0.0.1` (DNS rebinding). Send no CORS headers. (all security-minded reviewers)
- Confine evidence paths: resolve each path and reject anything that escapes the run folder or the project root; reject symlinks. (implementation-readiness)
- Log every content read (timestamp, relative path, outcome, never the content), written outside `.iap_kbm`, so the read-only promise holds. (codebase-details) Note: the log itself can expose third-party paths, so keep it minimal. (codebase-details counter-argument)
- Consider a per-launch random token even for a single-user tool. (design, structural)

### F. Scope and the two-format model (Major)

- **Legacy-only v1.** The only real data is legacy JSON. Build the STD-RUN-001 reader later, against a pinned fixture. (zoom-out, codebase-details, implementation-readiness)
- **One canonical model with an adapter per format.** Each UI field has an availability flag. Legacy adapters show "not available in legacy" instead of inventing data. (structural, inventive-catalyst)
- **Legacy maps to gates, not tasks.** The legacy run has no `tasks/`, so label the gate list as gates and do not call it a task list. (inventive-catalyst)
- **The full visual replica is not the core value.** Six panels, a KPI strip, and a timeline are mostly empty or fake for one legacy run. Treat the design as a loose layout reference, not a pixel target. (zoom-out)
- **Static export may be enough.** A stdlib script that writes one HTML file gives the same read-only view with no port, no request handling, and no rebinding surface. Add a live server only if refresh is needed. (zoom-out, comprehension, structural)

### G. Data truth and operational behaviour (Major)

- **Source disagreements appear in the real run.** The design reviewer reports `gate-evidence-G2.json` says a transcript sample of N=3, while `gate-register.json` says N=1, and ~9,900 Gmail threads are referenced while 25 are sampled. The viewer should show the source file and line for each value and flag mismatches, not show one value. (design) These were reported by a reviewer and were not re-verified in this brief.
- **Health endpoint.** Report detected format, file list, parse errors with file and line, and load time. Tolerate a truncated last line in `events.jsonl` and report it as a warning. (codebase-details)
- **Torn reads.** run_core may write `state.json` while the server reads it. Retry on JSON parse error and show "updating", not an error. (implementation-readiness)
- **Freshness.** Show "last loaded" and file mtimes. Offer a manual reload, not a file watcher. (codebase-details)
- **Unknown schema versions** should fail closed with a visible message, and show raw JSON rather than guessing. (structural, implementation-readiness)

### H. Terms, references, and fixtures (Major)

- Core terms are undefined for a newcomer: run, gate, Tx, STD-RUN-001, legacy, evidence, plugin, orquestador, run_core, solution-ideation. Add a glossary of 6-10 lines and a path to the spec. (comprehension)
- No problem statement or user story. State what the owner decides or checks with this viewer, and one success case. (comprehension)
- The design canvas (claude.ai URL and `project/Main.dc.html`) is not in the repo. Export the layout as static HTML/CSS or screenshots, and name it as the reference. (design, comprehension, implementation-readiness)
- The design's sample data (`ddd-domain-design / demo-1`) does not match the real run (`okf-personal-km-20261204`). Use the real run as the fixture. Never copy real third-party-derived evidence into the repo; build synthetic fixtures. (design, zoom-out, structural)
- No acceptance tests are defined. Minimum set: legacy run renders gates with CONDITIONAL and approved states; hash status for a file with no reference reads "not recorded"; a traversal request returns 403 or 404; a third-party file shows path only; the server writes nothing to the run folder. (implementation-readiness)

### I. Upstream spec coupling (Major)

- The concept cites `ianache/ia-plugins-marketplace` and pins only "v0.1.0". The codebase-details reviewer found a local copy of STD-RUN-001 at `C:/Users/ilver/.claude/plugins/marketplaces/IA-plugins-catalog/plugins/STD-RUN-001-v0.1.0.md`. The clone folder name does not match the repo name in the concept, so the origin is unconfirmed. `run_core.py` was not read by any reviewer.
- Pin the spec by commit, vendor the schema fixtures, and fail closed on unknown `schema_version`. (structural, implementation-readiness)

### J. Other notes (Nit)

- Legacy field names (`current_gate`, `approved`, `outcome` with CONDITIONAL/PENDING) need an explicit mapping table to the STD names. (implementation-readiness)
- Which plugins are listed (all, or one selected) is not stated. (comprehension)

## Goals vs. Non-Goals

**Goals (v1)**

- Read-only view of run status, gates with outcome and `next_action` text, and the legacy file set.
- Evidence list with path and a five-state hash status. Hashes are computed only for non-third-party files, and never for files on a third-party basis.
- Localhost only (127.0.0.1), GET only, strict Host check, path confinement.
- Default-deny content: no content is shown unless the owner's allowlist names the file and the file is non-third-party.
- Standard library only. Acceptance tests against the real legacy run and synthetic fixtures.

**Non-Goals**

- Any write, any button that changes a run, any run_core trigger.
- Multi-user authentication (out of scope, as stated).
- Showing evidence content of third-party material.
- Recomputing hashes for third-party files.
- Pixel-level reproduction of the design canvas.
- YAML/STD-RUN-001 support in v1, unless the spec is pinned and a parser decision is made.
- File watchers or live push updates.
- Copying real run evidence into the repo as test fixtures.

## Alternatives Weighed

| Option | What it is | Assessment |
| --- | --- | --- |
| A. Concept as written | Live server, both formats, full replica, content view | Not buildable as written: no classifier, no YAML parser, hash policy conflict, no test data for STD |
| B. Live server, legacy-only, metadata-only, default-deny (recommended) | Localhost GET-only page over legacy JSON, adapter boundary for STD later | Fits the policy and the real data; smallest surface; loses the content view and STD support until later |
| C. Static HTML export | Script writes one HTML file from the run folder | Same read-only value with no server, no port, no rebinding surface; loses live refresh; user must regenerate |
| D. CLI validator | Prints the five hash states and parse errors, exits non-zero on errors | Least surface and fits debugging needs; no visual layout, which the user asked for |
| E. Live server with hand-written YAML | Full STD support via custom parser | High fragility risk; no real STD sample to test against; contradicts the spirit of a simple stdlib tool |

Recommended path: **B**, with **C** as a fallback if the owner does not want a running server. **D** can be built first as a diagnostic step because it is cheap and tests the parsers.

## Key Decisions & Staging for Next Steps

### Accepted by the owner (2026-12-05)

- **v1 scope:** legacy JSON only, metadata only, default-deny content, localhost GET-only server (decisions 1, 4 and 5 below, with the recommended answers).
- **Buttons:** removed, not disabled; `next_action` shown as text (decision 6).
- Reader for STD-RUN-001 (YAML) postponed to Stage 4.

### Decisions still open for the owner

1. **Metadata-only v1?** Accepted: yes.
2. **Allowlist.** Who maintains the list of files whose content may be shown, and in what format (config file path)?
3. **Meet transcripts.** Is there a documented legal basis? Resolve the `state.json` contradiction before any content view.
4. **Server or static export?** Recommended: server (B), with static export (C) as fallback.
5. **YAML.** Drop YAML from v1 (recommended), or allow a dependency. Dropping it keeps the stdlib-only constraint.
6. **Buttons.** Confirm removal, not disabling, and that `next_action` is shown as text.
7. **Upstream source.** Confirm which repo and commit is authoritative for STD-RUN-001 and `run_core.py`.
8. **Design reference.** Export the design layout into the repo as the reference.

### Staging

- **Stage 0 (no code):** Decisions 1-8 above. Add the glossary and the acceptance test list. Pin the spec.
- **Stage 1:** Legacy JSON adapter and canonical model. Run it against the real `okf-personal-km-20261204` run. CLI diagnostic (option D) with the five hash states and parse errors. Read-only, no content.
- **Stage 2:** Localhost GET-only server with security tests (Host header, traversal, no write methods). Static layout from the design export, using the real run's fields. Health endpoint.
- **Stage 3:** Evidence content view, only for allowlisted non-third-party files and only after a documented basis exists. Access log outside the run folder.
- **Stage 4:** STD-RUN-001 adapter, built against a pinned fixture from the spec, with an explicit YAML decision from Stage 0.

## Ideal Final Result

A single standard-library Python script that the owner runs locally. It binds to 127.0.0.1, accepts GET requests only, and rejects non-local Host headers. It reads `.iap_kbm/<plugin>/runs/<run>/` and shows:

- A sidebar of orchestrators and runs.
- KPIs computed from real fields only.
- Gates with outcome and `next_action` text rendered verbatim. No buttons.
- For legacy runs, the gate list labelled as gates, with no invented tasks.
- Evidence list with path and one of five hash states. Hashes are never recomputed for third-party files, and "not recorded" is never shown as a pass.
- Content only for files on the owner's allowlist that are not third-party. Otherwise metadata only.
- A health panel with detected format, file list, parse errors with file and line, and the load time.
- A timeline built from dates in the real run files.
- Visible banners for source disagreements and for the `state.json` policy conflict.

Tests: acceptance tests against the real legacy run and synthetic fixtures; security tests for the Host header, path traversal, symlinks, and absence of write methods; a check that the server writes nothing into the run folder.

## Open Risks

- **Legal basis is undocumented.** The `state.json` policy and its own Meet-access decision conflict. Any content feature is blocked until this is resolved.
- **Upstream spec is unverified.** The repo name does not match the local clone; `run_core.py` was not read. STD-RUN-001 details in this brief come from the local spec file only.
- **Design source is unreachable.** Layout claims are unverified; the claude.ai URL was not fetched.
- **Data disagreements in the real run** (N counts, thread counts) are unexplained and may confuse the owner.
- **Allowlist burden.** Default-deny is safe but means the owner maintains a list by hand.
- **Access log could leak paths.** A content-read log may itself reveal third-party file names; keep it minimal.
- **Torn reads and stale data** while run_core is writing.
- **The user asked for content, and this brief recommends against it in v1.** The owner may reject that cut; that is a decision, not a silent scope change.

## Counter-Arguments Recorded

1. **Static export beats a live server** for a single-user, read-only tool with no refresh need (zoom-out, comprehension, structural).
2. **Metadata-only is the lawful and most useful cut.** Content is the part the rules block, so most of the value comes from gates, status, and hashes (inventive-catalyst, implementation-readiness, zoom-out).
3. **Legacy may be retired.** Building a legacy-only reader could mean rework; the adapter boundary limits that cost (zoom-out).
4. **A custom YAML parser is more risk than value.** Either drop YAML or accept one named dependency and drop the stdlib-only claim (structural, implementation-readiness).
5. **A CLI validator may be enough.** Single-user, no telemetry: a validator with the same status states meets the debugging need with far less surface (codebase-details).

---

## Decisions taken during egm-draft (2026-12-05)

These supersede the matching open items above. The design document is
`docs/designs/iap-kbm-run-viewer-design.md`.

*   **Allowlist (Q1):** JSON file `viewer-allowlist.json` at the project root,
    outside `.iap_kbm/`. Starts empty until the Meet legal basis (Q2) is documented.
*   **Rendering (D2):** server-rendered HTML with no JavaScript. Replaces any
    implied client-side JavaScript in the brief.
*   **Legacy layouts (D3):** only the `solution-ideation` layout
    (`execution-plan.json`, `gate-register.json`, `state.json`). Other runs show
    "unsupported layout".
*   **CLI diagnostic:** `iap_kbm_viewer/diagnose.py` is part of v1 (Stage 1).
*   **No conflict banner in v1:** the viewer shows stored values only. A
    keyword-based warning was removed because it would reintroduce a classifier.
    The `state.json` contradiction (Q2) is listed in the README instead.
*   **Hash policy:** six ordered states. Recorded hashes come from
    `viewer-hashes.json` at the project root (owner-maintained; absent in v1, so
    every entry shows `NOT_RECORDED`). Hashes are read only for allowlisted files.
    Evidence paths are relative to the project root. See the design document.
*   **Stylesheet:** the CSS is a constant in `views.py`, served at `/style.css`.
    No static folder.
