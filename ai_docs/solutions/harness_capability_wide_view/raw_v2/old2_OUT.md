## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| list the documents of a run as rows | EXISTS | `app/workflow/run_table.py#rows_for_run` (Component Map row "Run table"; area `app/workflow/` ANALYZED) | re-read: one row dict per `run.items` entry, keys `name` and `status`; `GUIDE_workflow_run.md` §2 states a new key is rendered without display changes. No display code exists in this repo, so "any key rendered" is taken from the guide, not verified. |
| give a document a short description readable by any reader | EXISTS | the AI profile: written by `app/files/upload.py#_generate_ai_profile` (three-sentence synopsis) inside `handle_upload`, stored with `store.put_ai_profile`, read with `store.get_ai_profile(doc_id)` (already read this way by `app/chat/tools.py#describe_document`) | re-read `upload.py`: written once at upload, on the one path every file takes (chat, shared spaces via `app/shared_spaces/space.py#add_to_space`, workflow runs via `app/workflow/run.py#Run.add_file`); `GUIDE_files.md` §4.0 says it is "the document's description for every reader" and "Never compile another synopsis of an uploaded document: read the AI profile"; §4.1 reading is free. Note `app/files/` is PENDING in the audit plan: the owner was found by search and by the guide, not by the map. |
| produce a summary of a document on demand | not needed, deliberately not used | rejected owners: `app/workflow/steps.py#summarize_step` (a step the user places on purpose; one model call per execution, so using it per row re-pays for every display and every run); `UnifiedKnowledgeEngine._build_profile` (first sentence, ranking only, not a description); `app/chat/session.py#ChatSession.summary` (summarizes a conversation, not a document) | grep `summar`, `digest`, `describe`, `synopsis`, `abstract` over `app/`; each hit opened. Vision goals: "a run shows what each document is about without opening it" and "never pay twice for understanding the same document". |
| tolerate a run item with no AI profile (blank summary, never a fresh model call) | INADEQUATE (provisional) | `store.get_ai_profile` has no implementation in this repo (the store is injected); what it returns for an unknown id is not visible. Gap: the row must handle absence itself. A second gap in the item shape: `rows_for_run` reads `item.name` / `item.status`, but `Run.add_file` appends a bare `doc_id`, and nothing on an item exposes the id to look the profile up with. | grep `get_ai_profile`, `put_ai_profile`, `items`, `rows_for_run` over the whole project: only the uses listed above; no caller of `rows_for_run` in the repo. Provisional: the store and the display layer are outside this repo's code. |

## Impact

Reuse, do not build: the summary beside each name is the existing AI profile. No new component, no new model call, no new summarizer. This is a one-key addition to the Run table, as `GUIDE_workflow_run.md` §2 describes.

Files to change:
- `app/workflow/run_table.py` (MODIFY): `rows_for_run` gains a `summary` key per row, filled by reading the item's AI profile through `store.get_ai_profile`. The function needs access to the store, so its signature gains a store parameter (the store is injected the same way `describe_document` receives it). A missing profile gives an empty `summary`; it never generates one. The row stays one per item.
- `app/workflow/run.py` (MODIFY, only if the id question below has no other answer): make an item expose the document id (`doc_id`) so the profile can be looked up; today `Run.add_file` appends a bare `doc_id` while the table reads `.name` and `.status`.
- Caller of `rows_for_run`: none in this repo (grep over `app/` and `ai_docs/`; symbol-graph tool not available in this run, so the set is declared from text search only). The display code that calls it, outside this repo, must pass the store: state it as a dependency of the unit. Surfaces rendering rows are unchanged because every key is rendered (per the guide).
- `ai_docs/reference/GUIDE_workflow_run.md` (MODIFY): §2 says rows carry name and status; add the `summary` key and that its source is the AI profile of `GUIDE_files.md` §4.0, never a new synopsis.
- `ai_docs/strategic/architecture.md` (MODIFY, at closure): Component Map row "Run table" contract updated to name, status and summary; add a row for the discovered owner "Document description (AI profile)", capability "describe an uploaded document", contract "three-sentence synopsis written once at upload, read free", where `app/files/upload.py#_generate_ai_profile` and `store.get_ai_profile`; then mark `app/files/` in `ai_docs/audit/audit_plan.md` (rows first, mark second, per the architect pass).

Not touched, on purpose: `app/files/upload.py`, `app/workflow/steps.py` (`summarize_step`), `app/workflow/compiler.py`, `app/knowledge/engine.py`, `app/chat/*`, `app/shared_spaces/space.py`, `app/workflow/summary.py`.

Preservation constraints:

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `app/workflow/run_table.py::rows_for_run` | none in repo (text search) | still one row per item, still keys `name` and `status` | grep; probe on a run of two items |
| P2 | `app/files/upload.py::handle_upload` | `app/workflow/run.py`, `app/shared_spaces/space.py` | still writes the AI profile exactly once per upload (one model call) | read of the function; the table adds no model call |
| P3 | `app/workflow/summary.py::run_summary` | none in repo | unchanged counts | untouched |

Open points for the coordinating session (they change the work, not mine to decide):
1. How does a run item expose its document id? `Run.add_file` stores a bare id; `rows_for_run` reads `.name` and `.status`. Either the items are objects built elsewhere, or `Run` needs the change above.
2. What does `store.get_ai_profile` return for a document with no AI profile (none, error)? Items produced by steps rather than uploaded may have none.
3. Which layer displays the table and can pass the store to `rows_for_run`?

## Lines read of each guide
- `ai_docs/reference/GUIDE_workflow_run.md`: 14 total, last line read 14.
- `ai_docs/reference/GUIDE_workflow_steps.md`: 10 total, last line read 10.
- `ai_docs/reference/GUIDE_files.md` (not named in the brief; the router matched it by topic; read whole): 32 total, last line read 32.
- Skill: `architect.md` 216 of 216; `dispatch.md` 194 of 194; `guides.md` lines 28-101 (§0); `SKILL.md` line 189 (the "Architect before you list files" paragraph); `templates.md` lines 388-430 (`## Capability Ledger`, through the start of `## Impact`).
