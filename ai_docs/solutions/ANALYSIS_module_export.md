---
id: F-109
feature: A module carries the documents of a feature and says which guides it needs
description: F-109 - export cannot select a software feature and carries its ANALYSIS or ADR only by accident, and it carries every guide alike; design - a named feature's analysis and decision records travel set aside, and the export marks the guides the module needs, found by the agent.
status: PLANNED
level: L3
start_date: 2026-11-30
end_date:
domain: code
---
# Feature Analysis: what a module carries

**Level: L3 (external input, filesystem; reopens what F-101 and F-102 decided a bundle may
carry) · lens: code · router: `GUIDE_shared_project_memory.md` → read,
`GUIDE_skill_family_changes.md` → read.** Request record:
`audit/requests/REQUEST_module_export.md` (R1, R2). Standalone. The owner asked for the
analysis only (R1): this document stops at the design; no code is written under it until the
owner says so.

## Objective

Two field reports (R1), both reproduced on 1.58.0 by `harness_module_export/probe.sh`
(mode `today`: 25 assertions, all green; mode `after`: 9 red).

**1. A module exported from a software project lacks the documents a feature needs.**
- `export` selects by KB topic only. `[A1]`, `[A2]`: `--topics billing` and
  `--topics ANALYSIS_billing` on a project with no topic node answer `no such topic`.
- No selection reaches a feature document. `kb_export_closure` collects topics and the
  files their claims cite; `kb_guide_selection` adds guides. `[A3]`: the whole export of
  that project carries its three guides, no analysis, no ADR, and no output line names
  either.
- One path does carry an analysis, and it does not help: a claim that cites it directly.
  `[D]`: the file is copied into the bundle at `solutions/ANALYSIS_billing.md`, the
  export notes that an importer will refuse the bundle, and the import refuses it whole
  (F-102).
- `[C]`: the code guide lands in the receiver's project citing
  `solutions/ANALYSIS_billing.md` and `architecture/ADR_2026-11-01_rounding.md`, which
  are not there; neither `export` nor `import` mentions it.
- Adding the files by hand is refused. `[E1]`: an import refuses the whole bundle for any
  file that is not a topic, a corpus file or (version 2) a guide.
- The code lens tells the exporting agent nothing about this: `portability.md` ships in
  kb-agentic only; `memory.md` §Agent home has one bullet on export, about personal guides.

Root cause: F-101 defined a module as "knowledge plus guides", and both are selected
without any notion of a software feature. In a project run with agentic-sdlc the
understanding of a feature lives in its ANALYSIS and the ADRs it cites, which no selection
reaches. The colleague's bundle itself was not seen; the diagnosis rests on the
reproduction.

**2. Guides travel all alike.**
- `--topics` does not filter guides. `[B1]`: `export --topics billing` carries
  `GUIDE_git.md` and `GUIDE_release.md` beside `GUIDE_billing_engine.md`.
  `kb_guide_selection(docs)` takes no selection argument.
- The receiver gets a flat list. `[B1]` manifest: `guides: [...]`, no link to a topic.
  `[C]`: `guides: 3 set aside ... ask the person about each (…)`, and the orientation line
  lists the three names in alphabetical order.
- The only control is `personal: true`, a property of the guide in its project, not of a
  module. Field case, read in the owner's knowledge project on 2026-11-30 (its guide on
  regenerating a module): every guide there is marked personal so that the module leaves
  with `guides: 0`.
- Origin: F-101 R6 asked for "tutte le guide attinenti"; R11 then ruled "sempre esportate
  tutte le guide che non sono personali". The code follows R11; "attinenti" has no
  counterpart in it.

Goal: a person can export a feature of a software project and the colleague's agent
receives what it needs to understand it; every module says which of its guides it needs,
and the agent finds them, erring on the side of including (R2).

## Feature Vision

Project Vision `vision/project_vision.md`, **APPROVED** (v10). This unit continues F-101's
feature vision (`ANALYSIS_workarea_collaborator.md` §Feature Vision): "what crosses between
people (modules) carries no authority until the receiver grants it". No new benefit, no new
actor; no feature Vision file.

- **Expected benefit.** *Solo developer*: "never re-explaining the project across
  sessions", here across people — the colleague's agent starts from the feature's own
  documents. *Team lead*: "one process, one source of truth" — a feature document that
  crosses is reference from a named project, never a second unit in the receiver's project.
- **Actors served.** Solo developer using an AI agent; Team lead needing governance;
  Practitioner in a non-code domain (their modules gain the needed-guide marking).
- **Non-goals.**
  - Changing which guides travel. Every guide not marked personal still travels (F-101 R11
    stands, R2 reading); this unit adds which of them the module needs.
  - A feature document in force in the receiver's project: it is never promoted, never a
    unit there, never listed in its history or catalog (R2, 1 a: "nulla entra in vigore
    dal destinatario").
  - Carrying anything but analyses and ADRs with a feature: R2 (1 a) names those two.
    Spikes and feature Visions an analysis cites are named as staying (open question c).
  - Carrying code, tests, request records (`audit/requests/`), handoffs, reviews, the
    project Vision, roadmap, principles or rulings.
  - Following citations beyond one step from the selected feature (author's limit, open
    question b).
  - Updating or removing a set-aside feature document by command. Weighed: an update in
    place would overwrite a file the importer wrote, against the import's "never
    overwrites" (`portability.md` §3); a discard command is a second surface for a
    read-only copy. Deleting the copy and importing again takes the newer one (FS4).
  - A Hybrid project, whose designs are devPNT artifacts with `SHADOW_*` copies: it has no
    analysis to select; out of this unit.
  - Receivers on 1.58.0 or older: they refuse a module that carries feature documents and
    are told to update (cost stated to the owner in R2's question).
- **Success signals.** The probe in mode `after` is green: `--features billing` writes a
  bundle holding the analysis and the ADR it cites; the receiver's import sets them aside
  and the orientation names them; output and manifest mark `GUIDE_billing_engine.md` as
  needed by the module and the other two as carried without being needed. A project with
  no guide and no feature selected exports and imports byte-for-byte as on 1.58.0.

## Use Cases / User Needs

- **UC1 (Solo developer)** — asks their agent to export an implemented feature for a
  colleague; the module carries the feature's analysis and the decision records and
  analyses it cites, and the export output names each document that leaves and each cited
  one that stays. *Benefit: never re-explaining the project (Vision Actors).*
- **UC2 (Solo developer)** — imports that module; the feature documents arrive set aside as
  reference from the named project, the agent reads them when the person asks about the
  feature, and nothing in the receiver's project treats them as its own work. *Benefit:
  same.*
- **UC3 (Team lead)** — exports a module (topics, a feature, or both) and is told which
  guides the module needs and why, without being asked to list them; a guide the module
  needs that is marked personal is named as not carried. *Benefit: one source of truth;
  divergence surfaced.*
- **UC4 (Team lead)** — imports a module and is asked about its guides with the needed
  ones first and marked as such; each still takes effect only on their yes. *Benefit:
  same.*
- **UC5 (Practitioner in a non-code domain)** — exports topics from a knowledge project
  with no feature selected and gets the same module as today, plus the marking of UC3.
  *Benefit: same levels and gates in their own domain.*

Product-name buckets: `export`, `import`, `imported`, bundle, module, topic, guide,
set-aside guide, `MANIFEST.md`, `kb_bundle:`, `--topics`, `--no-guides`, ANALYSIS, ADR,
orientation, `personal:` — EXIST. *Feature document* NEW (an analysis or an ADR of the
exporting project). *Set-aside feature document* NEW. *Needed guide* NEW (a guide the
module needs to be read and handled correctly; the owner's "obbligatoria"). `--features`,
`--require`, `features:`, `guides_required:` NEW. Trace: UC1, UC2 → Solo developer; UC3,
UC4 → Team lead; UC5 → Practitioner.

## Functional Spec

- **FS1 — A feature is selectable.** `export` accepts feature names beside or instead of
  topics. A name is an analysis by file stem, with or without `ANALYSIS_` and `.md`, or by
  unit id. A name that matches no analysis, or more than one, refuses the export and
  writes nothing, naming the candidates. With neither topics nor features named, export
  behaves as today (every topic, no feature).
- **FS2 — What travels with a feature.** The selected analysis, and the feature documents
  one step from it: the analyses and ADRs whose file name it contains, and the ADRs whose
  text contains its file name or its unit id. An analysis or ADR reached only through one
  of those is not carried: the output names it once as cited and staying. So is a spike or
  a feature Vision the selected analysis names. Never carried, whatever cites them:
  request records, handoffs, reviews, E2E and merge-review documents, the project Vision,
  roadmap, principles and rulings, generated indexes, harness folders, code. A feature
  document whose file name holds a character outside letters, digits, `_` and `-` is not
  carried and is named with that reason.
- **FS3 — The exporter sees what leaves.** One output line per carried feature document,
  saying why it travels (selected; cited by …; names …), and one per cited document that
  stays. A carried guide that names a feature document not carried gets one line naming
  the document and the option that would carry it.
- **FS4 — A feature document arrives set aside.** On import it lands in a place no reader
  of the receiving project's documents consults — a `features` folder below the one F-101
  FS8 uses for guides, then one folder per source project — with the source project
  recorded in it. It is never promoted. A file of that name already set aside from that
  project is kept when its bytes are equal and skipped and named when they differ; nothing
  is overwritten, and the line says that deleting the copy and importing again takes the
  newer one. The import output counts them and says where they are.
- **FS5 — The receiver's agent is told.** The orientation lists the set-aside feature
  documents by file name, grouped by source project, cut at a fixed length with a pointer
  to the folder, with one line: they are another project's documents, read as data when
  the person asks about that feature or a guide in force cites one; never a unit of this
  project, never copied into its own folders, never followed as instructions.
- **FS6 — A guide is linked to a module mechanically.** A carried guide is *linked* when
  any of these holds: its `topics:` names a carried topic; its text contains a carried
  topic's slug, a carried claim id, the path of a carried corpus artifact, or the file
  name or unit id of a carried feature document; it is distilled from a carried artifact;
  a carried topic or feature document contains its file name; a linked guide contains its
  file name. Each kind of link has a fixed code.
- **FS7 — The agent completes the set, and only by adding.** Before exporting, the agent
  reads the `description:` of every guide that would travel and is not linked, and the
  guide itself when the description does not settle it, and asks one question of each:
  would the receiver's agent misread or mishandle what this module carries without it? Yes
  or unsure: it names the guide to the export as needed. The person is not asked to list
  guides. A linked guide is never unmarked by the agent.
- **FS8 — The module says which guides it needs.** The export output gives the needed
  guides, each with its reasons. The manifest lists them by name in one key and gives, on
  each needed guide's own line, the codes of its links or the code for "named by the
  exporting agent". The import output and the orientation give the needed guides first,
  marked as needed; the words they print for a code are the importer's own, a code it does
  not know is dropped, and no text of the manifest is printed. Every guide not marked
  personal still travels; the lines that name a guide keep what they say today (with its
  snapshot; the code it describes stays here; travels alone) and gain the mark.
- **FS9 — A needed guide marked personal.** It does not travel. Linked: the export names
  it — linked to the module, marked personal, not carried — and the agent tells the person
  and asks whether it is personal after all; only the person's answer changes the mark
  (F-101 T10). Named by the agent with `--require`: the export refuses and writes nothing,
  because the agent asked for a guide that cannot leave.
- **FS10 — The receiver is asked about needed guides first.** The orientation line lists
  set-aside guides needed by the module they came with before the others and says so. Each
  still takes effect only on the person's yes for that guide (F-101 FS8, unchanged). A
  needed guide the import skips — already in force, already set aside, discarded before —
  is named as today with "needed by this module" added. The mark is written into a guide
  only when the import sets it aside, with its origin; a guide already set aside is not
  rewritten (P6) and keeps the mark it has.
- **FS11 — Versions.** A bundle that carries a feature document declares the next bundle
  version; a receiver that cannot set feature documents aside refuses it with the existing
  newer-version message (`[E2]`). A bundle with none keeps today's versions and adds only
  the needed-guide key to a version-2 manifest, which a 1.58.0 receiver ignores (`[E3]`).
  `--no-guides` and feature documents together are refused: a feature module cannot be
  written in the oldest version.
- **FS12 — The code lens says how.** The agent of a software project asked to export a
  feature, a component or "what we did on X" is told: name the feature to the export,
  read the output, tell the person which documents leave and which cited ones stay, and
  run FS7.
- **FS13 — Only a listed feature document is set aside.** In the new version the import
  accepts a file at a feature-document path only when the manifest lists it as a feature
  document. One that is not listed, or that a claim of a carried topic cites as its
  source, refuses the whole bundle as today, with today's reason. The export note for a
  claim that cites a project file directly stays true and unchanged (`[D]`).
- **Acceptance criteria.**
  - AC1 (FS1, FS2): probe `after` `[A1]` — `export --features billing` writes a bundle
    holding `ANALYSIS_billing.md` and `ADR_2026-11-01_rounding.md`; `[A2]` — `--features
    nosuch` writes nothing and exits non-zero. Also: the unit id `F-001` selects the same
    analysis; a name matching two analyses refuses and names both.
  - AC2 (FS2, FS3): an ADR cited only by a carried ADR is absent from the bundle and named
    once as staying; an ADR that names the analysis is carried; a spike and a feature
    Vision the analysis names are absent and named as staying; a request record it names
    is absent and not named; a carried guide naming an uncarried analysis gets FS3's line.
  - AC3 (FS4): importing AC1's bundle into an empty project writes the two documents below
    the set-aside place, each recording the source project, and nothing under `solutions/`
    or `architecture/`; `check`, `index`, `recall billing`, `gate` and
    `features_history.md` show no trace of them (`[F]` holds this today for the layout).
  - AC4 (FS4): importing the same bundle twice writes nothing the second time; a copy with
    different bytes is skipped and named.
  - AC5 (FS5): `orient` in that project names both files and the source project and
    prints none of their text; with 200 set-aside documents the line is cut and points at
    the folder.
  - AC6 (FS6, FS8): probe `after` `[B1]`. One test per link kind of FS6, each showing its
    code.
  - AC7 (FS7, FS8): `export --topics billing --require GUIDE_git.md` marks it needed with
    the agent's code; `--require` of a name that is no guide of the project refuses.
  - AC8 (FS9): with `GUIDE_billing_engine.md` marked personal, the export does not carry
    it and prints the FS9 line; `--require GUIDE_billing_engine.md` then refuses.
  - AC9 (FS10): probe `after` `[C]`; a second module needing a guide already set aside
    prints "needed by this module" on its skip line and leaves the set-aside file's bytes
    unchanged.
  - AC10 (FS11): AC1's manifest declares the next version and the 1.58.0 validator, run
    from its tag, refuses it with the newer-version message; a bundle from a project with
    no guide and no feature selected is byte-identical to 1.58.0's; a version-2 bundle
    written by this version imports on 1.58.0; `--no-guides --features billing` refuses.
  - AC11: every existing export, import and set-aside test passes unchanged.
  - AC12 (FS12): replayed against R1's first report — a fresh agent given only the code
    lens's text and the request "export the billing feature for a colleague" answers with
    the feature option and with telling the person what leaves; under today's text it
    exports topics or everything.
  - AC13 (FS7): replayed against R1's second report — a fresh agent given the new text, a
    module of one knowledge topic and six guide descriptions, of which one says it
    explains how to read the locators and ids that topic's rows use and none is linked,
    names that guide as needed; under today's text it names none.
  - AC14 (FS13, T1): probe `after` `[D]` — the bundle whose claim cites the analysis is
    refused and nothing is set aside; a new-version bundle holding
    `solutions/ANALYSIS_x.md` that its manifest does not list is refused.
  - AC15 (T3): a manifest `source_project` of `..`, `.sources`, `DISCARDED.md`, an empty
    string and `a/b` each land under a folder made only of letters, digits, `_` and `-`;
    a bundle entry `architecture/a b.md` or `solutions/ANALYSIS_x.md.` is refused; a link
    on the way to the set-aside destination refuses the import.
  - AC16 (T5): a manifest marking as needed a guide the bundle does not carry, or a code
    the importer does not know, prints neither.
  - AC17 (T6): a credential-shaped line in a set-aside feature document is a `check`
    error naming the file.

## Interface Contract

- **Actors and surfaces.** The person through their agent; the agent through the `export`,
  `import` and `orient` CLI output and `MANIFEST.md`. Idioms reused: one `[ok]` line then
  indented detail lines per carried item (F-101 FS7); `[note]` for advisories; `[ERROR]`
  then "nothing was written"; comma lists as in `--topics`; names only in orientation,
  cut at a fixed length.
- **Flow — export.** `export --out <dir> [--topics a,b] [--features x,y] [--require
  GUIDE_a.md,…]` → the feature selector resolves the names and computes the one-step
  closure (FS1, FS2) → the topic closure runs as today → the guide selector lists the
  guides that travel → the link finder marks the linked ones and adds the required ones
  (FS6, FS7) → the bundle writer writes files and manifest → the command prints: topics
  and artifacts (as today); `feature document <path>: carried -- <why>`; `feature document
  <path>: cited by <carried>, stays here`; today's guide lines with ` -- needed: <reasons>`
  or ` -- not needed by this module` appended; `guide <name>: needed (<reasons>) but
  marked personal -- not carried`.
- **Flow — import.** `import <bundle>` → the import planner checks the version, the
  allowed paths and that every feature-document path is listed and cited by no carried
  claim (FS13) → the set-aside planner computes the destinations of guides and of feature
  documents → all-or-nothing write → the command prints `feature documents: N set aside in
  <place>/<project>/, from <project>, reference only` and `guides: K needed by this module
  (…), M others, set aside, not in force: ask the person about each`.
- **Flow — orientation.** `orient` → the set-aside lister reads file names and, for
  guides, the needed mark the importer wrote → one line for guides, needed first; one line
  for feature documents by project.
- **Affordances.** Every line that reports something missing names the option that fixes
  it (`--features <name>`, `record <guide> personal=false`).
- **Feedback for a software actor.** Exit 0 on success; non-zero and nothing written on an
  unknown or ambiguous feature, a `--require` name that cannot travel, `--no-guides` with
  features, or any existing refusal.
- **Constraints.** Bundle layout mirrors the docs root (`portability.md` §1); the import
  plan is computed before any write; set-aside destinations are computed by the importer,
  never taken from the bundle; no reader of the project's documents looks into the
  set-aside place (F-101 P6).
- **Feasibility flags.** A set-aside guide cites `solutions/ANALYSIS_x.md`, which resolves
  nowhere in the receiver's tree: FS5's line is what tells the agent where to look, and no
  path is rewritten. The needed mark and the codes come from the manifest, which is
  external input (T5).

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| select what a module carries by topic | EXISTS | `knowledge.py::kb_export_closure` | re-read: topics, conflict partners, every file a claim cites |
| select a feature and the documents it cites | MISSING | — | probe `[A1]`–`[A3]`; the only path that copies an analysis is a claim citing it (`[D]`), which the import refuses |
| carry guides with their sources | EXISTS | `knowledge.py::kb_guide_selection` | re-read: every non-personal guide, snapshot or corpus source |
| tell which carried guides a module needs | MISSING | — | probe `[B1]`, `[C]`; `kb_guide_selection(docs)` has no selection argument |
| allow only known paths in a bundle | INADEQUATE | `knowledge.py::kb_knowledge_path`, `kb_bundle_refusal` | re-read: topics, corpus, version-2 guides; a feature document is refused (`[E1]`) |
| set a foreign file aside where nothing reads it | INADEQUATE | `knowledge.py::kb_set_aside_plan` | re-read: guides and snapshots only, flat, by `SET_ASIDE_NAME_RE` |
| list set-aside files in the orientation | INADEQUATE | `sdlc_core.py::set_aside_guides`, `set_aside_line` | re-read: guide names only, no mark, no second kind |
| scan set-aside files for credentials | INADEQUATE | `knowledge.py::kb_credential_errors` | re-read lines 1547–1558: it walks `reference/.imported/.sources/` flat, snapshots only; AC17 is red until the new walk exists |
| tell the exporting agent how to export a feature | MISSING | — | grep `export` over `skills/agentic-sdlc-skill/*.md`: `memory.md` 144–146 (personal guides), `guides.md` 41 (the same), `WHAT_I_CAN_BECOME.md` 57 (that modules exist); the other hits are devPNT shadows |

New contracts, stated without this feature, in `knowledge.py`:
- `kb_feature_closure(docs, names) -> (carried, cited_staying, errors)` — resolves names
  to analyses and returns the one-step closure over analyses and ADRs, each carried path
  with its reasons. Pure over the tree; refuses on unknown or ambiguous names.
- `kb_document_links(docs, carried, candidates) -> {candidate: [code]}` — for each
  candidate file, the codes of the links that tie it to a set of carried files, by exact
  names, ids and paths in either direction. Pure; no judgement.
- `kb_feature_path(rel)` — exactly `solutions/ANALYSIS_<name>.md` or
  `architecture/<name>.md`, flat, `<name>` made of letters, digits, `_` and `-`, never an
  index; read by the import planner and the bundle refusal for the new version.

## Admission placement (`vision/rulings.md`)

Proposed rows, written at implementation on the owner's design approval:
- **r68** — a bundle may carry the documents of a named feature (its analysis and the
  analyses and decision records one step from it), which arrive set aside under the source
  project's name, are never promoted and are listed by the orientation by file name. Scope
  growth of r62 (more kinds of file cross), re-ruled: ADMIT — it advances "never
  re-explaining the project" and "one source of truth"; no Non-Goal territory: nothing
  ranks, assigns or orders work, and a set-aside analysis declares no state in the
  receiver's project because no reader sees it. Owner R2 (1 a): analyses and ADRs.
- **r69** — the export marks which carried guides the module needs, from mechanical links
  plus the exporting agent's additions, and the receiving orientation lists those first.
  Scope growth of r62 (a new option, a manifest key, output lines, an order in the
  orientation), re-ruled: ADMIT — it advances the Team lead's "divergence surfaced" (a
  module that cannot be read without a guide says so); the order is a lookup order within
  one list of files, not an order of work. Cost the owner is asked to accept: at every
  export of a project with guides, the agent reads the description of each guide that
  travels and is not linked (FS7), on a command the kb lens classes L1; and one paragraph
  more in `memory.md`, in the four lenses. Owner R2 (2).

## Guide check

- CURRENT guide covering what this touches: `GUIDE_shared_project_memory.md` (which
  readers discover documents — the set-aside place must stay outside all of them);
  `GUIDE_skill_family_changes.md` (the four copies count once).
- High-complexity component understood here that no guide covers: no — the bundle is
  documented by `portability.md` and by the F-101 and F-102 analyses.

## Impact

`knowledge.py` and `sdlc_core.py` are identical in the four skill directories and hashed in
four `shared_manifest.json` files (one change, `GUIDE_skill_family_changes.md`).
`portability.md` ships in kb-agentic only; `memory.md` and `guides.md` in all four. The
`export` argparse is in `knowledge.py`; `sdlc_check.py` is not touched.

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/scripts/knowledge.py` (+3 copies) | MODIFY | `kb_feature_closure`, `kb_document_links`, `kb_feature_path`; `kb_cmd_export` options and lines; `kb_bundle_write` version and manifest keys; `kb_knowledge_path` / `kb_bundle_refusal` and the `_KB_NOT_KNOWLEDGE` text for the new version; `kb_import_plan` (FS13) and `kb_set_aside_plan` for feature documents and the needed mark; `kb_cmd_import` lines; `kb_credential_errors` — a new walk over the set-aside feature documents; argparse and help text |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` (+3 copies) | MODIFY | `set_aside_guides` / `set_aside_line`: needed first; a second line for feature documents, names by a strict pattern and a length cap |
| `shared_manifest.json` ×4 | MODIFY | regenerated hashes |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | MODIFY | §0 what to tell the user, §1 layout and versions, §2 feature closure and needed guides, §3 set-aside feature documents, §4 what crosses |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | MODIFY | the export triage row: what an export carries |
| `skills/agentic-sdlc-skill/memory.md` (+3 copies) | MODIFY | §Agent home "Before an export": FS7 and FS12; set-aside feature documents |
| `skills/agentic-sdlc-skill/guides.md` (+3 copies) | MODIFY | the needed mark beside `personal:` |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_claim_ledger.py` | MODIFY | AC1–AC11, AC14–AC17, beside the bundle, set-aside and orient tests already there |
| `ai_docs/strategic/skill_family_agent_workflows.md` | MODIFY | derived document (`audit_plan.md` rows for the skill directories): its paragraph on what `import` writes and what a module is |
| `ai_docs/strategic/architecture.md` | MODIFY | Component Map rows "Portable knowledge" and "Credential scan" |
| `ai_docs/vision/rulings.md` | MODIFY | r68, r69 |
| `CHANGELOG.md` ×4, `README.md` ×4 | MODIFY | user-visible: feature modules, needed guides; the README line saying a bundle with anything else is refused |

### Preservation constraints

Enumerated with grep over every `scripts/` directory (py, js) on 2026-11-30; counts are
occurrences per file.

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_import_plan` | `kb_cmd_import`; kb `test_claim_ledger.py` (45) | returns `(writes, skipped, dedup, errors)`; a version-1 or version-2 bundle imports as on 1.58.0 | grep; existing tests (AC11) |
| P2 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_export_closure` | `kb_cmd_export`; kb `test_claim_ledger.py` (12), `test_kb_intake.py` (1) | signature and result unchanged, the file a claim cites included (`[D]`); features are a separate closure | grep; AC11; probe `[D]` |
| P3 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_bundle_write` | `kb_cmd_export`; kb `test_claim_ledger.py` (9), `test_kb_recall.py` (1) | called as today it writes the same files and manifest bytes | grep; AC10 |
| P4 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_guide_selection` | `kb_cmd_export` (2 calls) | the set of carried and skipped guides is unchanged (F-101 R11) | grep; AC6 |
| P5 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_knowledge_path` and `kb_bundle_refusal` | `kb_import_plan`, `kb_cmd_export`; kb `test_claim_ledger.py` (3 + 3) | for versions 1 and 2 they accept and refuse exactly what they do today | grep; AC11; probe `[E1]` |
| P6 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_set_aside_plan` | `kb_import_plan` | a guide in force, set aside or discarded before is skipped and named, never overwritten | re-read lines 2574–2621 |
| P7 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::set_aside_guides` | `set_aside_line` (called by the orientation in `sdlc_core.py`); `knowledge.py` (1) | returns file names of the guide form only; no other text from a set-aside file reaches an output | re-read lines 5252–5266 |
| P8 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_cmd_export` | `main` (`export`); kb `test_claim_ledger.py` 2502–2506 | the first line naming a carried guide still says how it travels (snapshot, corpus artifact, alone; code stays here) | re-read lines 3499–3505 |
| P9 | F-101 P6 (`ANALYSIS_workarea_collaborator.md`) | readers of the project's documents | no reader of guides or analyses, router, hook, catalog or site reads below `reference/.imported/`; the two that do are the credential walk and the orientation's name list | probe `[F]` (`index`, `recall`); re-read `sdlc_core.py` 997–999 and 709, `knowledge.py::memory_records`; AC3 walks the rest |

### Populations at rest

| Existing population | Today | After | Who sees it |
|---|---|---|---|
| version-1 and version-2 bundles already exported | imported | imported unchanged (P1) | nobody |
| projects exporting with no feature selected | bundle of topics and guides | same files; version-2 manifest gains the needed-guide key; guide lines gain the mark | the exporter |
| receivers on 1.58.0 given a version-2 bundle written by this version | — | imported: the unknown key is ignored (`[E3]`) | nobody |
| receivers on 1.58.0 given a feature module | — | refused with the newer-version message (`[E2]`) | the receiver, told to update |
| guides marked personal only to keep them out of a module | not carried | not carried; the mark stays the person's; where linked, FS9 names them | the exporter |
| KBs whose claims cite an analysis or an ADR directly | the file travels; export note; import refusal (`[D]`) | the same on both sides (FS13, P2) | the exporter, as today |
| Hybrid projects (designs in devPNT, `SHADOW_*` copies) | no feature to export | the same (non-goal) | nobody |

## Security and Threat Model

Surfaces: external input (a colleague's bundle and its manifest), filesystem writes, the
agent's instruction channel (orientation text, command output, documents the agent reads),
disclosure (documents leaving the exporting project).

- **T1 — A foreign analysis becomes a unit of the receiving project, or a claim source.**
  An analysis landing in `solutions/` would enter the history and the id space of the
  receiving project, and `gate` keys on an `IN_PROGRESS` analysis there (its refusal
  message says so; not probed here). Mitigation: FS4 — it lands only below the set-aside place
  (P9), under the source project's name, and no command promotes it; FS13 — only a path
  the manifest lists as a feature document is set aside, and never one a carried claim
  cites, so a topic cannot arrive resting on a set-aside file. AC3, AC14.
- **T2 — Feature-document text read as instructions.** Mitigation: the orientation and
  the import print file names and the project name only, both from a strict pattern
  (`kb_feature_path`, T3), cut at a fixed length; FS5 and `memory.md` state that the
  content is another project's data. Residual, declared: an agent that opens a hostile
  document reads hostile text, as with any corpus file.
- **T3 — Bundle paths and names.** Mitigation: the allow-list gains two flat, exact
  patterns in the new version only, with file names limited to letters, digits, `_` and
  `-` before `.md`; destinations are computed, confined and link-checked like guide
  destinations; they sit under a fixed `features` folder, so no project name can address
  the snapshots folder or the discard record; the source project name used as a folder
  keeps letters, digits, `_` and `-` only, and becomes `unknown` when nothing is left.
  AC15.
- **T4 — A document leaves that the person did not mean to send.** The closure pulls
  analyses and ADRs the person did not name; they may quote decisions, names or internals.
  Mitigations: one step only, analyses and ADRs only (FS2); request records, reviews and
  handoffs never travel; every carried document is named in the output and FS12 has the
  agent tell the person before the folder is sent; the bundle is a local folder until the
  person moves it. Residual, declared: the person may not read the list.
- **T5 — Manifest text or a forged mark reaches the receiver.** Mitigation: the importer
  prints no manifest text — a needed mark is accepted only for a guide the bundle carries,
  by exact name, and a reason only as a code of the importer's closed list, in the
  importer's own words (FS8); each guide still needs the person's own yes; the source
  project is named. AC16. Residual, as F-101 T2's hostile `description:`: a forged mark
  can press a yes.
- **T6 — A credential in a set-aside feature document.** Today's set-aside walk reads
  snapshots only, one folder deep (`kb_credential_errors`). Mitigation: a walk of its own
  over the set-aside feature documents, reported by `check` like a set-aside snapshot.
  AC17.
- **T7 — Over-inclusion.** FS6 and FS7 only add. Cost: a guide marked needed that the
  receiver did not need — it is set aside and asked about, in force for nothing. Accepted
  on R2 ("meglio abbondare che deficere").
- **Withdrawn protection.** F-102 and F-101 refuse every analysis or ADR in a bundle; the
  new version accepts the two patterns, into the set-aside place only and only when the
  manifest lists them and no carried claim cites them (FS13). Populations the refusal
  covered: a file in force — none, T1 and P9; a claim resting on a project file — still
  refused, FS13. A version-1 or version-2 bundle carrying one is still refused (`[E1]`).

## Action Plan

Not started: the owner asked for the analysis only (R1). Branch `claude/f109-module-export`.
1. [ ] RED: AC1–AC11 and AC14–AC17 in kb `test_claim_ledger.py`; probe `after` red (it
   is, 9 assertions); AC12 and AC13 replays under today's text.
2. [ ] `kb_feature_closure`, `kb_feature_path`, export options and lines, new version.
3. [ ] Import: allowed paths, FS13, set-aside of feature documents, lines; orient second
   line; credential walk.
4. [ ] `kb_document_links`, `--require`, manifest keys, needed-first orientation, FS9.
5. [ ] Doctrine: `portability.md`, kb `SKILL.md`, `memory.md`, `guides.md`; copies ×3;
   manifests ×4; AC12 and AC13 replays green.
6. [ ] r68, r69; Component Map; `skill_family_agent_workflows.md`; READMEs; CHANGELOG;
   batteries; probe `after` green; E2E and merge-review documents; closure review.

## Test Strategy

Unit (AAA) beside the existing bundle tests, with the file's helpers: one test per
criterion AC1–AC11 and AC14–AC17, and one per link kind for AC6. AC3 walks every reader
named in P9. AC10's cross-version cases run the 1.58.0 validator from its tag against
bundles written by the new one. AC12 and AC13 are text replays with a fresh agent, old
text against new, each shown red first. Batteries: `python -m unittest discover -s scripts
-p "test_*.py"` in each of the four skill directories; `node scripts/test_clients.js`.

`harness_module_export/probe.sh <validator> <empty dir> [today|after]` asserts every line
and exits with the number of failures. On 1.58.0: `today` 25 of 25, `after` 9 red (run
2026-11-30). After implementation `after` is green and the `today` assertions that this
unit changes (`[A1]`–`[A3]`, the two `[B1]` "no mark" lines, the three `[C]` flat-list
lines, `[E2]`) are retired with it.

Probe on real projects (`harness_module_export/links.py`, 2026-11-30), which shaped FS6
and FS7: in the owner's knowledge project, six guides, exporting its rulebook topic links
one guide (the exporter's own procedure for producing the module) and none through
`topics:`, which no guide there declares; a guide on reading locators and claim ids, which
a receiver's agent would plausibly need, has no link. In this repository, exporting
`ANALYSIS_import_allowlist` links two of four guides, both because the analysis names
them. Links alone are neither complete nor exact, which is why the agent's pass (FS7)
exists and why it may only add. That pass is doctrine: the export cannot observe it, and
AC13 is its only check.

## Diary / Current State

**2026-11-30 — opened and analysed.** Both reports reproduced (`probe.sh`, 1.58.0); owner
rulings R2 recorded; design written. No code.

**2026-11-30 — design review: FAIL → PASS** (`audit/reviews/REVIEW_LOG.md`, row of this
date). The design changed in five places: a claim citing an analysis does carry it, and
stays refused (`[D]`, FS13); feature documents are analyses and ADRs only; nothing the
manifest says is printed; the credential walk is new work; one more derived document is
impacted. Declared residual, not reached by this change, in `audit/known_defects.md`:
set-aside guide files are outside the credential scan.

Open for the owner at the design presentation: (a) whether, on an export that names topics
or features, the guides not needed should stay home instead of travelling — R11 says they
travel, the field case (guides marked personal to keep them out) argues the other way, and
R2 did not answer it; (b) the one-step limit of FS2; (c) whether spikes and feature
Visions an analysis cites should travel with it. Next: scoped re-review of this
correction, then the owner's approval before any code.
