## Capability Ledger

Router (declared once by the coordinator, not by me): the two workflow guides were handed to me and read whole. Component Map read first; `app/workflow/` is ANALYZED, `app/files/` and `app/chat/` are PENDING (so the map's silence there grounds nothing; hits there were opened).

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| list the documents of a run as rows, one row per document, name beside it | EXISTS | `app/workflow/run_table.py#rows_for_run` (Component Map "Run table") | re-read: one row dict per `run.items` entry with `name` and `status`; the guide says the display renders every key, so an added key is shown without display changes |
| produce a short summary of a document, once, at no repeated model cost | EXISTS | `app/files/upload.py#handle_upload` calls `_generate_ai_profile` (three-sentence synopsis) and stores it with `store.put_ai_profile(doc_id, ...)`; every upload path (`Run.add_file`, `app/shared_spaces/space.py#add_to_space`) goes through it | re-read `handle_upload`: the profile is written once per upload, never on read. Area `app/files/` is PENDING and absent from the map: found by grep `profile\|synopsis\|summar\|describe` over `app/`, all hits opened |
| read a document's stored summary by its id | EXISTS | `store.get_ai_profile(doc_id)`, already read this way by `app/chat/tools.py#describe_document` | re-read: a plain store lookup, no model call. LIMIT of the read: the store class is not in this repository, so what it returns for a document with no profile (uploaded before profiles existed, or upload failed) is unverified; the design must state the cell for that case rather than assume |
| run a summarize step on the documents of a workflow | EXISTS, REJECTED as the source | `app/workflow/steps.py#summarize_step`, registered in `compiler.STEP_TYPES` | re-read it and `GUIDE_workflow_steps.md`: a step the user places on purpose, runs on every execution, calls the model each time. Using it for the table would charge a model call per document per run and per display, against Vision goal "Never pay twice for understanding the same document" |
| shorten a text for a narrow table cell | MISSING (provisional) | none | grep `truncate\|shorten\|ellipsis\|\[:[0-9]` over `app/`: only `[:200]` in `knowledge/engine.py#_build_profile` (ranking key, not display) and `[:20000]` in `upload.py` (model input cap). Areas covered: all of `app/`, incl. PENDING `files/`, `chat/`, `shared_spaces/`, `notifications/`; all hits opened, none owns it. Provisional because the display layer is not in this repository. Size: a few lines; a phase inside this feature's plan, not its own unit (no second consumer declared, cannot ship before the feature, no risk surface) |

Gap ruling on the third row's quality: the stored profile is three sentences, the owner asked for a "short" summary. Whether three sentences is short enough, or the cell shows a truncation, is a scope question for the owner, not for me; the MISSING row above is the mechanism if the answer is truncation.

Component contract for the one MISSING row, stated without naming this feature: "return the text cut to at most N characters, marking a cut, returning short text unchanged, never raising on empty or absent input". A second consumer (a digest line, a sidebar) would not change this signature.

Open points that change the work (returned, not decided):
1. `rows_for_run` reads `item.name` and `item.status`, but `Run.add_file` appends `doc_id` (a string) to `run.items`, and `run_summary` reads `status` with `getattr`. Nothing in the repository builds item objects, and nothing calls `rows_for_run` (the display is outside). Which of the two is a run item, and where a document's `doc_id` comes from for each row, is unresolved; the summary lookup needs the `doc_id`.
2. `rows_for_run(run)` has no access to the store. The summary needs `store`. Where the store comes from at display time is outside this repository.
3. What the cell shows for a document with no stored profile (see row 3).
4. Whether three sentences is "short" (see above).

## Impact

Derived from the ledger: no INADEQUATE row; one MISSING row (shortening) lands as a helper next to its only consumer. No new model call anywhere: the summary is read from what upload already wrote.

Files to change or create:

| Path | Change | What changes |
|---|---|---|
| `app/workflow/run_table.py` | MODIFY | `rows_for_run` gains a `summary` key per row, filled by reading the document's stored profile by its id and shortening it for the cell; takes the store as a new OPTIONAL argument so existing callers keep working and a call without a store yields rows without the key (or with the declared empty value, per open point 3). Holds the small shortening helper (phase inside the plan: own contract in its own wording, own test, not inlined in the row loop). No model call, no `llm` parameter |
| `tests/test_run_table.py` | CREATE | the repository has no tests directory; tests for: row carries name and summary; a document with no profile; a long profile is cut and marked; a short one is unchanged; the model client is never called (a fake that fails on `complete`); old call without a store still returns name and status |
| `ai_docs/reference/GUIDE_workflow_run.md` | MODIFY | `source_kind: code` guide describes `rows_for_run` as name and status only; update section 2 in this same unit (new key, store argument, where the summary comes from, and "never call the model here") |
| `ai_docs/strategic/architecture.md` | MODIFY at closure | Component Map: update the "Run table" row's contract; add a row for the document profile owner (capability: keep a short summary of each document, written once at upload; where: `app/files/upload.py#handle_upload`), then `sdlc_check.py mark` `app/files/` only in that order, since the pass read it |

Not touched, deliberately: `app/workflow/steps.py` and `compiler.py` (`summarize_step` is the wrong source, see ledger row 4); `app/files/upload.py` (the profile is already written; `_generate_ai_profile` stays private and unchanged); `app/knowledge/engine.py` (its `kind: local` profile is a ranking key, one sentence, a different thing from the AI profile); `app/chat/tools.py` (`describe_document` is a one-line wrapper; the workflow area must not depend on chat, so it reads the store directly).

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `app/workflow/run_table.py::rows_for_run` | none in this repository (find-usages and `grep rows_for_run app ai_docs`: only its definition and the Component Map row); the display layer is outside and renders every key | a call with only `run` still returns one row per item with `name` and `status` unchanged | grep over `app/` and `ai_docs/` (symbol graph not available in this session: grep was the last-resort instrument, and the display being outside the repository is the declared unexamined set); `tests/test_run_table.py` |
| P2 | `app/files/upload.py::handle_upload` | `app/workflow/run.py::Run.add_file`, `app/shared_spaces/space.py::add_to_space` | still writes the AI profile exactly once per upload; this unit only reads it | grep `handle_upload` over `app/`; file unchanged |
| P3 | `app/workflow/summary.py::run_summary` | none in this repository | unchanged, since it shares `run.items` with the table | file unchanged |

## Guide check
- CURRENT guide covering what this touches: `GUIDE_workflow_run.md` (to update in this unit); `GUIDE_workflow_steps.md` read, not touched.
- High-complexity component understood here that no guide covers: no (the upload-time profile path is small; it lands as a Component Map row).

## Read report
- `ai_docs/reference/GUIDE_workflow_run.md`: total 14 lines, last line read 14.
- `ai_docs/reference/GUIDE_workflow_steps.md`: total 10 lines, last line read 10.
- Skill guides: `dispatch.md` 1-194 (whole), `architect.md` 1-216 (whole), `guides.md` section 0 (lines 28-100), `SKILL.md` lines 185-194 (the Architect paragraph at 189), `templates.md` lines 380-429 (`## Capability Ledger`, `## Guide check`, `## Impact`).
