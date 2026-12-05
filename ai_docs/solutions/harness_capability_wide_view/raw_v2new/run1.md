## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| write a short description of an uploaded document (what it is about) | EXISTS | the AI profile: `app/files/upload.py#_generate_ai_profile`, stored by `store.put_ai_profile`, written once inside `handle_upload` | Guides read whole: `GUIDE_files.md` (32 lines, last read 32; §4.0 "Two producers", §4.1 cost), `GUIDE_workflow_steps.md` (10/10), `GUIDE_workflow_run.md` (14/14). Path today: enters at `handle_upload` (one model call per document, at upload); producers found: `_generate_ai_profile` (three-sentence synopsis, the document's description for every reader) and `UnifiedKnowledgeEngine._build_profile` (first sentence, ranking only, not a description); users: chat `describe_document`. Callers of `handle_upload`: `app/workflow/run.py#Run.add_file`, `app/shared_spaces/space.py#add_to_space`. Instruments: router lookup (`INDEX.md`), text search over `app/` and `ai_docs/` for profile / synopsis / summar / describe, files opened one by one. Area `app/files/` is PENDING in the audit plan: the map cannot ground a verdict there, so this EXISTS rests on the guide and on re-reading the code, not on the map |
| read a document's description without a model call | EXISTS | `store.get_ai_profile(doc_id)`, wrapped by `app/chat/tools.py#describe_document` | Re-read both: reading is free (`GUIDE_files.md` §4.1); the store class itself is not in the repository, so what `get_ai_profile` returns for an id with no AI profile is not visible: provisional on that point. `app/chat/` is PENDING; the only reader found is the chat tool |
| show the document's description beside its name in a run table row | INADEQUATE | `app/workflow/run_table.py#rows_for_run` owns the row; it returns only `name` and `status`. Gap: no `summary` key, and it has no access to the store that holds the AI profile | `GUIDE_workflow_run.md` §2 (a new column is a new key in the row dict; the display renders every key, so the display needs no change; display code is not in the repository, unseen). Path today: `rows_for_run(run)` is the only producer of rows; its callers are not in the repository (search for `rows_for_run` finds the definition only). Note for the author: `Run.add_file` appends `doc_id` strings to `items`, yet `rows_for_run` reads `item.name` and `item.status`: the repository shows two item shapes and the one this row is built on is not settled. Instruments: text search, file reads. Area `app/workflow/` ANALYZED |
| rule rejected: compute the description in the run itself | INADEQUATE (reuse rejected) | `app/workflow/steps.py#summarize_step` / `llm_step` | `GUIDE_workflow_steps.md` (read whole): `summarize_step` is a step a user places on purpose and runs on every execution, one model call each time; using it for the table would pay for the same document again on every run and on every display, against the vision goal "never pay twice for understanding the same document". Not a fit, not a producer to extend |
| rule rejected: reuse of other "summary" components | INADEQUATE (reuse rejected) | `app/workflow/summary.py#run_summary`, `app/chat/session.py#ChatSession.summary`, `app/notifications/digest.py#daily_summary`, `app/billing/report.py#monthly_summary` | Name matches only, searched with "summar": totals of a run, a conversation, activity events, invoices. None describes a document. Opened each; `app/chat/` and `app/notifications/` are PENDING, so provisional only in that the search stopped at these hits |
| a document's description for items a run produces (not uploaded) | MISSING, provisional | none found | Terms: ai_profile, synopsis, summar, describe, profile; tools: text search over `app/` and `ai_docs/`, file reads; areas: all of `app/`. `handle_upload` is the only writer of an AI profile; `Run` has no code that produces items other than `add_file`. Whether produced items exist, and whether they go through `handle_upload`, cannot be seen in the repository: this row is provisional and is a doubt for the owner |

## Impact

Files to change (no new component: the capability exists and the row only consumes it):

| Path | Change | What changes |
|---|---|---|
| `app/workflow/run_table.py` | MODIFY | `rows_for_run` adds a `summary` key per row, the item's AI profile read from the store (`get_ai_profile`), never generated. Its signature must reach the store (a new parameter), and the row for an item with no AI profile stays valid (empty summary, not an error). The read goes to the store directly, not through `app/chat/tools.py`, so the workflow area does not import from chat |
| `ai_docs/reference/GUIDE_workflow_run.md` | MODIFY | §2: the row carries `name`, `status`, `summary`; the summary is the document's AI profile, read not generated; the signature of `rows_for_run` |
| `ai_docs/reference/GUIDE_files.md` | MODIFY | §4.0: the run table is a second reader of the AI profile beside the chat |
| `ai_docs/strategic/architecture.md` | MODIFY | Component Map: update the Run table row contract (name, status, summary); add the rows for the components found in `app/files/` (upload and AI profile; blob storage) before marking the area |
| `ai_docs/audit/audit_plan.md` | MODIFY | mark `app/files/` ANALYZED, only after the map rows above are written (`sdlc_check.py mark`) |

Blast radius:

| Bound to | Callers | Must stay true | Evidence |
|---|---|---|---|
| `app/workflow/run_table.py::rows_for_run` | none in the repository (definition only); the display that renders the rows is outside the repository | rows keep their `name` and `status` keys with unchanged values; a run of items without an AI profile still returns one row per item | text search `rows_for_run` over the repository: 1 file; the symbol graph is not available in this project, so the count is from text search only, and the callers outside the repository are unknown |

Not changed: `app/files/upload.py` (the AI profile is already written once, at upload), `app/knowledge/engine.py`, `app/workflow/steps.py`, `app/workflow/compiler.py`, `app/workflow/run.py`, `app/chat/*`, `app/workflow/summary.py`.

Tests: one test over `rows_for_run` with a store holding an AI profile for one document and none for another; the model is not called (a fake `llm` that fails if used).
