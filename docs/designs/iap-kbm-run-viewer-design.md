# IAP KBM Run Viewer

*   **Author:** ianache
*   **Status:** Proposed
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

## Problem Statement

Runs live as folders of JSON and YAML files. To learn where a run stands, the
owner must open `state.json`, `gate-register.json`, and the evidence paths by
hand. Gate decisions and "next action" notes are spread across several files, so
the current state is easy to misread.

The v1 problem is narrow: show each run's status, current gate, approved gates, next action, and evidence hash states,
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

## Goals & Non-Goals

### Goals

*   Show, for each run under `.iap_kbm/<plugin>/runs/<run>/`: `current_status`,
    current gate, approved gates, `next_action`, and `blocked_by` entries.
*   Show each gate with its `gate` id, `name`, `outcome`, `approved` flag, and
    `issues` list, using the values in the files as written.
*   Show the list of evidence paths for each run, with one of seven hash states
    (see Technical Plan).
*   Show a timeline built only from `created_at` and `updated_at` in `state.json`.
*   Run on `127.0.0.1` only, serve GET requests only, and reject requests whose
    Host header is not one of the accepted values (see Technical Plan).
*   Use only the Python standard library.
*   Pass acceptance tests against the real legacy run
    (`okf-personal-km-20261204`) and against synthetic fixtures.

### Non-Goals

*   Any write to a run, any button that changes run state, and any call to
    `run_core`.
*   Multi-user access, login, or remote access.
*   Displaying the content of third-party material, including Meet transcripts
    and synced email, in v1.
*   Recomputing hashes for third-party files.
*   Pixel-level reproduction of the design.
*   Reading STD-RUN-001 (YAML) in v1. This waits for a parser decision and a
    pinned spec.
*   Live updates, file watchers, or push refresh. The owner reloads the page.
*   Copying real run evidence into the repository as test fixtures.

## Risks & Mitigations

| Risk | Mitigation |
| --- | --- |
| Third-party content read by mistake | Files are read only when the allowlist names them. v1 has no content route. |
| A hash state read as a pass | Ordered state rule; `NOT_RECORDED` and `NOT_CHECKED` never display as a pass. |
| A run file read while it is being written | One retry, then a note that the file may be in use. |
| Re-reads slow the page as runs grow | No cache; reads happen per request only. Target: 10 seconds per page for the current run (see Non-Functional Requirements). |
| A crafted URL reads files outside `.iap_kbm/` | Ordered path checks with no percent-decoding (see Technical Plan). |
| The legacy file format changes upstream | Required-key check; a run that fails it shows status `unsupported-files` or `unsupported-keys`. |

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
*   **Q5: YAML. Decided: out of v1.** The parser choice waits for Stage 4 and a
    pinned spec.

--------------------------------------------------------------------------------

## Critical User Journeys (CUJs)

### CUJ 1: Check where a run stands

*   **Given**: The viewer runs on `127.0.0.1`. The run
    `.iap_kbm/solution-ideation/runs/okf-personal-km-20261204/` exists.
*   **When**: The owner opens the page, selects the plugin, then selects the run.
*   **Then**: The run page shows `current_status` with the value in `state.json` (currently `awaiting_human_review`), current gate `G2`, and
    `next_action` as text. G0 and G1 show as approved; G0 `outcome` is
    `CONDITIONAL` (`gate-register.json`, `gates[0].outcome`). Every evidence entry
    shows `NOT_RECORDED`, or `MISSING` where its file is absent; none shows
    `MATCH` or `MISMATCH`. The page has no buttons.

### CUJ 2: Run with another layout

*   **Given**: A run folder contains `plan.yaml` and no legacy files.
*   **When**: The owner opens the plugin page.
*   **Then**: The run appears with status `unsupported-files` and its file names. The
    viewer does not try to parse it.

### CUJ 3: Broken JSON in a run

*   **Given**: `state.json` in a run has a syntax error.
*   **When**: The owner opens the run page, or runs the diagnostic.
*   **Then**: The health panel (a block on each run page that lists the detected format, the file list, and any parse errors) or the diagnostic output gives the file, line and column. The page also notes that the file may be being written. The rest of the page still renders.

### CUJ 4: Write attempt

*   **Given**: The viewer is running.
*   **When**: A client sends `POST`, `PUT`, `DELETE` or `PATCH`.
*   **Then**: The server answers 405 with `Allow: GET`. No file changes.

--------------------------------------------------------------------------------

## Glossary

- **Plugin:** a folder under `.iap_kbm/` that holds the runs of one orchestrator, for example `solution-ideation`.
- **Orchestrator:** the plugin that produces a run. The sidebar lists orchestrators, not tasks.
- **Run:** one execution of a plugin, stored in `<plugin>/runs/<run>/`.
- **Gate:** a checkpoint in a run (G0 to G6). Each gate has an outcome, for example CONDITIONAL or PENDING.
- **Evidence:** a file that a gate cites, listed by path in `gate-register.json`.
- **Legacy layout:** the run format this viewer reads in v1: `state.json`, `gate-register.json` and `execution-plan.json`.
- **STD-RUN-001:** the YAML run standard in the upstream spec. It is out of scope for v1.
- **run_core:** the upstream module that writes runs. The viewer never calls it.
- **Hash state:** the result of the check on one evidence file (seven states, see Technical Plan).
- **Allowlist:** `viewer-allowlist.json`, the owner's list of files the viewer may read.

## Technical Plan (Architecture)

### Fixed by the brief (v1)

*   **Standard library only.** No third-party packages.
*   **Local only.** The server binds to `127.0.0.1`. It rejects any request
    whose Host header is not `127.0.0.1:<port>` or `localhost:<port>`. The
    default port is 8765. A missing or malformed Host header returns 400. IPv6
    literals are not accepted in v1. This blocks DNS rebinding.
    No per-launch token is used. The server is bound to `127.0.0.1`, so only
    processes of the same user on the same machine can reach it. A token would not
    stop those processes, because they can read the terminal output where the
    token is printed. Other user accounts on the same machine can usually connect
    to a loopback port, so the viewer gives no protection against them. This is
    accepted because the viewer is meant for a single-user local tool (see the Non-Functional Requirements).
*   **GET only.** Any other method returns 405. The server has no route that
    writes to disk.
*   **Path confinement.** Every request path must resolve to a file inside
    `.iap_kbm/`, with no links or reparse points on the way and no percent-decoding.
    The ordered checks are in the `paths.py` entry of the Detailed Implementation
    Plan. A file changed between the check and the read is accepted as a risk for
    a single-user local tool.
*   **Read-only.** The server never creates, edits, or deletes files under
    `.iap_kbm/`. Its access log goes to stderr only; no log file exists in v1.
*   **Metadata by default.** No file content is returned unless the allowlist
    names it (see Open Question Q1).
*   **Torn reads.** A JSON parse error gets one retry, then a note that the file
    may be being written. The legacy layout check (required keys and types) is
    described in the Detailed Implementation Plan under `legacy_reader.py`.

### Data flow

```text
 browser (127.0.0.1:<port>)
     |  GET only, Host checked
     v
 HTTP handler  --route-->  view layer (HTML text, html.escape on all values)
     |                          ^
     v                          |
 run reader  -->  plain dicts (legacy_reader)
     |                          ^
     v                          |
 legacy JSON files under .iap_kbm/<plugin>/runs/<run>/
```

### Six hash states

Each evidence entry shows the first matching state in this order. The viewer never
shows "not recorded" as a pass.

Evidence paths in `gate-register.json` are relative to the project root and start
with `.iap_kbm/`. Recorded hashes are read from `viewer-hashes.json` at the project
root, shape `{"hashes": {"<evidence path as written>": "<64 lowercase hex characters>"}}`.
The real legacy run has no hashes, so the file is absent in v1 and every entry is
`NOT_RECORDED`. A malformed value in the file counts as no recorded hash, and the
health panel shows the error. The file is owner-maintained; the viewer never writes it.

| Order | State | Meaning | Condition |
| --- | --- | --- | --- |
| 1 | `UNSAFE_PATH` | The evidence path does not start with `.iap_kbm/` or fails `safe_join` | No stat; no read |
| 2 | `MISSING` | The run lists the file, but it is absent on disk | Stat only; no read |
| 3 | `NOT_RECORDED` | The run has no hash for this entry | No read |
| 4 | `NOT_CHECKED` | A hash is recorded, but the file is not on the allowlist | No read |
| 5 | `MATCH` | A hash is recorded, the file is on the allowlist, and the hashes are equal | Read and compare |
| 6 | `MISMATCH` | A hash is recorded, the file is on the allowlist, and the hashes differ | Read and compare |
| 7 | `UNREADABLE` | A hash is recorded and the file is on the allowlist, but the read fails (permission denied, locked file, or a directory at the path) | Read attempt raises `OSError`; no comparison |

Traceability: the concepts brief (2026-12-05) listed five states. This draft
keeps seven, because `NOT_CHECKED` and `UNSAFE_PATH` were added by decision D1 and
the Stage 8 review, and `UNREADABLE` was added in the Stage 9 review.

The `MISMATCH` case is tested by test 16 in the Detailed Implementation section (`tests/test_hashing.py`). Fixture
hashes are computed at test time with `hashlib.sha256` over the fixture bytes,
not stored in the repository, so the test uses the same hashing code path as the
viewer.

### Decisions the owner must make

Each decision below had more than one defensible answer. The owner chose one
option for each, through a single-select choice. The options not chosen are
listed under each decision.

*   **D1. Source of the third-party and hash policy. Decided: global allowlist.**
    The owner keeps one configuration file that lists the files the viewer may
    read and hash. Any file not on the list is never read. Its state is `NOT_RECORDED` when no hash is recorded, or `NOT_CHECKED` when a hash is recorded.
    The file format and location are decided (JSON at the project root). The list
    contents are still open (Q1).
    *   Options considered: (a) global allowlist, chosen; one file, and paths not
        listed are never read. Trade-off: manual upkeep. Fails when the list is
        empty, so the viewer shows no hashes. (b) Per-run policy file; the
        classification sits next to the data. Fails when an orchestrator rewrites
        the run folder. (c) Declared-only; the viewer never reads evidence bytes.
        Fails when a file is altered, because nothing detects it.
*   **D2. Rendering model. Decided: server-rendered HTML, no JavaScript.** Each
    GET returns a complete HTML page. All values are escaped on output. Sidebar
    and row selection are plain links. The design's row selection becomes
    navigation to a detail URL.
    *   Options considered: (a) server-rendered HTML, chosen; no JavaScript and
        easy to test. Fails when the owner needs in-page interaction, because each
        click reloads the page. (b) JSON endpoints with a page script; closer to
        the design's selection, but adds an escaping surface in the browser and a
        second contract to test. (c) Static export; no port, but no refresh and
        the output must sit outside `.iap_kbm/`.
*   **D3. Legacy format coverage. Decided: only the real layout.** The reader
    understands the `solution-ideation` layout: `execution-plan.json`,
    `gate-register.json`, and `state.json`. Any other run shows status
    `unsupported-files` (missing files) or `unsupported-keys` (wrong keys) and lists its file names. The `run_core.py` legacy adapters are not
    read in v1.
    *   Options considered: (a) only the `solution-ideation` layout, chosen; tested
        against the real run, and other runs are marked unsupported. (b) The legacy
        families in `run_core.py`; broader coverage, but those adapters have not
        been read. (c) A generic reader; it never reports unsupported, but labels
        can be wrong.

### Target Layout

*   `iap_kbm_viewer/`: the package with the reader, model, and HTTP handler (file
    list in the Detailed Implementation section).
*   `tests/`: acceptance tests against the real legacy run and synthetic
    fixtures.

--------------------------------------------------------------------------------

## Alternatives Considered

The alternatives below come from the brainstorm (see [iap-kbm-run-viewer.md](./iap-kbm-run-viewer.md),
section "Alternatives Weighed"). No option was rejected by a maintainer. Each entry
states the technical reason. The owner accepted v1 after reviewing them.

### Alternative A: Concept as written (live server, both formats, full replica, content view)

*   **Pros**: Matches the original request one-to-one, including STD-RUN-001 and
    content viewing.
*   **Cons**: Not buildable as specified. It needs a YAML parser the standard
    library does not have, a third-party classifier that has no data source, and
    reads of third-party content that the run's own policy forbids. There is no
    YAML sample in the project to test against.
*   **Status**: Not chosen for v1. Its policy requirement conflicts with `state.json`,
    and its format requirement conflicts with the stdlib-only constraint.

### Alternative B: Live server, legacy JSON only, metadata only, default-deny (chosen)

*   **Pros**: Fits the policy and the real data. No write route and no JavaScript.
    Standard library only.
*   **Cons**: Loses the content view and STD-RUN-001 support until a later stage.
    Needs a server process running.
*   **Status**: Chosen for v1.

### Alternative C: Static HTML export

*   **Pros**: Same read-only value with no port and no DNS-rebinding surface. No
    server process.
*   **Cons**: No live refresh; the owner must regenerate the files after each
    run change. The output folder must sit outside `.iap_kbm/`, or it counts as a
    write to the run.
*   **Status**: Not chosen for v1. Static export removes the port and Host check,
    but the output does not refresh when a run changes, and the output folder must
    sit outside `.iap_kbm/`. It stays the fallback if the owner later does not want
    a running process.

### Alternative D: CLI validator

*   **Pros**: Needs no server and no browser. Prints the seven hash states and parse errors with
    file and line, and exits non-zero on errors. Good for testing the parsers.
*   **Cons**: No visual layout. The owner asked for a web page.
*   **Status**: Not chosen for v1 as the product, because the owner
    asked for a web page. It is included in v1 as a companion tool,
    `iap_kbm_viewer/diagnose.py` (see Detailed Implementation, file 20), because
    it needs no server and tests the reader.

### Alternative E: Live server with a hand-written YAML parser

*   **Pros**: Full STD-RUN-001 support without a dependency.
*   **Cons**: No real YAML sample exists to test a parser against, and a
    hand-written parser covering part of the spec would be untested for the rest.
*   **Status**: Not chosen for v1. The brief defers STD support to
    Stage 4, after a pinned spec and a parser decision.

--------------------------------------------------------------------------------

## Non-Functional Requirements

*   **Security & Privacy**: The server binds to `127.0.0.1`, checks the Host
    header, and accepts GET only. The response sets `Content-Security-Policy: default-src 'none'; style-src 'self'; img-src 'none'`.
    Third-party content is not read or displayed in v1, and not hashed. The
    viewer shows file names and paths, which can reveal the existence of
    third-party files to anyone with access to the owner's screen. This is
    accepted for a single-user local tool. The access log goes to stderr only;
    no log file exists in v1.
*   **Performance & Latency**: The real run folder is about 25 KB. Each request
    re-reads the run files; there is no cache in v1. Target: each page responds
    within 10 seconds on the owner's machine, measured as wall-clock time from
    request receipt to the last byte written. The target covers the current run
    only. Test 18 asserts it.
*   **Rollout & Rollback**: Nothing is deployed. The owner runs the package with
    Python. Rollback is deleting the `iap_kbm_viewer/` folder, `tests/`,
    `viewer-allowlist.json`, `viewer-allowlist.example.json`, and `viewer-hashes.json`. No migration is needed, and nothing is written under
    `.iap_kbm/`.

--------------------------------------------------------------------------------

## Detailed Implementation Plan

Design only. No production file is created by this draft. Pseudocode and
interface sketches are allowed; implementation code is not.

### Decisions recorded in this section

*   **Allowlist (Q1, format and location): decided.** A JSON file at the project
    root, `viewer-allowlist.json`, outside `.iap_kbm/`. The file format is
    `{"allow": [".iap_kbm/<path>", ...]}`. Entries use the same project-root-relative form as the evidence paths in `gate-register.json`. Missing file or empty
    list means nothing is read. The legal basis for Meet transcripts (Q2) is
    still open, so the list stays empty until Q2 is resolved.
*   **Minimum Python: 3.10.** Mechanical choice. The project has no Python files
    yet, so 3.10 is a chosen floor, not a measured one. The
    code uses no 3.11+ standard-library module (`tomllib` is not used because the
    allowlist is JSON).
*   **Tests use `unittest`.** `pytest` is not in the standard library, so it is
    not used.
*   **Package name: `iap_kbm_viewer`.** Mechanical choice; it sits at the project
    root next to `.iap_kbm/`.
*   **Project root:** the current working directory when the command starts, or
    `--project <path>`.

### Build phases

Each phase ends in a state that can be built and tested before the next starts.
"Test N" means Target Files item N. Each file belongs to exactly one phase.

*   **Phase A (core reader):** `__init__.py` files (item 22), fixtures (item 19),
    `paths.py`, `allowlist.py`, `discovery.py`, `legacy_reader.py`, `hashing.py`,
    `model.py`, `diagnose.py`; tests 13, 14, 15, 16, and test 21. Checkpoint: `python -m iap_kbm_viewer.diagnose
    --project <root>` exits 0 on the real run, and those tests pass.
*   **Phase B (web layer):** `views.py` (including the CSS constant), `server.py`,
    `__main__.py`; tests 17 (including the escaping case) and 18. Checkpoint:
    the server starts on 127.0.0.1, and tests 17 and 18 pass.
*   **Phase C (documentation):** `iap_kbm_viewer/README.md` (item 11),
    `viewer-allowlist.example.json` (item 12). Checkpoint: the README lists the run
    commands, the allowlist format, and the manual `html.escape` and `safe_join`
    review checklist.

### Public interfaces

Each name below is defined here. Return types use the standard `typing` forms.

*   `paths.py`: `safe_join(root: Path, *parts: str) -> Path`, where `root` is the
    `.iap_kbm/` directory. Raises `UnsafePath(ValueError)` for every rule in the
    Technical Plan. A component that does not exist is not an error: the path is
    returned, and the caller's stat gives `MISSING`.
*   `discovery.py`: `discover(root: Path) -> list[dict]`, where `root` is the
    `.iap_kbm/` directory. The list is sorted by plugin, then by run. Each dict
    has: `plugin` (str, folder name), `run` (str, folder name), `path` (str,
    `<plugin>/runs/<run>` with forward slashes, relative to `root`), `file_names`
    (list[str], sorted), and `format` (str: `legacy-solution-ideation` or
    `no-known-format`). `format` is a discovery value only; it is never a run
    status, so the token `unsupported-files` belongs to the reader alone.
*   `legacy_reader.py`: `read_run(run_dir: Path) -> dict` returns exactly these keys:
    *   `status` (str): one of `supported`, `unsupported-files`,
        `unsupported-keys`, `parse-error`.
    *   `fields` (dict[str, object]): `{}` for `unsupported-files` and
        `unsupported-keys`, so no field value is shown. For `supported` and
        `parse-error` it holds the keys below whose source file parsed. From
        `state.json`: `run_id`, `scenario`, `current_gate`, `current_status`,
        `approved_gates`, `next_action`, `blocked_by`, `created_at`, `updated_at`.
        From `execution-plan.json`: `objective`, `sources_initial`. From
        `gate-register.json`: `gates`, a list[dict] whose items have `gate`,
        `name`, `outcome`, `approved`, `issues`, `evidence_paths`. A field whose
        file failed to parse is absent from `fields`, and the page shows
        "not available" for it.
    *   `errors` (list[dict]): error records `{file, kind, line, column,
        message}` (see the record format below). Empty when there are none.
    *   `file_names` (list[str]): copied from discovery.
*   `allowlist.py`: `load_allowlist(project_root: Path) -> tuple[set[str], list[str]]`
    returns (`allowed`, `problems`). Stored form: each item of `allowed` is the
    string `os.path.normcase(str(resolved))`, where `resolved` is
    `safe_join(project_root / ".iap_kbm", *entry[len(".iap_kbm/"):].split("/")).resolve()`.
    `problems` has one message per rejected entry, or one message for a file-level
    error. Comparison rule: `hash_state` (file 8) applies the same transform to the
    evidence path and checks membership in `allowed`. Two paths that differ only in
    letter case match on Windows (`normcase` lowercases) and do not match on other
    platforms.
*   `hashing.py`: `load_hashes(project_root: Path) -> tuple[dict[str, str], list[str]]`
    returns (`hashes`, `problems`). `hashes` maps the evidence path exactly as
    written in `gate-register.json` to its 64-character lowercase hex value. Lookup
    is an exact string match, with no case folding. `sha256_file(path: Path) -> str`
    returns the lowercase hex digest. `hash_state(evidence_path: str,
    project_root: Path, allow: set[str], hashes: dict[str, str]) -> str` takes
    `allow` from `load_allowlist` and returns one of the seven state names.
*   `model.py`: the seven state constants as strings equal to their names, for
    example `MATCH = "MATCH"`.
*   `views.py`:
    *   `CSS: str`.
    *   `render_index(plugins: list[str]) -> str`: `plugins` are plugin folder names.
    *   `render_plugin(plugin: str, plugins: list[str], runs: list[dict]) -> str`:
        `runs` are the discovery dicts of this plugin, each with `status` added.
    *   `render_run(run: dict, hash_states: dict[str, str], plugins: list[str], runs: list[dict], problems: list[str]) -> str`:
        `problems` holds the messages from `load_allowlist` and `load_hashes`;
        the health panel lists them. The handler passes the two lists it got from
        those loaders on the same request.
        `run` has keys `plugin`, `run`, `status`, `fields`, `errors`, `file_names`,
        and `evidence` (list[dict] with `path` and `gate`, one entry per gate and
        path, taken from `fields["gates"]`; `[]` when `fields` is `{}`). The
        handler builds it; `render_run` does not read `fields["gates"]` directly.
        `hash_states` maps each evidence `path` to a state name.
        `plugins` and `runs` feed the sidebar, as above.
    All return HTML text.
*   `server.py`: `make_server(project_root: Path, port: int) -> ThreadingHTTPServer`.

### Target Files to Create

#### 1. `iap_kbm_viewer/__main__.py` (Create)

*   **Type / Scope**: CLI entry point.
*   **Proposed Changes**: Parses `--project` (default: current directory) and
    `--port` (default 8765). Computes `<project>/.iap_kbm` and the allowlist
    path. Builds the server bound to `127.0.0.1` and calls `serve_forever()`.
    Exits with code 2 if `.iap_kbm/` does not exist. The bind address is fixed to
    `127.0.0.1`. No `--host` option exists in v1; an unknown flag exits with code 2.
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
        body = route.handler(...)         // returns HTML text or the CSS constant
        respond 200 with headers below
        ```
    *   Headers on every response: `Content-Security-Policy: default-src 'none';
        style-src 'self'; img-src 'none'`, `X-Content-Type-Options: nosniff`,
        `X-Frame-Options: DENY`, `Cache-Control: no-store`, `Referrer-Policy:
        no-referrer`.
    *   Routes: `GET /` (orchestrator list), `GET /plugins/<plugin>` (runs of one
        plugin), `GET /runs/<plugin>/<run>` (run page), `GET /style.css`.
        Any other path is 404. Any path that fails the confinement checks is
        also 404, including any path containing `%` or `\`. A bad Host header is
        400. Other methods are 405. The handler
        defines `do_GET` and overrides `send_error`, so a request with any other
        method, including HEAD, OPTIONS, TRACE and an unknown verb, returns 405 with
        `Allow: GET`. The default 501 of `http.server` is not used.
        The override of `send_error` works as follows: if the request method is
        not GET and the code passed is 501, it sends 405 with `Allow: GET`;
        otherwise it sends the code the caller passed, so 400 and 404 keep their
        codes. The method check runs before the Host check, so a non-GET request
        with a bad Host returns 405.
    *   Error responses (400, 404, 405) carry a plain-text body with the status
        phrase, `Content-Type: text/plain; charset=utf-8`, and the same headers.
    *   Overrides `log_message` to write one line per request to stderr, in the
        form `<timestamp> <method> <path> <status>`. No log file in v1. A log of content reads
        (timestamp, relative path, outcome, never the content), kept outside
        `.iap_kbm/`, is added with the content view in Stage 3, because v1 reads no
        content.
*   **Rationale**: Host and method checks are the defence against DNS rebinding
    and writes from other local pages. The CSP blocks script, so injected markup
    cannot run script. HTML escaping in `views.py` is the control against markup injection.

#### 3. `iap_kbm_viewer/paths.py` (Create)

*   **Type / Scope**: Path confinement.
*   **Proposed Changes**: `safe_join(root, *parts) -> Path`, where `root` is the `.iap_kbm/` directory and each part is the path after the `.iap_kbm/` prefix. Splits each path on `/`, then rejects
    empty segments, `.`, `..`, and segments with a drive letter, and any
    component that is a symlink or Windows reparse point. Checks in order: (1)
    reject any request path containing `%`, `\`, or a NUL byte, with no
    percent-decoding; (2) split on `/` and validate each segment; (3) join the
    parts under `.iap_kbm/`; (4) `lstat` each component of the joined, unresolved
    path and reject any symlink or reparse point (`st_file_attributes` bit
    `0x400`); (5) only after step 4 passes, `resolve()` and check the result is
    inside `root.resolve()`. Plugin and run names must also match
    `[A-Za-z0-9][A-Za-z0-9._-]{0,127}`.
*   **Rationale**: Route parameters come from the URL. Every filesystem access
    goes through this function.

#### 4. `iap_kbm_viewer/discovery.py` (Create)

*   **Type / Scope**: Finds plugins and runs.
*   **Proposed Changes**: Lists directories under `.iap_kbm/` (plugins), then
    `runs/` under each plugin (runs). Skips entries that are not directories or
    are symlinks. Reports a run's format as `legacy-solution-ideation` when it
    contains `execution-plan.json`, `gate-register.json` and `state.json`, and
    as `no-known-format` otherwise, with its file names. Discovery makes only this
    file-name check. The final run status is computed by `legacy_reader.py` as one
    of `supported`, `unsupported-files`, `unsupported-keys` or `parse-error`.
*   **Rationale**: Format detection is separate from parsing, so unsupported runs
    still appear in the list.

#### 5. `iap_kbm_viewer/legacy_reader.py` (Create)

*   **Type / Scope**: Reader for the one supported legacy layout (D3).
*   **Proposed Changes**: Reads `state.json`, `gate-register.json` and
    `execution-plan.json`, each opened with `open(path, encoding="utf-8")` and parsed
    with `json.load`. A byte-order mark (BOM) at the start of a file is an error.
    The reader checks for a leading `﻿` before parsing and records kind
    `encoding` with line and column `null`, not retried.
    Returns plain dicts; no model classes. On
    `json.JSONDecodeError`, it retries the file once after 0.2 seconds, and no
    other error triggers a retry. If the retry also fails, it returns a parse
    error with file name, line, column and the note "file may be being written".
    Error record: `{file, kind, line, column, message}`.
    `JSONDecodeError` gives kind `json`, with line and column, retried once.
    `UnicodeDecodeError` gives kind `encoding`, not retried, line and column `null`.
    `OSError` gives kind `io`, not retried, line and column `null`. Both give
    status `parse-error` for the run (see layout case 2). A top-level
    JSON value that is not an object gives kind `layout` and fails the run as
    `unsupported-keys`. A required key that is absent gives kind `missing-key`,
    and a required key with the wrong type, or a `null` value, gives kind
    `wrong-type`. Both have `line` and `column` set to `null`, and `message`
    names the key and its file. Each gives status `unsupported-keys`.
    Required keys. Only the keys the viewer reads are required. All are required
    in v1; none is optional. A `null` value fails the type check, so the run is `unsupported-keys`.

    | File | Required key | Expected JSON type |
    | --- | --- | --- |
    | `state.json` | `run_id`, `scenario`, `current_gate`, `current_status`, `next_action`, `created_at`, `updated_at` | string |
    | `state.json` | `approved_gates`, `blocked_by` | array |
    | `gate-register.json` | `gates` | array of objects |
    | `gate-register.json` | each `gates[]` item: `gate`, `name`, `outcome`, `evidence_paths`, `issues` | string, string, string, array, array |
    | `gate-register.json` | each `gates[]` item: `approved` | boolean |
    | `execution-plan.json` | `objective` | string |
    | `execution-plan.json` | `sources_initial` | array |

    Keys not read by the viewer (for example `decisions`, `completed_steps`,
    `reviewer`, `skill`, `run_id` in `gate-register.json`) are not checked.

    Layout cases:
    Page content by status (decision 5). `supported` and `parse-error` render the
    full page. For `unsupported-files` and `unsupported-keys`, `GET
    /runs/<plugin>/<run>` responds 200 with the top bar (run name and status), the
    sidebar, and the health panel (format, file names and the error). The main
    area states the reason in plain text and shows no KPIs, gates, evidence or
    timeline. `render_run` takes this branch for these two statuses.
    The reader checks the file names first. If a required file name is absent,
    no file is opened or parsed, and the status is `unsupported-files` (case 1).
    Only when all names are present are the files parsed. Then, when several
    files fail, the worst status wins, in this order: `parse-error`, then
    `unsupported-keys`, then `supported`. Every error is kept in `errors`.
    1. A required file name is absent: status `unsupported-files`, file names only, no parse.
    2. All names present, one file fails to parse (a JSON error, an `encoding` error or an `io` error): status `parse-error`, and the run page renders. The
       fields from the failed file show "not available", and the health panel
       shows the parse error.
    3. All names present, parse succeeds, but a required key is missing or has
       the wrong type: status `unsupported-keys`, and the page names the key.

    The legacy files have no version field, so key presence and type are the
    only checks.
    Mapping, field by field:
    *   `run_id`, `scenario`, `current_gate`, `current_status`, `approved_gates`,
      `next_action`, `blocked_by`, `created_at`, `updated_at`: from `state.json`.
    *   Gates (id, name, outcome, approved, issues, evidence paths): from
      `gate-register.json` `gates[]`.
    *   Objective and sources: from `execution-plan.json`. Shown as text.
    *   Evidence entries: each path listed in a gate's `evidence_paths`. The
      reader records the path and the gate it belongs to.
    *   Timeline: the two dates from `state.json` (`created_at`, `updated_at`).
      No other date is invented.
    *   Approved gates: the source is `gate-register.json` `gates[].approved`.
      The `approved_gates` list in `state.json` is shown as raw text only and is
      not used for any count.
    *   KPIs: approved gates = count of `gates[]` items with `approved` true; total
      gates = length of `gates[]`; evidence count = number of distinct paths in
      `gates[].evidence_paths`; blocked count = length of `blocked_by`. Each KPI
      shows its source file.
*   **Rationale**: Reads only fields that exist in the real run. A `null` value makes
    the run unsupported, as does a missing required key, so no
    field is shown as missing.

#### 6. `iap_kbm_viewer/model.py` (Create)

*   **Type / Scope**: Module with only the `HashState` constants: `MATCH`,
    `MISMATCH`, `NOT_RECORDED`, `NOT_CHECKED`, `MISSING`, `UNSAFE_PATH`, `UNREADABLE`. Run, gate, evidence and
    event data are plain dicts.
*   **Rationale**: One supported layout does not need model classes. Extract a
    model when a second format is approved.

#### 7. `iap_kbm_viewer/allowlist.py` (Create)

*   **Type / Scope**: Loads `viewer-allowlist.json` at the project root.
*   **Proposed Changes**: Missing file returns an empty allowlist. Invalid JSON or
    a shape other than `{"allow": [list of strings]}` returns a parse error that
    the health page shows. Each entry must start with `.iap_kbm/`. The rest is
    resolved with `safe_join` under the `.iap_kbm/` directory, and the resolved
    absolute path is compared with `os.path.normcase` when a file is checked. Entries that do not resolve are reported and ignored.
*   **Rationale**: Default-deny. A broken allowlist makes the viewer stricter,
    never looser.

#### 8. `iap_kbm_viewer/hashing.py` (Create)

*   **Type / Scope**: Computes the hash state of each evidence entry.
*   **Proposed Changes**: Applies the states in this order; the first match wins.
    (1) `UNSAFE_PATH` when the path does not start with `.iap_kbm/` (string test, no
    stat, no read) or when `safe_join` rejects it after its `lstat` walk. (2) `MISSING` when the path does not exist
    (stat only, no read). (3) `NOT_RECORDED` when `viewer-hashes.json` has no
    valid entry for the path (no read; the real run has none, so every entry that
    exists shows this state in v1). (4) `NOT_CHECKED` when a hash is recorded but
    the path is not on the allowlist (no read). (5) Only after the allowlist check
    passes, reads the file in 64 KiB chunks and returns `MATCH` or `MISMATCH` by
    comparing with the recorded hash. If the read raises `OSError` (permission
    denied, locked file, or a directory at the path), the state is `UNREADABLE`;
    the health panel shows the error message, and no hash is compared.
*   **Recorded-hash loader**: `load_hashes(project_root)` reads
    `viewer-hashes.json` at the project root with `json.load`. Shape:
    `{"hashes": {"<evidence path as written>": "<64 lowercase hex characters>"}}`.
    A missing file gives an empty map with no error. Invalid JSON, a top-level
    value that is not an object, or a `hashes` key that is not an object rejects
    the whole file: the map is empty and the health panel shows
    `viewer-hashes.json: <kind>`. A value that is not a string or not 64 lowercase
    hex characters drops that entry only (state `NOT_RECORDED`), and the health
    panel names the key. The viewer never writes this file, and no example file
    is shipped.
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
*   **Block order and content** (the design canvas is not in the
    repository, so the layout is defined here):
    1. Top bar: plugin name, run id, `current_status` value, `current_gate`.
    2. Sidebar: plugin list, then the runs of the selected plugin with each run's
       status.
    3. KPI row: approved gates (source `gate-register.json`), total gates, evidence
       count, blocked count. Each KPI shows its source file.
    4. Gate list in file order: `gate`, `name`, `outcome` (coloured as below),
       `approved`, `issues` as a list.
    5. Evidence list: `evidence_paths` entries with the gate they belong to and
       the hash state (coloured as below).
    6. Timeline: `created_at` and `updated_at` as text.
    7. Health panel: detected format, file list with name, size and modification
       time (mtime, from `os.stat`, shown in local time), parse errors with file
       and line, load time.
    Colour table. Every element has a text label as well as a
    colour, so colour is never the only signal. Values are set by this design,
    not taken from the canvas (Q4 stays open and does not block the build).
    *   Hash states: `MATCH` text `#111111` on `#FFFFFF`; `MISMATCH` text
        `#8B0000` on `#FBE9E9`; `NOT_RECORDED`, `NOT_CHECKED`, `MISSING`,
        `UNSAFE_PATH` text `#374151` on `#E5E7EB`. `UNREADABLE` text `#8B0000` on `#FBE9E9`.
    *   Gate outcomes: `CONDITIONAL` text `#8B0000` on `#FFFFFF`; `PENDING` text
        `#374151` on `#FFFFFF`; any other outcome text `#111111` on `#FFFFFF`.
    *   Run status badges: `supported` text `#111111` on `#E5E7EB`;
        `unsupported-files` and `unsupported-keys` text `#374151` on `#F9FAFB`
        with a `#E5E7EB` border; `parse-error` text `#8B0000` on `#FBE9E9`.
    *   Top bar: background `#FFFFFF`, bottom border `#E5E7EB`, text `#111111`.
    *   Sidebar: background `#F9FAFB`, right border `#E5E7EB`. Selected run or
        plugin: text `#8B0000` with a 3 px left border `#8B0000`.
    *   KPI cards: background `#FFFFFF`, border `#E5E7EB`, value text `#111111`,
        label text `#374151`.
    *   Health panel: background `#F9FAFB`, border `#E5E7EB`, text `#374151`.
        Parse-error and hash-file error lines use text `#8B0000`.
*   **Rationale**: Escaping is in one module, so it can be tested in one place.
    The viewer has no classifier. It shows the stored values and does not infer
    conflicts between sources. The README states that the page shows no
    cross-source warnings.

#### 10. `iap_kbm_viewer/views.py` CSS constant (Create, part of file 9)

*   **Type / Scope**: The stylesheet is a string constant `CSS` in `views.py`.
    There is no file under `static/` and no file read for CSS. The handler serves
    the constant at `GET /style.css` with `Content-Type: text/css; charset=utf-8`.
    The HTML links to `/style.css`, which the CSP allows as `style-src 'self'`.
*   **Proposed Changes**: Colour and font tokens set in this design:
    background `#FFFFFF`, surface `#F9FAFB`, borders `#E5E7EB`, text `#111111`,
    muted `#374151`, accent `#8B0000`, and error tint `#FBE9E9`; the element
    values are the colour table in file 9. Font stacks: Inter, then system UI;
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
*   **Proposed Changes**: Rejects each of these with `UnsafePath`: `..`, `.`, empty
    segments, absolute paths, drive-letter segments (`C:`), backslash (`..\..\x`,
    `a\b`), NUL bytes, `%2e%2e` and any other `%`, and a query string left in the
    path. Accepts a plain relative path. Rejects a symlink component and a Windows
    junction (created in a temporary directory with
    `subprocess.run(["cmd", "/c", "mklink", "/J", link, target], check=False)`;
    skipped with the message "junction creation not permitted" when the return
    code is non-zero). Rejects names that do not
    match the pattern. Checks that the `lstat` walk runs before `resolve()` by
    giving a symlink whose target is inside the root and asserting rejection.

#### 14. `tests/test_allowlist.py` (Create)

*   **Type / Scope**: Unit tests.
*   **Proposed Changes**: Missing file, empty list, invalid JSON, wrong shape,
    entry outside `.iap_kbm/`, and a valid entry.

#### 15. `tests/test_legacy_reader.py` (Create)

*   **Type / Scope**: Unit tests with synthetic fixtures under `tests/fixtures/`.
*   **Proposed Changes**: Valid layout; broken JSON reports file, line and column;
    CUJ 2 run with only `plan.yaml` (status `unsupported-files`) is listed with
    its file names and not parsed; a missing required key makes the run
    unsupported and names the key; a wrong type (for example `gates` as an object)
    makes the run unsupported; a file with invalid UTF-8 reports a parse error
    with the file name; a top-level JSON value that is not an object is a
    layout failure; a JSON error followed by a successful retry shows the data
    (the retry is checked by patching `legacy_reader.json.load` with
    `unittest.mock.patch` so that the first call raises `JSONDecodeError` and the
    second returns the valid data; no file or thread is involved); a
    JSON error that persists after the retry shows the note "file may be being
    written"; a `null` value on a required key gives `unsupported-keys`; approved-gate KPI counts
    `gates[].approved` only.

#### 16. `tests/test_hashing.py` (Create)

*   **Type / Scope**: Unit tests.
*   **Proposed Changes**: A non-allowlisted file is never opened (checked by
    patching `iap_kbm_viewer.hashing.open` with `create=True`, and asserting it
    is never called for a non-allowlisted path; `hashing.py` calls only the
    builtin `open()`, never `Path.open`, `io.open` or `read_bytes`). Also asserts
    `hashlib.sha256` is not called for that path. A path not starting with
    `.iap_kbm/` returns `UNSAFE_PATH` with no stat call. A missing file returns
    `MISSING`, also when it has no recorded hash. An entry without a recorded hash
    returns `NOT_RECORDED`. A malformed value in `viewer-hashes.json` returns
    `NOT_RECORDED` and a health-panel error. A recorded hash that matches returns
    `MATCH` and one that differs returns `MISMATCH`. The expected hash in the
    test is computed by a helper in `hashing.py` (`sha256_file`), which has its
    own test. The test does not call `hashlib` directly for the expectation.
    A case where the allowlist entry differs from the evidence path only in
    letter case returns `MATCH` on Windows (path comparison uses `os.path.normcase`);
    the hash key is the evidence path as written. On other platforms this test is
    skipped with the message "case-insensitive comparison is Windows-only".
    *   Fixture setup: the tests build their project roots in
        `tempfile.TemporaryDirectory()`. No committed file is used. The helper
        `make_project(tmp, allow, hashes)` writes the evidence file
        `.iap_kbm/solution-ideation/runs/fixture-run/hash-target.txt` with the bytes
        `b"fixture evidence\n"`, writes `viewer-allowlist.json` as `{"allow": allow}`,
        and writes `viewer-hashes.json` as `{"hashes": hashes}`. Expected states:
        MATCH: the path is in `allow`, and `hashes` maps it to `sha256_file` of the
        bytes. MISMATCH: as MATCH, but the recorded value is `"0" * 64`.
        NOT_CHECKED: a hash is recorded and `allow` is empty. NOT_RECORDED: the path
        is in `allow` and `hashes` is empty. Each assertion names the expected state.

#### 17. `tests/test_server_security.py` (Create)

*   **Type / Scope**: Integration tests against a server on an ephemeral port.
*   **Proposed Changes**: POST, PUT, DELETE, PATCH, HEAD, OPTIONS, TRACE and an unknown verb each return 405 with `Allow: GET`. A `Host:
    evil.example` header returns 400. `GET /../../etc` returns 404. Responses carry
    the CSP and `nosniff` headers. The server binds to `127.0.0.1` only.
    Additional cases: a missing Host header returns 400; an IPv6 Host
    (`[::1]:8765`) returns 400; `localhost:<port>` is accepted; a Host with a
    different port returns 400. Requests are sent as raw request lines over a
    socket, so the client does not normalise `..` before the server sees it.
    Asserts `httpd.server_address[0] == "127.0.0.1"`. A path with `%` or `\`
    returns 404. `GET /style.css` returns 200 with `text/css; charset=utf-8`. `views.py` escapes `<`, `>`, `"`, `'` and `&` in every value: one test renders a run whose values contain each character and asserts the escaped forms.
    Rendered HTML has no `style=` attribute and no `<style` element. The
    `GET /plugins/<plugin>` and `GET /runs/<plugin>/<run>` routes return 200 for
    an existing plugin and run and 404 for an unknown one. The 405 response
    carries `Allow: GET`.

#### 18. `tests/test_acceptance_real_run.py` (Create)

*   **Type / Scope**: Acceptance test against the real run
    `.iap_kbm/solution-ideation/runs/okf-personal-km-20261204/`.
*   **Proposed Changes**: Renders the run page and checks invariants, not live values: the status is one
    of the values in `state.json`; every gate id in `gate-register.json` appears on
    the page; every evidence entry shows `NOT_RECORDED`, or `MISSING` when its file
    is absent (no hashes exist); the timeline has the two dates from `state.json`.
    Before and after rendering, it records the path, size and mtime of every file
    under the run folder (stat only, no content hash) and asserts they are equal.
    It also asserts that the set of file names in the run folder equals the ten
    names listed in the run (names only): execution-plan.json, hypotheses.json,
    idea-backlog.json, README.md, opportunity-map.md, gate-evidence-G1.json,
    gate-register.json, gate-evidence-G2.json, state.json, problem-framing.md.
    It also asserts that the run page responds within 10 seconds, measured as
    wall-clock time from request receipt to the last byte written.
    Exact-value assertions go in the synthetic fixture (file 19).
    The test reads the real run in place and copies nothing into the repository.
*   **Rationale**: Proves the read-only rule against the real data and does not
    create fixtures from third-party material.

#### 19. `tests/fixtures/` (Create)

*   **Type / Scope**: Synthetic run folders (invented ids, no real content).
*   **Proposed Changes**: Each fixture is a project root under `tests/fixtures/<case>/`
    with the layout `.iap_kbm/solution-ideation/runs/fixture-run/`. Evidence
    paths in `gate-register.json` are written as
    `.iap_kbm/solution-ideation/runs/fixture-run/<file>`. The valid run contains
    `state.json`, `gate-register.json`, `execution-plan.json`, `hypotheses.json`,
    `gate-evidence-G1.json`, `gate-evidence-G2.json`, `opportunity-map.md` and
    `problem-framing.md`. Each `.json` evidence file holds `{}`; each `.md` file
    holds one line of text. Names are invented; contents are synthetic.
    *   `valid-run/`: `state.json` with the keys listed in the legacy_reader table
        (`current_status` `"awaiting_human_review"` (invented for the fixture; the real run value is not asserted against), `current_gate` `"G2"`, two
        `approved_gates`, two `created_at`/`updated_at` strings); `gate-register.json`
        with three gates (G0 `CONDITIONAL` approved, G1 approved, G2 not approved),
        each with a non-empty `evidence_paths` list of `.iap_kbm/...` paths that
        exist in the fixture; `execution-plan.json` with `objective` and
        `sources_initial`.
    *   `broken-json-run/`: the same files, but `state.json` is exactly three lines,
      each ending in a newline: `{`, `  "run_id": "fixture-run",`,
      `  "scenario": "fixture",`, and no further bytes. Python's `json` module
      reports line 4, column 1 for this content; the test asserts those values.
    *   `missing-evidence-run/`: the valid run without `hypotheses.json`. Its
      evidence entry shows `MISSING`.
    *   `unsupported-run/`: `plan.yaml` only.
    *   `missing-key-run/`: the valid run with `approved_gates` removed from `state.json`.
    *   `wrong-type-run/`: the valid run with `gates` as an object.
    *   `plugin-without-runs/`: a project root whose `.iap_kbm/solution-ideation/`
        folder holds one file, `notes.md` (one line of text), and no `runs/` folder.
        Test 21 expects zero runs for this plugin.
    *   `no-iap-kbm/`: a project root holding one file, `README.txt` (one line of
        text), and no `.iap_kbm/` folder. Test 21 expects `diagnose.py` to exit 2.
    *   The unknown `--run` case in test 21 uses `valid-run/` with the run name
        `solution-ideation/does-not-exist`; no extra fixture is needed.
    *   Hash-test project roots (test 16) are built in temporary directories by
        the test. No committed fixture holds `viewer-allowlist.json` or
        `viewer-hashes.json`.

#### 20. `iap_kbm_viewer/diagnose.py` (Create)

*   **Type / Scope**: Command-line diagnostic (added to v1 by the owner's choice
    to include a validation command).
*   **Proposed Changes**: Run as `python -m iap_kbm_viewer.diagnose --project
    <path> [--run <plugin>/<run>]`. For each run, prints the detected format, the
    file list, parse errors with file, line and column, and one of the seven hash
    states per evidence entry. Uses the same `discovery`, `legacy_reader`,
    `allowlist` and `hashing` modules as the server, so it tests the same code
    path. Exit codes: 0 when every run is parsed (unsupported runs are listed, not
    errors); 1 when a run file, the allowlist or `viewer-hashes.json` fails to
    parse; 2 when `.iap_kbm/` is missing, `--run` names an unknown run, or the
    argument parser rejects a flag. Read-only, like the server.
*   **Rationale**: Gives a way to test the reader and the hash states without a
    browser. It is also the first check to run when a new run layout appears.

#### 21. `tests/test_discovery_diagnose.py` (Create)

*   **Type / Scope**: Unit and command-line tests.
*   **Proposed Changes**: Discovery returns `legacy-solution-ideation` for the valid
    fixture, `no-known-format` for `unsupported-run/`, and lists a plugin folder with
    no `runs/` folder as zero runs. `diagnose.py` exits 0 on `valid-run/` and on
    `missing-key-run/` (status `unsupported-keys` is listed, not a parse error), exits
    1 on `broken-json-run/`, and exits 2 when `.iap_kbm/` is missing.
    The acceptance test (file 18) skips with a message naming the path when the
    real run folder is absent.

#### 22. `iap_kbm_viewer/__init__.py` and `tests/__init__.py` (Create)

*   **Type / Scope**: Empty package markers.
*   **Proposed Changes**: Empty files, so `python -m unittest discover -s tests -v`
    and `python -m iap_kbm_viewer` work from the project root. All commands in the
    Verification Plan run from the project root.
*   **Rationale**: Without them, imports depend on the working directory.

### Modified Files

None. No existing application code exists in the project.

### Verification Plan

*   **Compilation/Build**: `python -m compileall iap_kbm_viewer tests`.
*   **Unit Tests**: `python -m unittest discover -s tests -v`.
*   **Static Analysis & Linting**: None required in v1, because the standard
    library has no linter. A manual review checklist for `html.escape` use and
    for every filesystem call going through `safe_join` is recorded in
    `iap_kbm_viewer/README.md`.
*   **Test Coverage Requirement**: No numeric coverage target in v1. Required
    coverage is the list of security cases in tests 13, 14, 16 and 17.
*   **E2E/Integration**: `tests/test_acceptance_real_run.py` (acceptance) and
    `tests/test_server_security.py` (integration). Manual step: start the server,
    open `http://127.0.0.1:8765/`, and confirm the run page shows these blocks in this
    order: top bar, sidebar, KPI row, gate list, evidence list, timeline, health panel.

--------------------------------------------------------------------------------

*Drafted with EGM*
