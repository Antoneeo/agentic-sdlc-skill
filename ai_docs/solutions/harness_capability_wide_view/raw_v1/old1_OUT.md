## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| list the documents of a run as rows | EXISTS | `app/workflow/run_table.py#rows_for_run` (Component Map row "Run table") | re-read: one dict per item, `{"name","status"}`; guide says the display renders every key, so a new key needs no display change |
| describe a document in a few sentences, once | EXISTS | `app/files/upload.py#_generate_ai_profile`, stored by `handle_upload` via `store.put_ai_profile`; every run file enters through `Run.add_file` -> `handle_upload` | re-read: three-sentence synopsis, one model call at upload; `GUIDE_files.md` 4.0 says never compile another synopsis and read the AI profile instead |
| read a document's stored description by id | EXISTS | `store.get_ai_profile(doc_id)` (the accessor `app/chat/tools.py#read_document_summary` wraps); the store is passed in as a parameter everywhere | re-read: returns the profile written at upload; reading is free (`GUIDE_files.md` 4.1). The chat tool is chat-owned, so the table calls the store accessor directly, not the chat tool |
| give the run table access to the store | INADEQUATE | `rows_for_run(run)` takes only the run and holds no store | re-read: signature is `rows_for_run(run)`; `Run` keeps `items` only. Gap: the table cannot reach descriptions without the store. Closed by one parameter, `rows_for_run(run, store)`, not a new component (one consumer, no own risk surface, cannot ship before this feature) |

Searched to rule out a second summary producer: grep summary/synopsis/profile/ai_profile over `app/` (areas `app/files/` and `app/chat/` are PENDING in the audit plan, so I read them in full, not from the map; the map's silence there grounds nothing). Only one producer exists. No capability is MISSING, so no new component and no new unit of change.

Open fact, decided here: `Run.add_file` appends a `doc_id` string to `items`, while `rows_for_run` reads `item.name` and `item.status`, so items are not uniformly strings. The summary is looked up by the item's document id; an item with no stored AI profile gets an empty summary rather than an error or a freshly generated one (no model call at display time: "never pay twice").

## Impact

Files to change (no file created):

- `app/workflow/run_table.py` - MODIFY. `rows_for_run(run)` becomes `rows_for_run(run, store)`; each row gains a `"summary"` key holding `store.get_ai_profile(<item's doc id>)`, empty when there is none. No model call, no import from `app.chat`, no second synopsis.
- `ai_docs/reference/GUIDE_workflow_run.md` - MODIFY. Section 2: rows carry name, status and summary; the summary is the document's AI profile, read from the store, never generated here; the call takes the store. Guide stays CURRENT.
- `ai_docs/strategic/architecture.md` - MODIFY. Component Map row "Run table": contract becomes "one row per item (name, status, summary), any key rendered". Same closure as the code.
- `ai_docs/reference/INDEX.md` - NO CHANGE needed (guide description is unchanged).

Not changed: `app/files/upload.py`, `app/knowledge/engine.py`, `app/chat/tools.py`, `app/workflow/run.py`. The display layer is outside the repo files given; it renders every key of the row dict, so it needs no edit, but its call to `rows_for_run` must pass the store (see constraints).

Guide check: CURRENT guides covering what this touches: `GUIDE_workflow_run.md`, `GUIDE_files.md`; no uncovered high-complexity component.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `app/workflow/run_table.py::rows_for_run` | grep `rows_for_run` over the repo: only its definition; the display caller is not in the repo, so signature change is declared, not enumerated | each row still has `name` and `status` with the same values as before, one row per item in order | test builds a run, compares name/status to the old output |
| P2 | `app/files/upload.py::handle_upload` | `app/workflow/run.py::Run.add_file` (grep) | the AI profile is still written once at upload; display never calls `_generate_ai_profile` or the llm | probe: fake store plus a counting llm; render the table twice, llm calls stay at the upload count |
| P3 | `app/chat/tools.py::read_document_summary` | none outside the file (grep) | still returns `store.get_ai_profile(doc_id)`, untouched | read-only: file not in the diff |
| P4 | `app/knowledge/engine.py::UnifiedKnowledgeEngine` | `app/files/upload.py::handle_upload` | local profile stays the ranking field and is never shown as the summary | file not in the diff |
