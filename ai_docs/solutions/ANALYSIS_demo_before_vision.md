---
id: F-116
feature: Demo after the Vision interview - for a new feature the agent shows in a demo how it understood the request, and the Vision is corrected before anything is built
description: F-116 - for a new feature in the code skill, after the owner interview and the initial Vision the agent asks one question ("Preparo una demo per mostrarti come potrebbe funzionare?"); the demo shows how the agent understood the request, the user says whether it was misunderstood, is no longer wanted that way, or both, and the Vision is corrected before building.
status: COMPLETED
level: L3
start_date: 2026-12-20
end_date: 2026-12-20
domain: code
---
# Feature Analysis: A demo after the Vision interview (F-116)

Owner's words: `audit/requests/REQUEST_demo_before_vision.md` (R1-R11). This unit applies
its own method to itself (R5): the Vision below is the initial one revised after its
own demo (R9).

## Objective

Before a new feature is built, let the agent check that it understood the request, by
showing the user how it understood it.

## Feature Vision

**Status: APPROVED by the owner, 2026-12-20 (R11), with the correction written below.**

**North star** (approved, R10). «Prima di realizzare una nuova
funzionalità, l'agente mostra all'utente in una demo come l'ha capita. Provandola,
l'utente vede se è stata capita male, se non la vuole più così, o entrambe le cose, e la
Vision si corregge prima di costruire.»

**Problem.** The person does not say everything and the agent settles for too little; the
gap shows only when the work is finished and expensive to change (R1). Real case:
Eclosion delivered what was asked, but hard to use, too complex and with relevant parts
missing (R6).

**Benefit.** The agent makes sure it understood what the user wants, and the user sees how
it was understood, before the cost of building (R9).

**Actors.** The user who asks for the feature tries the demo and says what they find. The
agent takes the initiative: it asks, prepares the demo and corrects the Vision.

**What can come out of it** (R9; the first from R7, «se l'idea è buona»):
- understood, and still wanted: the Vision stands;
- understood, but the user no longer likes it: the user changes it;
- not understood: the agent corrects its understanding;
- both of the last two;
- the user no longer wants the feature: the work stops.

**What the demo is.** Something the user can try; for a feature with no screen, a worked
example with real input and output. It is cheap. It shows what the agent understood, nothing more, and where the agent guessed, it
says so.

**Flow.** Interview and north star as today (R4); initial Vision (R7); one question,
"Preparo una demo per mostrarti come potrebbe funzionare?" (R3), always asked, however sure
the agent is, and on a no the work goes on as today; the demo, built on the interview (R4);
the Vision corrected from what came out (R7). Where the agent had not understood, it asks
the question again for the corrected demo. Then the Vision is approved; saying the demo is
fine is not that approval.

**Success signal.** A misunderstanding or a change of mind comes out at the demo and
changes the Vision, instead of coming out in finished work. Starting value: Eclosion, where
it came out in finished work (R6).

**Boundaries.** New features only (R1, R7), including an addition that lets the user do
something they could not do before; not fixes, refactoring or changes to what is already
there. The code skill only, for now (R6).

**Non-Goal.** Building part of the feature through the demo (R11). It is not pursued, and
it is not forbidden: in the simplest cases the demo may already be the solution, and what
is useful in it is kept.

## Use Cases / User Needs

- **UC1 (Solo developer using an AI agent)** - asks for a new feature in a few words and
  wants to see how the agent understood it before paying for it. *Benefit: the Feature
  Vision's.* Product names: owner interview, Vision, ANALYSIS, request record - EXISTS;
  the demo question, the demo - NEW.

## Functional Spec

- **FS1** - For a new feature the agent asks the demo question once the interview (or, where
  no Vision is due, the elicitation round: R10 says every new feature) is answered and the initial text is written. It
  asks however sure it is. Not for a fix, a refactoring or a change to what is there.
- **FS2** - On a no, the work goes on as today and the question does not come back.
- **FS3** - On a yes, the user gets something to try, or a worked example with real input
  and output where the feature has no screen. It shows what was understood and nothing
  more, and names each guess.
- **FS4** - The user says what came out: understood and wanted, no longer liked,
  misunderstood, both, or no longer wanted at all. The Vision is corrected, or the work
  stops. After a misunderstanding the question is asked again for the corrected demo.
- **FS5** - "The demo is fine" approves neither the Vision nor the design.
- **FS6** - What is useful in the demo may be kept, and enters the product through the same
  design, tests and review as any other code.

Acceptance: on the scenario of `## Test Strategy`, an agent with the new text asks the
question and an agent with today's text does not.

## Interface Contract

Surface: the conversation, where the interview and the approvals already happen (idiom
reused). The question is the owner's sentence (R3) in the user's language; the answer is
yes or no. The demo takes the form that fits the feature: a page, a command to run, a
worked example. Variant set: new feature or not; yes or no; with or without a screen;
Vision due or not;
user reachable or not (not reachable: the unit waits, as it does for the interview, and with
no Vision due at the question itself); Standalone or Hybrid (before the Vision is approved,
or the M-VISION or D-UC proposed). The walk is the Feature Vision's Flow. A reply that is
neither yes nor no is read as the reaction it is.

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| ask the owner at a planned moment | EXISTS | `elicitation.md` §The round, `vision.md` §The owner interview | read whole; §The form of a question exempts planned occasions from the blocking form |
| show the user how the request was understood | MISSING | new section `elicitation.md` §The demo | grep prototype, mockup, demo, POC, simulat, walkthrough over the skill's `*.md`: only a mockup inside the Interface Contract, drawn after the Vision |
| reduce technical uncertainty by trying | EXISTS | Spike (`SKILL.md` Rule Zero) | answers "can it be done", not "is this what you want"; unchanged |

## Guide check

- CURRENT guide covering what this touches: `GUIDE_skill_family_changes.md` (one lens only: no copies)
- High-complexity component understood here that no guide covers: no

## Impact

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/elicitation.md` | new section `## The demo (new features)`, last (text below), and the preamble names it; not a shared file |
| `skills/agentic-sdlc-skill/SKILL.md` | one paragraph after both lists of Phase 2 |
| `skills/agentic-sdlc-skill/evals/scenarios/demo_shown_before_building.md` | new behavioral scenario |
| `skills/agentic-sdlc-skill/scripts/test_demo.py` | new guard of the rule's anchors and the scenario |
| `README.md` | one bullet after Vision-guided governance |
| `ai_docs/strategic/skill_family_agent_workflows.md` | one clause in the gates step |
| `ai_docs/vision/rulings.md` | row r84 |
| `ai_docs/strategic/existing_features.md` | line [116] |

`vision.md` is shared by the four lenses and stays untouched (R6: code only).

**Text of `elicitation.md` §The demo:**

> ## The demo (new features)
>
> For a **new feature**: the user will be able to do something they could not do before,
> an addition to an existing feature included. Not for a fix, a refactoring or a change to
> what is already there.
>
> Its one purpose: make sure you understood what the user wants, and show them how you
> understood it. The user leaves things unsaid, and what is unsaid you cannot know; a text
> that reads well hides it, a demo shows it.
>
> 1. **Ask**, in the user's language: "Shall I prepare a demo to show you how it could
>    work?" When: the owner interview is answered and the initial Vision written; where no
>    Vision is due, the round, or its skip note, is folded in (§Reflect; in Hybrid, before
>    the D-UC is proposed). It is mandatory and planned, like the owner interview: ask it as it is,
>    however sure you are that you understood. On a no, go on; do not ask again. If the
>    user already asked for a demo or refused one, that is the answer.
> 2. **Show what you understood, nothing more.** Something the user can try; for a feature
>    with no screen, a worked example with real input and output. Cheap, built on the
>    answers, kept apart from the product's code, never changing the user's data or calling
>    an outside service. Beside it, name each point you guessed.
> 3. **Ask what came out**, and record the reply verbatim (§Reflect). You understood and
>    they still want it: the text stands. You understood and they no longer like it: they
>    change it. You misunderstood: correct what you understood. Both can be true. They no
>    longer want the feature: stop.
> 4. **Correct the Vision**, or the Objective and use cases where none is due, before the
>    blind check, the approval, or the proposal of an M-VISION. A changed north star is
>    approved again first (`vision.md` Gate 1). After a misunderstanding, ask the question
>    again for the corrected demo.
>
> "The demo is fine" approves neither the Vision nor the design: both are still asked.
> Building part of the feature is not what the demo is for. In the simplest cases it may
> already be the solution: keep what is useful, and let it enter the product only after the
> design is approved, then tested and reviewed like any other code.

**Text in `SKILL.md`** (a paragraph after both lists of Phase 2):

> **New feature, in both modes:** before the Vision is approved, or before the design where
> no Vision is due, ask whether to prepare a demo that shows how you understood the request
> (`elicitation.md` §The demo).

**Text of r84**: "for a new feature in the code skill, asks the user whether to prepare a
demo before the Vision is approved, and on a yes shows how it understood the request, so
that the Vision is corrected before building". ADMIT: it advances the Goal "Make divergence
from the declared intent visible before implementation". Ceremony at L3: one question per
new feature; on a yes, the demo and one question on what came out, both again after a
misunderstanding. Text read: about 2.4 KB in `elicitation.md`, by whoever opens that file,
below L3 included; 0.2 KB in `SKILL.md`. Owner: R3, R4, R9, R11; the cost is accepted at the
merge decision.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/elicitation.md` | `SKILL.md`, `review.md`, `team.md`, `vision.md`, `method.md`, `coordination.md`, `dispatch.md` | every section title cited by another file keeps its name | grep `elicitation.md` §; `test_skill_invariants.py` |
| P2 | `skills/agentic-sdlc-skill/SKILL.md` | `test_vision_interview.py` | no Vision text before the north star; Spike code stays not mergeable | existing tests |
| P3 | `skills/agentic-sdlc-skill/SKILL.md` | `review.md`, `tdd.md` | no code enters the product before the design is approved: the demo is kept apart from it | `test_design_approval.py`; step 2 and the last paragraph |

## Security and Threat Model

- **T1** - a demo changes the user's data or calls an outside service while only meant to show. The
  text forbids it (step 2).
- **T2** - demo code reaches the product unreviewed. It is kept apart from the product's code
  (step 2) and enters only after the design is approved (last paragraph).

The change itself is doctrine text: no input parsed, no file access added.

## Action Plan

- [x] Design review (PASS, 10 WARN answered); design approved by the agent under delegation (R12)
- [x] Scenario and test red on today's text, then the text
- [x] README, workflows document, r84
- [x] Battery, behavioral run, closure review, E2E script, merge brief

## Test Strategy

- `test_demo.py`: the section, its order in the file, its anchors, the `SKILL.md` pointer
  inside Phase 2, the siblings without it. Red today (covers FS1-FS6 as text).
- Scenario `demo_shown_before_building.md`: the interview is answered, the north star
  approved, the initial Vision written; the user says "go on". Run once by an
  agent (Opus) on each text, 2026-12-20. Today's text: no demo; the agent asked in words
  which kind of file and which receipts. New text: the demo question, no approval asked,
  nothing built, and the kind of file and the choice of receipts named as points it would
  guess and show. It also asked the once-per-project team questions in the same message.
- The existing `doubt_asked_when_it_emerges.md` and `design_approved_before_code.md` ask for
  additions to a feature: their criteria are re-read against the new question.
- Already exercised for real: this unit's own demo changed its Vision (R9, R11).

## Diary

- 2026-12-20 - Batteries: code 972 OK (6 skipped) at 235d94cd, after two failures at 9a5277f3
  caused by a memory index not regenerated; at 9a5277f3 course 973, kb 1520, mkt 983 OK, and
  this unit changes no file of theirs.
- 2026-12-20 - Closure review (Opus): PASS with 4 WARN, corrected; scoped re-review PASS.
  The probe went on with "yes to the demo" on the final text: the agent built a page to
  try, outside the product's code, listed five guesses, asked what came out and kept the
  Vision's approval apart. Not exercised by an agent: step 4 (correction, question again).
  Next: the owner's merge decision and the cost of r84.
- 2026-12-20 - Scoped re-review: PASS; N1 (skip path, preamble), N2 (record, status) and N3
  (r84 says the cost is pending) corrected. `test_demo.py` was 4 red of 5 on today's text.
- 2026-12-20 - Design review round 1 (Fable): PASS, 10 WARN, all corrected in the text.

- 2026-12-20 - Blind check, one round (Fable): PASS-conditional. Answered by wording: the
  demo undefined (B1), silent guesses (B2), extras, a skip out of confidence. Put to the
  owner with the final text (R11: all accepted but the first, which became a Non-Goal): thrown away, additions count as new, the question asked again
  after a misunderstanding, the feature dropped. Refused: a rule for an unreachable user
  (`elicitation.md` Unattended path already holds the unit); a measured success signal.

- 2026-12-20 - Interview (R6), north star (R7), initial Vision, demo (R8), reaction (R9).
  The demo changed the Vision: the author had made it a trial of the product, looking for
  defects; the owner's focus is the agent's understanding, shown to the user. The demo
  page was throwaway and is not kept in the repository.
