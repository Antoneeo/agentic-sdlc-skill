## Capability Ledger

Areas: `app/workflow/` ANALYZED (Component Map rows exist); `app/files/`, `app/chat/`, `app/knowledge/` read directly. `app/files/`, `app/chat/` are PENDING in the audit plan, so the Component Map was not used to ground any verdict there; each verdict below rests on source I opened.

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| list the items of a run as rows, with a column per key | EXISTS | Run table, `app/workflow/run_table.py#rows_for_run` | re-read: one dict per item, name and status; GUIDE_workflow_run §2 says a new column is a new key and the display renders every key. No change to the display needed |
| describe a document in a few sentences, readable by any consumer | EXISTS | AI profile, `app/files/upload.py#_generate_ai_profile`, stored by `store.put_ai_profile`, read by `store.get_ai_profile` (already used by `app/chat/tools.py#describe_document`) | re-read: a three-sentence synopsis written once per document by `handle_upload`; reading is free (GUIDE_files §4.0-4.1). `Run.add_file` goes through `handle_upload`, so every document added to a run already has one |
| read a document's stored description without a model call | INADEQUATE | `describe_document` in `app/chat/tools.py` owns the read, but it lives in the chat tool module and takes only `(store, doc_id)`; the workflow area must not import from chat | re-read: a one-line `store.get_ai_profile(doc_id)`. Gap: the read has no owner outside the chat feature. For a one-line read of a store method the workflow code calls `store.get_ai_profile` directly (two consumers of a store method, not a component to build); no new component |
| hand a run's rows the document each row stands for | INADEQUATE | `rows_for_run(run)` has no `store` and the row has no doc id; `Run.items` holds mixed things (`add_file` appends a `doc_id` string, while `rows_for_run` reads `.name`/`.status` as attributes) | re-read `run.py` and `run_table.py`. Gap: the row cannot reach the AI profile without the store and an item-to-document id. How items are shaped at runtime is not visible in this repo (items come in through `Run.__init__`): provisional, to confirm against the run's real items before the design is final |
| generate a new summary of a document with the model | EXISTS, deliberately not used | `app/workflow/steps.py#summarize_step` (via `llm_step`) | re-read: a step the user places on purpose; it runs on every execution and costs a model call each time (GUIDE_workflow_steps). Using it for the table would charge a model call per document per display and duplicate the AI profile. Rejected by the vision goal "never pay twice for understanding the same document" |
| generate a conversation or activity summary | EXISTS, unrelated | `app/chat/session.py#ChatSession.summary`, `app/notifications/digest.py#daily_summary`, `app/billing/report.py#monthly_summary`, `app/workflow/summary.py#run_summary` | name matches only: chat history, event titles, invoice totals, status counts. None describes a document. Not candidates |
| a local, cheap description of a document | EXISTS, unrelated | `app/knowledge/engine.py#UnifiedKnowledgeEngine._build_profile` (first sentence, used for ranking only) | re-read: a ranking key of up to 200 characters, not a description for readers (GUIDE_files §4.0). Not used here |

No MISSING capability, so no component is built. The summary column reads the document's existing AI profile; no second synopsis is compiled anywhere.

## Impact

Files to change (none to create, no new dependency, no new model call):

- `app/workflow/run_table.py` - `rows_for_run` gains the AI profile as one more key in each row dict (a short summary beside the name), read from the store with `store.get_ai_profile(doc_id)`. It needs the store passed in and each item's document id; the table never calls `llm`, never calls `summarize_step`, and does not generate a synopsis. A document with no AI profile yields an empty or absent summary rather than an error. If an item is a bare `doc_id` string (as `Run.add_file` appends), the name and status keys have to come from somewhere other than attributes: settle the item shape first (see Open point).
- `app/workflow/run.py` - only if the item shape must change so a row can name its document id (`add_file` appends `doc_id`; the table reads `.name`/`.status`). Keep `add_file` going through `handle_upload`: that is what guarantees the AI profile exists.
- `ai_docs/reference/GUIDE_workflow_run.md` - §2: the table now carries a summary key sourced from the AI profile via the store, `rows_for_run`'s new parameter, and a pointer to `GUIDE_files` §4.0 "never compile another synopsis".
- `ai_docs/strategic/architecture.md` - Component Map, Run table row: capability and contract updated (a row also carries the document's AI profile as its summary).
- Tests for `rows_for_run`: a row carries the stored AI profile as its summary; a document with no AI profile is handled; the model is not called (a fake `llm` that fails if used).

Not changed: `app/files/upload.py`, `app/files/storage.py`, `app/knowledge/engine.py`, `app/workflow/steps.py`, `app/workflow/compiler.py` (no new step type), `app/chat/*`, `app/workflow/summary.py`.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `app/workflow/run_table.py::rows_for_run` | none in this repo outside the file and its guide/map entries (grep `rows_for_run`: only run_table.py, GUIDE_workflow_run.md, architecture.md); the run display lives outside this repo and renders every key, per GUIDE_workflow_run §2 | existing `name` and `status` keys keep their meaning; the new key is purely additive. The new `store` parameter is a signature change, so the external display caller must be updated in the same unit | grep `rows_for_run` over `app/` and `ai_docs/` (3 hits, text search; no symbol graph available in this project); display caller not visible, cannot be enumerated here |
| P2 | `app/files/upload.py::handle_upload` (via `Run.add_file`) | `app/workflow/run.py`, `app/shared_spaces/space.py`; chat uploads go through it per GUIDE_files §1 | every document added to a run has an AI profile written once at upload, and the run reads it, never rewrites it | grep `handle_upload`; unchanged by this unit |
| P3 | `app/workflow/steps.py::summarize_step` | `app/workflow/compiler.py#STEP_TYPES` | stays a user-placed step, run on each execution of that step; the table must not call it | no change to the file; test with a fake `llm` that fails if called |

Open points that change the work (returned, not decided): (1) the shape of `Run.items` at runtime (objects with `name`/`status`, or doc ids); (2) which caller renders the table and how it passes the store; (3) whether the summary of a run item that is not an uploaded document (no AI profile) should be blank or fall back to something.
