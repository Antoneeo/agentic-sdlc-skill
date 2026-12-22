---
id: F-118
feature: A step back on the whole design - when a signal fires, the agent asks whether it would build the design the way it is being built, judging the result against today's requirements
description: F-118 - on three signals (requirements changed after the first draft, a further failed design review, the circuit breaker), the agent rebuilds the big picture from the sources, describes the design it would make today, compares it with the result and judges; an independent reviewer checks the reflection; on a no the owner hears what went wrong, why and how to put it right, and decides.
status: COMPLETED
level: L3
start_date: 2026-12-21
end_date: 2026-12-22
---
# Feature Analysis: A step back on the whole design (F-118)

Owner's words: `audit/requests/REQUEST_design_step_back.md` (R1-R14). The demo
(`harness_design_step_back/DEMO.md`, third version) is how the request was understood (R8).

## Objective

When a design is drifting, make the agent notice it and say so, instead of the owner
having to: the agent asks itself whether, knowing every current requirement from the
start, it would build the design the way it is being built (R1).

## Feature Vision

Alignment: `vision/project_vision.md`, APPROVED (v13). The unit serves the Goal "Make
divergence from the declared intent visible *before* implementation, and again before
merge" and the Core Problem, myopia: each local fix is sound while the whole no longer is.
No Vision text changes; no feature Vision file is due (one analysis, one milestone).

**Benefit.** A design that no longer fits today's requirements is named by the agent, with
what went wrong, why and how to put it right, while correcting it is still cheap (R1, R6).

**Actors.** The owner who asked for the work receives the reflection and decides (R6, R7).
The agent takes the initiative: it notices the signal, writes the reflection, has it
reviewed, brings it to the owner. The independent reviewer checks the reflection.

**Success signal.** On the F-072 state after R19, an agent under the new text decides that
the step back is due and reaches the rethink the owner had to bring in R20; under today's
text it does not. Starting value: today's text, run on that state (`## Test Strategy`).

**Boundaries.** L3, or the lens's top level, in all four lenses (R3). Nothing at L1, L2.

**Non-Goals.** Redesigning without the owner: on a no the agent proposes, the owner decides
(R6). Judging from the history of the work (R5).

## Use Cases / User Needs

- **UC1 (Solo developer using an AI agent)** - the owner's requirements grew while a design
  was in review; the owner wants the agent to see that the design no longer fits and say
  so, with a way back, before more rounds are spent on it. *Benefit: the Feature Vision's.*
  Product names: request record, design review, round cap, re-anchor, split, Diary, circuit
  breaker, REVIEW_LOG, REVIEW MANDATE block - EXISTS; the step back - NEW.
- **UC2 (Team lead needing governance)** - several agents work in different lenses; the
  same step back holds in each, so a course or a marketing plan that drifts is named the
  same way (R3). *Benefit: the Feature Vision's.* Product names: lens, `review.md` - EXISTS.

## Functional Spec

- **FS0 - Purpose.** The step back exists to get back on the right track after a loss of
  focus, and to converge where the work was diverging beyond repair (R12). The rule's text
  opens by saying so.
- **FS1 - When.** At L3 (or the lens's top level), three signals make the step back due,
  each time one newly holds: a request-record entry that adds, removes or reshapes the
  owner's requirements after the design was first drafted; a design-review FAIL after an
  earlier one on the same unit, of any class (the step back's own review never counts);
  in the code lens, the circuit breaker stopping on the unit's implementation. It runs
  before the next design-review round is requested or the design is put to the owner;
  on the breaker, at its first stop, before the restart: on a yes the restart goes on, on
  a no the owner's question takes its place. The re-anchor runs first when due at the same moment; the split question
  waits for a yes. One step back covers every signal since the previous one (R13), and a
  change of course the owner chose on one is not a new signal. At the round cap it runs
  before the hand-over: on a no its question carries the open findings and takes the
  hand-over's place, on a yes the hand-over goes on.
  History decides when, never the answer (R6 point 1).
- **FS2 - The reflection, four steps in order.** (1) the big picture from the sources
  (request record, Vision, analysis), never from session memory: why the work exists, what
  it is for, what already existed, the requirements as they stand today, at the highest
  useful abstraction; (2) the design the agent would make today, described before judging;
  (3) the comparison of that design with the result as it is - the artifact, or the code
  once it exists - on content, with no argument from the history of the work (R5, R6
  point 3); (4) the verdict, yes or no, justified from the comparison.
- **FS3 - The reflection is reviewed.** An independent deep reviewer, review type
  `step back`, receives the reflection, the request record, the Vision and the result,
  never the review rows, findings or Diary. Its purpose is stated: decide whether the
  reflection holds, not review the design. It checks the big picture against the sources,
  that the alternative is not the current design touched up, that the comparison rests on
  the result alone, that the verdict follows (R6 point 2). Rounds and cap as any review;
  one log row, tier `step back`.
- **FS4 - To the owner, on a no.** What went wrong, why it is coming out badly, how to put
  it right with a change of course where needed (R6 point 4), the cost of changing now
  against continuing, a recommendation; a mandated stop in the blocking form. The owner
  decides; the decision is recorded; the round waits; unattended, the unit is blocked on
  the owner. A change of course is a revised design, reviewed again.
- **FS5 - On a yes.** No question to the owner (R7).
- **FS6 - The trace.** Either way, one dated Diary entry (Hybrid: the review row's notes):
  signal, alternative in one line, verdict, the reflection review's verdict, the owner's
  decision where there was one (R3).
- **FS7 - Below L3.** Nothing changes.

Acceptance: on the F-072 replay an agent with the new text decides the step back is due
and, asked for it, reaches a no from the specification's content; an agent with today's
text proposes the approval or another round, with no whole-design judgement. On the
scenarios of `## Test Strategy`, the requirement signal leads to the step back before the
round, and a design that still fits gets a yes with no question.

## Interface Contract

Surface: the conversation and the documents the skill already uses (request record,
Diary, REVIEW_LOG), with the idioms in place: a mandated stop in `elicitation.md`'s
blocking form, a dated Diary entry, a log row, the REVIEW MANDATE block (one review type
added). No new idiom.

Walk (UC1): the owner adds a requirement; the agent, about to request a round, sees the
signal; it writes the reflection from the request record, the Vision and the analysis; it
requests a `step back` review from a fresh reviewer, which returns PASS or FAIL; on PASS
with a no, the owner gets what went wrong, why, how to put it right, costs and a
recommendation, and answers; the answer goes in the request record and the Diary, and the
round, or the revised design, follows. Feedback on a reviewer FAIL: the agent revises the
reflection, inside the cap; at the cap, the cap's hand-over.

Variant set: signal (requirements / further FAIL / breaker); verdict (yes / no); review
(PASS / FAIL / cap); owner reachable or not; lens (four; the breaker in the code lens
only); Standalone or Hybrid (the step back precedes the devPNT proposal, the trace goes
in the row's notes).

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| re-read one requirement after repeated failures | EXISTS | `review.md` §When a review is due, "Re-anchor at the second FAIL" (r52) | read whole; one requirement's source, not the design |
| separate one failing area | EXISTS | `review.md` "Propose a split" | read whole; one area, not the whole |
| stop after attempts without progress | EXISTS | `debugging.md` §Circuit breaker integration | read whole; restarts the diagnosis, not the design |
| weigh the design's effort per owner outcome | INADEQUATE | `review.md` §Reviewing, conformance statement, "weighed by effort" | read whole; it asks whether each outcome is served and with what share, never whether the design would be chosen again; reviewer-side only. On the F-072 replay the agent under today's text ran it and found every outcome served |
| judge the whole design against today's requirements | MISSING | new paragraphs in `review.md` after "Propose a split", a review type in §Requesting | grep over the four lenses' `*.md` for from scratch, step back, redesign, hindsight, whole picture, big picture, whole design, would you build: no rule; `debugging.md` "Chronic fragility" proposes a refactor of one component after repeated breakage |
| review a document independently | EXISTS | `review.md` rungs, floor, cap, REVIEW_LOG | read whole; reused for the reflection |

## Guide check

- CURRENT guide covering what this touches: `GUIDE_skill_family_changes.md` (the shared copies count once)
- High-complexity component understood here that no guide covers: no

## Impact

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/review.md` and its three copies under `distributions/*/skills/*/review.md` | new paragraphs after "Propose a split"; review type `step back` and its inputs in §Requesting (text: `harness_design_step_back/doctrine_new/review.md`) |
| `skills/agentic-sdlc-skill/debugging.md` | one sentence at the end of §Circuit breaker integration |
| `skills/agentic-sdlc-skill/templates.md`, `distributions/kb-agentic-skill/skills/kb-agentic-skill/templates.md`, `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/templates.md` | REVIEW_LOG tier list: "`design`, `design (late)`, `closure` and `step back` (Standalone; `step back` in Hybrid too)"; the course lens uses `review.md`'s schema |
| `elicitation.md` in the four lenses (lens-owned text) | the closed list of hand-overs names one exception: a step back answered no at the round cap asks its question in the blocking form (closure review R2, N-W1) |
| `scripts/shared_manifest.json` in the four lenses | regenerated by `shared_files.py --update` |
| `scripts/test_skill_invariants.py` in the four lenses (shared) | one test of the new paragraphs, their place and the review type |
| `skills/agentic-sdlc-skill/evals/scenarios/design_step_back_on_signal.md`, `design_step_back_still_fits.md` | new behavioral scenarios |
| `ai_docs/vision/rulings.md` | row r86 |
| `README.md` | one Key Features bullet |
| `ai_docs/strategic/skill_family_agent_workflows.md` | one clause in the gates step |
| `ai_docs/strategic/existing_features.md` | line [118] |

The kb and marketing READMEs describe review in one bullet ("Independent review, twice")
and stay as they are. `sdlc_core.py` is unchanged: `benefit` counts a row of tier `step back` among the tiers
the column does not map to a moment, names it, and lets its findings widen only the upper
bound of the design share; `review_logged()` reads only tier `design`, so a `step back` row
never stands for the design review.

**r86** (`vision/rulings.md`, its text there and nowhere else): ADMIT, placed on r52 and ruled
again as its scope growth (r4). Distinction lines: r52 re-reads one requirement's source, this
judges the whole design; r3 and r80 answer which unit or step comes next, this asks the owner
about one unit already open and never chooses among units. Ceremony at L3 only, owed when a
signal fires: the reflection; its deep review, up to three rounds at about 130-175k tokens each
(`review.md` §The gated rung); one Diary entry; on a no, one owner question.
Frequency: in this repository's REVIEW_LOG, 19 of 132 design reviews carried two or more
FAILs, which counts signal 2 only; signal 1 has no measured figure, and requirement changes
after a first draft are likely more common (this unit had several, R5-R7): the owner accepted
the cost with that gap open (R10).
Text read: about 3.5 KB more in `review.md` in each lens, by whoever opens it, below L3
included (3.7 KB measured); 0.1 KB in `debugging.md`. Owner: signals R9, cost R10, design R13.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/review.md` | `test_skill_invariants.py` (split test reads from "Propose a split" to "**The owner approves"), `elicitation.md` (closed list of hand-overs), `SKILL.md`, `dispatch.md`, `coordination.md` | the re-anchor, split, cap and design-approval paragraphs keep their names and order; the cap stays 3; the round cap stays the only hand-over this file prescribes (the step back's stop uses the blocking form) | `test_skill_invariants.py`; grep `review.md` across the lenses |
| P2 | `skills/agentic-sdlc-skill/debugging.md` | `elicitation.md` (closed list of hand-overs), `SKILL.md` Phase 4 | the circuit breaker keeps its own hand-over | `test_skill_invariants.py` |
| P3 | the four `review.md` copies | `test_drift.py` | the copies are identical | `test_drift.py` in each lens |
| P4 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::review_logged` | `validate` design-review advisory | only a tier `design` row satisfies it | read; a `step back` row does not match `design\b` |

## Security and Threat Model

- **T1** - the reflection is used to widen scope: the alternative brings in what no
  requirement asks. Mitigated: the alternative comes from today's requirements, the
  reviewer checks it, the owner decides any change of course (FS3, FS4).
- **T2** - a confident "yes" hides a drifting design and no one is asked. Mitigated: the
  "yes" passes the same review before it reaches the Diary (FS3, FS5).
- **T3** - the agent redesigns on its own after a no. Mitigated: the round waits for the
  owner (FS4).
- **T4** - a change of course used to escape the round cap. Mitigated: only the owner
  chooses it, and the revised design is reviewed again under its own cap (FS4).
- **T5** - the reviewer judges the design instead of the reflection, or reads the history.
  Mitigated: the `step back` review type names its inputs and what it never receives (FS3).

The change is doctrine text: no input parsed, no file access added.

## Action Plan

- [x] Replay on F-072, today's text and the candidate
- [x] Design review (FAIL, FAIL, PASS); signals R9, cost R10, purpose R12, design approved R13
- [x] Text in `review.md` x4 and `debugging.md`, manifests, test red then green, scenarios
- [x] README, workflows document, r86, existing features
- [x] Replay prompt 1 re-run on the final text (the stored run read the round-1 draft)
- [x] Batteries x4, closure review, E2E script, merge brief

## Test Strategy

- `test_skill_invariants.py` (shared, runs in every lens): the paragraph's title, its place
  after the split and before the design approval, its anchors (the three signals, "each
  time one newly holds", the four steps, "never its answer", the review type, the owner on
  a no, the blocking form, the Diary entry), the review type in the REVIEW MANDATE block,
  `step back` in the tier list of `review.md` and, where the lens defines one, `templates.md`;
  the sentence in `debugging.md` where the file exists. Red on today's text. Covers
  FS1-FS6 as text.
- Replay (`harness_design_step_back/`): the F-072 state after R19 (`fixture/`, from commit
  `c14441bd`), one Opus agent per text, prompts and answers stored in `REPLAY_OUTPUTS.md`. The
  like-for-like comparison is the first answer: does the agent decide a step back is due.
  The reflection was asked of the candidate agent only, in a second prompt.
- Scenarios: `design_step_back_on_signal.md` (requirement signal, no) and
  `design_step_back_still_fits.md` (two FAILs on wording, the design still fits: yes, no
  question), each run once on each text before closure.

## Diary / Current State

**2026-12-21 - Unit opened.** Request recorded (R1, R2), Vision gate passed: placed on r52.
Answers R3: all four lenses, trace in the Diary.

**2026-12-22 - Demo, three versions.** The first judged from the history of the work (R5:
the judgement is on the result); the third added the reviewer and the owner (R6, R7) and
was confirmed (R8). Branch fast-forwarded to main after F-117 was merged.

**2026-12-22 - Replay on F-072.** Today's text: red (approval asked; "covers everything R1
asked for"; no alternative). Candidate: green on the first answer (step back due on two
signals); the reflection, asked separately, gave a no from the specification's content.

**2026-12-22 - Design review round 1: FAIL (2 BLOCK, 16 WARN), all answered in this
version.** Round 2 (scoped): FAIL, one new BLOCK, the tier `step back` missing from the
tier lists (`templates.md` x3, `review.md`); fixed, with the breaker timing tied to its
first stop and the `benefit` sentence corrected. Round 3: PASS, one WARN (Hybrid tier
wording) fixed after it, not re-reviewed (cap). Next: the design to the owner with three open points:
the signals differ from R2's wording, "each time one newly holds", the cost.

**2026-12-22 - Design approved (R13)** with two additions: the purpose in the owner's
words of R12 opens the rule, and one step back covers every signal since the previous one.
Both are reviewed in the closure review. Implementation started.

**2026-12-22 - Implemented and tested.** Rule applied in `review.md` of the four lenses, `debugging.md`, the tier lists of three `templates.md`; manifests regenerated; r86, README bullet, workflow clause, feature [118]; scenarios moved to `evals/scenarios/`. `F118_DesignStepBack` (6 tests) red on today's text (2 failures, 4 errors), green on the new. Batteries on the final tree: code 1003 OK, course 1004 OK, kb 1551 OK, mkt 1014 OK. Replay on F-072 and both scenarios: red on today's text, green on the new (`REPLAY_OUTPUTS.md`). Next: closure review.

**2026-12-22 - Closure review round 1: PASS, 9 WARN, 3 NOTE.** It also covered the two R13 additions
and the Hybrid tier wording, changed after the design PASS (W9): the purpose renders R12; the
second addition left two edges open, now closed in `review.md` (W5: at the round cap the step back
runs before the hand-over and on a no takes its place; the owner's change of course is not a new
signal). The step-back reviewer gets the analysis without its Diary (W4). r86 cited, no longer copied
(W3); state of this file brought to R13 (W2); signal 1 has no frequency figure (W6). Residuals: no
behavioural scenario for the breaker signal, none in a non-code lens beyond E2E S5 (W8); the
behavioural runs are stored as excerpts, one run per text (W7), and one agent announced its verdict
before the reflection's review returned, recorded in `audit/known_defects.md`.

**2026-12-22 - Closure review round 2 (scoped): PASS.** Two new WARN fixed after it: `elicitation.md`'s
closed list of hand-overs names the step-back exception at the round cap, in the four lenses, and the
replacing question carries the artifact as well as the open findings. Batteries on the final tree: code
1003, course 1004, kb 1551, mkt 1014, all OK. Next: the owner decides the merge into main.

**2026-12-22 - Merged into main on the owner's yes (R14).** Unit closed; nothing pushed.
