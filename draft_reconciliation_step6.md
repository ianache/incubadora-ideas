# Step 6.1 reconciliation: concepts_brief.md versus the design draft

Draft: `docs/designs/iap-kbm-run-viewer-design.md`
Brief: `concepts_brief.md` (2026-12-05)

Contradictions are listed first. Each one needs a decision from the owner. The draft is not changed to match the brief until the owner decides.

## Contradictions (owner decides each)

C1. **Hash states.** Brief (Analysis B): "Use five distinct states: `verified`, `mismatch`, `not_recorded`, `missing_file`, `unreadable`." Draft (Decisions D1 and Technical Plan): six states, `MATCH`, `MISMATCH`, `NOT_RECORDED`, `NOT_CHECKED`, `MISSING`, `UNSAFE_PATH`. Options: (a) keep six, record the change; (b) return to five by merging `NOT_CHECKED` into `NOT_RECORDED` and dropping `UNSAFE_PATH` as a state (it would become an error page).

C2. **Torn reads.** Brief (G): "Retry on JSON parse error and show 'updating', not an error." Draft (legacy reader): one retry after 0.2 s, then a `parse-error` with the note "file may be being written". Options: (a) keep the draft, with the note as the "updating" message; (b) show the word "updating" and keep it out of the error list.

C3. **Raw JSON for unknown layouts.** Brief (G): "Unknown schema versions should fail closed ... and show raw JSON rather than guessing." Draft: no raw JSON is shown; an unsupported run shows its file names and status only (no field values). Options: (a) keep the draft; (b) add a raw-JSON view for unsupported runs, which means showing file content that the content policy may cover.

C4. **Conflict banners.** Brief (Ideal Final): "Visible banners for source disagreements and for the `state.json` policy conflict." Draft: no conflict banner in v1 (decision taken during egm-draft, recorded in the RFC file). Options: (a) keep no banner in v1; (b) add the `state.json` policy banner only, since it is about the Meet decision that matters most to the owner.

C5. **Declared hashes.** Brief (A): "Show the declared hash (if any) as 'declared, integrity not verified', and never recompute." Draft (D1 option c): declared-only was considered and not chosen; the viewer reads only `viewer-hashes.json`. Options: (a) keep the draft (no declared state); (b) add a `DECLARED` state, which needs a source for declared hashes that the real run does not have.

C6. **Content-read log.** Brief (E): "Log every content read (timestamp, relative path, outcome), written outside `.iap_kbm`." Draft: the access log goes to stderr only; no log file in v1. Content reads are out of v1 scope, so the draft has nothing to log. Options: (a) keep stderr-only for v1, and add the read log when the content view is built (brief Stage 3); (b) add the read log now.

C7. **Design export.** Brief (Stage 2, decision 8): "Export the design layout into the repo as the reference." Draft: the canvas is not in the repo; the colour values and block order are set in the draft (decision 1 of stage 9). Options: (a) keep the draft's values and do not export; (b) export the canvas as static HTML or screenshots and check the values against it.

## Gaps (not contradictions; the brief asks for them, the draft lacks them)

G1. **Glossary.** Brief (Stage 0, H): "Add a glossary of 6-10 lines and a path to the spec." Draft: no glossary. Options: (a) add a glossary section; (b) drop it and say that the reader is the owner.

G2. **Mtimes in the health panel.** Brief (F, G): "Show 'last loaded' and file mtimes." Draft: health panel shows file name, size and load time; mtimes appear only in test 18. Options: (a) add mtime to the health panel; (b) keep the draft.

G3. **Per-launch token.** Brief (E): "Consider a per-launch random token." Draft: not mentioned. Options: (a) leave it out and record the reason; (b) add it.

## Agreements (no action)

- Metadata-only v1, legacy JSON only, localhost, GET only, default-deny content (brief Goals; draft D1, D2, D3).
- No buttons; `next_action` shown as text (brief D; draft CUJ 1 and the page layout).
- YAML / STD-RUN-001 postponed (brief C and Staging; draft Non-Goals).
- Server rendering with the CLI validator (brief Alternatives B and D; draft D2 and `diagnose.py`).
- Allowlist default empty; Meet access not used until Q2 is resolved (brief Decisions 2 and 3; draft Open Questions Q1 and Q2).
- Acceptance tests against the real run and synthetic fixtures (brief Ideal Final; draft tests 13 to 21).

## Owner decisions (contradictions)

- C1 Hash states: keep seven and record the change. Traceability note added to the design.
- C2 Concurrent reads: keep `parse-error` with the note "file may be being written".
- C3 Raw JSON: keep it out; unsupported runs show status and file names only.
- C4 Conflict banners: none in v1.
- C5 Declared hashes: keep it out; no `DECLARED` state.
- C6 Read log: stderr for requests in v1; the read log of content is added in Stage 3. Note added to the design.
- C7 Canvas: keep the values in the document; no export.

## Owner decisions (gaps)

- G1 Glossary: added to the design, ten lines, before the Technical Plan. The term "Tx" from the brief is not included, because its meaning is not in the project.
- G2 Mtimes: added to the health panel (name, size, mtime in local time). The run dict does not yet carry file sizes or mtimes; this must be added in the next design pass.
- G3 Token: no per-launch token. The reason is written in the Localhost security section.

## Status

Step 6.1 is complete: C1 to C7 and G1 to G3 are decided. Steps 6.2 to 6.6 (target directory, index, write, formatting, handoff) wait for the stage 9 verification to pass.
