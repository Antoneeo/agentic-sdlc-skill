---
id: F-116
feature: Demo after the Vision interview - whoever asks for a new feature tries it in a demo before it is built, and the Vision is revised from what they find
description: F-116 - for a new feature in the code skill, after the owner interview and the initial Vision the agent asks one question ("Preparo una demo per mostrarti come potrebbe funzionare?"); trying the demo shows whether the idea is good, needs correcting or was misunderstood, and the Vision is revised before anything is built. Initial Vision only; the demo of this unit comes next.
status: PLANNED
level: L3
start_date: 2026-12-20
domain: code
---
# Feature Analysis: A demo after the Vision interview (F-116)

Owner's words: `audit/requests/REQUEST_demo_before_vision.md` (R1-R7). This unit applies
its own method to itself (R5): the Vision below is the initial one, to be revised after
its demo.

## Objective

Let whoever asks for a new feature try it before it is built.

## Feature Vision

**Status: INITIAL, not approved.** The north star is the owner's text (R7).

**North star.** «Chi chiede una nuova funzionalità la prova in una demo prima che venga
realizzata, e si accorge se l'idea è buona o va corretta o non era stata ben compresa.» (R7)

**Problem.** The person does not say everything, the agent settles for too little, and
the gap shows only when the work is finished and expensive to change (R1). Real case:
Eclosion delivered what was asked, but hard to use, too complex and with relevant parts
missing (R6).

**Benefit.** The person finds out before the cost of building whether the idea is good,
needs correcting, or was misunderstood (R7).

**Actors.** The person who asks for the feature receives the benefit and tries the demo.
The agent takes the initiative: it asks, prepares the demo and revises the Vision
(derived from R1 and R3; read back to the owner, not corrected in R6).

**Flow.**
1. The owner interview and the north star, as today (R4).
2. The initial Vision (R7, «VISION iniziale»).
3. One question: "Preparo una demo per mostrarti come potrebbe funzionare?" (R3). On a no,
   the work goes on as today.
4. The demo, built on the interview's answers (R4). The person tries it.
5. The Vision is revised from what they found (R7), then checked and approved.

**Success signal.** A wrong, weak or misunderstood idea is found at the demo and changes
the Vision, instead of being found in finished work. Starting value: Eclosion, where the
defects were found in finished work (R6).

**Boundaries.** New features only (R1 «Magari solo quando si sta inventando una
funzionalità», R7 «una nuova funzionalità»). The code skill only, for now (R6).

**Open, for the demo to show** (author's proposals, not the owner's words):
- the demo is throwaway and never becomes the product's code;
- the demo follows one whole real case, so that missing parts are noticed;
- the agent states beside the demo what it assumed without being told;
- the final check and approval of the Vision happen once, after the demo.
