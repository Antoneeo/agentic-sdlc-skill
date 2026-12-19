---
id: F-114
feature: Docs site coverage - every document a lens names has a declared site decision (shown, or excluded with its reason), a battery test goes red otherwise, and a guide says when and how to decide
description: F-114 - after F-085 no unit touched the docs site and documents the agent reads (known defects, leases, audit plan, KB inventory) got no page; one table of decisions in docs_site.py, a test anchored to the paths each lens names, audit documents in the tree (owner R4), and a guide keep the site's check rule true as the skills evolve.
status: COMPLETED
level: L3
start_date: 2026-12-19
end_date: 2026-12-19
domain: code
---
# Feature Analysis: Docs site coverage (F-114)

## Objective

The docs site (F-072, ruling r29) holds to one check rule, owned by
`ANALYSIS_kb_site.md` §Feature Vision: everything the agent reads to orient itself or
resume work is in the site, and the site shows nothing the agent does not have. Since
F-085 (2026-10-27) no unit touched `docs_site.py`, and nothing failed when a unit added a
document the agent reads. The owner noticed the defects register missing and asked to
review everything added since the site existed (`REQUEST_docs_site_coverage.md#R1`), and
to put the check in a guide so that it does not slip again as the skills evolve (#R2,
framing approved #R3).

This unit (a) restores the check rule for what slipped, (b) gives every document a lens
names one declared decision, so that a new one fails the battery until someone decides it,
and (c) writes the guide that says when to look and how to decide.

## Feature Vision

**Alignment.** `vision/project_vision.md` (APPROVED, v12). The site advances the Goal
"keep understanding durable across sessions" (r29): the user sees the sources the agent
reads. A site that silently omits what the agent reads breaks that promise.

### Placement against the ruling ledger (before the prose)

- **r29 (the site), maintained.** Its purpose (show what the agent reads) and actors are
  unchanged. Its surface changes in one place, by the owner's decision: the document tree
  now lists the audit documents that have a page, besides the shared memory catalog
  (`#R4`, reversing F-072 `REQUEST_kb_site.md#R23` «Pagina, non albero» for the tree only).
  No new page kind, view, count or order; the tree keeps its lookup order. The shared
  memory catalog and `recall` are unchanged.
- **v10 / r66, the known-defects register.** "A plain rendering of the file as one
  document among the project's others is the file itself." The register gets exactly
  that: its document page, its tree line, and a search hit that names the document. It
  never enters the home, the chronology, "Lately", the state view, a count, or a list
  built from its entries.
- **r27, r40, r42 (state view, leases).** `audit/leases.md` is rendered as a document,
  never read into the open-work cards: r40's line holds (a resource and a session, never a
  unit), and no holder is shown as anyone's assignment.
- **Ceremony (Non-Goal 3).** Zero for users at every level: the decision table is read by
  the site; the test runs in each skill's own battery; the guide lives in this repository's
  `ai_docs/` and is never shipped. The cost lands on this repository's maintainer: one
  table row when a lens starts naming a new docs-root path.

**Requirements (R1's second question).** Already on the site, verified on this
repository's build: the request records each have a page and their dated entries are
chronology events; the requirement ids of F-085 (`UC`, `FS`, `T`, `P`) live inside each
analysis page, whose chain view links its request record. With FS2 the request records are
also in the tree. No separate requirements view is added: the agent reads them in those
documents, so the site shows them there.

**Non-goals.** No agent-home or agent-global KB guides on the site (r57: the agent-home
overview has no site); no git history; no new page kind; no change to the shared memory
catalog or `recall`.

## Use Cases / User Needs

For the solo developer and the team lead (Vision Actors), each reading their own project:

- **UC1 — See the documents the agent reads at work.** The defects register, the audit
  plan, the coordination leases, the knowledge base's inventory of exclusions, the
  request records and the review reports open on the site and are listed in the
  document tree.
- **UC2 — The home introduces the project.** The home's opening text is the reading
  guide's first paragraph of prose, not its `## Team` list or a source comment.
- **UC3 — The site keeps up as the skills change.** For the team lead "one source of
  truth" (Vision Actors): when a skill starts naming a new kind of document, the site's
  coverage of it is decided before the skill ships — shown, or excluded with a reason —
  so what the agent reads does not silently drop out of what the user sees.

Names: *docs site*, *document tree*, *home*, *search* — EXISTS (F-072); *known-defects
register*, *leases*, *audit plan*, *inventory of exclusions*, *request record*, *review
log* — EXISTS (F-107, F-088, bootstrap, F-084, F-067, review.md); *review report* — EXISTS
in this repository only (`audit/reviews/REVIEW_*.md`, cited by its review log rows), not
named by any lens; *site decision* — NEW.

## Functional Spec

- **FS1 — One decision per document kind.** The site holds one ordered list of decisions;
  each names a docs-relative path pattern, a verdict (shown or excluded) and its reason
  in one sentence. The first matching decision applies; in a pattern, `*` matches any
  run of characters, `/` included. A path no decision matches is undecided.
- **FS2 — Audit documents shown are pages and tree lines.** Every `.md` file directly
  under `audit/`, `audit/requests/` or `audit/reviews/` whose decision is "shown" has a
  page and a line in the document tree, under its folder, in the tree's lookup order
  (folders sorted, documents sorted by path). An undecided or excluded one has neither.
  A file reached through a link or junction, or resolving outside the docs root, has
  neither, as for the catalog.
- **FS3 — The defects register is only a document.** `audit/known_defects.md` appears as
  its page, its tree line, and a search hit naming the document; no text of it reaches
  the home, the chronology, the state view, any count or the open-work cards. The same
  holds for `audit/leases.md`.
- **FS4 — The decisions, at start:**

  | Pattern | Verdict | Reason |
  |---|---|---|
  | `reference/.sources/*` | excluded | Verbatim snapshots a guide cites, read on demand, never to orient. |
  | `reference/.imported/*` | excluded | Imported material set aside, not in force until promoted. |
  | `solutions/harness_*` | excluded | Probes shipped with an analysis, not documents. |
  | `memory/INDEX.md` | excluded | Generated from the same records the tree and the search are built from. |
  | `strategic/features_history.md` | excluded | Generated from the analyses' own fields, which the features page shows. |
  | `corpus/INDEX.md` | excluded | Generated from the source sidecars, which the sources page shows. |
  | `corpus/given/*.meta.md` | shown | Each source sidecar is shown as its source's own page. |
  | `audit/handoff.md` | shown | The workstream registry the agent reads at orientation. |
  | `audit/HANDOFF_*.md` | shown | A workstream's resume notes, read on resuming it. |
  | `audit/project_notes.md` | shown | Project-wide notes read at orientation. |
  | `audit/audit_plan.md` | shown | The map of the project's areas and their state, read by the architect pass before a design. |
  | `audit/known_defects.md` | shown | Read for the place a change reaches; shown as the file itself only (Vision v10). |
  | `audit/leases.md` | shown | The coordinating session and its leases, read on resuming coordinated work. |
  | `audit/INVENTORY_exclusions.md` | shown | The files the knowledge base never examined, read before intake. |
  | `audit/requests/*` | shown | The owner's words a unit cites, read on resuming it. |
  | `audit/reviews/*` | shown | The review log and the reports its rows cite, read on resuming a review. |
  | `README.md` | shown | The reading guide the agent reads first at orientation. |
  | `INDEX.md` | shown | The canonical manifest the agent reads at orientation. |
  | `reference/INDEX.md` | shown | The guide router the agent reads at orientation. |
  | `topics/INDEX.md` | shown | The topic index the agent reads to answer from the knowledge base. |
  | `vision/*` and the other catalog folders (`reference`, `architecture`, `functional`, `strategic`, `solutions`, `topics`, `corpus/notes`, `research`, `strategy`, `tactics`, `deliverables`, `spikes`) | shown | In the shared memory catalog the agent consults; one row per folder. |

  The rows are ordered so that each exclusion precedes the folder row it carves from.
- **FS5 — Coverage test.** In each lens's battery: every `.md` docs-root path that the
  lens's own shipped Markdown files (the top level of its skill folder, where its
  `SKILL.md`, templates and support files sit) name in backticks or at the start of a `##` heading —
  placeholders `[x]`, `<x>` and `*` instantiated — is created in a fixture project and
  the site is built. A path written only as a bare file name, or under a folder not in
  that list, is not seen: the guide names this limit.
  The test fails, naming the paths and `GUIDE_docs_site_coverage.md`, when a named path is
  undecided; when a path decided "shown" has no page (a sidecar counts when its source has
  a source page); when a path decided "excluded" has a page; or when a reason does not
  read as a sentence (it starts with a capital letter and ends with a period, at least
  four words).
- **FS6 — Home opening.** The home's opening text is the first paragraph of prose in the
  reading guide after its title. Skipped, each as a whole block: headings, HTML
  comments, tables, fenced code, quotations, and list items with their indented
  continuation lines. With no such paragraph the opening is empty.

Acceptance criteria — done when:
- the site built from this repository has pages and tree lines for
  `audit/known_defects.md`, `audit/leases.md`, `audit/audit_plan.md`, the request records
  and the review reports, and no text of the register or the leases in the home, the
  chronology or the open-work cards;
- the coverage test is red on main (`ac1ae8f6`) in every lens and green after;
- the home of this repository's site opens with "Must-reads for this repository, in
  order." and no `## Team` list or comment;
- the battery is green in all four distributions and `shared_files.py --check` agrees.

## Interface Contract

The surface is the existing site; no new idiom.

| Surface | Variant | Behaviour |
|---|---|---|
| Documents page, tree | an `audit` folder holds shown documents | a folder line labelled by its folder name, its documents beneath, sorted by path |
| | `audit/requests` / `audit/reviews` hold shown documents | one folder line each, labelled |
| | a folder holds only undecided or excluded files | no folder line |
| | an audit file is a link or resolves outside the docs root | no line, no page |
| Document page | a shown audit document | the existing page kind: title, frontmatter labels, body |
| Search | a query matching the register's text | one hit naming the register as a document, like any page |
| Home, opening slot | the reading guide has a prose paragraph after the title (before or after a `## Team` list) | that paragraph |
| | only headings, lists, tables or comments | empty slot, as today when no paragraph exists |

UC3 has no actor-facing surface beyond these: its flow is the maintainer's, through the
battery and the guide (below).

## Capability Ledger

| Capability | Verdict | Evidence |
|---|---|---|
| Render a docs-root Markdown file as a page | EXISTS | `docs_site.doc_page` |
| List documents by folder | EXISTS | the `tree` in `docs_site.build`; extended to shown audit pages |
| Confine a read to the docs root | EXISTS | `sdlc_core._memory_safe`, used by `knowledge.memory_records`; now also by the audit pages |
| Declare what the site shows and does not, with a reason | INADEQUATE | `knowledge.memory_records` skips dot folders, `harness_*`, `INDEX.md` and `features_history.md`, and `audit_pages` lists six paths, with no reason and no decision for anything else; `SITE_DECISIONS` in `docs_site.py` states them, and `memory_records` keeps its own rules for the catalog |
| Know the docs-root paths a lens names | MISSING | no list of document kinds in `sdlc_core` or `docs_site`; built in the test from the lens's own Markdown |

## Guide check

No CURRENT guide covers the site (`reference/INDEX.md`: four guides, none on it). The owner
asked for one (`#R2`): `reference/GUIDE_docs_site_coverage.md`, `source_kind: document`,
`source:` the owner's words `#R2` and the decision `#R4`, with the procedure below; the
snapshot in `reference/.sources/` quotes R2 and R4.

**The guide's content.** *When:* consult it when a change makes any lens's shipped
Markdown name a docs-root path it did not name, renames or removes one, or adds a
register, a folder or a section the agent reads at orientation or on resuming work;
the coverage test failing is the same moment. *Decide:* apply F-072's check rule — the
agent reads it to orient or resume: shown; it does not (generated duplicate, snapshot,
set-aside material, probe code): excluded, with the reason in one sentence. *Before
showing a register:* read the Vision clause that admits it; a register the Vision
restricts (the defects register under v10) is shown only as its own page and tree line,
never in the home, the chronology, the state view or a count. *Then:* add or change the
row in `docs_site.SITE_DECISIONS`, run the coverage test in every distribution
(`shared_files.py` copies), build this repository's site and open the document.
*Never:* show anything the agent does not read; add a view, count or order for it.

## Impact

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/scripts/docs_site.py` | `SITE_DECISIONS` + `site_decision(rel)`; `audit_pages` lists shown `audit/`, `audit/requests/`, `audit/reviews/` documents through `_memory_safe`; the tree adds shown audit pages; `opening_paragraph` takes the first prose paragraph |
| `skills/agentic-sdlc-skill/docs_site/strings.js` | folder labels `folder_audit`, `folder_audit_requests`, `folder_audit_reviews` |
| `skills/agentic-sdlc-skill/scripts/test_docs_site.py` | `Criterion16Coverage` (FS1–FS5), `HomeOpening` (FS6); `Documents.test_the_tree_is_the_catalogs_list` becomes tree = catalog + shown audit pages (R4); `test_audit_documents_have_pages_but_are_not_in_the_tree` renamed and inverted for the tree |
| `distributions/*/skills/*/` same three files, `scripts/shared_manifest.json` | identical copies through `shared_files.py`, counted once (`GUIDE_skill_family_changes.md`) |
| `ai_docs/reference/GUIDE_docs_site_coverage.md`, `ai_docs/reference/.sources/docs-site-coverage.md` | the guide and its source |
| `ai_docs/` indexes, request record, E2E, merge brief, `strategic/architecture.md` Component Map row for the site | closure |

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `docs_site.audit_pages` | `docs_site.build` (only caller; grep and symbol search agree) | the orientation sources, `topics/INDEX.md`, project notes, review log, handoff sources and request records keep their pages | `Criterion01CheckRule`, `Documents` |
| P2 | `docs_site.opening_paragraph` | `docs_site.build_home` (only caller) | a reading guide whose first prose paragraph follows the title keeps it as the opening | `Criterion02FourQuestions` |
| P3 | the `tree` in `docs_site.build` | `app.js` `pageDocuments` | folders sorted, documents sorted by path; every catalog record stays listed | `Documents` (amended by R4) |
| P4 | the chronology and the home | `build_home`, `app.js` | no event and no home text comes from the defects register or the leases | `Criterion16Coverage` |

## Security and Threat Model

- **T1 — Wider rendering of `audit/`.** The site renders files the user's repository
  already holds, with the escaping every page has (`_esc`, `markdown`). A security entry
  of the register names only place and kind (v10), so its page carries no evidence. No
  new input source, no network.
- **T2 — Links out of the docs root.** Audit pages pass `_memory_safe` like the catalog
  (FS2): a link, a junction or a path resolving outside the docs root is not rendered or
  zipped. This also closes the unguarded read `audit_pages` had. The work page's project
  notes and every file the chronology reads (analyses, spikes, project notes, request
  records, review log, ADRs, corpus notes and sidecars) go through the same guard; the
  chronology's one caller, `build_home`, feeds "Lately" and the chronology page, and on
  this repository the event count is unchanged (1342).
- **T3 — Sharing.** `--zip` writes the site to share: after this change the archive
  carries the register and the leases, as the repository does. Sharing stays the user's
  act on their own files; the `--zip` behaviour is unchanged and no file the repository
  does not hold enters it.
- **T4 — A test reading shipped Markdown.** Reads the skill's own files, in the test only.

## Action Plan

1. Tests for FS1–FS6 (amend `Documents`); show them red on the baseline in every lens.
2. `docs_site.py` and `strings.js`; green.
3. Copy to the distributions with `shared_files.py`; all four batteries.
4. The guide and its source; `index`.
5. Closure: E2E script, closure review, merge brief, `check`.

## Test Strategy

TDD in `test_docs_site.py`. The coverage test is its own probe, run on the baseline in each
lens's skill folder: red on every undecided named path (the decision table does not exist
on main). The tree and home tests are red on the baseline for their own reason (no audit
lines; the Team list is the opening). Confinement is probed twice: with a real link where
the machine permits one, and with `sdlc_core._memory_safe` patched to refuse `audit/project_notes.md`, which
has a page on main, red on the baseline (which never calls it); junctions are covered by
`_memory_safe`'s own tests, not here. Full battery in every
distribution (`python -m unittest discover -s scripts -p "test_*.py"`),
`shared_files.py --check`, `sdlc_check.py check`; the site of this repository is built and
read for the acceptance criteria.

## Diary / Current State

**2026-12-19 — opened.** Inventory of F-070..F-113: the documents the agent reads and the
site lacks are the defects register (F-107), the leases (F-088), the audit plan, the KB
inventory of exclusions (F-084) and the review reports; the request records and the
requirement ids (F-085) are already on the site. Also found: since F-098 the home opening
is the README's `## Team` list and an escaped HTML comment.

**2026-12-19 — design review.** Round 1 FAIL, round 2 PASS with warnings; each round's
findings and how they were answered are in `audit/reviews/REVIEW_LOG.md`. The owner chose
audit documents in the tree (`#R4`).

**2026-12-19 — implemented.** `SITE_DECISIONS`, the confined audit pages, the tree and the
home opening in `docs_site.py`, three folder labels in `strings.js`, copied to the four
skill folders (`shared_files.py`: 39 identical). The new tests were red on `ac1ae8f6` in
every lens and are green; full battery green in all four distributions. Closure review
round 1: PASS with warnings, corrected (`audit/reviews/REVIEW_LOG.md`); among them the
work page and the chronology now read through the same docs-root confinement as the pages
(T2). Round 2 scoped re-review PASS.

**2026-12-19 — closed.** `check` CLEAN after `mark`; merge brief
`solutions/MERGE_REVIEW_docs_site_coverage.md`; E2E script
`solutions/E2E_TEST_docs_site_coverage.md`. Preservation constraints P1–P4 are named in the
docs-site row of `strategic/architecture.md` (no code guide for the site). Merge into main
is the owner's.
