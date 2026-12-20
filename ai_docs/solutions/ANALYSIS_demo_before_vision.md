---
id: F-116
feature: Demo after the Vision interview - for a new feature the agent shows in a demo how it understood the request, and the Vision is corrected before anything is built
description: F-116 - for a new feature in the code skill, after the owner interview and the initial Vision the agent asks one question ("Preparo una demo per mostrarti come potrebbe funzionare?"); the demo shows how the agent understood the request, the user says whether it was misunderstood, is no longer wanted that way, or both, and the Vision is corrected before building.
status: PLANNED
level: L3
start_date: 2026-12-20
domain: code
---
# Feature Analysis: A demo after the Vision interview (F-116)

Owner's words: `audit/requests/REQUEST_demo_before_vision.md` (R1-R9). This unit applies
its own method to itself (R5): the Vision below is the initial one revised after its
own demo (R9).

## Objective

Before a new feature is built, let the agent check that it understood the request, by
showing the user how it understood it.

## Feature Vision

**Status: REVISED after the demo; north star approved (R10); blind check, then the owner's final approval.**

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
- both of the last two.

**Flow.** Interview and north star as today (R4); initial Vision (R7); one question,
"Preparo una demo per mostrarti come potrebbe funzionare?" (R3), and on a no the work goes
on as today; the demo, built on the interview (R4); the Vision corrected from what came out
(R7), then approved.

**Success signal.** A misunderstanding or a change of mind comes out at the demo and
changes the Vision, instead of coming out in finished work. Starting value: Eclosion, where
it came out in finished work (R6).

**Boundaries.** New features only (R1, R7). The code skill only, for now (R6).

## Diary

- 2026-12-20 - Interview (R6), north star (R7), initial Vision, demo (R8), reaction (R9).
  The demo changed the Vision: the author had made it a trial of the product, looking for
  defects; the owner's focus is the agent's understanding, shown to the user. The demo
  page was throwaway and is not kept in the repository.
