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

1. **Guide selection depends on one reader's interpretation, and nothing repairs it.**
   The router is matched once, against the task's subject (`SKILL.md` Rule Zero). A
   dispatched subagent «does NOT run its own router consult» and reads only the guides
   in its brief (`dispatch.md` §Guide consumption under dispatch). The coordinator
   misread the unit and named the workflow guides, not the file-handling ones (R3);
   no later step could add `GUIDE_files.md`.
2. **No guide declares what it covers.** The router carries one when-to-consult line
   per guide; no capability, no code area (R3, R5).
3. **The evidence for EXISTS/INADEQUATE is "the one guarantee you re-read"**
   (`architect.md` §2): one symbol suffices, so a second producer stays unseen.
4. **"Silence is unread" and the evidence floor bind MISSING only**; an INADEQUATE,
   and a reuse rejected outside the ledger (the U4 author rejected it in its own §13),
   escape both.
5. **The owner search is "text search first, symbol-graph second"**: the summary layer
   (devPNT `search_summaries`/`get_summaries`), which gives exactly the wide view, is
   never named, and devPNT went unused (R4).
6. **The Component Map says what owns a capability and where, not who uses it**, and is
   nearly silent on a brownfield project (R4).
7. **The edit hook does not run for subagents** (`sdlc_core.py::verdict_reason` returns
   early on `agent_id` and on a sidechain transcript): the U4 author worked unenforced.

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

Admission: the architect pass and the guide layer keep their purpose, actors and
surface — the change makes their verdicts correct (exemption, `## The admission
test`). Increment 2 adds metadata and a check, so its ceremony is disclosed below
under the ceremony Non-Goal.

Non-goals of this unit: no fixed "Principles" section in every L3 analysis (report P5;
recommendation in R2, ceremony with no mechanism behind it); no change to the rule
that a guide chosen is read whole (R7); no change to the Rule Zero router line in
`SKILL.md`, which every session loads.

Actors: Solo developer and Team lead (`vision/project_vision.md` §Actors).

## Use Cases / User Needs

- **UC1 (Solo developer)** — when the agent designs a feature, it finds a capability
  the platform already has, with every place that produces and uses it, before
  proposing to build it; the owner no longer catches the duplicate by asking. *Benefit:
  Core Problem (myopia); Goal "Keep understanding durable".*
- **UC2 (Team lead)** — when a coordinating session hands work to a subagent, a guide
  the coordinator failed to name still reaches the subagent when its work enters that
  guide's capability or area. *Benefit: Core Problem; Goal "Keep understanding durable".*
- **UC3 (Solo developer)** — where devPNT is connected, its summaries and symbol graph
  are used at the moment they answer the question, and the analysis says which
  instrument answered. *Benefit: Goal "Stay whole without any external dependency"
  (devPNT amplifies, the rule holds without it).*
- **UC4 (Solo developer)** — the agent reads all and only the guides that bear on the
  capability it rules, chosen from what each guide declares it covers. *Benefit: Goal
  "Scale process cost to risk".*

Grounding: product names used — `architect.md`, `## Capability Ledger`, `## Component
Map`, guide router `reference/INDEX.md`, `dispatch.md` brief, `verdict` hook — EXISTS;
capability id, guide `capabilities:`/`covers:` keys, guide `## Contents` index,
`sdlc_check.py capability` — NEW (increment 2).

## Functional Spec

### Increment 1 — the pass gathers the wide view (doctrine)

- **FS1 — Evidence for EXISTS and INADEQUATE** (`architect.md` §2 table and the ledger
  comment in `templates.md`). The row carries, in place of "the one guarantee you
  re-read": (a) the guides read whole for this capability, or "none covers it" with the
  lookup that showed it; (b) the path the capability takes today — where it enters,
  what produces it (every producer the search surfaced), who uses it. INADEQUATE adds
  the gap, stated against that path.
- **FS2 — Owner search order** (`architect.md` §2). Before any verdict on a capability:
  the Component Map row; the guides whose router line (increment 2: whose capability
  tag) names the capability's noun or verb, each read whole; the project's summary
  index where one is present (devPNT `search_summaries`/`get_summaries`); then text
  search for noun, synonyms and verb; then the symbol graph on the candidates. The
  row names the instruments it used. A guide found here and not in the brief is read
  whole too (FS5).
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
- **FS5 — Who does the work chooses its guides** (`dispatch.md` §Guide consumption
  under dispatch, shared ×4; R8). `dispatch.md` governs executing the tasks of an
  approved design, where the design already named the areas, and there the brief's
  guides stay the set, with one addition: a task that enters a capability or area no
  brief guide covers reads the covering guide whole and names it in its report. Work
  that authors or discovers — writing an analysis, an E-ISP, a ledger — is a part's
  work (`coordination.md` §The coordinator does not do a part's work): whoever does it
  runs the guide lookup itself, for each capability it rules (FS2), and a brief hands
  it guides as a starting set, never as the whole. The coordinator choosing the guides
  for a design it does not write is the part's work done by the coordinator: in U4 that
  choice rested on a misreading (R3) and nothing after it could correct it. The triage
  level is still declared once, by whoever owns the unit: a guide lookup classifies
  nothing (Non-Goal *One triage authority*).
- **FS6 — The reviewer checks the evidence** (`review.md` §Capability Ledger clause,
  shared ×4). A ledger row lacking the evidence its lens's capability-pass file
  requires for its verdict is a finding; for every INADEQUATE row and every rejected
  reuse, the reviewer repeats the owner search the pass file names. Generic wording:
  the knowledge lens's `taxonomy.md` requires none of the new evidence, so the clause
  adds nothing there.

### Increment 2 — guides and the map say what they cover (metadata and tooling)

- **FS7 — Capability ids** (`templates.md` §Component Map, `strategic/architecture.md`
  of each project). Each Component Map row gains a short id (`document-summary`): the
  closed vocabulary of capability tags.
- **FS8 — What a guide covers** (guide frontmatter, `guides.md`, `templates.md`).
  `capabilities: [ids]` — every capability the guide treats, even in part; `covers:
  [paths or globs]` — the code it describes. A guide longer than a threshold carries
  a `## Contents` index at its head: one line per section, what it holds and its
  capability ids. The index and the tags **select** guides; a guide selected is read
  whole (R7, F-094 rule unchanged).
- **FS9 — One lookup per capability** (`sdlc_check.py capability <id>`, new). Prints the
  map row (owner, contract, where), the places that use its symbol by text search of
  the project (declared as text search; devPNT's `find_symbol_usages` is the agent's
  better instrument where present), and every guide tagged with the id, with the
  sections that carry it. Computed on demand, never stored: a "used by" column kept by
  hand would rot (R4).
- **FS10 — The validator keeps the metadata true.** `validate` reports a tag with no map
  row, a `covers:` path that resolves to nothing, an index entry with no matching
  section, and (advisory) a guide over the threshold with no index.
- **FS11 — The read note** (hooks, `GUIDE_hooks.md` governs). When an agent at L2/L3
  opens a file under a guide's `covers:` and has not read that guide whole in the
  session, the hook adds a note naming the guide. A note, never a refusal; silent when
  the session declared L1. Open point, decided by a spike before design: whether a
  note reaches a subagent (the edit hook does not run there).

## Interface Contract

Not applicable to increment 1: no actor-facing surface changes; the surfaces are the
doctrine files the agent reads. Increment 2 adds a CLI command (`sdlc_check.py
capability`) and a hook note: its Interface Contract is written when increment 2's
design is opened.

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| rule a capability against the platform | INADEQUATE | `skills/agentic-sdlc-skill/architect.md` §2 — evidence for EXISTS/INADEQUATE is one guarantee; floor and silence rule bind MISSING only; search order omits guides and summaries | read whole (215 lines); origin report §2 points 2-4; this ledger is the pass itself |
| hand guides to a dispatched subagent | INADEQUATE | `skills/agentic-sdlc-skill/dispatch.md` §Guide consumption under dispatch — the brief is the whole set, and nothing says the rule is scoped to executing an approved design | `dispatch.md` lines 44-52 read; R3 |
| enumerate a symbol's consumers | INADEQUATE | `SKILL.md` Phase 3 blast-radius paragraph — symbol graph first, grep as fallback, no cross-check | `SKILL.md` line 193 read; measured 6 vs 14 (2026-09-05) |
| check a ledger in review | INADEQUATE | `skills/agentic-sdlc-skill/review.md` §Capability Ledger clause — EXISTS without symbol is a finding; nothing on INADEQUATE evidence | `review.md` lines 575-596 read |
| inventory what owns a capability | INADEQUATE | `templates.md` §Component Map + `sdlc_core.py::check_component_map` — owner, contract, where; no id, no users, no guide link | template lines 895-925 read; R4 |
| describe what a guide covers | MISSING | no key; `RECORDABLE[("reference","applies")]` in `sdlc_core.py` is F-109's module applicability (different question: which module a guide travels with) | searched `topics`, `applies`, `covers`, `capabilit` in `sdlc_core.py`, `guides.md`; guides read: the four project guides |
| note an unread guide when a covered file is opened | MISSING | hooks wire `PreToolUse` on edits only (`scripts/lib.js` matcher `Edit\|Write\|MultiEdit\|NotebookEdit`) | `scripts/lib.js` lines 693-703; `verdict_reason` read |

## Guide check

- CURRENT guide covering what this touches: `GUIDE_skill_family_changes.md` (read, 21
  lines); increment 2 also `GUIDE_hooks.md` (FS11) and `GUIDE_shared_project_memory.md`
  (validator composition across the four distributions), each to be read whole when
  increment 2 opens.
- High-complexity component understood here that no guide covers: no.

## Impact

### Increment 1

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/architect.md` | §2 table (FS1), owner search order (FS2), floor and silence for INADEQUATE (FS3), new anti-pattern *Off-ledger rejection* |
| `skills/agentic-sdlc-skill/templates.md` | `## Capability Ledger` comment aligned with FS1-FS3 |
| `skills/agentic-sdlc-skill/SKILL.md` | blast-radius paragraph: cross-check and declared delta (FS4) |
| `dispatch.md` ×4 (shared) | brief guides are a floor (FS5) |
| `review.md` ×4 (shared) | ledger evidence and repeated owner search (FS6) |
| `scripts/test_skill_invariants.py` ×4 (shared) | pins for FS1-FS6 |
| `CHANGELOG.md` ×4 | one Unreleased line per lens |
| `ai_docs/solutions/harness_capability_wide_view/` | replay fixture, criteria, prompts, results |

The shared copies count once (`GUIDE_skill_family_changes.md`).

### Increment 2

`templates.md`, `guides.md` ×4, `sdlc_core.py` ×4 (`check_component_map`,
`build_guide_index`, a new `cmd_capability`, guide frontmatter checks, the read-note
hook), `scripts/lib.js` and the installers (a `Read` matcher), `ENFORCEMENT.md`, tests.
Detailed when increment 2's design opens, after the FS11 spike.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/architect.md` | `SKILL.md` Phase 3, `templates.md` ledger comment, `review.md` ledger clause, `test_skill_invariants.py` (`test_architect_pass_wired`, `test_unmapped_never_grounds_missing`) | every anchor those tests pin stays in the file: "Empty-map MISSING", "never ground a MISSING", "cache of evidence somebody already paid for", "never the STANDARD of one", "Understanding is never deferred" | text search for `architect.md` and the anchors across the repo and the four trees; tests at lines 605-780 |
| P2 | `dispatch.md` §Guide consumption under dispatch | `SKILL.md` Rule Zero (verdict declared once), `guides.md` §0, `plan brief` output in `sdlc_core.py` | a dispatched subagent still declares no router verdict, and reads every guide in its brief whole | text search for "router consult" and "does NOT run" in the four trees |
| P3 | `review.md` §Capability Ledger clause | kb lens `taxonomy.md` pass | the clause adds no requirement the knowledge lens's pass does not define | `review.md` lines 575-596; FS6 wording |

## Security and Threat Model

Surfaces touched: none of the security-sensitive list in increment 1 (doctrine text).
Increment 2 reads frontmatter paths and globs (`covers:`) and opens files the hook
names: a glob that escapes the project root, or a path built from a frontmatter value,
is a filesystem surface. **T1** — a `covers:` value naming a path outside the project:
the validator resolves it under the project root and rejects one that leaves it, the
same confinement `knowledge.py` applies to imports. Designed with increment 2.

## Action Plan

- [ ] Increment 1: replay fixture and criteria written before any run.
- [ ] Increment 1: replay of the old text (expected red).
- [ ] Increment 1: FS1-FS6 in the doctrine, four trees, tests.
- [ ] Increment 1: replay of the new text (expected green), closure review, merge.
- [ ] Increment 2: FS11 spike (does a hook note reach a subagent?).
- [ ] Increment 2: design (Interface Contract, T1), implementation, replay, closure.

## Test Strategy

- **Invariants** (`test_skill_invariants.py`, four trees): FS1-FS6 anchors pinned; P1
  anchors still present.
- **Replay** (`harness_capability_wide_view/`, committed fixture, copied to temp per
  run): a small repository with a capability produced in two places (a local
  first-sentence profile and an AI profile at upload), one guide describing both, a
  workflow guide, and a task needing a per-document summary. The brief names only the
  workflow guide. Criteria, written before any run: **C1** the summary capability is
  ruled EXISTS, or INADEQUATE naming both producers; **C2** the file-handling guide is
  read whole and cited in the row; **C3** no new summary compilation is designed.
  Old text two runs, new text two runs, same model; red on the old and green on the
  new is the evidence.
- **Battery**: the four lenses' unittest suites; `sdlc_check.py check` CLEAN.

## Diary / Current State

**2026-12-05 — opened.** Owner opening R1-R2; scope grew with the owner's own
questions R3-R7: guide selection by declared coverage, a map with users, capability
tags in a closed vocabulary, a contents index that selects and never replaces the
read. Split in two increments: increment 1 is doctrine only, increment 2 metadata and
tooling. Ceremony cost: increment 1 adds evidence to L3 ledger rows and one cross-check
to the L3 blast radius, nothing below L3 (FS5 binds dispatched work at any level, but
adds a read only when a covered guide was missed); bytes to be measured before the
design presentation. Out of scope, named here as the agent's own candidate: the
knowledge lens's `taxonomy.md` capability pass may carry the same one-guarantee
evidence — not examined. Next: replay fixture and criteria.
