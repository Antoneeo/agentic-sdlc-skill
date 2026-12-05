## Capability Ledger

Component Map read first (`ai_docs/strategic/architecture.md`): it lists only Run table and Knowledge search. `app/workflow/` and `app/knowledge/` are ANALYZED; `app/files/` and `app/chat/` are PENDING, so the map's silence about summaries cannot ground a MISSING there. I searched those areas by text and opened every hit.

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| produce a short summary of a document | EXISTS | `app/files/upload.py#_generate_ai_profile`, run once per document inside `handle_upload` and stored with `store.put_ai_profile` (guide `GUIDE_files.md` 4.0: "never compile another synopsis of an uploaded document") | re-read `handle_upload`: every upload, including `Run.add_file`, writes a three-sentence AI profile. Reading it costs no model call (guide 4.1). `UnifiedKnowledgeEngine._build_profile` is NOT this capability: it is the local first-sentence profile, used only for ranking |
| read a document's summary by document id | EXISTS | the store: `store.get_ai_profile(doc_id)`; `app/chat/tools.py#read_document_summary` is only a one-line chat wrapper around it | re-read both: a plain lookup, returns the stored profile. Grep summar/profile/synopsis/describe + read/get, over `app/` (all four areas, including PENDING `files/` and `chat/`), tool: grep + file reads; only these owners. The store class itself is outside the repo tree (injected), so its behaviour for a document with no profile is unverified. This is probed before design |
| identify which document a run item is | INADEQUATE | `app/workflow/run.py#Run.items` and `app/workflow/run_table.py#rows_for_run` | gap: `rows_for_run` reads `item.name` and `item.status`, but `Run.add_file` appends the bare `doc_id` string, so no item carries a document id to look the summary up with, and a string has no `.name`. Re-read both files. This is also an existing inconsistency, to be probed against a run built through `add_file` |
| show an extra field per row in the run display | EXISTS | `app/workflow/run_table.py#rows_for_run`, contract "one row per item, any key rendered" (Component Map row "Run table") | the guide states the display renders every key, so a new key needs no display change. The renderer is not in `app/`: found by grep for rows_for_run and run_table, only the one definition. The claim rests on the guide and is probed before design |

Decisions (the platform answers, no new component):
- No new summarizer and no second synopsis: the feature is a consumer of the AI profile.
- No new shared "summary reader" component: the store lookup is the single owner and the contract is already in its own vocabulary (document id to stored profile). The run table calls the store, never `app.chat.tools` (wrong dependency direction).
- The only INADEQUATE row is run-item identity. Its gap is closed inside the Run table component by making the item carry its document id. No separate unit of change: one consumer, no independent shipping, no new risk surface (no security, public contract or new dependency).
- Scope note, no silent degradation: the summary is the three-sentence AI profile, which is the "short summary" the guide designates. A document with no stored profile gets an empty summary, not a regenerated one (that would pay twice, against the Vision goal).

## Impact

Files to change:

- `app/workflow/run_table.py` (MODIFY): `rows_for_run` gains access to the store and adds one key to each row, `summary`, read with `store.get_ai_profile(<the item's document id>)`. The existing keys `name` and `status` are unchanged. It does not call the LLM and does not use `UnifiedKnowledgeEngine`. A missing profile gives an empty summary and never raises. Callers: no callers of `rows_for_run` in the repo (grep over all files; the display lives outside `app/`), so the new parameter must be given a form the external caller can adopt, e.g. a trailing `store` argument, decided in design after the probe.
- `app/workflow/run.py` (MODIFY): the item that `Run.add_file` appends must carry the document id together with name and status, instead of the bare `doc_id` string. Only `Run.add_file` appends to `items`, and there are no other callers in the repo. Confirm by probe that today a run built through `add_file` breaks `rows_for_run`, then fix it as part of this unit.
- `ai_docs/reference/GUIDE_workflow_run.md` (MODIFY): section 2 says rows hold name and status, and now also the summary, read from the AI profile and not regenerated. Update `source_hash` and `status` as the guides rules require.
- `ai_docs/strategic/architecture.md` (MODIFY): Component Map, "Run table" row: the capability and contract now include the per-row summary. No new component row. Also add the discovered owners, in the same closure and before any `mark`: a row for the AI profile (owns: write and read a document's short summary; `app/files/upload.py#_generate_ai_profile`, store `put_ai_profile`/`get_ai_profile`), then `sdlc_check.py mark` `app/files/`.
- `ai_docs/solutions/ANALYSIS_workflow_run_summary.md` (CREATE): this analysis, with the Guide check: CURRENT guides covering this are `GUIDE_workflow_run.md` and `GUIDE_files.md`; no uncovered high-complexity component.
- `ai_docs/solutions/harness_workflow_run_summary/` (CREATE): assertion harness for the probes (run built via `add_file`; `get_ai_profile` on a missing document; the display renders any key), each shown red before green.

Explicitly not changed: `app/files/upload.py`, `app/knowledge/engine.py`, `app/chat/tools.py`, `GUIDE_files.md` (nothing about profiles changes).

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `app/workflow/run_table.py::rows_for_run` | none in the repo (grep rows_for_run, whole tree); the external display consumes the rows | every row still has `name` and `status` with the same values; one row per item | grep over the whole tree plus a probe of the output keys |
| P2 | `app/workflow/run.py::Run.add_file` | none in the repo (grep add_file) | still calls `handle_upload` exactly once per file, so the AI profile is written once (no second model call) | probe with a counting fake LLM: one call per `add_file` |
| P3 | `app/files/upload.py::handle_upload` | `Run.add_file` (grep handle_upload) | untouched: the AI profile is still written once at upload | unchanged file, probe P2 |
| P4 | `app/knowledge/engine.py::UnifiedKnowledgeEngine._build_profile` / `search` | `handle_upload`, called from `Run.add_file` | the local first-sentence profile and search ranking are untouched, and not used as the summary | unchanged file |
