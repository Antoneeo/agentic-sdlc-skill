---
id: F-110
feature: A capability verdict taken with the wide view
status: IN_PROGRESS
level: L3
start_date: 2026-12-05
end_date:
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

Sketched; designed, and its cost put to the owner, when it opens.

- **FS7 — Capability ids** (`templates.md` §Component Map, `strategic/architecture.md`
  of each project). Each Component Map row gains a short id (`document-summary`): the
  closed vocabulary of capability tags (R5).
- **FS8 — What a guide covers** (guide frontmatter, `guides.md`, `templates.md`).
  `capabilities: [ids]` — every capability the guide treats, even in part; `covers:
  [paths or globs]` — the code it describes. A guide longer than a threshold carries a
  `## Contents` index at its head: one line per section, what it holds and its
  capability ids. The index and the tags **select** guides; a guide selected is read
  whole (R6, R7).
- **FS9 — One lookup per capability** (`sdlc_check.py capability <id>`, new). Prints the
  map row (owner, contract, where), the places that use its symbol by text search of
  the project (declared as text search; devPNT's `find_symbol_usages` is the agent's
  better instrument where present), and every guide tagged with the id, with the
  sections that carry it. Computed on demand, never stored (R4).
- **FS10 — The validator keeps the metadata true** (agent's proposal, to confirm with
  the owner when increment 2 opens). `validate` reports a tag with no map row, a
  `covers:` path that resolves to nothing, an index entry with no matching section, and
  (advisory) a guide over the threshold with no index.
- **FS11 — The read note** (agent's proposal, to confirm with the owner; depends on
  F-111's spike). When an agent at L2/L3 opens a file under a guide's `covers:` and has
  not read that guide whole in the session, the hook adds a note naming the guide. A
  note, never a refusal; silent when the session declared L1.

- **FS14 — The coordinator's state answer** (`sdlc_check.py status`, new; R19-R21).
  Reads, without switching checkouts, every worktree and branch of the repository and
  prints what each document declares of itself — the HANDOFF row (unit, level, branch,
  status, next step, updated) and the ANALYSIS status — grouped by status, blocked
  units first, and inside a group the most recently updated first, by the date the
  HANDOFF declares; the next step shown verbatim, never parsed. Nothing computed and
  nothing taken from other files' rows (Vision, state view, conditions 1-3). Validates each HANDOFF as the registry check does. The
  coordinator answers "what is the state of the work" from it, as declared state,
  verifying on the diff only what it is about to accept.

## Interface Contract

Not applicable to increment 1: no actor-facing surface changes; the surfaces are the
doctrine files the agent reads. Increment 2 adds a CLI command (`sdlc_check.py
capability`) and a hook note: its Interface Contract is written when increment 2's
design is opened.

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| rule a capability against the platform | INADEQUATE | `skills/agentic-sdlc-skill/architect.md` §2 — evidence for EXISTS/INADEQUATE is one guarantee; floor and silence rule bind MISSING only; search order omits guides and summaries | read whole (215 lines); origin report §2 points 2-4; this ledger is the pass itself |
| hand guides to a dispatched subagent | INADEQUATE | `skills/agentic-sdlc-skill/dispatch.md` §Guide consumption under dispatch and `guides.md` §0 — the brief is the whole set; scope (execution of an approved design) unstated; the never-list is not cited there | `dispatch.md` read whole (193); `guides.md` lines 80-100; `coordination.md` lines 21-41 |
| enumerate a symbol's consumers | INADEQUATE | `SKILL.md` Phase 3 blast-radius paragraph — symbol graph first, grep as fallback, no cross-check | `SKILL.md` line 193 read; measured 6 vs 14 (2026-09-05) |
| check a ledger in review | INADEQUATE | `skills/agentic-sdlc-skill/review.md` §Capability Ledger clause — EXISTS without symbol is a finding; nothing on INADEQUATE evidence | `review.md` lines 575-596 read |
| inventory what owns a capability | INADEQUATE | `templates.md` §Component Map + `sdlc_core.py::check_component_map` — owner, contract, where; no id, no users, no guide link | template lines 895-925 read; R4 |
| describe what a guide covers | MISSING | no key; `RECORDABLE[("reference","applies")]` in `sdlc_core.py` is F-109's module applicability (a different question: which module a guide travels with) | searched `topics`, `applies`, `covers`, `capabilit` in `sdlc_core.py`, `guides.md`; the four project guides read |
| note an unread guide when a covered file is opened | MISSING | hooks wire `PreToolUse` on edits only (`scripts/lib.js` matcher `Edit\|Write\|MultiEdit\|NotebookEdit`) | `scripts/lib.js` lines 693-703; `verdict_reason` read |

## Guide check

- CURRENT guide covering what this touches: `GUIDE_skill_family_changes.md` (read, 21
  lines); increment 2 also `GUIDE_hooks.md` (FS11; read whole 2026-12-05 for F-111) and
  `GUIDE_shared_project_memory.md` (validator composition across the four
  distributions), each read whole when increment 2 opens.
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

`templates.md`, `guides.md` ×4, `sdlc_core.py` ×4 (`check_component_map`,
`build_guide_index`, a new `cmd_capability`, guide frontmatter checks, the read-note
hook), `scripts/lib.js` and the installers (a `Read` matcher), `ENFORCEMENT.md`, tests.
Detailed when increment 2's design opens, after F-111's spike.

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

## Action Plan

- [x] Increment 1: replay fixture and criteria written before any run.
- [x] Increment 1: replay of the old text, three runs (expected red), before the design
  presentation.
- [x] Increment 1: design presentation with cost; owner approval.
- [x] Increment 1: FS15 replay of the old text (expected red) before its edit.
- [x] Increment 1: FS1-FS6, FS12, FS13, FS15 in the doctrine, four trees, tests.
- [x] Increment 1: replay of the new text, three runs (expected green), closure review.
- [ ] Increment 1: merge (owner).
- [ ] Increment 2: opens after F-111's spike; FS10-FS11 confirmed with the owner first; FS14 `status` with it.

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
