# IAP KBM Run Viewer

*   **Author:** ianache
*   **Status:** Draft
*   **Date:** 2026-12-05

--------------------------------------------------------------------------------

## Overview

A local, read-only web page that shows the runs created by the orchestrator
plugins under `.iap_kbm/`. Each user runs it on their own machine. It reads the
run files and shows the run status, the gates with their outcomes and next
actions, the list of files each run produced, and the hash status of the
evidence files.

The page does not change anything. It does not start tasks, approve gates, or
call `run_core`. Every action stays in the terminal.

## The Problem

Runs live as folders of JSON and YAML files. To learn where a run stands, the
owner must open `state.json`, `gate-register.json`, and the evidence paths by
hand. Gate decisions and "next action" notes are spread across several files, so
the current state is easy to misread.

The v1 problem is narrow: make the state of each run readable at a glance,
without adding a write path and without displaying third-party content.

The brainstorm found three blockers. They shape the scope below:

1. The rule "show evidence content only for non-third-party files" has no data
   source. No file marks an item as third-party. The rule exists only as prose in
   `state.json`.
2. Checking a sha256 hash means reading the file. For third-party files, that
   read is forbidden by the same policy. The real legacy run has no recorded
   hashes, so there is nothing to check against.
3. The STD-RUN-001 format uses YAML. The Python standard library cannot parse
   YAML, so a stdlib-only reader cannot support that format without a decision.

## Goals

*   Show, for each run under `.iap_kbm/<plugin>/runs/<run>/`: status, current
    gate, approved gates, `next_action`, and blocking reasons.
*   Show each gate with its id, label, outcome, and note, using the values in
    the files as written.
*   Show the list of evidence paths for each run, with one of five hash states
    (see Technical Plan).
*   Show a timeline built only from dates that appear in the run files.
*   Run on `127.0.0.1` only, serve GET requests only, and reject requests whose
    Host header is not local.
*   Use only the Python standard library.
*   Show content only when the owner's allowlist names the file and the file is
    not third-party. Otherwise show metadata only.
*   Pass acceptance tests against the real legacy run
    (`okf-personal-km-20261204`) and against synthetic fixtures.

## Non-Goals

*   Any write to a run, any button that changes run state, and any call to
    `run_core`.
*   Multi-user access, login, or remote access.
*   Displaying the content of third-party material, including Meet transcripts
    and synced email, in v1.
*   Recomputing hashes for third-party files.
*   Reproducing the design canvas pixel by pixel. The layout follows the design;
    the styling does not have to match exactly.
*   Reading STD-RUN-001 (YAML) in v1. This waits for a parser decision and a
    pinned spec.
*   Live updates, file watchers, or push refresh. The owner reloads the page.
*   Copying real run evidence into the repository as test fixtures.

## Open Questions

*   **Q1: Allowlist. Partly decided.** Format and location are decided: JSON at
    the project root (see Detailed Implementation). Still open: the list itself
    stays empty until the legal basis for Meet transcripts (Q2) is documented.
*   **Q2: Meet transcripts.** Is there a documented legal basis for reading
    them? `state.json` contradicts itself: `decisions.meet_content_access`
    authorizes reading them, while `third_party_basis` and `next_action` forbid
    it. Until this is resolved, the viewer follows the stricter rule.
*   **Q3: Upstream source.** Which repository and commit are authoritative for
    STD-RUN-001 and `run_core.py`? The spec was read from
    `ianache/ia-plugins-marketplace` on GitHub. `run_core.py` was not read.
*   **Q4: Design reference.** Should the design layout be exported into the
    repository as the visual reference?
*   **Q5: YAML.** Drop YAML from v1 (the brief's recommendation), or accept one
    named parser dependency? Accepting a dependency breaks the stdlib-only goal.

--------------------------------------------------------------------------------

## Technical Plan (Architecture)

### Fixed by the brief (v1)

*   **Standard library only.** No third-party packages.
*   **Local only.** The server binds to `127.0.0.1`. It rejects any request
    whose Host header is not `127.0.0.1:<port>` or `localhost:<port>`. This
    blocks DNS rebinding.
*   **GET only.** Any other method returns 405. The server has no route that
    writes to disk.
*   **Path confinement.** Every path is resolved against
    `.iap_kbm/`. Symlinks that leave that root are rejected. Path segments that
    contain `..` are rejected.
*   **Read-only.** The server never creates, edits, or deletes files under
    `.iap_kbm/`. Its access log goes outside the run folders.
*   **Metadata by default.** No file content is returned unless the allowlist
    names it and it is not third-party (see Open Question Q1).

### Data flow

```text
 browser (127.0.0.1:<port>)
     |  GET only, Host checked
     v
 HTTP handler  --route-->  view layer (HTML text, html.escape on all values)
     |                          ^
     v                          |
 run reader  -->  canonical model (Run, Gate, Evidence, Event)
     |                          ^
     v                          |
 legacy JSON files under .iap_kbm/<plugin>/runs/<run>/
```

### Five hash states

Each evidence entry shows exactly one of these states. The viewer never shows
"not recorded" as a pass.

| State | Meaning | When it appears |
| --- | --- | --- |
| `MATCH` | Recorded hash equals the computed hash | Non-third-party file, hash recorded, file present |
| `MISMATCH` | Recorded hash differs from the computed hash | Non-third-party file, hash recorded, file changed |
| `NOT_RECORDED` | The run file has no hash for this entry | Any file; the real legacy run has no hashes |
| `NOT_CHECKED` | The viewer did not read the file | Third-party or not allowlisted; hash not computed |
| `MISSING` | The run lists the file, but it is absent on disk | Any file |

### Decisions the owner must make

Each decision below has more than one defensible answer. The draft does not
pick one. The owner chooses through a single-select gate, one decision at a time.

*   **D1. Source of the third-party and hash policy. Decided: global allowlist.**
    The owner keeps one configuration file that lists the files the viewer may
    read and hash. Any file not on the list is not read and shows `NOT_CHECKED`.
    The file format and location are still open (Q1).
*   **D2. Rendering model. Decided: server-rendered HTML, no JavaScript.** Each
    GET returns a complete HTML page. All values are escaped on output. Sidebar
    and row selection are plain links. The design's row selection becomes
    navigation to a detail URL.
*   **D3. Legacy format coverage. Decided: only the real layout.** The reader
    understands the `solution-ideation` layout: `execution-plan.json`,
    `gate-register.json`, and `state.json`. Any other run shows "unsupported
    layout" and lists its file names. The `run_core.py` legacy adapters are not
    read in v1.

### Target Layout

*   `src/`: the reader, model, and HTTP handler (exact file list in the
    Detailed Implementation section, after the decisions).
*   `tests/`: acceptance tests against the real legacy run and synthetic
    fixtures.

--------------------------------------------------------------------------------

## Alternatives Considered

The alternatives below come from the brainstorm (see `docs/designs/iap-kbm-run-viewer.md`,
section "Alternatives Weighed"). None was rejected by a maintainer. Each entry
states the technical reason. The owner accepted v1 after reviewing them.

### Alternative A: Concept as written (live server, both formats, full replica, content view)

*   **Pros**: Matches the original request one-to-one, including STD-RUN-001 and
    content viewing.
*   **Cons**: Not buildable as specified. It needs a YAML parser the standard
    library does not have, a third-party classifier that has no data source, and
    reads of third-party content that the run's own policy forbids. There is no
    YAML sample in the project to test against.
*   **Reason for Rejection**: Its policy requirement conflicts with `state.json`,
    and its format requirement conflicts with the stdlib-only constraint.

### Alternative B: Live server, legacy JSON only, metadata only, default-deny (chosen)

*   **Pros**: Fits the policy and the real data. Smallest attack surface of the
    live options. Standard library only.
*   **Cons**: Loses the content view and STD-RUN-001 support until a later stage.
    Needs a server process running.
*   **Reason for Rejection**: Not rejected. This is the chosen design for v1.

### Alternative C: Static HTML export

*   **Pros**: Same read-only value with no port and no DNS-rebinding surface. No
    server process.
*   **Cons**: No live refresh; the owner must regenerate the files after each
    run change. The output folder must sit outside `.iap_kbm/`, or it counts as a
    write to the run.
*   **Reason for Rejection**: Not chosen for v1. The brief recommended the live
    server, and the owner accepted v1 with a server and decision D2 (server-rendered
    HTML). Static export remains the fallback if the owner later does not want a
    running process.

### Alternative D: CLI validator

*   **Pros**: Smallest surface. Prints the five hash states and parse errors with
    file and line, and exits non-zero on errors. Good for testing the parsers.
*   **Cons**: No visual layout. The owner asked for a web page.
*   **Reason for Rejection**: Not chosen for v1 as the product, because the owner
    asked for a web page. It is included in v1 as a companion tool,
    `iap_kbm_viewer/diagnose.py` (see Detailed Implementation, file 20), because
    it is cheap and tests the reader.

### Alternative E: Live server with a hand-written YAML parser

*   **Pros**: Full STD-RUN-001 support without a dependency.
*   **Cons**: High fragility. There is no real STD sample to test against, and a
    hand-written YAML parser that handles only part of the spec gives false
    confidence.
*   **Reason for Rejection**: Not chosen for v1. The brief defers STD support to
    Stage 4, after a pinned spec and a parser decision.

--------------------------------------------------------------------------------

## Detailed Implementation Plan

Design only. No production file is created by this draft. Pseudocode and
interface sketches are allowed; implementation code is not.

### Decisions recorded in this section

*   **Allowlist (Q1, format and location): decided.** A JSON file at the project
    root, `viewer-allowlist.json`, outside `.iap_kbm/`. The file format is
    `{"allow": ["<relative path under .iap_kbm>", ...]}`. Missing file or empty
    list means nothing is read. The legal basis for Meet transcripts (Q2) is
    still open, so the list stays empty until Q2 is resolved.
*   **Minimum Python: 3.10.** Mechanical choice. The project's `__pycache__`
    files are CPython 3.13, so 3.10 is a floor that the local runtime meets. The
    code uses no 3.11+ standard-library module (`tomllib` is not used because the
    allowlist is JSON).
*   **Tests use `unittest`.** `pytest` is not in the standard library, so it is
    not used.
*   **Package name: `iap_kbm_viewer`.** Mechanical choice; it sits at the project
    root next to `.iap_kbm/`.
*   **Project root:** the current working directory when the command starts, or
    `--project <path>`.

### Target Files to Create

#### 1. `iap_kbm_viewer/__main__.py` (Create)

*   **Type / Scope**: CLI entry point.
*   **Proposed Changes**: Parses `--project` (default: current directory) and
    `--port` (default 8765). Computes `<project>/.iap_kbm` and the allowlist
    path. Builds the server bound to `127.0.0.1` and calls `serve_forever()`.
    Exits with code 2 if `.iap_kbm/` does not exist. Refuses any `--host` value
    other than `127.0.0.1`; there is no option to bind elsewhere in v1.
*   **Rationale**: Single place where the bind address is fixed, so the
    local-only rule cannot be changed by a flag.

#### 2. `iap_kbm_viewer/server.py` (Create)

*   **Type / Scope**: HTTP layer on `http.server.ThreadingHTTPServer`.
*   **Proposed Changes**:
    *   Pseudocode for every request:
        ```text
        if method != GET:                 respond 405, Allow: GET
        if Host not in {127.0.0.1:port, localhost:port}: respond 400
        route = match(path)               // unknown -> 404
        body = route.handler(...)         // returns HTML text or static file
        respond 200 with headers below
        ```
    *   Headers on every response: `Content-Security-Policy: default-src 'none';
        style-src 'self'; img-src 'none'`, `X-Content-Type-Options: nosniff`,
        `X-Frame-Options: DENY`, `Cache-Control: no-store`, `Referrer-Policy:
        no-referrer`.
    *   Routes: `GET /` (orchestrator list), `GET /plugins/<plugin>` (runs of one
        plugin), `GET /runs/<plugin>/<run>` (run page), `GET /static/style.css`.
        Any other path is 404.
    *   Overrides `log_message` to write one line per request to stderr. No log
        file in v1.
*   **Rationale**: Host and method checks are the defence against DNS rebinding
    and writes from other local pages. The CSP forbids script, so a rendering bug
    cannot run code in the page.

#### 3. `iap_kbm_viewer/paths.py` (Create)

*   **Type / Scope**: Path confinement.
*   **Proposed Changes**: `safe_join(root, *parts) -> Path`. Rejects empty
    parts, `.`, `..`, parts with a path separator or drive letter, and any
    component that is a symlink. After joining, it resolves the result and checks
    it is inside `root.resolve()`. Plugin and run names must also match
    `[A-Za-z0-9][A-Za-z0-9._-]{0,127}`.
*   **Rationale**: Route parameters come from the URL. Every filesystem access
    goes through this function.

#### 4. `iap_kbm_viewer/discovery.py` (Create)

*   **Type / Scope**: Finds plugins and runs.
*   **Proposed Changes**: Lists directories under `.iap_kbm/` (plugins), then
    `runs/` under each plugin (runs). Skips entries that are not directories or
    are symlinks. Reports a run's format as `legacy-solution-ideation` when it
    contains `execution-plan.json`, `gate-register.json` and `state.json`, and
    as `unsupported` otherwise, with its file names.
*   **Rationale**: Format detection is separate from parsing, so unsupported runs
    still appear in the list.

#### 5. `iap_kbm_viewer/legacy_reader.py` (Create)

*   **Type / Scope**: Reader for the one supported legacy layout (D3).
*   **Proposed Changes**: Reads `state.json`, `gate-register.json` and
    `execution-plan.json` with `json.load`. Maps them into the model below. On
    `json.JSONDecodeError`, returns a parse error with file name, line and column.
    Mapping, field by field:
    *   Run id, scenario, current gate, status, `next_action`, `blocked_by`,
      `created_at`, `updated_at`: from `state.json`.
    *   Gates (id, name, outcome, approved, issues, evidence paths): from
      `gate-register.json` `gates[]`.
    *   Objective and sources: from `execution-plan.json`. Shown as text.
    *   Evidence entries: each path listed in a gate's `evidence_paths`. The
      reader records the path and the gate it belongs to.
    *   Timeline: the two dates from `state.json` (`created_at`, `updated_at`).
      No other date is invented.
    *   KPIs: approved gates over total gates; evidence count; number of entries
      in `blocked_by`. Each KPI shows its source file.
*   **Rationale**: Reads only fields that exist in the real run. A missing field
    becomes `null` and is shown as "not in file", never as zero.

#### 6. `iap_kbm_viewer/model.py` (Create)

*   **Type / Scope**: Plain dataclasses: `Run`, `Gate`, `EvidenceEntry`,
    `TimelineEvent`, `ParseError`, and the enum `HashState` with the five values
    `MATCH`, `MISMATCH`, `NOT_RECORDED`, `NOT_CHECKED`, `MISSING`.
*   **Rationale**: The view layer depends on this model only, so a later STD-RUN-001
    reader can produce the same objects.

#### 7. `iap_kbm_viewer/allowlist.py` (Create)

*   **Type / Scope**: Loads `viewer-allowlist.json` at the project root.
*   **Proposed Changes**: Missing file returns an empty allowlist. Invalid JSON or
    a shape other than `{"allow": [list of strings]}` returns a parse error that
    the health page shows. Each entry is resolved with `safe_join` under
    `.iap_kbm/`. Entries that do not resolve are reported and ignored.
*   **Rationale**: Default-deny. A broken allowlist makes the viewer stricter,
    never looser.

#### 8. `iap_kbm_viewer/hashing.py` (Create)

*   **Type / Scope**: Computes the hash state of each evidence entry.
*   **Proposed Changes**: Returns `NOT_CHECKED` for any path not on the allowlist,
    without opening the file. Returns `MISSING` when the path does not exist.
    Returns `NOT_RECORDED` when the run has no hash for the entry (the real run
    has none, so every allowlisted entry shows this state in v1). Only when a
    recorded hash exists does it read the file in 64 KiB chunks and return
    `MATCH` or `MISMATCH`.
*   **Rationale**: The read happens only after the allowlist check. The view never
    shows `NOT_RECORDED` as a pass.

#### 9. `iap_kbm_viewer/views.py` (Create)

*   **Type / Scope**: HTML rendering with the layout of the design: top bar,
    sidebar of plugins and runs, KPI row, gate list, evidence list with hash
    state, timeline, health panel.
*   **Proposed Changes**: Functions that return strings. Every value passes through
    `html.escape`. Gates are labelled as gates, never as tasks. `next_action` is
    shown as plain text. The page has no buttons. The health panel lists the
    detected format, the file list, parse errors with file and line, and the load
    time.
    *   **Keyword banner (decided, contradiction 2)**: the run page shows a warning
        banner when any value in `state.json` `decisions` or in `next_action`
        contains one of these terms, case-insensitive: `tercero`, `third`,
        `meet`, `transcripc`, `transcript`, `correo`, `email`. The banner quotes
        the matching `decisions` key and its value verbatim. The banner does not
        decide which rule wins; it tells the owner that the file's own text may
        conflict with the policy. The term list lives in one constant in
        `views.py`.
*   **Rationale**: Escaping is in one module, so it can be tested in one place.
    The keyword list is a known weakness: it can miss wording it does not list,
    and the banner can fire on a benign entry. Both risks go in the README.

#### 10. `iap_kbm_viewer/static/style.css` (Create)

*   **Type / Scope**: Stylesheet.
*   **Proposed Changes**: Colour and font tokens from the design canvas:
    background `#FFFFFF`, borders `#E5E7EB`, text `#111111`, muted `#374151`,
    accent `#8B0000`, and the badge colours. Font stacks: Inter, then system UI;
    JetBrains Mono, then monospace. No web font is loaded from the network (the
    design file loads Google Fonts; the viewer does not, so it works offline).
*   **Rationale**: Matches the look without a network request. The CSP already
    blocks external fonts.

#### 11. `iap_kbm_viewer/README.md` (Create)

*   **Type / Scope**: Usage and security notes.
*   **Proposed Changes**: How to run (`python -m iap_kbm_viewer --project <path>`),
    the allowlist format, the list of hash states, and the statement that the
    viewer writes nothing.
*   **Rationale**: The owner runs it on their own machine and needs the rules in
    one place.

#### 12. `viewer-allowlist.example.json` (Create)

*   **Type / Scope**: Example configuration.
*   **Proposed Changes**: `{"allow": []}` with no entries. The real
    `viewer-allowlist.json` is created by the owner and is not part of this draft.
*   **Rationale**: Shows the shape without naming any real file.

#### 13. `tests/test_paths.py` (Create)

*   **Type / Scope**: Unit tests.
*   **Proposed Changes**: Rejects `..`, absolute paths, drive letters, symlinks
    (created in a temporary directory; skipped with a message where the OS does
    not allow symlink creation), and names that do not match the pattern.

#### 14. `tests/test_allowlist.py` (Create)

*   **Type / Scope**: Unit tests.
*   **Proposed Changes**: Missing file, empty list, invalid JSON, wrong shape,
    entry outside `.iap_kbm/`, and a valid entry.

#### 15. `tests/test_legacy_reader.py` (Create)

*   **Type / Scope**: Unit tests with synthetic fixtures under `tests/fixtures/`.
*   **Proposed Changes**: Valid layout; broken JSON reports file, line and column;
    missing optional field becomes `null`; a KPI is not shown when its source
    field is absent.

#### 16. `tests/test_hashing.py` (Create)

*   **Type / Scope**: Unit tests.
*   **Proposed Changes**: A non-allowlisted file is never opened (checked by
    patching `open` to fail); a missing file returns `MISSING`; an entry without a
    recorded hash returns `NOT_RECORDED`; a recorded hash that matches returns
    `MATCH` and one that differs returns `MISMATCH`.

#### 17. `tests/test_server_security.py` (Create)

*   **Type / Scope**: Integration tests against a server on an ephemeral port.
*   **Proposed Changes**: POST, PUT, DELETE and PATCH return 405. A `Host:
    evil.example` header returns 400. `GET /../../etc` returns 404. Responses carry
    the CSP and `nosniff` headers. The server binds to `127.0.0.1` only.

#### 18. `tests/test_acceptance_real_run.py` (Create)

*   **Type / Scope**: Acceptance test against the real run
    `.iap_kbm/solution-ideation/runs/okf-personal-km-20261204/`.
*   **Proposed Changes**: Renders the run page and checks that: the status is
    `IN_PROGRESS`; gates G0 and G1 show as approved; G0 shows `CONDITIONAL`; every
    evidence entry shows `NOT_RECORDED` (no hashes exist); the timeline has the
    two dates from `state.json`. Before and after rendering, it records a
    sha256 digest of every file under the run folder and asserts they are equal.
    The test reads the real run in place and copies nothing into the repository.
*   **Rationale**: Proves the read-only rule against the real data and does not
    create fixtures from third-party material.

#### 19. `tests/fixtures/` (Create)

*   **Type / Scope**: Synthetic run folders (invented ids, no real content).
*   **Proposed Changes**: One valid legacy run, one run with broken JSON, one run in
    an unsupported layout.

#### 20. `iap_kbm_viewer/diagnose.py` (Create)

*   **Type / Scope**: Command-line diagnostic (Stage 1 of the brief, added to v1
    by owner decision on contradiction 1).
*   **Proposed Changes**: Run as `python -m iap_kbm_viewer.diagnose --project
    <path> [--run <plugin>/<run>]`. For each run, prints the detected format, the
    file list, parse errors with file, line and column, and one of the five hash
    states per evidence entry. Uses the same `discovery`, `legacy_reader`,
    `allowlist` and `hashing` modules as the server, so it tests the same code
    path. Exits with status 0 when no parse errors occur, 1 when any occur, and 2
    when `.iap_kbm/` is missing. Read-only, like the server.
*   **Rationale**: Gives a way to test the reader and the hash states without a
    browser. It is also the first check to run when a new run layout appears.

### Modified Files

None. No existing application code exists in the project.

### Verification Plan

*   **Compilation/Build**: `python -m compileall iap_kbm_viewer tests`.
*   **Unit Tests**: `python -m unittest discover -s tests -v`.
*   **Static Analysis & Linting**: None required in v1, because the standard
    library has no linter. A manual review checklist for `html.escape` use and
    for every filesystem call going through `safe_join` is recorded in
    `iap_kbm_viewer/README.md`.
*   **Test Coverage Requirement**: None numeric in v1. Required coverage is the
    list of security cases in tests 13, 14, 16 and 17.
*   **E2E/Integration**: `tests/test_acceptance_real_run.py` (acceptance) and
    `tests/test_server_security.py` (integration). Manual step: start the server,
    open `http://127.0.0.1:8765/`, and confirm the page matches the layout.
