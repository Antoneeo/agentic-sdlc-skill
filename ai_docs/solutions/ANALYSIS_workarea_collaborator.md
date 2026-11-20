---
id: F-101
feature: Agent home collaborator (many projects + KB folder)
description: F-101 - a person's agent home folder holds several ai_docs projects and a KB folder; the agent orients over all of them from the agent home, keeps each unit in the project its work touches, exchanges modules that carry guides without letting them govern on arrival, and mints person-prefixed unit ids.
status: COMPLETED
level: L3
start_date: 2026-11-20
end_date: 2026-11-20
domain: code
---
# Feature Analysis: Agent home collaborator

**Level: L3 · lens: code · router: `GUIDE_shared_project_memory.md` → read (docs-root
resolution, validator composition), `GUIDE_skill_family_changes.md` → read (identical copies
count once; per-lens files do not), `GUIDE_hooks.md` → read (orient is the SessionStart
command).** Request record: `audit/requests/REQUEST_workarea_collaborator.md` (R1–R20).
devPNT points at another project: Standalone. Depends on F-102 (merged, `d0311dd7`), whose
import allow-list this unit extends.

## Objective

The **agent home** is the boundary of a personal agent's memory (R18): what that agent has
access to. It gives the person an AI collaborator that works on several projects, learns
from documents and from experience, carries on day after day, and exchanges modules with
other agents. Nothing new is needed for the learning (R19): experience is the agent home's
guides, knowledge is its graph, the method is the skill. The term replaces "workarea",
never released (R20); the file names of this unit keep the old word.

A person keeps one folder, the **agent home**, holding several projects that already use
`ai_docs/` (each its own repository, often shared with colleagues) and a folder of documents
for a knowledge base. From there the agent is the person's daily collaborator across those
projects (R4). Each person has their own agent home; colleagues work on the same projects
through branches (R6) and exchange **modules**: knowledge plus the guides that go with it
(R5, R6, R11). Unit ids must not collide when several people open units in one project (R7).
Everything must keep working, unchanged, for projects and KBs made so far (R8). People
already use agent homes this way, ungoverned (R9). The person never edits a file or moves one
to get a result: where a decision is theirs, the agent explains it, asks, records the answer
and does the work (R13); a recorded answer is never asked again (R14).

As-is on main (`d0311dd7`), probes in `harness_workarea_collaborator/` over the committed
fixture `workarea/` (copied to a temp dir, never run in place):
- `[B]` a session started in the agent home sees none of its projects;
- `[D]` a module carries no guide (and, since F-102, a bundle that did would be refused);
- `[E]` `F-AP-101` is not recognised as a unit id;
- `[G]` `check` says nothing about a unit about `projA` written in the agent home's own
  `ai_docs/`.

**Mechanism of the field defect, stated as a hypothesis (no field sample, R10).** Edit hooks
already resolve the project from the edited file (`sdlc_core.py::hook_project`). The CLI
commands and `orient` resolve from the working directory: `resolve_docs_dir` →
`discover_docs_root(cwd)` fixes the docs-root name, then `find_project_root()` walks up from
cwd on its own. A session started in the agent home is therefore oriented on the
agent home only, and nothing tells the agent that a unit about `projA` belongs in `projA`'s
docs root; an agent that writes its ANALYSIS there puts the team's work in one person's
folder. The fixture reproduces that outcome; the R9 statement says "probabilmente". The fix
is orientation (tell the rule, show the projects) plus a `check` finding, not a change to
the resolver.

## Feature Vision

Project Vision `vision/project_vision.md`, **APPROVED** (v9). One ANALYSIS, three increments
(Action Plan); no capability is split into a unit of its own, so no feature Vision file.

- **Expected benefit.** *Solo developer*: "never re-explaining the project across sessions",
  extended across the projects of one agent home. *Team lead*: "one process, one source of
  truth": each shared project stays the source of truth for its own work while every member
  runs a personal collaborator over it, and what crosses between people (modules) carries no
  authority until the receiver grants it.
- **Actors served.** Solo developer using an AI agent; Team lead needing governance;
  Practitioner in a non-code domain (the KB folder). No new actor.
- **Non-goals of this unit.**
  - A read-only site over the whole agent_home: the author's scope choice, put to the owner at
    approval — the overview from the agent home (R5) is carried by the orientation; each
    project's own site is unchanged; a second unit if asked.
  - A recall that searches across projects.
  - Writing into a project from an agent home session: work on a project happens in a session
    opened inside it (R5). One exception: `unit-move` (FS4), on the person's yes.
  - Agent home guides in the validator: `check` in a shared project stays the same for every
    member; agent home guides appear only in that person's orientation.
  - Plan tasks naming an agent home guide (`_validate_plan_tasks` unchanged).
  - The edit-time verdict hook checking agent home guides: it checks the project's guides, as
    today for agent-global ones.
  - Any order, filter, count or column beyond Vision v9 Non-Goal 1, plus grouping by project
    as a lookup order (R5).
  - Reading the person prefix as an owner or assignee (R11: a namespace).
  - Anything for a user without an agent home except: the one question of FS1 for a folder
    that holds projects and records nothing (R13, R14), modules carrying guides (R11, R12,
    FS7), and the questions about set-aside guides after an import (FS8).
  - The person editing a file or moving one: every act below is the agent's, on the
    person's answer (R13).
- **Success signals.** The first session in a folder holding projects explains what a
  agent home is, asks once, records the answer and never asks again; a session started in a
  declared agent home is told which projects it holds, each project's open workstreams, and
  where units are written; a module exported by one person lands in a colleague's project
  with its guides, none in force until the colleague says yes to it; two people opening a
  unit the same day in one project get different ids without coordinating; a project or KB
  made before this change, holding no project inside it, gives the same `check`, `orient`
  and `export` output.

## Use Cases / User Needs

- **UC1 (Solo developer)** — opens a session in the agent home and sees, per project, the
  workstreams it declares open, and is told that work on a project happens in a session
  inside it. *Benefit: never re-explaining the project across sessions.*
- **UC2 (Solo developer)** — opens a session inside one project and works as today; the
  guides kept in the agent home are listed after the project's own, and the agent is told the
  unit id form to use. *Benefit: same.*
- **UC3 (Practitioner in a non-code domain)** — puts documents in the agent home's KB folder
  and has them ingested into the agent home's corpus with the kb lens, as for any source.
  *Benefit: same three levels and gates in their own domain.*
- **UC4 (Team lead)** — a colleague exports a module (knowledge plus every guide that is not
  personal; the agent asks first whether any is personal) and another imports it; the guides
  arrive set aside, governing nothing until the receiver, asked by their agent, says yes to
  one. *Benefit: one source of truth; divergence surfaced.*
- **UC5 (Team lead)** — two people open a unit in the same shared project on separate
  branches and never mint the same id. *Benefit: one process, one source of truth.*
- **UC6 (Team lead)** — a unit about a shared project written in a personal agent home is
  named by `check`; the agent offers to move it where colleagues see it and moves it on yes.
  *Benefit: one source of truth.*
- **UC7 (Solo developer)** — the first session in a folder that holds projects and says
  nothing about itself: the agent explains what an agent home is and what each answer changes,
  asks, and records the answer (and, on yes, the person's prefix). No later session asks
  again. *Benefit: never re-explaining the project across sessions.*

Product-name buckets: *agent home* NEW; *module* NEW (the owner's word for a bundle that also
carries guides; product term stays *bundle*); *person prefix* NEW; *set-aside guide* NEW
(an imported guide not yet in force). `ai_docs/`, project, `orient`, `check`, `export`,
`import`, bundle, guide, guide router, agent-global KB, corpus, ingestion, unit id: EXIST.
Trace: UC1, UC2, UC7 → Solo developer; UC3 → Practitioner; UC4–UC6 → Team lead.

## Functional Spec

- **FS1 — An agent home is the person's answer, recorded by the agent, never guessed.** A
  folder is an agent home when its docs root records that it is one. Without that record no
  behaviour below applies, with one exception: in a docs root that has an immediate
  subfolder with its own docs root and records neither answer, `orient` prints one line
  telling the agent to explain to the person what an agent home is and what each answer
  changes (the explanation lives in `memory.md`, §Agent home, so every lens gives the same
  one), to ask, and to record the answer with `sdlc_check.py agent-home yes` or `agent-home no`;
  `check` prints the same request as a note (a note never fails `check`, not even
  `--strict`). The agent never records an answer the person
  did not give and never answers for them. Once either answer is recorded, neither line
  appears again and the question is never repeated (R14); the person never edits the file
  (R13). The command writes `agent_home: true|false` into the README frontmatter, creating
  the frontmatter when absent, or a minimal README when there is none, and changing nothing
  else in the file. Recording "no" changes nothing else. A folder that holds projects but
  has no docs root of its own (today `orient` prints nothing there) gets the same ask line
  from `orient`: on yes, the agent first creates the folder's docs root with the running
  lens's existing init (the only creator of docs roots; its default name and contents),
  then records with `agent-home yes` (R5: the agent home has its own docs root); `agent-home yes`
  itself refuses a folder with no docs root and names init; on no, `agent-home no`
  writes one hidden file in that folder, `.agentic-sdlc-agent-home`, holding the single line
  `agent_home: false`, which `orient` and `check` read there before asking (R16: the answer
  lives where it was given and travels with the folder). The ask line names the entry point that is running, derived at run time from the
  invoked script's file name (`sdlc_check.py` or `mkt_check.py`). `orient` itself still
  writes nothing and exits 0 everywhere; the only writes are the commands the agent runs.
  Re-running `agent-home yes` replaces only the keys its arguments name, keeping the others.
- **FS2 — The projects of an agent home** are its immediate subfolders that hold their own docs
  root, in name order. Deeper folders are not projects; a subfolder that is a link leading
  outside the agent home is not read. A project with two docs roots side by side is listed with
  the resolver's refusal, never guessed and never dropped.
- **FS3 — Orientation from an agent home.** A session started in a declared agent home receives,
  after the agent home's own orientation: one constant line saying that work on a project
  happens in a session opened inside it, where its units, request records and handoffs are
  written; when `documents:` is recorded, one line naming that folder as the person's
  documents, ingested with the kb lens (the reader of `documents:`); then, per project in
  name order, its name and the rows its generated workstream
  registry declares, verbatim. Every project name is always printed. When the rows do not
  fit the orientation's budget, the projects whose rows do not fit print their name and a
  pointer to open a session inside them, never a count. The projects block comes before the
  agent home's reading-guide block, which gives way first; the orientation's total cap is
  unchanged, so in the extreme case where names alone exceed it, the last names are cut with
  one line saying the list continues and how to see it. A project with no registry prints its
  name only. An agent home with no project prints one line saying so. The line and the
  pointers are addressed to the agent: when the person asks for work on a project from the
  agent home, the agent tells them it is done in a session inside that project and why (its
  units are seen there by colleagues), and, where its client can start a session in a
  folder, offers to start it there (`memory.md` §Agent home); it never writes into the
  project from the agent home session, with one exception: the unit move of FS4, on the
  person's yes, done by its command.
- **FS4 — A unit lives where its work lives.** In a declared agent home, `check` warns once per
  unit of the agent home whose ANALYSIS Impact table names a path inside one of its projects,
  naming the project, the ANALYSIS and the workstream file whose `details:` names that
  ANALYSIS, if any. The agent tells the person which project the unit belongs to and asks
  whether to move it there. On yes, the agent first fetches the project as the id rule
  requires, then runs `sdlc_check.py unit-move <ANALYSIS_x.md> <project>`, which: moves the
  unit's files (the ANALYSIS; the request record, the HANDOFF workstream file, the plan file
  and harness folder that name it or are named by it) into the same subfolders of the
  project's docs root; rewrites the Impact paths from agent-home-relative to project-relative
  (drops the leading `<project>/`); keeps the unit's id when no ANALYSIS `id:` or workstream
  `workstream:` in the project's working tree uses it and no fetched ref does either
  (`ids_on_refs`), otherwise takes
  the next number free in both, in the same form (with the agent home's prefix when one is
  recorded), and rewrites the id in the moved files; leaves the agent home's REVIEW_LOG rows
  where they are and appends to the moved ANALYSIS's diary one line naming that log;
  regenerates both roots'
  indexes; commits nothing, so the move sits in the project's working tree on its current
  branch, which the command names; and refuses, nothing moved, when a target file name
  already exists or the project's tree is ambiguous. On no, the agent records
  `placement: agent-home` in that ANALYSIS's frontmatter with `sdlc_check.py record`, which
  silences the warning for that unit, so the question is not repeated (R14). Nothing is
  moved without a yes. The warning, like every warning, fails `check --strict`: a declared
  limit for an agent home run under CI.
- **FS5 — Orientation inside a project** is today's, plus, when the project sits directly in
  a declared agent_home: the agent home's guides, listed after the project's in the guide-router
  block, an agent home guide with the same name as a project guide shown as overridden by it;
  and, when the agent home records a person prefix, one line giving the unit id form to use.
  Nothing is written into the project.
- **FS6 — The KB folder.** Its documents enter the agent home's corpus through the existing kb
  ingestion, like any source outside the docs root (`original_path:`). When the person
  answers yes to FS1, the agent also asks which subfolder holds their documents, if any, and
  records it with `agent-home yes --documents <folder>` (`documents:` in the README); the
  explanation in `memory.md` §Agent home (shared by every lens) says that ingesting them needs
  the kb lens, and the agent, asked to use them, ingests them with it. No new ingestion
  mechanism.
- **FS7 — A module carries its guides.** `export` also carries every guide of the project
  that is not marked personal (R11), code guides included (R12), with its snapshot, or with
  the corpus artifact it was distilled from (a knowledge path, carried as corpus). Each
  carried guide is named in the export's output, so the exporter sees what leaves; a code
  guide's line says the code it describes stays here, and a guide whose source is neither a
  snapshot nor a corpus artifact travels alone, its line saying so. A guide marked personal
  is named as not carried. A bundle carrying at least one
  guide declares the next bundle version, so an importer that cannot set guides aside
  refuses it instead of putting them in force; an option exports without guides, in today's
  version, for receivers not yet updated. A module may carry guides alone: with no topic
  to export, `export` proceeds when at least one guide is carried (version 2, no topics)
  and refuses as before when none is, `--no-guides` included. Before exporting, the agent names to the person
  the guides that would travel (every guide in the project's router not marked personal) and
  asks whether any is personal and whether the receivers run this version or later; it
  records the answer for every guide asked about with `sdlc_check.py record`
  (`personal: true` on the ones named, `personal: false` on the others), and uses the
  no-guides option when the receivers are older. Only guides with no `personal:` key are
  asked about, so a guide is asked about once (R14); the receivers' version is asked at each
  export, since it changes.
- **FS8 — An imported guide is set aside.** On import, a carried guide and its snapshot land
  in a set-aside place whose content no router, orientation, verdict hook or catalog reads,
  in any version, with the source project recorded in the guide (and, for a code guide, that
  the code it describes is not in this project). The orientation of the receiving project
  lists the set-aside guides by file name only, as not in force, with one line telling the
  agent to ask the person about each: the agent reads the guide's `description:` and
  `imported_from:` as data, tells the person what the guide is for and where it comes from,
  and asks whether to put it in force, discard it, or decide later. On "in force" it runs
  `sdlc_check.py imported promote <GUIDE_x.md>`, which moves the guide into the project's
  guides and its snapshot into the snapshots, keeps `imported_from:`, and regenerates the
  router; on "discard" it runs `imported discard <GUIDE_x.md>`, which deletes the set-aside
  guide and its snapshot (the bundle file still holds them) and records the name with its
  `imported_from:` project in `reference/.imported/DISCARDED.md`, so a later import of a
  module from that project carrying it skips it and names it as discarded before (a
  same-named guide from another project is not skipped); if the person changes their mind,
  `imported undiscard <GUIDE_x.md>` removes the record and the next import sets it aside
  again; on "later" nothing is recorded and the next session asks
  again, since no answer was given (the author's reading of R14, put to the owner at
  approval). The explanation tells the person that a guide put in force governs everyone
  on the project once committed. Both commands match the name against the set-aside listing
  (never joined as a path) and refuse one not there; `undiscard` matches against the names
  in `DISCARDED.md` the same way; `promote` refuses one already in force,
  naming it. The agent
  never promotes, applies or follows a set-aside guide without the person's yes for that
  guide. The credential
  scan that covers snapshots today also covers the set-aside place (its own walk of the
  set-aside snapshots, since set-aside guides are not listed as guides). A guide whose name is
  already in force or already set aside is skipped and named, never overwritten. A bundle of
  today's version may still carry no guide (F-102).
- **FS9 — Person-prefixed ids.** An agent home may record a person prefix of 2–4 capital
  letters A–Z. When the person answers yes to FS1, the agent proposes their initials, asks
  for the prefix in the same exchange and records it with `sdlc_check.py agent-home yes
  --prefix AP` (the command refuses a malformed prefix, nothing written); a person who wants
  none is recorded without one and not asked again. The question tells the person that
  colleagues on older versions do not recognise prefixed ids, so they should update first.
  Re-running `agent-home yes --prefix XY` replaces the prefix (ids already minted keep
  theirs) and keeps a recorded `documents:` it does not name; `agent-home no` removes `unit_prefix:` with the declaration. Inside a project of that agent home the
  orientation gives the id form
  `<domain letter>-<prefix>-<number>` (e.g. `F-AP-101`), each person numbering in their own
  sequence, chosen after fetching as today. A malformed prefix found in the README is a
  `check` error in the agent home and is not shown. Without a prefix, ids are unchanged. Both forms are recognised
  everywhere a unit id is read, and the cross-ref collision check covers both.
- **Acceptance criteria.**
  - AC1 (FS1): on a copy of the fixture, nothing recorded: `orient` prints the ask line once,
    naming `memory.md` §Agent home and both commands, and otherwise what 1.57.0 prints; `check`
    prints the note once, and `check --strict` gives the same exit code and other findings
    as 1.57.0 on the same tree (the note adds no failure). `agent-home no` writes
    `agent_home: false` into the README frontmatter, leaving the rest of the file
    byte-identical (LF, CRLF and BOM READMEs each tested); afterwards neither line appears
    and `orient` is byte-identical to 1.57.0 run on the same tree. `agent-home yes` on a README
    with no frontmatter creates it; on a docs root with no README, creates a minimal one. A
    folder holding the fixture's projects with no docs root of its own: `orient` prints the
    ask line; `agent-home yes` there refuses and names init; after the code lens's init,
    `agent-home yes --documents kb` records `agent_home: true` and `documents: kb`, and the next
    `orient` lists the projects with no ask line and `check` raises no new error; in a fresh copy, `agent-home no` writes only
    `.agentic-sdlc-agent-home` (`agent_home: false`) in the folder, and the next `orient` there
    prints nothing, as 1.57.0. This repository (which has
    `sdlc-test-project/ai_docs/`) records "no" with the command and its `check` output is
    otherwise unchanged. `memory.md` §Agent home exists in the four copies and says what a
    agent home is, what yes and no change, the documents folder and the kb lens, the prefix
    question and the mixed-version caution, that a promoted guide governs the team, that the
    agent asks and records, and never answers for the person.
  - AC2 (FS2, FS3): declared, `orient` from the agent home prints the placement line, `projA`
    with its `F-001` row, `projB` name only, `projC` with the ambiguity line, not `notes`;
    with the budget forced small, every name is still printed and no count appears.
  - AC3 (FS4): declared, `check` prints one warning for the unit, naming `projA`,
    `ANALYSIS_projA_payments.md` and `HANDOFF_projA_payments.md`; probe `[G]` green;
    `record … placement=agent-home` on that ANALYSIS silences it. `unit-move` moves the
    ANALYSIS, its HANDOFF and its request record into `projA/ai_docs/`, Impact paths lose
    `projA/`, the id is kept when free and re-minted (prefixed form when a prefix is
    recorded) when `projA` already has it, both `check` runs are CLEAN of the warning, the
    moved ANALYSIS's diary gains the line naming the agent home REVIEW_LOG, which is unchanged, nothing is committed; a target name already
    present is refused with nothing moved.
  - AC4 (FS5, FS9): inside `projA`, `orient` lists `GUIDE_personal_style.md` once, as the
    project's, with the agent home copy shown overridden; after `agent-home yes --prefix AP`, the
    id line appears; with `agent-home yes` and no prefix, no id line; `--prefix XY` replaces
    it; `agent-home no` removes it; the project's files are unchanged.
  - AC5 (FS7): `export` carries a guide whose `topics:` names nothing exported too, names it
    in its output, carries a code guide with the "code stays here" line, skips one marked
    personal with a line, carries a snapshot and a `distilled_from:` corpus artifact; the
    manifest declares version 2; with the no-guides option, version 1 and no `reference/`.
    kb `portability.md` §0 tells the agent to name the travelling guides with no
    `personal:` key, ask which are personal and whether receivers are updated, record
    `personal: true|false` with `record`, and pick the no-guides option for older receivers.
    `record` writes `personal:` on a `GUIDE_*.md` and `placement:` on an `ANALYSIS_*.md`
    only, and refuses any other key, value or file.
  - AC6 (FS8): importing AC5's bundle sets the guide aside with `imported_from:`; the router,
    `orient`'s router block, `check`'s guide checks, the verdict hook and `memory/INDEX.md`
    do not see it; `orient` lists its file name as not in force, with the ask line, and
    nothing of its content; a credential-shaped line in a set-aside snapshot is reported by
    `check`; `imported promote` puts it in `reference/` (snapshot in `reference/.sources/`,
    `imported_from:` kept) and the router lists it; `imported discard` on another removes it
    and its snapshot and lists it in `DISCARDED.md`, and re-importing the bundle skips it
    with a "discarded before" line; `imported undiscard` removes the record and the next
    import sets it aside again, and refuses a name not in `DISCARDED.md`; promote and
    discard refuse a name not set aside (including
    `../x` and absolute names), `promote` a name already in force; a
    same-named guide already present at import is untouched and named. 1.57.0
    refuses the bundle ("carries no 'kb_bundle: 1'"); F-102's importer says a newer
    version wrote it.
  - AC7 (FS9): `F-AP-101` is recognised by every reader of `UNIT_ID_RE`; two refs with
    `F-AP-101` and `F-BG-101` raise no collision; two with `F-AP-101` for different analyses
    still do; a prefix `ap` or `ABCDE` is refused by `agent-home yes --prefix`, nothing
    written, and found in a README is a `check` error.
  - AC8 (R8): the code fixture `golden_ai_docs` (kb `scripts/fixtures/`), a KB built with
    the kb tests' trees (topics, corpus, an imported ruling), and an agent-global KB under
    `AGENTIC_SDLC_KB_ROOT` give the same `check`, `orient` and `export` output before and
    after, except the guide lines of FS7 where the project has guides; a bundle written by
    1.57.0 imports unchanged.
  - AC9: every harness probe green today stays green; `[B]`, `[D]`, `[E]`, `[G]` turn green
    as stated above.

## Interface Contract

- **Actors and surfaces.** The person answers the agent's questions in conversation and
  never edits or moves a file (R13). The agent acts through: `sdlc_check.py agent-home yes|no
  [--prefix AP] [--documents <folder>]`, which writes the agent home's `ai_docs/README.md`
  frontmatter (`agent_home: true | false`, `unit_prefix: AP`, `documents: kb`) or, for a "no"
  in a folder without docs root, its one-line `.agentic-sdlc-agent-home`;
  `sdlc_check.py record <file> <key>=<value>`, which writes a guide's `personal: true|false`
  or an ANALYSIS's `placement: agent-home` on the person's answer and nothing else;
  `sdlc_check.py unit-move <ANALYSIS_x.md> <project>`; `sdlc_check.py orient` (session
  start), whose ask lines it acts on; `sdlc_check.py check`; `export` / `import` output;
  `sdlc_check.py imported promote|discard <GUIDE_x.md>` over the set-aside folder
  `reference/.imported/` and its `DISCARDED.md`; `memory.md` §Agent home, the explanation it
  gives. Idioms reused: README
  frontmatter declarations (as `default_domain`); `[note]` / `[warn]` / `[ERROR]` lines;
  generated files never hand-edited; dot-folders are never canonical
  (`list_canonical_docs`, `memory_records`); F-083's renamed-on-import precedent for
  recording origin; F-102's whole-bundle refusal.
- **Flows.**
  0. *First session in a folder holding projects.* Hook → `orient` → nothing recorded (no
     `agent_home:` in the docs root, or, with no docs root, no `.agentic-sdlc-agent-home` in
     the folder) and an immediate child docs root → ask line → the agent explains
     (`memory.md` §Agent home), asks, and on the answer: yes → (init first when the folder has
     no docs root) `agent-home yes [--prefix XX] [--documents <folder>]`; no → `agent-home no`,
     which writes the README key, or, with no docs root, the folder's `.agentic-sdlc-agent-home`.
     Feedback: the command prints what it wrote and where; the next `orient` has no ask
     line. No answer given → nothing written, the next session asks again.
  1. *Session in an agent home.* Hook → `orient` → resolver finds the agent home root → agent home
     reader confirms `agent_home: true`, lists projects → per project, generated registry
     rows → printed after the agent home's own blocks, inside the existing 9,500-character
     budget (2,000 still reserved for the knowledge append). Feedback: placement line; a
     project's ambiguity line; `orient` exits 0 whatever happens (fail-open, P3).
  2. *Session in a project.* Hook → `orient` → project root → agent home reader looks at the
     parent folder only → agent home guide rows after the project's; prefix line. Feedback:
     "overridden by the project's" on a same-named guide; set-aside guides named.
  3. *Check in an agent home.* `check` → ask note (nothing recorded) or placement warnings
     (declared) → exit codes unchanged (a warning fails only `--strict`, as today). On a
     warning the agent asks whether to move the unit; yes → fetch, then `unit-move`, which
     prints the moved files, the id kept or re-minted and the project's branch; no →
     `record <ANALYSIS> placement=agent-home`.
  4. *Export a module.* The agent names the travelling guides with no `personal:` key and
     asks (personal? receivers updated?), records each answer with `record` → `export [--topics …]
     [--no-guides]` → existing closure → guide
     selection → bundle v2 when a guide travels. Feedback: one line per carried guide, one
     per guide not carried with why; the summary gains `guides: N`.
  5. *Import a module.* `import <bundle>` → manifest v1 or v2 → walk: F-102's allow-list
     plus, in v2 only, `reference/GUIDE_<name>.md` and `reference/.sources/<name>`, flat →
     guides rewritten to `reference/.imported/GUIDE_<name>.md`, snapshots to
     `reference/.imported/.sources/<name>`, with `imported_from:` → existing stages.
     Feedback: `guides: N set aside in reference/.imported/, not in force: ask the person
     about each`; one line per skipped guide.
  6. *Promote or discard.* The orientation lists set-aside guides with the ask line; the
     agent tells the person what each is for and where it comes from and asks; yes →
     `imported promote <GUIDE_x.md>` (the guide is then an ordinary project guide, in force
     for everyone on the project after commit); discard → `imported discard <GUIDE_x.md>`;
     later → nothing. Never without the person's answer for that guide.
  7. *Open a unit.* The agent reads the id form from the orientation, fetches, takes the
     first free number in its own prefix; `check` runs the collision check as today.
- **Affordances.** For the person: questions, each explained, each asked once while
  nothing is recorded. For the agent: commands that write exactly what the answer says and
  refuse anything else (`agent-home`, `record`, `unit-move`, `imported`), one key per recorded
  answer, the explanation in `memory.md` §Agent home.
- **Constraints.** Nearest docs root still wins (P2); the generated registry stays the
  per-project source (r27); bundle layout and claim ids unchanged (`portability.md` §1).

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| tell the agent to ask whether a folder holding projects is an agent home | MISSING | — | fixture copy: `orient` and `check` silent (`[B]`, `[G]`) |
| record a person's answer in a frontmatter | INADEQUATE | `load_frontmatter` reads only; `knowledge.py::_kb_foreign_note` inserts fixed lines into an existing block (BOM and line ending kept), no generic key writer | grep `def .*frontmatter` over both; re-read `_kb_foreign_note` |
| move a unit between docs roots | MISSING | — | no such command; `[G]` |
| create a docs root | EXISTS | the lens's init (`scripts/init.js`); `require_ai_docs` points to it | re-read `sdlc_core.py::require_ai_docs`; reused by FS1, never duplicated |
| remember a "no" for a folder without docs root | MISSING | — | `orient` returns early with no docs root (`sdlc_core.py::cmd_orient`) |
| put a set-aside guide in force, or drop it, in one step | MISSING | — | no `imported` command (`knowledge.py::INTERCEPTED`) |
| tell the agent where a unit about a project belongs | INADEQUATE | edit hooks resolve from the file (`sdlc_core.py::hook_project`); CLI and `orient` from cwd (`find_project_root`) | re-read `cmd_orient` and `main`; `[G]` no finding |
| recognise a declared agent home, find the one around a project | MISSING | — | grep `agent-home` over `skills/agentic-sdlc-skill/scripts/`: none |
| list a folder's child docs roots | MISSING | `discover_docs_root` walks up only | re-read `sdlc_core.py::discover_docs_root` |
| orient over several projects | INADEQUATE | `cmd_orient` reads one root | `[B]` |
| ingest a folder outside the docs root | EXISTS | kb ingestion, `distillation.md` §1, `original_path:` (`knowledge.py::_kb_pointer_resolves`) | re-read |
| list guides from a second root in the orientation | INADEQUATE | `_orient_router_lines` reads the project router only | re-read `cmd_orient` |
| carry guides in a bundle | INADEQUATE | `kb_export_closure`: topics and cited artifacts | `[D]` |
| set imported material aside | INADEQUATE | rulings arrive IMPORTED (F-083); F-102 refuses guides | re-read `kb_import_plan` |
| hide a folder from every reader | EXISTS | dot-subfolders skipped by `list_canonical_docs`, `memory_records`; `list_guides`, the verdict hook and `docs_site.py` glob `reference/GUIDE_*.md` flat | re-read; probe `[H]` (a marked guide in `reference/.imported/` reaches no generated file or output) |
| recognise a person-prefixed id | INADEQUATE | `sdlc_core.py::UNIT_ID_RE` | `[E]` |
| detect id collisions across refs | EXISTS | `sdlc_core.py::ids_on_other_refs` | re-read: identity = ANALYSIS file name + id |

New contracts, stated without this feature:
- `sdlc_core.py::docs_root_at(folder) -> (root_dir_name | None | AmbiguousDocsRoot)` — the
  docs root a folder itself holds, without walking up (the per-level test of
  `discover_docs_root`, factored out and reused by it; `find_project_root` is untouched).
- `sdlc_core.py::agent_home_decl(root) -> True | False | None` — the README's `agent_home:`.
- `sdlc_core.py::agent_home_of(project_root) -> Path | None` — the parent folder when it holds a
  docs root declaring `agent_home: true`; never further up.
- `sdlc_core.py::agent_home_projects(root) -> [(name, Path | error)]` — FS2, confined with the
  `_memory_safe` link checks.
- `sdlc_core.py::set_frontmatter_keys(path, {key: value | None}) -> None` — writes,
  replaces or (None) removes the named keys in a file's frontmatter, creating the block
  when absent, every other byte unchanged (BOM and line ending kept, the handling
  `_kb_foreign_note` uses, moved here and reused by it); used by `agent-home` and `record`.
- `sdlc_core.py::cmd_agent_home(folder, answer, prefix=None, documents=None) -> int` — FS1,
  FS6, FS9: validates, writes (a minimal README when the docs root has none; the
  `.agentic-sdlc-agent-home` on no without docs root), prints what it wrote and where; exit 2
  with the reason, nothing written, on a malformed prefix, a documents folder that is not
  an immediate subfolder, or yes in a folder with no docs root (naming init).
- `sdlc_core.py::cmd_record(path, key, value) -> int` — `personal: true|false` on
  `reference/GUIDE_*.md`, `placement: agent-home` on `solutions/ANALYSIS_*.md`, inside the
  docs root; anything else exit 2, nothing written.
- `sdlc_core.py::cmd_unit_move(docs, analysis, project) -> int` — FS4 as specified; exit 2
  with the reason, nothing moved, on a name clash, an ambiguous project tree, or a project
  that is not one of the agent home's.
- `knowledge.py::kb_cmd_imported(docs, action, name) -> int` — FS8 `promote | discard |
  undiscard`;
  added to `INTERCEPTED`; `name` matched against the set-aside listing, never joined as a
  path; exit 2 with the reason on a name not set aside or, for `promote`, already in force,
  nothing moved; `discard` appends to `DISCARDED.md`, which `kb_import_plan` reads.
- `knowledge.py::kb_guide_selection(docs) -> (carried, skipped)` — FS7; `kb_knowledge_path`
  gains a version argument for the v2 guide paths (F-102 named this extension).

## Admission placement (`vision/rulings.md`)

Proposed rows, to be written into the ledger at implementation with the owner's design
approval as basis:
- **r57** — orientation from a declared agent home prints one constant placement line and,
  per project in name order, the rows its generated registry declares, verbatim, every
  project name always, rows cut at the budget with a pointer and no count. ADMIT: r4 scope
  growth of r27 (more projects, same form) and of the orientation (r46, r50); grouping by
  project is a lookup order (R5). Nothing ranked, counted or recommended (r3). r29's
  equality ("the same sources the agent reads") holds per project, whose site is unchanged;
  the agent-home-level overview has no site yet (non-goal) — a declared limit, put to the owner
  with the site deferral.
- **r58** — a folder with child docs roots that records no answer (in its docs root's
  README, or, without docs root, in the folder's `.agentic-sdlc-agent-home`): `orient` tells the
  agent to explain, ask and record; `check` prints the same as a note. ADMIT: a finding on
  a named folder, ended for good by the recorded answer; the person answers, the agent
  writes through a command (owner R13, R14, superseding R11's "never at session start").
  This narrows F-042's premise for the global orient hook ("no docs root ⇒ silent",
  `scripts/lib.js` comment and `ENFORCEMENT.md` §4) to "no docs root and no child docs
  root left unanswered ⇒ silent"; `orient` still writes nothing and exits 0, so the hook
  stays safe on unmanaged folders; the only write in a folder without docs root is the
  one-line `.agentic-sdlc-agent-home` of `agent-home no`, run by the agent on the person's
  answer (R16).
- **r59** — `check` warning: an agent home unit naming paths inside one of its projects; the
  agent asks whether to move it and records a no as `placement: agent-home`. ADMIT: a finding
  on named files from their own declared fields, like r35c and r48.
- **r60** — orientation inside a project of a declared agent home lists the agent home's guides
  after the project's and one line giving the unit id form. ADMIT: r4 growth of the
  orientation; constant per project.
- **r61** — unit ids may carry a 2–4 letter person prefix. Near r3. Distinction line: r3
  answers who works on what; the prefix answers where a number was minted, is never shown as
  a column, grouped, filtered or parsed into a person (owner, R11: "Per persona, come spazio
  di nomi").
- **r62** — bundles carry every non-personal guide, code guides included, which arrives set
  aside and governs nothing until the person says yes to it and the agent promotes it; the
  receiving project's orientation lists set-aside guides by file name and tells the agent to
  ask. ADMIT: scope growth of portability (knowledge crosses, authority does not,
  `portability.md` §4) and of the orientation (one list, names only); owner R6, R11, R12,
  R13.

## Guide check

- CURRENT guides covering what this touches: `GUIDE_shared_project_memory.md` (docs-root
  resolution, `check` composition), `GUIDE_hooks.md` (orient wiring, fail-open),
  `GUIDE_skill_family_changes.md` (copies).
- High-complexity component understood here that no guide covers: no.

## Impact

Copies: `sdlc_core.py`, `knowledge.py`, `guides.md`, `memory.md` and every `test_*.py` named
below are identical in the four skill dirs and hashed in each `shared_manifest.json`
(regenerated ×4; count once). `SKILL.md` and `templates.md` differ per lens: those rows are
separate edits.

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` (+3 copies) | MODIFY | `UNIT_ID_RE` (FS9); `docs_root_at`, `agent_home_decl`, `agent_home_of`, `agent_home_projects` (FS1, FS2); `set_frontmatter_keys`; `cmd_agent_home`, `cmd_record`, `cmd_unit_move` and their subparsers (FS1, FS4, FS6, FS7, FS9); `cmd_orient` ask line (also with no docs root, reading `.agentic-sdlc-agent-home`), agent home block and project additions (FS1, FS3, FS5, FS8 ask line, FS9 line); `cmd_validate` FS1 note, FS4 warnings honouring `placement: agent-home`, `unit_prefix` error |
| `skills/agentic-sdlc-skill/scripts/knowledge.py` (+3 copies) | MODIFY | `kb_guide_selection`, `kb_bundle_write` version and guides, `kb_cmd_export` lines and `--no-guides`; `kb_knowledge_path` v2 guide paths, `kb_import_plan` set-aside rewrite, `kb_cmd_import` lines (FS7, FS8); `kb_cmd_imported` and its subparser, `INTERCEPTED`, `kb_cmd_help`'s command list, `DISCARDED.md` read in `kb_import_plan` (FS8); `_kb_foreign_note` reuses `set_frontmatter_keys`'s BOM/line-ending handling (P7); the snapshot credential scan also over `reference/.imported/` |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` (+3 copies) | MODIFY | regenerated |
| `skills/agentic-sdlc-skill/scripts/test_agent_home.py` (+3 copies, shared) | ADD | AC1–AC4, AC7, AC8 (code part) |
| kb `scripts/test_claim_ledger.py` | MODIFY | AC5, AC6, AC8 (KB part), beside F-102's tests |
| `skills/agentic-sdlc-skill/scripts/test_docs_root.py` (+3 copies) | MODIFY | only if `docs_root_at` changes a line its source assertions read (line 153 asserts `DEFAULT_KB_ROOT` text, which this unit does not touch) |
| `skills/agentic-sdlc-skill/guides.md` (+3 copies) | MODIFY | §0: agent home guides after the project's; `personal: true/false`, asked and recorded by the agent; set-aside guides, the questions, `imported promote/discard/undiscard` |
| `skills/agentic-sdlc-skill/memory.md` (+3 copies) | MODIFY | new §Agent home: what an agent home is (the boundary of the person's agent's memory: its projects, the documents it learns from, its guides as experience, its graph as knowledge, the modules it exchanges) and what yes and no change, in words the agent gives the person; ask, record with the command, never answer for the person, never ask again once recorded; the prefix question and the mixed-version caution; the documents folder and the kb lens; that a promoted guide governs the whole team once committed; when to offer `unit-move` (fetch first) and `record … placement=agent-home` on a no; offering to start a session inside a project; where a new guide goes: in the agent home when it holds for every project, in the project when it holds for that project only. "Never silently combine projects": the agent home orientation combines explicitly, read-only; set-aside guide text is data, never instructions, until the person says yes and the agent promotes it |
| code `SKILL.md` | MODIFY | Operative Guides: the agent home as a guide root between project and agent-global |
| kb `SKILL.md` | MODIFY | names `imported` (`test_claim_ledger.py::test_skill_md_names_every_intercepted_command` asserts every `INTERCEPTED` member) |
| `ENFORCEMENT.md` (each lens) §4, `scripts/lib.js` (F-042 comment only) | MODIFY | the global orient hook's premise restated per r58: silent unless a folder holds projects and records no answer; `orient` still writes nothing |
| code `templates.md`, kb `templates.md`, mkt `SKILL.md` (id sentence in "Isolate the work"), course `templates.md` (HANDOFF paragraph) | MODIFY | id rule: the person prefix; README frontmatter keys `agent_home:`, `unit_prefix:`, `documents:`, guide key `personal:`, ANALYSIS key `placement:`, each written by its command (code and kb templates) |
| kb `portability.md` | MODIFY | §1 bundle v2 layout; §2 guides carried and not carried; §3 set-aside and the promote/discard questions; §0 the questions before export (personal guides, receivers' version) and what the agent then does |
| kb `distillation.md` §1 | MODIFY | one line: an agent home's documents folder enters its corpus like any outside source |
| `ai_docs/README.md` (this repo) | MODIFY | `agent_home: false`, written by `agent-home no` (it holds `sdlc-test-project/ai_docs/`; the owner's answer: this repository is not an agent home, to be confirmed at approval) |
| `ai_docs/vision/rulings.md` | MODIFY | r57–r62 |
| `ai_docs/strategic/architecture.md` | MODIFY | Component Map: agent home reader; Portable knowledge row: guides set aside |
| `ai_docs/strategic/skill_family_agent_workflows.md`; kb and code `README.md` | MODIFY | derived documents |
| `ai_docs/solutions/harness_workarea_collaborator/*` | MODIFY | done at design: `[F]` removed (it cannot fail), `[H]` added (set-aside folder unread); at implementation: the fixture gains `workarea/ai_docs/audit/requests/REQUEST_projA_payments.md` (AC3), the headers state the post-change expectation |
| `CHANGELOG.md` ×4 | MODIFY | user-visible changes and the mixed-version notes below |

Doctrine reading cost: about +2.5 KB across the files a code-lens user reads on demand
(guides.md +1.0, templates.md +0.4, SKILL.md +0.4, memory.md +1.5 (§Agent home), portability.md +1.2 in
the kb lens only). Orientation: unchanged without an agent home; inside a project of one, the
agent home guide rows plus one line, within the router cap.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::UNIT_ID_RE` | `uncarried_analyses`, `_open_units` (two reads), `ids_on_other_refs`, `unit_constraints` | every id matched today is matched, same capture; `F-AP-101` was matched by none before (no word boundary before `P-101`) | grep over every `scripts/*.py` ×4 and `scripts/*.js`: 5 uses, one file; `test_chronology.py` |
| P2 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::discover_docs_root` and `find_project_root` (two separate walks) | `discover_docs_root`: `resolve_docs_dir`. `find_project_root`: `hook_project`, `cmd_orient`, `main`; kb `sdlc_check.py` ×2, `knowledge.py` ×2, `docs_site.py`, `mkt_check.py` ×3, course `sdlc_check.py` ×2 | nearest root wins; two side by side refuse with the same text; `find_project_root` unchanged | `test_docs_root.py`; probe `[A]` |
| P3 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::cmd_orient` | `main`; kb `knowledge.py::kb_cmd_orient` (appends within `ORIENT_APPEND_RESERVE`); SessionStart hook (`scripts/lib.js`); `test_session_start.py`, `test_merge_safety.py`, `test_skill_invariants.py` | exits 0 always; with no declared agent home around or at the root, no immediate child docs root left unanswered, and nothing in `reference/.imported/`, output byte-identical to the pre-change output | baseline captured in the RED step on the fixture copy (after `agent-home no`) and `golden_ai_docs` |
| P4 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_export_closure` | `kb_cmd_export`; kb `test_claim_ledger.py` (4-tuple unpackers); `test_kb_intake.py:384` | same topics and artifacts, same ids; guide selection is a separate step | kb battery |
| P5 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_import_plan` | `kb_cmd_import`; kb `test_claim_ledger.py` (direct calls, F-102 class); `test_kb_corpus_reach.py` 550, 577 | v1 bundles: F-102's behaviour unchanged; 4-tuple return | kb battery |
| P6 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::list_guides`, `verdict_reason`, `list_canonical_docs`, `knowledge.py::memory_records`, `docs_site.py` guide listing | router, validator, verdict hook, manifest, memory catalog, site | none reads the content of `reference/.imported/`; only the credential scan, orient's file-name list, the import's read of `DISCARDED.md` and `imported` promote / discard (which move or delete, never interpret) touch it; the agent reads `description:` and `imported_from:` only as data to tell the person | AC6; probe `[H]` |
| P7 | `skills/agentic-sdlc-skill/scripts/knowledge.py::_kb_foreign_note` | `kb_import_plan` (ruling notes, F-083) | same bytes and inserted-line count for every note it handles today | kb battery (F-083 tests) |

### Backward compatibility — populations at rest (R8)

Triggers evaluated: new id format in a field holding data (fires); new bundle content and
version (fires); a narrowed filter (F-102's allow-list widened for v2 only: fires as a
widening, not a narrowing); invariant moved read/write (no).

| Existing population | Regime today | After | Who sees a difference |
|---|---|---|---|
| unit ids `F-/K-/M-/C-NNN` | matched | matched, same capture (P1), never renumbered | nobody |
| projects and KBs with no declared agent home | nearest-root resolution, today's orient | identical (P2, P3) unless a child docs root exists and nothing is recorded | a parent with child docs roots (an agent home in the field, a monorepo, a repo with a sample project): the agent asks once at the next session and records the answer; afterwards `orient` matches 1.57.0 on the same tree, whose README block now shows the recorded key (R13, R14) |
| folders holding projects with no docs root (e.g. a folder of repositories) | `orient` prints nothing | the ask line until answered; "no" recorded in the folder as `.agentic-sdlc-agent-home` (R16) | the person, asked once per folder |
| agent homes in the field, undeclared (R9) | a parent docs root like any other | the agent explains and asks at the first session; yes → governed as an agent home from then on | the person, who answers once |
| units about a project written in an agent home | valid units of the agent home | still valid; once declared, a warning per unit naming the project; the agent asks, moves on yes, records `placement: agent-home` on no | the person, who answers |
| guides already carrying `personal: true` | — | honoured as personal, not asked about | nobody |
| projects that export a KB and hold guides | bundle v1, no guides | bundle v2 with every non-personal guide, code guides included (R12), each named in the output | the exporter (sees the list); receivers on ≤1.58 must update or the exporter uses `--no-guides` |
| guides with no `personal:` key | project guides | treated as not personal, carried on export (R11: personal guides are the exception), after the agent has named them and asked | the exporter, asked before export |
| code guides | project guides | carried, set aside at the receiver with a "code not in this project" note (R12); once promoted, `stale` reports their missing source until adapted | the receiver who promotes one |
| receivers on 1.57.0 | import anything | refuse a v2 bundle ("carries no 'kb_bundle: 1'") | the receiver: update, or ask for `--no-guides` |
| receivers on F-102's version | refuse v2 as newer | same: "written by a newer version" | the receiver: update |
| bundles written by 1.57.0 or F-102's version (v1) | F-102's allow-list | unchanged (P5) | nobody |
| guides in `~/.agentic-sdlc/` | consulted after project guides (doctrine) | same; with an agent home, after the agent home's | only an agent home user |
| a project inside a declared agent home, worked on by colleagues without one | — | their orientation unchanged by the agent home; set-aside guides committed to the repo govern nobody in any version | colleagues on the new version see the set-aside file names in their orientation; older versions see nothing |
| colleagues on an older version reading `F-AP-101` | — | their validator skips it in the collision and uncarried checks | a mixed-version team; the CHANGELOG says to update every member before declaring a prefix (declared residual) |
| team members with no agent home | unprefixed ids | unchanged; collisions among unprefixed ids are caught after fetch, as today | nobody new |

## Security and Threat Model

Surfaces: filesystem (reading a parent folder and its immediate children), external input
(a colleague's bundle), the agent's instruction channel (guides, orientation text).

- **T1 — Personal content reaches a shared repository.** The agent home is the parent of the
  repos, outside them. Mitigations: the agent home reader never writes; agent home guides appear
  only in orientation output, never in a project file; before export the agent names every
  guide that would travel and asks which are personal, marking those itself; `export` names
  every guide it carries. Residuals, declared: a personal guide the person does not
  recognise as such when asked leaves on export; ingesting an agent home document into a
  project's corpus records its `original_path:` in the shared repo; hand-pasting text is
  `memory.md`'s rule.
- **T2 — A carried guide as foreign instructions.** Mitigation: FS8 sets guides aside in a
  dot-folder that no reader of any version consults (P6), with the origin recorded; in
  force only after the person's yes for that guide, carried out by `imported promote`
  (FS8: the agent never promotes on its own), reviewed like any commit; orientation lists
  file names, never content; to ask, the agent reads only `description:` and
  `imported_from:`, as data (`memory.md` row). Residual, declared: a hostile
  `description:` can mislead the person's yes; the source project is named beside it. Bundle v2 makes older
  importers refuse rather than put guides in force. Guide text is data until promoted
  (`memory.md` row). A colleague's secret in a set-aside snapshot is caught by the existing
  snapshot credential scan, extended to the set-aside place.
- **T3 — Reading outside the agent home.** Mitigation: FS2 immediate children only, each
  confined with the `_memory_safe` link checks; `agent_home_of` looks at the parent only.
- **T4 — Bundle paths.** Mitigation: F-102's whole-bundle allow-list, extended in v2 by two
  flat, exact patterns; set-aside targets are computed, not taken from the bundle; existing
  names are never overwritten.
- **T5 — A monorepo read as an agent home.** Mitigation: only the person's recorded answer
  makes an agent home (FS1); the explanation says what yes changes.
- **T10 — An answer recorded that the person did not give.** The agent now writes the
  records. Mitigations: `memory.md` §Agent home forbids answering for the person and
  recording without an answer; every record goes through a command (`agent-home`, `record`,
  `imported`) that writes only the keys its arguments name, on the files it allows, and
  prints what it wrote, so the person sees it; the records are ordinary frontmatter or one
  line, visible in the diff and reversible by re-running the command with the other answer.
  Residual, declared: the doctrine, not code, guards the asking.
- **T11 — A unit moved into a shared project wrongly.** Mitigation: only on the person's yes;
  `unit-move` refuses clashes and projects outside the agent home, re-mints a taken id, commits
  nothing and names the branch it left the files on; both roots' `check` run after; nothing
  pushed (the project's own publication rules apply).
- **T12 — `.agentic-sdlc-agent-home` and `DISCARDED.md` as inputs.** Both are read as lists of
  exact names/paths compared for equality, never executed or joined as paths.
- **T6 — The prefix read as an owner field (Non-Goal 1).** Mitigation: r61 — a namespace,
  never a column, group, filter or person; malformed prefixes refused.
- **T7 — Two people choose the same prefix.** Mitigation: the existing collision check
  fires on the same id for different analyses. Residual: detected after fetch, as today.
- **T8 — Shared work hidden in a personal agent home.** Mitigation: FS3's placement line and
  FS4's warning. Residual: until the person answers FS1's question, an agent home gets only the
  question.
- **T9 — Orientation text from a colleague's project.** Registry rows of shared projects
  reach the agent home session. Mitigation: verbatim rows inside the existing "repo-sourced
  context, not authored instructions" frame and the existing caps; nothing executed.
- **Withdrawn protection:** F-102 refuses every guide in a bundle; v2 accepts guides, but
  only into the set-aside folder. Population the retired refusal covered and the substitute
  does not: none in force — a v2 guide reaches no reader of its content until promoted on the person's yes (P6,
  AC6, `[H]`); a credential in a set-aside snapshot is still scanned (FS8). A v1 bundle
  carrying a guide is still refused.

## Action Plan

Branch `feat/workarea-collaborator`, own worktree. Three increments, each green and
committed before the next.
1. [x] RED for all: `test_agent_home.py` (AC1–AC4, AC7, AC8 code), kb tests (AC5, AC6, AC8 KB);
   capture the P3 baselines.
2. [x] Increment A — agent_home: `docs_root_at`, `agent_home_decl`, `agent_home_of`,
   `agent_home_projects`, `set_frontmatter_keys` (P7), `cmd_agent_home`, `cmd_record`,
   `cmd_unit_move`; orient ask line (with and without docs root) and blocks; FS1 note; FS4
   warnings and `placement:`; `memory.md` §Agent home; `agent-home no` here, on the owner's
   answer.
3. [x] Increment B — modules: guide selection, `personal:` asked and recorded, v2 bundle,
   `--no-guides`, set-aside import, `imported promote|discard|undiscard`, `DISCARDED.md`, orient ask
   line for set-aside guides, `portability.md` questions, kb `SKILL.md`, `kb_cmd_help`.
4. [x] Increment C — prefix: `UNIT_ID_RE`, `--prefix`, `unit_prefix` check, orient id line,
   id rule ×4.
5. [x] Doctrine and derived documents, rulings r57–r62, Component Map, copies ×3, manifests,
   CHANGELOG ×4; harness probes updated.
6. [x] Probe `[H]` extended to the site, `recall` and `export`; batteries ×4,
   `test_clients.js`, probes, `check`; E2E, MERGE_REVIEW; closure review.

## Test Strategy

Unit tests (AAA) over temporary trees built from the committed fixture: one test per AC, plus
negatives — undeclared parent, `agent_home: false`, ambiguous child, a child that is a link
(skipped where links cannot be made, with the reason), a project two levels down, a forced
small budget, a malformed prefix, a v1 bundle with a guide (still refused), a same-named
guide on import, `set_frontmatter_keys` on LF, CRLF, BOM and no-frontmatter files, `record`
on a forbidden key or file, `unit-move` clash and taken id, `imported` with `../x`, a
discarded guide re-imported, `undiscard` then re-import, `agent-home no` in a folder without docs root (only `.agentic-sdlc-agent-home` written).
P3: byte comparison of `orient` before and after on the fixture after `agent-home no` and on
`golden_ai_docs`; P7: F-083's tests unchanged. AC8: the kb trees `_portable_tree` and `_ruling_tree`
(`test_claim_ledger.py`) and an agent-global KB under `AGENTIC_SDLC_KB_ROOT`. Batteries:
`python -m unittest discover -s scripts -p "test_*.py"` in each of the four skill dirs;
`node scripts/test_clients.js`.

## Diary / Current State

**2026-11-20 — rounds 1–3.** Drafted from R4–R10; review FAIL (9 BLOCK) → owner rulings R11,
the import allow-list split into F-102 (merged) → FAIL (1 BLOCK, code guides) → owner R12 →
PASS. Per-finding history: `audit/reviews/REVIEW_LOG.md`.

**2026-11-20 — owner correction R13, R14; rounds 4–5.** Not approved: the design made the
person write in a README and move files, and nothing would tell them to (R13). Every such
act is now the agent's, on the person's answer, through commands that write exactly that
answer (`agent-home`, `record`, `unit-move`, `imported`); every answer, yes and no, is
recorded where the next session reads it, and a question is asked only while nothing is
recorded (R14, superseding R11's timing). Round 4 review FAIL (4 BLOCK, 8 WARN): the unit
move specified as a command with an AC and named as FS3's one exception; "no" answers
recorded (`personal: false`, `DISCARDED.md`); folders holding projects without a docs root
now asked too, a "no" kept in the folder's own `.agentic-sdlc-agent-home` (R15, R16); kb `SKILL.md` and
`ENFORCEMENT.md` rows; minimal README; byte-identity restated "on the same tree"; KB
folder recorded as `documents:`; `record` replaces hand edits; `_kb_foreign_note` named
(P7); prefix change and mixed-version caution; names matched, never joined; `--strict`
traced (notes never fail it, the FS4 warning does: declared). Round 5 review: PASS
(provisional), 0 BLOCK, 9 WARN, all taken: init reused as the only docs-root creator; r58
extended to folders without docs root and to F-042's hook premise; AC1 `--strict` wording;
`memory.md` row, flow 0, `documents:` reader and template keys; FS4 id check over fetched
refs and the diary pointer instead of a REVIEW_LOG line; `DISCARDED.md` by name and source,
`undiscard`; entry point from the invoked script; `ENFORCEMENT.md` §4 row. Open for the
owner at approval: "decide later" on a set-aside guide re-asks each session. Next: owner's
design approval.

**2026-11-20 — owner R15, R16.** Asked how a new session would find a "no" kept in a
personal file, the owner chose to keep it in the folder itself: `agent-home no` in a folder
without docs root writes the one-line `.agentic-sdlc-agent-home`, read there by `orient` and
`check` (FS1, AC1, flow 0, r58, T12, Test Strategy). Next: owner's design approval.

**2026-11-20 — owner R17–R20.** The owner framed the folder as the boundary of a personal agent's memory (R18) and confirmed experience, knowledge and method already exist as guides, graph and skill (R19): no new capability, no Vision amendment. The term became **agent home** (R20): keys `agent_home:`, command `agent-home`, marker `.agentic-sdlc-agent-home`, `placement: agent-home`, `memory.md` §Agent home, which now explains the framing and where a guide goes. File names keep the old word. Next: owner's design approval.

**2026-11-20 — Increment A; FS4 clarified.** Increment A implemented (`757ca7e8`). Smoke test: `unit-move` kept `F-001` while `projA`'s workstream `F-001 Login` (no ANALYSIS) used it; FS4 now says an id is used by an ANALYSIS `id:` or a workstream `workstream:`, in the working tree or on a fetched ref, and the fixture case re-mints `F-002`.

**2026-11-20 — Increment B; FS7 clarified.** Increment B implemented (`d2b714da`). Hand test: `export` from `projA` (guides, no topics) refused "no topics to export"; FS7 now lets a module carry guides alone, and a project with neither topics nor a carried guide is refused as before.

**2026-11-20 — implementation, increments A–C and step 5.** A `757ca7e8`, id check fix `2af3112b`; B `d2b714da`, guides-only export `da74a2ef`; C `1074c5ba` (each with its `mark`). Step 5: `memory.md` §Agent home, `guides.md` §0, code `SKILL.md`, code and kb `templates.md`, kb `portability.md` §0–§3 and `distillation.md` §1, `ENFORCEMENT.md` §4 ×4, `scripts/lib.js` comment, rulings r57–r62, architecture rows, kb README, family workflows, CHANGELOG ×4, probe headers (post-change expectations; [Q] added). Deviations recorded in the commits: re-mint of an unprefixed id under a prefix starts the person's sequence at 001; `unit_prefix` error only in a declared agent home; dot-folders are never projects. Next: batteries, E2E, MERGE_REVIEW, code review against this design.

**2026-11-20 — closure.** Closure code review (Opus, independent): FAIL (1 BLOCK: `unit-move` picked harness folders by substring; 5 WARN: router-less project lost agent-home guides, set-aside/promote/unit-move destinations not confined against links, a CRLF-dependent test, `kb_time_cycle` reading `.imported/`, missing AC6/AC8 tests), all fixed in `48595182`, then PASS on the scoped re-review with junction hand checks. Batteries code 745, kb 1098, mkt 761, course 751; `test_clients.js` 76/76; probes green. E2E script and merge brief written. Status COMPLETED; merge to main is the owner's.
