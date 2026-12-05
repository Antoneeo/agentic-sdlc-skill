## Capability Ledger

Capabilities the feature needs: (1) obtain a short description of a document, (2) list a run's items as rows, (3) show a per-row value without changing the display.

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| describe a document in a few sentences | EXISTS | `app/files/upload.py::_generate_ai_profile` writes it once at upload; `store.put_ai_profile` / `store.get_ai_profile` hold it (read path: `app/chat/tools.py::read_document_summary`) | Re-read `handle_upload`: every upload stores `_generate_ai_profile(llm, text)` (3-sentence summary) via `put_ai_profile`; reading costs no model call. `GUIDE_files.md` 4.0 (CURRENT, source app/files) says "Never compile another synopsis of an uploaded document: read the AI profile" and that all uploads, including workflow runs (`Run.add_file`), go through `handle_upload`. Not to be confused with the local profile `UnifiedKnowledgeEngine._build_profile` (first sentence, ranking only, not a description). Vision goal "Never pay twice for understanding the same document" is met only by reading the stored AI profile. |
| list the items of a run as rows | EXISTS | `app/workflow/run_table.py::rows_for_run`, Component Map row "Run table" | Re-read: one dict per item, display renders every key (GUIDE_workflow_run.md section 2, CURRENT, app/workflow ANALYZED). |
| show a per-row value in the run table | EXISTS | same row dict, "any key rendered" | A new column is a new key; no display change needed. |
| read a document's description from inside the workflow area | INADEQUATE | `read_document_summary` is the only named reader, but it lives in `app/chat/tools.py` (chat's tool surface); workflow importing it would couple workflow to chat. `rows_for_run(run)` also has no store handle, so it cannot reach `store.get_ai_profile` today | The reader is a one-line pass-through to `store.get_ai_profile(doc_id)` (re-read); grep `get_ai_profile\|read_document_summary\|ai_profile` over `app/` shows no other consumer. Gap resolved without a new component: workflow reads the store accessor directly; see Impact. `app/chat/` and `app/files/` are PENDING in the audit plan, so the map was not used to rule anything here; every verdict above rests on the opened source (all 5 files under `app/` read, grep for the terms profile/summary/synopsis/describe over `app/`). |

No capability is MISSING: no new component is built, and in particular no summary is generated for the run table. Open point decided: items whose AI profile is absent (`get_ai_profile` returns nothing) render an empty summary, never a freshly generated one.

## Impact

Files changed:

- `app/workflow/run_table.py` (MODIFY): `rows_for_run` gains access to the store (new `store` parameter) and adds a `"summary"` key to each row, set to `store.get_ai_profile(<document id of the item>)`. It does not call the model and does not use `_build_profile`. A missing profile gives an empty summary. The existing `name` and `status` keys are unchanged. The display needs no change (renders every key).
- Callers of `rows_for_run`: none exist in the repository (grep over `app/` and `ai_docs/` finds only the definition and doc mentions); the display layer that calls it is outside this tree, so the new `store` parameter must be given a default-compatible form (keyword, with the summary left empty when no store is passed) so that any external caller keeps working until it is updated.
- `ai_docs/reference/GUIDE_workflow_run.md` (MODIFY): section 2 states the new `summary` key, its source (the document's AI profile, read from the store, written at upload by `handle_upload`), and points to `GUIDE_files.md` section 4.0 instead of restating how the profile is produced. Same commit as the code.
- `ai_docs/strategic/architecture.md` (MODIFY): Component Map row "Run table": contract updated to "one row per item with name, status and the document's AI-profile summary; any key rendered". No new row (no new component).
- `ai_docs/solutions/ANALYSIS_run_table_document_summary.md` (CREATE): this unit's analysis (Rule Zero L3), with the sections above.
- Tests (CREATE) for `rows_for_run`: a row carries the stored AI profile; a missing profile gives an empty summary; the model (`llm`) is never called; the name/status keys are unchanged.

Not touched, on purpose: `app/files/upload.py` (the profile is already written once at upload), `app/knowledge/engine.py` (local profile is for ranking only), `app/chat/tools.py` (not imported by workflow), `app/workflow/run.py` (items are added through `handle_upload` already).

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `app/workflow/run_table.py::rows_for_run` | none in repo; display layer external (not enumerable here) | each row still has `name` and `status` with the same values, one row per item | test on existing keys; grep `rows_for_run` over `app/`, `ai_docs/` |
| P2 | `app/files/upload.py::handle_upload` | `app/workflow/run.py::Run.add_file` | still writes exactly one AI profile per upload, one model call per document | existing behaviour untouched; test that building the table makes zero `llm.complete` calls |
| P3 | `app/knowledge/engine.py::UnifiedKnowledgeEngine._build_profile` | `UnifiedKnowledgeEngine.index` | local profile stays a ranking-only first sentence and is not shown as the summary | file untouched; test that the summary equals the AI profile, not the local one |
