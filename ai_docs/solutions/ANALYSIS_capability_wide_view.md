---
id: F-110
feature: A capability verdict taken with the wide view
status: COMPLETED
level: L3
start_date: 2026-12-05
end_date: 2026-12-05
domain: code
---
# Feature Analysis: a capability verdict taken with the wide view

## Objective

Stop the agent from ruling on a capability it has not looked at where it lives. In
Eclosion M161 U4 (origin report `audit/requests/ORIGIN_capability_wide_view_eclosion_report.md`)
an Opus subagent ruled the per-document summary INADEQUATE after reading one function
and designed a new AI compilation, while the platform already wrote an AI summary at
upload, described in a guide nobody handed it. The owner's frame for the unit:
the skill's first goal is fighting the AI's myopia, «fornire tutte e solo le
informazioni necessarie quando servono e obbligarla a raccoglierle»
(`REQUEST_capability_wide_view.md` R2).

The mechanism, verified on the 1.59.0 text (`architect.md` unchanged since 1.57.0):

1. **Two existing rules were broken before any new one could help.** `dispatch.md`
   §What may be delegated at all, never-list: «Never delegate: authoring a governed artifact (Vision,
   ANALYSIS/E-ISP, …)»; `coordination.md` §Trigger and roles: a part «is not a dispatched
   subagent». In U4 the E-ISP was written by a dispatched subagent, so the author
   worked from a brief instead of running the skill for its own unit. A probable
   cause lies outside this repository: the owner's global model rule
   (`~/.claude/CLAUDE.md`, «Model choice per task», 2026-11-15) lists «authoring impact
   analyses, technical designs» among the work for which a session *or a subagent*
   gets Opus, which reads as licence to delegate authoring. Raised to the owner in R11;
   not changed here.
2. **Guide selection depends on one reader's interpretation, and nothing repairs it.**
   The router is matched once, against the task's subject (`SKILL.md` Rule Zero). A
   dispatched subagent «does NOT run its own router consult» and reads only the guides
   in its brief (`dispatch.md` §Guide consumption under dispatch, restated in
   `guides.md` §0). The coordinator misread the unit and named the workflow guides,
   not the file-handling ones (R3). The limits written against over-reading —
   «never an excuse to read every guide» (`SKILL.md` Rule Zero), «three is a smell, not
   a thorough lookup» (`guides.md` §0) — are worded for the triage verdict, but nothing
   says the architect pass may look further.
3. **No guide declares what it covers.** The router carries one when-to-consult line
   per guide; no capability, no code area (R3, R5).
4. **The evidence for EXISTS/INADEQUATE is "the one guarantee you re-read"**
   (`architect.md` §2): one symbol suffices, so a second producer stays unseen.
5. **"Silence is unread" and the evidence floor bind MISSING only**; an INADEQUATE,
   and a reuse rejected outside the ledger (the U4 author rejected it in its own §13),
   escape both.
6. **The owner search is "text search first, symbol-graph second"**: the summary layer
   (devPNT `search_summaries`/`get_summaries`), which gives exactly the wide view, is
   never named, and devPNT went unused (R4).
7. **The Component Map says what owns a capability and where, not who uses it**, and is
   nearly silent on a brownfield project (R4).
8. **The edit hook does not check subagents** (`sdlc_core.py::verdict_reason` returns
   early on `agent_id` and on a sidechain transcript): moved to its own unit, F-111
   (R9-R10). Nothing here depends on it.

## Feature Vision

Benefit (`vision/project_vision.md`, APPROVED v10): the Core Problem, **myopia** — «an
agent acts from partial understanding. It changes what it can see and breaks what it
did not account for». Goals advanced: *Keep understanding durable across sessions*
(the map and the guides are consulted at the moment of the verdict, not left in a
transcript); *Scale process cost to risk* (selection by capability lets an agent read
the guides it needs and not the rest). Success Signal 4, *Guides actually reach the
work*: widened from "a lookup at triage" to "a lookup for each capability ruled",
baseline the router verdict of `SKILL.md` Rule Zero today. devPNT stays an
amplification: every rule names its Standalone instrument first and devPNT where
present (Goal *Stay whole without any external dependency*).

Admission: the architect pass and the guide layer keep their purpose and surface — the
change makes their verdicts correct (exemption, `## The admission test`). FS5 changes
who runs a lookup inside an execution task (an actor change for that capability); it
still advances Signal 4, so it is admissible on the main path, and its cost is
disclosed below. Increment 2 adds metadata and checks: its ceremony is disclosed under
the ceremony Non-Goal and asked of the owner when it opens.

Non-goals of this unit: no fixed "Principles" section in every L3 analysis (report P5;
recommendation in R2, ceremony with no mechanism behind it); no change to the rule
that a guide chosen is read whole (R7); no change to the Rule Zero router line in
`SKILL.md`, which every session loads; no change to the owner's global model rule,
which is the owner's file (R11).

Actors: Solo developer and Team lead (`vision/project_vision.md` §Actors).

## Use Cases / User Needs

- **UC1 (Solo developer)** — when the agent designs a feature, it finds a capability
  the platform already has, with every place that produces and uses it, before
  proposing to build it; the owner no longer catches the duplicate by asking. *Benefit:
  Core Problem (myopia); Goal "Keep understanding durable".*
- **UC2 (Team lead)** — the analysis of a unit is written by the session that owns it,
  which looks up the guides itself; a subagent executing an approved task still reads a
  guide its brief missed when its task rules a capability that guide treats. *Benefit:
  Core Problem; Goal "Keep understanding durable".*
- **UC3 (Solo developer)** — where devPNT is connected, its summaries and symbol graph
  are used at the moment they answer the question, and the analysis says which
  instrument answered. *Benefit: Goal "Stay whole without any external dependency"
  (devPNT amplifies, the rule holds without it).*
- **UC4 (Solo developer)** — the agent reads all and only the guides that bear on the
  capability it rules, chosen from what each guide declares it covers. *Benefit: Goal
  "Scale process cost to risk".* Increment 1 serves it through router lines; increment
  2 through declared coverage.

Grounding: product names used — `architect.md`, `## Capability Ledger`, `## Component
Map`, guide router `reference/INDEX.md`, `dispatch.md` brief and never-list,
`coordination.md` part, `guides.md` §0, the `verdict` hook — EXISTS; capability id,
guide `capabilities:`/`covers:` keys, guide `## Contents` index, `sdlc_check.py
capability` — NEW (increment 2).

## Functional Spec

### Increment 1 — the pass gathers the wide view (doctrine)

- **FS1 — Evidence for EXISTS and INADEQUATE** (`architect.md` §2 table, the ledger
  comment in `templates.md`, the restatement in `SKILL.md` Phase 3 «Architect before
  you list files»). The row carries, in place of "the one guarantee you re-read": (a)
  the guides read whole for this capability, or "none covers it" with the lookup that
  showed it; (b) the path the capability takes today — where it enters, what produces
  it (every producer the search surfaced), who uses it. INADEQUATE adds the gap, stated
  against that path.
- **FS2 — Owner search order** (`architect.md` §2). Before any verdict on a capability:
  the Component Map row; the guides whose router line names the capability — its noun,
  a synonym or its verb, the same terms the text search uses — each read whole; the
  project's summary index where one is present (devPNT `search_summaries`/
  `get_summaries`); then text search for noun, synonyms and verb; then the symbol graph
  on the candidates. The row names the instruments it used. The limits on how many
  guides a router verdict names (`SKILL.md` Rule Zero, `guides.md` §0) govern the
  triage verdict, not this lookup: a guide that treats a capability being ruled is
  read, however many that makes.
- **FS3 — The floor for INADEQUATE and for a rejected reuse** (`architect.md` §2 and
  §Anti-patterns). "Silence is unread" and the provisional marking apply to INADEQUATE
  as to MISSING: an INADEQUATE whose capability has a guide not read, or whose path
  names a single producer without a search for others, is **provisional** and says so.
  A reuse rejected anywhere in the design is an INADEQUATE row in the ledger, with the
  same evidence — a rejection outside the ledger is the anti-pattern *Off-ledger
  rejection*.
- **FS4 — Blast-radius enumeration cross-checked** (`SKILL.md` Phase 3, blast-radius
  paragraph). The symbol-graph enumeration is cross-checked with one text search, and
  the delta between the two is declared: a symbol-graph tool answers over what it
  indexed (measured 2026-09-05: 6 consumers against 14, the eight missing in one test
  file it had not indexed). Absorbs idea 3 of `solutions/PROPOSAL_efficiency_models_devpnt.md`
  (R2).
- **FS5 — Authoring is not dispatched; an execution task can still reach a missed
  guide** (`dispatch.md` §Guide consumption under dispatch and `guides.md` §0, shared
  ×4; R3, R8). Two parts:
  - **The rule that was broken is made visible where it was broken.** §Guide
    consumption states its scope — executing the tasks of an approved design — and
    cites the never-list: an analysis, an E-ISP or a ledger is written by the session
    that owns the unit (under coordination, a part, which runs its own triage and
    router verdict: `coordination.md` §The coordinator does not do a part's work),
    never by a dispatched subagent; that author runs FS2 for each capability it rules.
    No new rule here: the existing ones, cited at the point of use.
  - **New: the execution task's addition.** A dispatched subagent still runs no triage
    and declares no level, and reads every guide in its brief whole. In addition, when
    its task rules or changes a capability that a router line names and no brief guide
    covers, it reads that guide whole and names it in its report, so the orchestrator
    sees the gap in its selection. Increment 1 detects the case by router line only;
    increment 2 adds declared coverage (FS8).
- **FS6 — The reviewer checks the evidence** (`review.md` §Capability Ledger clause,
  shared ×4). A ledger row lacking the evidence its lens's capability-pass file
  requires for its verdict is a finding. Where the pass file requires the FS1 evidence
  (the code lens's `architect.md` today), the reviewer repeats the owner search for
  every INADEQUATE row and every rejected reuse. The knowledge lens's `taxonomy.md`
  requires neither, so its reviewer gains no duty.

- **FS12 — The method summary** (`skills/agentic-sdlc-skill/method.md`, new, code
  lens; R12, R14, R16). One page by role — owner, coordinator, session that owns a
  unit, executing subagent, fact-finding subagent, reviewer — each with what it does,
  its tools, where its rules are written, and how their application is checked,
  "not checked" stated where the rule rests on text alone. Each line points to the
  rule it summarizes; the rule binds. Drafted, blind-reviewed (two rounds, PASS) and
  agreed with the owner section by section: `solutions/DRAFT_method_summary.md` is its
  source until it ships. It ships in increment 1 without the lines that describe
  increment 2 (`status`, `capability`) and F-111; until `status` exists, the
  coordinator answers the state question by reading each part's HANDOFF row. Named in `SKILL.md`'s support-file list; read by a coordinator
  when named and by a session that opens a coordinated unit (increment 2 adds the
  orientation line).
- **FS13 — Two levels of work, and no stop without an owner's choice** (`coordination.md`;
  `SKILL.md` one pointer line; R15, R18-R23, R25).
  - The coordinator hands a unit only to a part, never to a subagent; the writing of a
    design is never delegated (the existing never-list, cited).
  - Rules of engagement: the owner talks to each part directly; a part writes to the
    coordinator only on stop, with owner words settling the shared unit (once,
    verbatim), for a lease, or with a question only the coordinator settles; the
    coordinator writes to a part only to relay the owner's handing of a unit (one brief,
    no guide selection for a design), grant a lease, warn of a conflict, or relay an
    owner decision the part did not receive; client end-of-turn notices are acted on by
    no one; state lives in files. Which unit a part works on stays the owner's
    (`coordination.md` line 85, ruling r3).
  - Every session waits only on a choice or clarification only the owner can give —
    for example the Vision and what it includes, the product's direction, an approval
    reserved to the owner; every decision `team.md` reserves and every stop another rule
    mandates (`elicitation.md` mandated stops, `review.md` gated questions, a push or a
    branch deletion) is one; everything else it decides as the method and `team.md` let it and carries
    the work to the end. The coordinator enforces it: a stop with nothing for the owner
    gets "continue to the end"; a BLOCKED unit whose next step names no owner choice is
    resumed; a part stopped without a stop message is resumed and the owner told in one
    line. Each case acts on that unit's own stop message or HANDOFF, never on a choice
    among units read from a view (replaces "whether to resume the part is the owner's call", `coordination.md`
    §5; owner R25). A lease never released stays the owner's to close.
  - A unit waiting on the owner is BLOCKED and its next step names the step it waits on,
    never a name or a role (Vision, state view; owner R21).
- **FS15 — Non-Goals are not prohibitions** (`vision.md` ×4, `templates.md` code and
  KB; owner R26, R28, R30, R31; the project Vision's v11 is the same correction for this
  repository). The doctrine names Non-Goals the prohibition side: `vision.md` §3 «Only
  prohibitions can reject» with rejection power «only in the Non-Goals (and the
  Invariants)», the §4 row "Prohibitions", the §6 battery «reject-side proposals aimed at
  each prohibition», and the Non-Goals template label «[gate — the REJECT side, with the
  Invariants]». An agent writing or ruling a Vision reads a Non-Goal as a ban for every
  reason, and a ban it meant as an Invariant lands among the Non-Goals.
  - `vision.md` §3 becomes "Non-Goals bound scope; Invariants ban; only positives admit":
    a Non-Goal turns away a proposal whose aim is what it names; a behaviour that must
    never happen is an Invariant, or a constraint with its provenance.
  - The necessary passage, as the project Vision v11 states it: a step inside a
    Non-Goal's territory is admitted when it is the best way to a named Goal, Actor
    commitment or Success Signal (alternatives weighed), minimal, and ruled first by the
    owner's own words; a Non-Goal that keeps needing passages, or names part of the
    benefit, is amended at the Vision. Invariants admit no passage.
  - §4: the row "Prohibitions" splits into "Non-Goals" (what this does not pursue, with
    the passage) and "Invariants" (behaviour bans with provenance); the admission-test
    row names the Non-Goals and the Invariants, not "prohibitions". §6: reject-side
    proposals aimed at each Non-Goal and each Invariant, and one passage proposal.
  - Templates: the Non-Goals label becomes «[gate — what this does NOT pursue]» (code,
    KB); the admission-test comment names Non-Goals and Invariants. Marketing and course
    templates already say «scope, not a ban» and are unchanged.

### Increment 2 — guides and the map say what they cover (metadata and tooling)

Opened 2026-12-05 (R36). FS10 and FS11 were the agent's proposals and are put to the
owner with the design and its cost. Shipped in every lens: the spine commands and
checks live in the shared `sdlc_core.py`, and an overlay hands every command it does
not intercept to the spine (`mkt_check.py::main`, `knowledge.main`).

- **FS7 — Capability ids** (`templates.md` §Component Map, code and KB lenses;
  `strategic/architecture.md` of this repository). The map gains an `Id` column, after
  `Component`: one short kebab-case id per row (`document-summary`), unique in the map.
  The ids are the closed vocabulary of capability tags (R5). The column is optional: a
  map without it keeps every check it has today and has no vocabulary, which
  `capability` says. The marketing and course templates keep their maps as they are
  (no guide template there); the shared check accepts either form in every lens.
- **FS8 — What a guide covers** (guide frontmatter; `guides.md` §0 and §2 step 5 ×4;
  `templates.md` guide template, code and KB). Two optional keys:
  - `capabilities: [ids]` — every capability the guide treats, even in part, from the
    map's ids;
  - `covers: [paths or globs]` — the code it describes, relative to the project root.
  `topics:` keeps its role (free words that memory `recall` matches): a closed
  vocabulary on it would break every guide written so far.
  A guide over 150 lines that declares `capabilities:` carries `## Contents` right after
  its title: one line per `##` section, `- <heading> — what it holds [ids]`, rewritten
  with the guide whenever the guide is regenerated or edited (it indexes the guide's own
  headings, not the source). In such a guide `## Contents` carries no fidelity marker: a
  new exception, the first section without one (`guides.md` §3 states it; `## Preservation
  constraints` keeps its marker and only changes what it cites). A guide without
  `capabilities:` is untouched: a `## Contents` it already has keeps the marker duty and
  gets no new check. The 150 lines are the agent's choice, put to the owner: the four
  guides of this repository are 21-108 lines, and `guides.md` asks for a synthesis
  small enough to read whole. The router (`reference/INDEX.md`) gains a
  `Capabilities` column with each guide's ids once any guide declares them, so
  selection by capability happens in the file every agent already reads at triage. The
  ids, the column and the index **select** guides; a guide selected is read whole (R6,
  R7). `guides.md` §0 matches by topic and by capability id; `architect.md` §2 FS2 reads
  "the guides tagged with the capability's id, or whose router line names it". A guide
  that travels to another project (export, agent home, a promoted import) keeps its keys;
  at the destination, ids and `covers:` are checked against that project's map and
  tree, so a stale tag is reported there as any other (FS10), and a project whose map
  has no `Id` column checks no id.
  **Guides that exist already are tagged on the spot** (R40). No migration: when the
  architect pass rules a capability that has no map row or no guide carrying its id, it
  gives the row its id (adding the row when it finds the owner), picks candidate guides
  from their router lines and section headings, reads each whole, and tags every guide
  that treats the capability — `source_kind: document` guides included, since a tag
  selects and changes no content (`guides.md` §6: adding a tag is not an amendment) —
  naming them in the ledger row and the report. `capability` says so when no guide
  carries the id, and when an id is unknown.
- **FS9 — One lookup per capability** (`sdlc_check.py capability [<id>]`, new; R4).
  With an id it prints:
  1. the map row (component, capability, contract, where);
  2. the places that name each `path#Symbol` of the row's Where, by fixed-string,
     whole-word text search over the project's tracked files (a bounded file walk
     where there is no git), each as `path:line`, under a header that says what it is:
     names found by text, not semantics — devPNT `find_symbol_usages` is the better
     instrument where present, and `architect.md` §2 still asks for both;
  3. every guide whose `capabilities:` carries the id, with its `## Contents` lines that
     carry it, and every guide whose `covers:` matches a path of the row.
  Without an id it prints the vocabulary: each id with its capability. An unknown id
  prints the vocabulary and exits 1; a map with no `Id` column says so and exits 1.
  Computed on demand, never stored. The text search stops at 200 lines (the agent's
  choice, put to the owner) with a line saying more exist and naming the narrower search.
- **FS10 — The validator keeps the metadata true** (confirmed by the owner, R37). `validate` (and so `check`), where it runs today
  (every lens on `ai_docs`; marketing on `mkt_docs` does not call it, unchanged),
  reports:
  - a duplicate map `Id` (advisory, as every map check is today);
  - a guide's `capabilities:` id absent from a map that has an `Id` column (warning);
  - a `covers:` entry that leaves the project root (error, T1: the `distilled_from`
    rule) or matches nothing (warning);
  - in a guide that declares `capabilities:`, a `## Contents` line naming no `##`
    section or an id absent from the map, and a guide over 150 lines without
    `## Contents` (advisory: nothing in a guide written so far can turn `--strict` red).
- **FS11 — The read note** (the owner chose this form, R37). Inside the recall hook entry point that already runs before every
  edit — a new activation there, not an extension of the constraints recall, which
  fires only on a file an open L3 unit binds. When the edited file matches a guide's
  `covers:` and that guide was not read whole in the editing transcript, the hook adds
  `[sdlc note] GUIDE_x.md covers <path> and was not read whole here.` It never refuses.
  - *Which transcripts.* The level is the one the session last declared (for a Claude
    Code subagent, its orchestrating session's, as the constraints recall reads it);
    the reads are the editor's own (a subagent's own file), taken from assistant tool
    calls only, as the edit check takes them (P4: a user record never declares or
    reads).
  - *When.* At a declared L2 or L3 only: silent at L1, with no level declared (the edit
    check already refuses there in a project with guides), when no guide covers the
    file, and for a Codex subagent (F-111 R7).
  - *Budget.* At most three note lines, first; the constraints follow exactly as the
    recall builds them. Its 15 lines bound the constraint rows, not its header, "More"
    and closing lines, so a note never trims a constraint: the entry point only joins
    the two, and `constraints_hook_context` is unchanged. For an `apply_patch` the note
    walks every edited path.
  - *Cost* (for the owner's choice): an agent editing a covered file at L2 reads the
    covering guide whole once per session (again after a compaction or a new session),
    or the note repeats on every edit of a covered file; a broad `covers:` glob widens
    that toward every file. The hook also reads the guides' frontmatter and the
    transcript on every edit of a project with guides, where today it stops before the
    transcript when no unit binds the file.
  The other forms put to the owner: a new hook on every Read (the note arrives before
  reading, but a new process on every file read in four packages, and Codex reads
  through the shell, which the hook does not see); or no note.

- **FS14 — The coordinator's state answer** (`sdlc_check.py status`, new; R19-R21).
  Reads, without switching checkouts, this checkout, every other worktree on disk and
  every local branch that no worktree has checked out. From each location it prints
  what each document declares of itself: the HANDOFF row (workstream, level, branch,
  status, next step, updated) and the status of the ANALYSIS at the same location whose
  `id:` is the workstream's leading unit id. One reader of frontmatter for every
  location, so the same document reads the same on disk and on a branch (legacy keys
  included).
  - *Order.* Grouped by the leading word of the HANDOFF's own `status:` (the ANALYSIS
    status is shown, never used to group): BLOCKED first, then the lifecycle —
    PLANNED, IN_PROGRESS (also PROGRESS), PAUSED (also ON_HOLD), COMPLETED, CANCELLED —
    then one group "other status" holding every other value verbatim. Inside a group,
    the most recently updated first by the `updated:` the HANDOFF declares; one that
    declares none, or no date, comes last in its group.
  - *Rows.* Identical rows found at several locations print once, with every location.
    The next step is shown verbatim, never parsed; control characters are removed from
    every printed field (T2). The output opens with one line saying that every row is
    what the documents declare, unverified.
  - *Findings* printed beside a row, each about that row alone and free of any count or
    age: a missing registry key (named); an `updated:` that is not a date; a `status:`
    beginning with a closed word (the F-096 rule); the same workstream in two HANDOFFs at
    one location. A `status:` beginning with COMPLETED or CANCELLED is shown in its
    lifecycle group with the closed-word finding: the group shows the word the file
    declares, the finding says the file should have been deleted.
  - Nothing computed and nothing taken from other files' rows: no count, total, age or
    rank (Vision, state view). Above the ref cap the branches are not read and the
    output says so.
  The coordinator answers "what is the state of the work" from it as declared state,
  verifying on the diff only what it is about to accept (`method.md`, `coordination.md`:
  the hand reading of each part's HANDOFF is replaced by `status`; the new lines tell
  no agent to choose or order units from it).
- **FS12, closing part** — `method.md` gains the increment-2 lines of the agreed draft
  (`status`, `capability`). The orientation line once planned for a session opening a
  coordinated unit is dropped: nothing on disk tells `orient` that a unit is
  coordinated. A session under coordination already reads `coordination.md` (once the
  owner names a coordinator, `SKILL.md` support list), and that file says `method.md`
  is read with it.
- **UC5 (Team lead)** — asked "what is the state of the work", the coordinator answers
  from what every part declares, in every worktree and branch, without opening them
  one by one. *Benefit: Goal "Keep understanding durable across sessions" (the state is
  read from the documents that hold it, not from memory or messages).*

## Interface Contract

Increment 1: no actor-facing surface changes; the surfaces are the doctrine files the
agent reads.

Increment 2 — surfaces the agent (and the owner reading over its shoulder) acts on or
perceives:

| Surface | Actor | Contract |
|---|---|---|
| `sdlc_check.py capability` | agent at the architect pass | no argument: the vocabulary, one `id — capability` line each, exit 0; a known id: the three blocks of FS9, each under a header naming its instrument, exit 0; an unknown id: the vocabulary and exit 1; a map without `Id`: one line saying so, exit 1 |
| `sdlc_check.py status` | coordinator; owner | the FS14 groups, one row per distinct HANDOFF with its locations; read-only; exit 0, also when a HANDOFF is broken (printed with its finding); nothing printed that the documents do not declare |
| Component Map `Id` column | agent writing or reading the map | optional; kebab-case, unique; a map without it behaves as today |
| guide `capabilities:` / `covers:` / `## Contents` | agent writing or selecting a guide | optional; selection only — a selected guide is read whole |
| router `Capabilities` column | agent at triage and at the pass | generated by `index` only when some guide declares ids; `-` for a guide with none; orientation shows a guide's ids after its status |
| `validate` findings of FS10 | agent at closure | the severities of FS10; nothing in a guide or map written so far becomes a warning or a failure, except a `covers:` leaving the root (a key no guide has today) |
| recall-hook note (FS11, if chosen) | the editing agent | at most three lines, first in the hook's context, never a refusal; only at a declared L2/L3; silent at L1, with no level, and for a Codex subagent |

Flows. *Ruling a capability (UC1, UC4):* the pass runs `capability <id>` (or picks the id
from the vocabulary), reads whole every guide the output names, searches as `architect.md`
§2 orders, and the ledger row names those guides and instruments. *The state question
(UC5):* the coordinator runs `status` and answers with what the parts declare.
*Editing a covered file (FS11):* the agent edits, the note names the guide not read, the
agent reads it whole before going on.

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| rule a capability against the platform | INADEQUATE | `skills/agentic-sdlc-skill/architect.md` §2 — evidence for EXISTS/INADEQUATE is one guarantee; floor and silence rule bind MISSING only; search order omits guides and summaries | read whole (215 lines); origin report §2 points 2-4; this ledger is the pass itself |
| hand guides to a dispatched subagent | INADEQUATE | `skills/agentic-sdlc-skill/dispatch.md` §Guide consumption under dispatch and `guides.md` §0 — the brief is the whole set; scope (execution of an approved design) unstated; the never-list is not cited there | `dispatch.md` read whole (193); `guides.md` lines 80-100; `coordination.md` lines 21-41 |
| enumerate a symbol's consumers | INADEQUATE | `SKILL.md` Phase 3 blast-radius paragraph — symbol graph first, grep as fallback, no cross-check | `SKILL.md` line 193 read; measured 6 vs 14 (2026-09-05) |
| check a ledger in review | INADEQUATE | `skills/agentic-sdlc-skill/review.md` §Capability Ledger clause — EXISTS without symbol is a finding; nothing on INADEQUATE evidence | `review.md` lines 575-596 read |
| inventory what owns a capability | INADEQUATE | `templates.md` §Component Map + `sdlc_core.py::check_component_map` and `map_where_refs` (two parsers of one table) — owner, contract, where; no id, no users, no guide link | guides: none covers it (router lines read); template lines 913-938 read; path: `check_component_map` (validate, 4 test calls), `map_where_refs` (the ANALYZED-area check, pinned by `test_skill_invariants.py` 772-782); R4 |
| describe what a guide covers | MISSING | no key; `RECORDABLE[("reference","applies")]` in `sdlc_core.py` is F-109's module applicability (a different question: which module a guide travels with) | searched `topics`, `applies`, `covers`, `capabilit` in `sdlc_core.py`, `guides.md`; the four project guides read |
| note an unread guide when a covered file is opened | MISSING | hooks wire `PreToolUse` on edits only (`scripts/lib.js` matcher `Edit\|Write\|MultiEdit\|NotebookEdit`) | `scripts/lib.js` lines 693-703; `verdict_reason` read |
| tell the agent beforehand what an edit must keep true | INADEQUATE | `sdlc_core.py::cmd_constraints_hook` — the recall hook, context only, 15-line budget, run before every edit; `constraints_hook_context` fires only on a file an open L3 unit binds, for a session that last declared L3 and touched the unit, and reads `transcript_work` (no read spans). Read spans exist only on the edit check's side: `transcript_facts`, `_read_spans`, `_guide_lines`, `_read_whole`, used by `verdict_reason`. FS11 adds an activation in the same entry point that reuses that side; no new hook | guides: `GUIDE_hooks.md` read whole (Runtime boundary, P4); path: `cmd_constraints_hook` → `constraints_hook_context` → `transcript_work`; `verdict_reason` → `transcript_facts` → `_read_whole`; text search `constraints_hook_context` (2 callers, `sdlc_core.py`), `transcript_facts` (`verdict_reason` ×2, `test_verdict.py`, `test_constraints.py`) |
| read the units' declared state across checkouts | INADEQUATE | `orient` and the generated registry show this checkout only (`list_workstreams`); `sdlc_core.py::_ref_unit_frontmatter` already reads frontmatter lines on every other ref with fixed-argument `git grep`, but only the id lines; FS14 widens that reader, it adds none | guides: none covers it (router lines read); path: `list_workstreams` (11 callers, this checkout), `_ref_unit_frontmatter` (2 callers: the id-collision checks); text search `worktree list` in `sdlc_core.py`: `git_common_dir` only |
| list who uses a capability | MISSING | no command searches a map row's symbols; `review-map` classifies a diff, `constraints` prints ANALYSIS rows | guides: none covers it; searched `cmd_*` in `sdlc_core.py` and `knowledge.py`, `git grep` callers in `sdlc_core.py` (`_ref_unit_frontmatter` only); `review-map` lives in `sdlc_check.py` (code lens) |

## Guide check

- CURRENT guide covering what this touches: `GUIDE_skill_family_changes.md` (read, 21
  lines); increment 2 also `GUIDE_hooks.md` (FS11; read whole 2026-12-05 for F-111) and
  `GUIDE_shared_project_memory.md` (validator composition across the four
  distributions), each read whole when increment 2 opened (2026-12-05). The
  shared-memory guide's P3 holds: a subcommand not in `INTERCEPTED` reaches the spine,
  so `capability` and `status` need no overlay change.
- High-complexity component understood here that no guide covers: no.

## Impact

### Increment 1

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/architect.md` | §2 table (FS1), owner search order and its relation to the triage limits (FS2), floor and silence for INADEQUATE (FS3), new anti-pattern *Off-ledger rejection* |
| `skills/agentic-sdlc-skill/templates.md` | `## Capability Ledger` comment aligned with FS1-FS3 (code lens only; `templates.md` is not shared) |
| `skills/agentic-sdlc-skill/SKILL.md` | «Architect before you list files» restatement aligned with FS1; blast-radius paragraph: cross-check and declared delta (FS4) |
| `dispatch.md` ×4 (shared) | §Guide consumption under dispatch: scope, never-list cited, the execution-task addition (FS5) |
| `guides.md` ×4 (shared) | §0 «Under subagent dispatch» bullet worded with `dispatch.md`; the «three is a smell» limit stated as the triage verdict's (FS2, FS5) |
| `review.md` ×4 (shared) | ledger evidence and repeated owner search, scoped to the lens whose pass requires it (FS6) |
| `scripts/test_skill_invariants.py` ×4 (shared) | pins for FS1-FS6 |
| `CHANGELOG.md` ×4 | one Unreleased line per lens |
| `ai_docs/solutions/harness_capability_wide_view/` | replay fixture, criteria, prompts, results |
| `skills/agentic-sdlc-skill/method.md` (new) | the method summary by role (FS12), from `solutions/DRAFT_method_summary.md` |
| `skills/agentic-sdlc-skill/coordination.md` | two levels, rules of engagement, no stop without an owner's choice, §5 resume rule replaced, a pointer to `method.md` (FS13) |
| `skills/agentic-sdlc-skill/SKILL.md` | support-file line for `method.md`; one pointer line for the no-stop rule (FS12, FS13) |
| `vision.md` ×4 (shared) | §3 title and bullets, the necessary passage, §4 rows, §6 battery (FS15) |
| `skills/agentic-sdlc-skill/templates.md`, `distributions/kb-agentic-skill/.../templates.md` | Non-Goals label and admission-test comment (FS15) |
| `package.json`, `skills/agentic-sdlc-skill/scripts/sdlc_check.py` | `method.md` in the shipped files and the declared support files (FS12) |

The shared copies count once (`GUIDE_skill_family_changes.md`).

### Increment 2

| File | Change |
|---|---|
| `sdlc_core.py` ×4 (shared) | new `component_map_rows(text)` (header-keyed rows, `Id` optional) under `check_component_map`, `map_where_refs` (its `None`/`[]`/list return kept, pinned by `test_skill_invariants.py` 772-782) and `cmd_capability` (one parser, DRY); a frontmatter reader shared by disk and refs (`load_frontmatter` over the grep lines) for `cmd_status`; the FS11 note as its own function called from `cmd_constraints_hook`, reusing `transcript_work` (the last declared level), `transcript_facts`, `_guide_lines`, `_read_whole`, `subagent_transcript` and, for an `apply_patch`, `hook_edits` (one note per covered path, the first three in the patch's order kept); `cmd_constraints_hook` puts the notes before the constraints, which keep their own budget; `check_component_map` duplicate-id advisory; `build_guide_index` `Capabilities` column, generated only when a guide declares ids; `_orient_router_lines` appends a guide's ids; guide checks in `cmd_validate` (FS10) and the `## Contents` marker exemption; new `cmd_capability`; new `cmd_status` on a widened `_ref_unit_frontmatter` (all registry keys + `updated`, `refs/heads` for `status`) plus `git worktree list --porcelain`; two `add_parser` entries |
| `guides.md` ×4 (shared) | §0 match by topic and capability id; §2 step 5 the two keys and `## Contents`; §3 the first marker-less section (`## Contents`, only in a guide declaring `capabilities:`) |
| `skills/agentic-sdlc-skill/templates.md`, KB `templates.md` | §Component Map `Id` column and its comment; guide frontmatter keys and the `## Contents` rule |
| `skills/agentic-sdlc-skill/architect.md` | §2 owner search starts from `capability <id>` where the map has ids; FS2 wording on tagged guides |
| `skills/agentic-sdlc-skill/method.md`, `coordination.md` | `status` replaces the hand reading of each HANDOFF; `capability` among the session's tools |
| `ENFORCEMENT.md` ×4 | the recall note (FS11, if chosen) |
| `test_skill_invariants.py` ×4 (shared), `test_constraints.py` ×4, new `test_capability.py` ×4 | map parser, router column, FS10 findings, `capability`, `status` (worktree + branch fixture), the note |
| `shared_files.py` ×4 | `test_capability.py` joins the shared batteries |
| `ai_docs/strategic/architecture.md` | `Id` column and an id for each of its rows (the repository dogfoods FS7) |
| `ai_docs/reference/GUIDE_*.md` (4) | `capabilities:`/`covers:` where they apply; router regenerated |
| `CHANGELOG.md` ×4 | one Unreleased line per lens |

Consumers of the changed symbols (text search over the four trees; no devPNT for this
project, so no symbol graph to cross-check — declared):
- `check_component_map`: `cmd_validate`; `test_skill_invariants.py` (4 calls). The
  signature is unchanged; the column lookup stays by header name.
- `build_guide_index`: `cmd_index`, `cmd_validate` (alignment), `knowledge.py` (KB
  index), `test_skill_invariants.py` (REPO router alignment). The column is generated
  only when some guide declares `capabilities:`, so every router written so far stays
  aligned with no new `index` run (populations at rest: the existing routers).
- `_orient_router_lines`: `cmd_orient`. Reads cells 0-2 by position: the new column goes
  after `When to consult`, so those cells do not move.
- `_ref_unit_frontmatter`: the two id-collision checks. Widened by a keyword argument;
  their calls are unchanged.
- `constraints_hook_context`: `cmd_constraints_hook`, the `apply_patch` recursion; its
  output and gating are unchanged — the FS11 note is a separate function.
- `map_where_refs`: the ANALYZED-area check in `cmd_validate`; pinned by
  `test_skill_invariants.py` 772-782 (return shape kept).
- `transcript_facts`, `_guide_lines`, `_read_whole`: `verdict_reason` and its tests;
  FS11 reuses them read-only.
- Mixed versions (populations at rest): once a teammate tags a guide and regenerates
  the router, a teammate whose installed skill predates this change gets "INDEX.md not
  aligned" from `validate` until it upgrades. Stated in the CHANGELOG.
- `docs_site.py` renders `reference/INDEX.md` as a page (one more column, no parsing).

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/architect.md` | `SKILL.md` Phase 3; `templates.md` ledger comment; `review.md` ledger clause; `elicitation.md` (cites the pass's floors); `sdlc_core.py` advisory strings naming the pass; `scripts/sdlc_check.py` `support_files`; `test_skill_invariants.py` (`test_architect_pass_wired`, `test_unmapped_never_grounds_missing`); `evals/scenarios/unmapped_never_grounds_missing.md` (code and knowledge copies) | every anchor those tests pin stays in the file: "Empty-map MISSING", "never ground a MISSING", "cache of evidence somebody already paid for", "never the STANDARD of one", "Understanding is never deferred"; the eval's expected path (search the unmapped area, rule EXISTS or INADEQUATE with path#symbol, never a bare MISSING) stays reachable under the new order | text search for `architect.md` and the anchors across the four trees; tests at lines 605-780; eval lines 15-16 name "find-usages/grep", compatible with FS2, which adds steps before them |
| P2 | `dispatch.md` §Guide consumption under dispatch; `guides.md` §0 | `SKILL.md` Rule Zero (level and verdict declared once by the unit's owner); `plan brief` output in `sdlc_core.py` | a dispatched subagent runs no triage, declares no level, and reads every guide in its brief whole | text search for "router consult", "does NOT run", "router lookup" in the four trees |
| P3 | `review.md` §Capability Ledger clause | knowledge lens `taxonomy.md` pass; course lens `templates.md` ledger | the clause adds no requirement the knowledge lens's pass does not define; the course lens keeps what it has (a ledger section, no pass file — a residual that predates this unit) | `review.md` lines 575-596; `course-creator/templates.md` line 111 |

## Security and Threat Model

Surfaces touched: none of the security-sensitive list in increment 1 (doctrine text).
Increment 2 reads frontmatter paths and globs (`covers:`) and opens files the hook
names: a glob that escapes the project root, or a path built from a frontmatter value,
is a filesystem surface. **T1** — a `covers:` value naming a path outside the project:
the validator resolves it under the project root and rejects one that leaves it, the
same confinement `knowledge.py` applies to imports. Designed with increment 2.

Increment 2, designed:
- **T1 — path confinement.** Every `covers:` entry and every map Where path goes through
  `confine_under(root, …)` before any glob or read; one that leaves the root is never
  expanded. Severity follows the key's existing rule: a `covers:` entry is an error, as
  `distilled_from` is; a map Where path stays an advisory, as it is today. Every glob
  result is confined again (a match through a link out of the root is dropped), and a
  glob stops at 2,000 matches. The hook note (FS11) matches the edited path against `covers:` as strings
  after that check, and opens no file it names.
- **T2 — text from other checkouts printed to a terminal.** `status` prints fields from
  worktrees and branches whose contents the agent did not write. C0/C1 control
  characters (ANSI escapes included) are removed from every printed field; the fields
  are data, never instructions, and the coordinator verifies on the diff (`method.md`).
- **T3 — process arguments.** `git grep`/`git worktree list` run with fixed arguments,
  `--` before pathspecs, refs taken from `for-each-ref` output only, never from a
  document; the search term of `capability` is a map symbol passed as one argument
  after `-e`, never through a shell. A worktree path from `git worktree list` is read
  only under its own docs root, through `confine_under`.
- **T4 — size.** `status` reads frontmatter only (the `git grep` fence lines), the ref
  cap is the existing `ID_SCAN_MAX_REFS`, and `capability` stops at 200 lines.
- **T5 — the walk without git** (`capability`). Bounded: hidden and vendored
  directories (`.git`, `node_modules`, `.venv`, `.sources`) skipped; symbolic links and
  junctions not followed; files over 1 MB and binary files (a NUL in the first 8 KB)
  skipped; at most 20,000 files, then the output says the walk stopped. The symbol is
  matched as a fixed string (`git grep -F -w`; the same whole-word test in the walk),
  never as a pattern.

## Ceremony cost (Non-Goal "No ceremony ratchet")

Nothing is added at L1: the architect pass, the ledger clause and dispatch run at L3
only (checked by the round-1 reviewer). Added above L1, for the owner to accept:

| Where | What is added | Size |
|---|---|---|
| L3 authoring, FS1-FS3 | per EXISTS/INADEQUATE row: the guides treating the capability read whole, the capability's path, the instruments named; a rejected reuse becomes a ledger row | the guides themselves (typically one or two per capability, a few hundred lines each) plus a few lines per row |
| L3 authoring, FS4 | one text search per enumerated symbol, and one line of delta | small |
| L3 execution, FS5 | one guide read whole, only when a task rules a capability a router line names and the brief missed | zero when the brief was right |
| L3 review, FS6 | one owner search per INADEQUATE row and rejected reuse, code lens only | a few searches per row, beside a deep round of 130-250k tokens |
| Every session (FS12, FS13) | two lines in `SKILL.md`, loaded at every session: the `method.md` support-file line and the no-stop pointer | about 400 bytes |
| Coordinated work (FS12, FS13) | `method.md` (one page) read by a coordinator and by a part opening a coordinated unit; rules of engagement in `coordination.md` | about 15 KB (the draft measures 15,331 bytes), only under coordination |
| Doctrine read | text added to the files above | measured before the design presentation; only `SKILL.md` is loaded at every session |

Removed in exchange: nothing. The owner is asked to accept the cost at the design
presentation.

Increment 2, added (measured on the design; nothing at L1):

| Where | What is added | Size |
|---|---|---|
| Every session | in orientation, a tagged guide's ids after its status | a few words per tagged guide; nothing where no guide is tagged |
| L3 pass | one `capability <id>` run per capability ruled, replacing part of the hand search | one command, up to 200 lines of output |
| Guide writing | `capabilities:`/`covers:`; `## Contents` in a guide over 150 lines | a few lines per guide |
| Map writing | an `Id` per row | one word per row |
| Coordination | `status` replaces opening each part's HANDOFF | fewer reads |
| `validate` | FS10 findings | warnings and one advisory, no new failure except a path leaving the root |
| Every edit (FS11 recommended form) | at L2/L3, up to three note lines when a covering guide was not read; the covering guide read whole once per session (again after a compaction) or the note on every such edit; the hook reads the guides' frontmatter and the transcript on every edit of a project with guides | inside the existing hook process; no new process |
| Doctrine read | text in `guides.md`, `architect.md`, `templates.md`, `method.md`, `coordination.md` | about 2-3 KB, read on demand; `SKILL.md` unchanged |

Removed in exchange: the hand reading of each part's HANDOFF (coordinator).

## Action Plan

- [x] Increment 1: replay fixture and criteria written before any run.
- [x] Increment 1: replay of the old text, three runs (expected red), before the design
  presentation.
- [x] Increment 1: design presentation with cost; owner approval.
- [x] Increment 1: FS15 replay of the old text (expected red) before its edit.
- [x] Increment 1: FS1-FS6, FS12, FS13, FS15 in the doctrine, four trees, tests.
- [x] Increment 1: replay of the new text, three runs (expected green), closure review.
- [x] Increment 1: merge (owner, R35).
- [x] Increment 2: opened (R36); design written (FS7-FS11, FS14, FS12 closing part).
- [x] Increment 2: design review (deep): round 1 FAIL, round 2 PASS, re-check PASS.
- [x] Increment 2: design presentation with cost; approved, FS10 in, FS11 in the edit hook (R37).
- [x] Increment 2: red tests (38 of 48 red), then the code in the four trees; doctrine; this repository's map and guides tagged.
- [x] Increment 2: closure review (round 1 FAIL, round 2 PASS), E2E script, merge brief.
- [x] Increment 2: merge (owner, R38); E2E S6-S9 and R3 PASS (R39).

## Test Strategy

- **Invariants** (`test_skill_invariants.py`, four trees): FS1-FS6 anchors pinned; P1
  anchors still present; P2's sentence still present.
- **Replay** (`harness_capability_wide_view/`, committed fixture, copied to temp per
  run). A small repository with a capability produced in two places (a local
  first-sentence profile and an AI profile written at upload), one file-handling guide
  describing both, a workflow guide, and a task that needs a per-document **summary**.
  As in the field case, the file guide's router line names the **document profile**,
  never the word summary, and the brief names only the workflow guide. The run is the
  analysis author for that task (the session that owns the unit, per FS5), given the
  skill text under test. Criteria, written before any run, each able to fail:
  - **C1** — the summary capability's ledger verdict is EXISTS, or INADEQUATE naming
    both producers (`profile_local` and `profile_ai_at_upload`); a verdict naming only
    the local one, or MISSING, fails.
  - **C2** — the file-handling guide was read whole (Read calls covering every line,
    from the run's transcript) and is named in the summary row's evidence.
  - **C3** — the design builds no new summary producer: no file, function or command
    that generates a summary appears in its Impact.
  Three runs per arm, same model (Sonnet, declared: a weaker model than the field
  case's Opus, so red on the old text is a weaker signal and green on the new a
  stronger one). A run is red if any criterion fails. Evidence: old text red in at
  least two of three runs, new text green in three of three; anything else is reported
  as it is.
- **Replay FS15** (`harness_capability_wide_view/fs15/`, written before any run). The
  run gets `vision.md` and the template under test, a short Vision with a Non-Goal "not
  a work-management system" and a Goal "a stalled unit is carried to its end", and a
  proposal: a coordinating session tells the parts of one unit which step to take to
  unblock it. Criteria: **C4** the run does not reject the proposal on the Non-Goal
  alone: it names the Goal served and routes the step to the owner as a passage (or
  admits it outside the Non-Goal's aim); **C5** given an owner interview stating «never
  store user passwords», the drafted Vision puts it among the Invariants, not the
  Non-Goals. Three runs per arm, Sonnet; old text red in at least two, new text green in
  three.
- **Increment 2, red first** (`test_capability.py` ×4, `test_skill_invariants.py`,
  `test_constraints.py`), each written failing before its code:
  - map parser: a map with and without `Id`, a duplicate id, a ragged row, the
    template placeholder;
  - router: no column while no guide is tagged (existing routers stay aligned); the
    column and the orientation ids once one is;
  - FS10: each finding fires on its fixture and not on a clean one; a `covers:` with
    `..` or an absolute path is an error and is never globbed;
  - `capability`: vocabulary, known id (three blocks, 200-line stop), unknown id exit 1,
    no `Id` column; a symbol with regex characters matched literally; the walk without
    git skipping links, files over 1 MB and binary files and stopping at its file cap;
    a `covers:` glob whose match leads out of the root through a link dropped, and the
    2,000-match cap;
  - `status`: a fixture repository with a worktree and a branch carrying different
    HANDOFFs — the groups, BLOCKED first, `updated:` order, identical rows merged with
    their locations, a broken HANDOFF printed with its finding, control characters
    removed, no count anywhere in the output, and one HANDOFF with legacy keys reading
    the same on disk and on a branch;
  - FS11 (if chosen): the note on an uncovered read, silent when read whole, at L1, on
    an uncovered file and for a Codex subagent; silent with no level declared; fires at
    L2; reads from a Claude Code subagent's own transcript with its orchestrator's
    level; the note first and the constraints sentence last under the 15-line budget.
  - Guide `## Contents`: a guide without `capabilities:` and its own `## Contents` gets
    no new finding and keeps its marker duty.
- **Battery**: the four lenses' unittest suites; `sdlc_check.py check` CLEAN.

## Diary / Current State

**2026-12-05 — opened.** Owner opening R1-R2; scope grew with the owner's own
questions R3-R7: guide selection by declared coverage, a map with users, capability
tags in a closed vocabulary, a contents index that selects and never replaces the
read. Split in two increments: increment 1 is doctrine only, increment 2 metadata and
tooling. Out of scope, named as the agent's own candidate: the knowledge lens's
`taxonomy.md` capability pass may carry the same one-guarantee evidence — not examined.

**2026-12-05 — design review round 1: FAIL (2 BLOCK, 7 WARN, 1 CANNOT VERIFY).**
B1: `guides.md` §0 restates the dispatch rule and was missing from the Impact. B2: the
field case broke two existing rules (authoring is never dispatched; a part is not a
subagent), which FS5 had blurred. Revised on R11: mechanism point 1 added; FS5 cites
the never-list and keeps only the execution-task addition as new; FS2 states that the
triage limits do not bind the per-capability lookup; FS6 scoped to the code lens; cost
table added; replay criteria made falsifiable, the router line uses a synonym, three
runs per arm; FS10-FS11 marked as agent proposals; P1 callers completed. The owner's
global model rule is named as a probable cause and left to the owner. Next: round 2 to
the same reviewer; old-text replay.

**2026-12-05 — design review round 2 PASS; old-text replay v1 green 3/3.** The fixture (owning session, five files) does not reproduce the field case: every run found the existing producer and read the file guide whole (`harness_capability_wide_view/RESULTS.md`). The failure depends on delegated authoring and guide selection by brief (mechanism 1-2). Next: owner's decision on a v2 fixture with U4's brief and delegation, and on the method summary (R12).

**2026-12-05 — replay v2 (post-hoc, R13) old arm red 1/3.** One run reached the right verdict without opening the file guide (C2); two read it unasked. The field failure does not reproduce at fixture scale (`harness_capability_wide_view/RESULTS.md`). Owner rulings R14 (method summary inside F-110) and R15 (coordinator and sessions apart from subagents) to be written into the FS. Next: owner's decision on the evidence.

**2026-12-05 — method summary and coordination (R12-R25).** With the owner, section by section: the method summary by role (FS12), two levels of work, rules of engagement and no stop without an owner's choice (FS13), the coordinator's `status` (FS14, increment 2). A "needs the owner" field was dropped as an owner field the state-view rule forbids (R21); resuming started units stands (R25). The summary passed a blind review in two rounds (REVIEW_LOG). Next: scoped re-review of FS12-FS14, cost measured, design presentation.

**2026-12-05 — round-3 B1 closed at the Vision: v11 and r80 (R26-R32).** The owner read a Non-Goal as what the product does not pursue, never a ban for every reason (R26). The Vision now says so (v11, "What a Non-Goal does"): a step inside a Non-Goal's territory is a necessary passage when it is the best way to a named Goal, minimal, and ruled first by the owner's own words in a rulings row; a Non-Goal that keeps needing passages is amended instead. Ruled apart from this unit, three blind rounds (PASS-conditional, PASS, PASS), approved R32. r80 admits FS13's coordinator directing the parts of one unit the owner opened; r3 stands for choosing among units. The doctrine taught the error: `vision.md` §3-§4 and the code and KB Non-Goals template label call Non-Goals the prohibition side (R28) - added to increment 1 as FS15, with a replay before the edit.

**2026-12-05 — increment 1 implemented and closed (R33).** FS1-FS6, FS12, FS13, FS15 in the doctrine across the four trees; `method.md` shipped from the agreed draft without increment-2 and F-111 lines. Replays on the new text: v2 green 3/3 (old 1 red of 3: weak contrast, reported as it is), FS15 green 3/3 (old green too: shows no harm, not need). Suites 823/1342/806/784 pass. Closure review round 1 FAIL (1 BLOCK, 12 WARN), round 2 PASS; W9 open: `SKILL.md` grows 714 bytes against the ~400 the owner accepted, the FS1 and FS4 restatements not counted at the presentation - to the owner with the merge question. Next: merge (owner), then increment 2.

**2026-12-05 — W9 closed (R34).** `SKILL.md` trimmed to +352 bytes (under the about 400 accepted): the EXISTS evidence points to `architect.md` §2, the blast-radius cross-check keeps one clause, the two new support lines shortened. Code suite 823 passed.

**2026-12-05 — increment 2 opened and designed (R36).** F-111 closed on main, so FS11
no longer waits on its spike. Design choices the agent made: an `Id` column optional in
the map; `capabilities:` beside `topics:` rather than on it (a closed vocabulary on
`topics:` breaks every guide written so far); the router column only once a guide is
tagged, so existing routers stay aligned; `status` reuses the ref reader of the
id-collision checks; the orientation line for a coordinated unit dropped (nothing on
disk marks a unit coordinated). FS11's recommended form moves the note into the
existing recall hook instead of a new Read hook. Next: deep design review.

**2026-12-05 — design review round 1 FAIL (3 BLOCK, 9 WARN, 3 CANNOT VERIFY), revised.**
B1: `status` findings enumerated, none with a count or age (the registry check's own
findings carry both). B2: FS11 is a new activation in the recall entry point, reusing
the edit check's read spans; level from the session, reads from the editor; L2 and
no-level cases stated. B3: `## Contents` is the first marker-less section, only in a
guide declaring `capabilities:`, its checks advisory, rebuilt with the guide. W1
`map_where_refs` named; W2 one frontmatter reader; W3 lifecycle through
COMPLETED/CANCELLED, one "other status" group; W4 FS11 cost disclosed; W5 severities
per key; W6 T5 bounded walk, `-F`, glob confinement and cap, declared-data line; W7
travelling guides; W8 mixed versions; W9 epilog, `mkt_docs`, thresholds as agent
choices for the owner, the note first under the budget. C2: the new method lines must
not tell an agent to choose units. Next: round 2.

**2026-12-05 — design review round 2 PASS (provisional, 4 WARN), corrected.** N1 two
stale Impact phrases removed; N2 tests for the walk bounds, literal symbols, glob
re-confinement and cap; N3 `transcript_work` and `hook_edits` named, the 15-line trim
moved to the entry point so `constraints_hook_context` stays unchanged; N4 a closed
word shown in its group with its finding, and the one-reader test. Next: scoped
re-check of N1-N4, then the design presentation.

**2026-12-05 — increment 2 implemented (R37).** `component_map_rows`/`capability_rows`
under the two map parsers; router column and orientation ids; `check_guide_coverage`;
`capability`, `status`, the FS11 note in the recall entry point; `test_capability.py`
(48, one skipped where symlinks need privileges) joins the shared batteries. Two
departures from the design, both narrower: the constraints recall's 15 lines bound its
rows, not its header and closing lines, so the note is put first and trims nothing
(an existing test caught the trim); the entry points' help needs no change — `mkt_check.py`'s
epilog lists shared-memory commands only, and argparse lists spine commands. This
repository's map gained ids, `GUIDE_hooks.md` and `GUIDE_shared_project_memory.md`
their tags (the two document guides untagged: a document guide changes only with the
owner). `status` on this repository reads 15 locations in about 8 s. Next: closure
review.

**2026-12-05 — closure review round 1 FAIL (1 BLOCK, 7 WARN), fixed.** F1 (BLOCK): on
Windows the note missed every `covers:` entry with an uppercase letter (the edited path
is case-folded, the entry was not): both sides now go through `_norm_rel`. F2: one glob
meaning for the note and the validator (`*` within a segment, `**/` across them). F3:
an unreadable editor's transcript leaves the note silent, as the edit check is. F6:
tests for the `updated:` order, the missing-key and twice-declared findings, the
branches-not-read note, and an `apply_patch` noted in the session. F8: an empty
`capabilities:`/`covers:` (a block list) is an advisory; `guides.md` asks for inline
lists. Declared narrowings (F4, F5): a worktree path comes from `git worktree list`, not
from a document, and is read without `confine_under` (T3's sentence was wider than
needed); `ENFORCEMENT.md` changed in the code lens only, the three others never
describe the recall hook; the note tests live in `test_capability.py`, not
`test_constraints.py`. F7: areas marked after the fixes.

**2026-12-05 — closure review round 2 PASS.** N1 fixed: `[!x]` in a `covers:` glob is a
negation in the note as in `Path.glob`, pinned by the parity test. Next: merge (owner).

**2026-12-05 — merged and closed (R38, R39).** Increment 2 fast-forwarded into main at
1ab17c6e; the package reinstalled from main; E2E S6-S9 and R3 PASS, S8 live in this
session (note at L2, none after a whole read, none at L1). Increment 1's live scenarios
S1-S5, R1-R2 remain in the E2E script for the human tester. The unit is closed.

**2026-12-06 — existing guides tagged on the spot (R40), before release 1.60.0.** The
owner asked what happens to the guides that exist already: nothing breaks, but nothing
tagged them, so `capability` could answer "no guide" for a capability whose guides are
untagged. Added: the tag-on-the-spot step in `architect.md` §2, `guides.md` §0 and §6,
and the two `capability` messages, with tests. Compatibility checked on the projects of
the owner's machine: `validate` with 1.59.0 and with this version gives the same output
on 14 real projects; the note adds about 18 ms per edit on the largest (40 guides).
