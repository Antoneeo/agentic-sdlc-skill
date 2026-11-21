---
description: Proposed v10 amendment of project_vision.md Non-Goal 1 - admit a known-defects register (one hand-kept file of facts about defects found and not fixed, no priority, status, id, count or assignment; the fixing change deletes the line; nothing tells an agent to pick work from it). Owner request R3/R4 of REQUEST_finding_scope.md, unit F-107; ruled apart, before any design.
status: DRAFT
---
# Proposal: Vision v10 — the known-defects register

**Status: draft, awaiting the blind round and the owner's decision.**

## Decision being proposed

The owner asked for «un registro dei difetti noti in modo da poter depositare un difetto
senza affrontarlo subito» (`audit/requests/REQUEST_finding_scope.md` R3), and agreed to
rule it as a Vision amendment first, apart from any design (R4; `REQUEST_known_defects.md`
R1). Non-Goal 1 forbids an issue tracker «in any form, under any name», and a list of
defects to be fixed later is the classic form of one. `## The admission test` requires an
amendment to be ruled **as its own proposal, before and apart from the capability that
needs it**, to **stand with that capability withdrawn**, and Non-Goals to change only by
the owner's decision at the Vision. This document is that proposal; F-107's design waits
on it.

## Why it stands on its own

1. **A defect seen and not written evaporates.** The Core Problem is myopia: what a
   session learned and did not write is gone for the next one. Today a defect found
   outside a change's scope is written in that change's own design document (F-106, r65),
   and an owner's report after merge in the review log (r39); a defect the owner notices
   with no unit open has nowhere to go. Neither place is read when the next change
   reaches the same code, so the same defect is rediscovered, re-reviewed and re-argued.
2. **It serves the Goal "keep understanding durable across sessions" and the team-lead
   Actor's "one source of truth"**: what is known to be wrong with the product is
   written once, in one place, and read when a change touches that place.
3. **The field case.** In chatPNT M168 three pre-existing risks first went to that
   project's own defect registry (its record R17); the review that later pulled one back
   into scope is what F-106 corrected. The registry was the valve that kept the change
   small; this repository has no equivalent.
4. **What Non-Goal 1 exists to keep out stays out**: the register answers "what is known
   to be wrong, where", never "what should be worked on next, in what order, or by
   whom". It has no priority, status, id, count, assignee or due date, and nothing we
   ship tells an agent to take work from it.

## The text

In `## Non-Goals`, first bullet ("Not a work-management system"), insert after the last
condition of the read-only state view ("**Nothing we ship or instruct tells an agent to
choose, prefer, avoid, skip or order units from it.**") and before "What separates this
from the tracker that stays out":

> **A second form is admitted, the known-defects register** (v10). One file, kept by the
> agent, where a defect found and not fixed is written so that it is not lost: a defect a
> change found outside its scope, or one the owner reports. It is admitted only while all
> of these hold:
> - **Each entry is a fact about the product, in one line**: what is wrong, where, the
>   evidence, and who found it and when (the unit, or the owner's report, and a date it
>   declares). Nothing else: no priority, severity rank, score, estimate, effort, age,
>   status, id, number, count, total, assignee, owner, due or target date, sprint or tag.
>   An entry is shown and kept verbatim; urgency, a name or an order written into its
>   text is that entry's defect, and the agent writing it leaves it out.
> - **Only defects.** A defect is behaviour the product shows that contradicts what the
>   product or its documents state, or that is faulty on its face (a wrong result, a
>   crash, data lost, a security hole), proved by the evidence in the entry. An improvement,
>   a wish, a missing feature, an idea, a question or a task is not a defect and is never
>   entered: those are work items.
> - **An entry exists or it does not.** There is no lifecycle: no open, in progress,
>   deferred, won't-fix or closed. The change that fixes the defect deletes its line, and
>   that change's own analysis says so; an entry proved wrong is deleted by the change
>   that proves it. Nothing is archived, counted or reported as closed.
> - **Its order is fixed**: by where, in lookup order of the path or area, and within one
>   place by the date found, oldest first. No other order, grouping, filter or view.
> - **It is read for the place, never for the work.** The agent reads the entries for the
>   places a change already in hand touches — so a defect there is known when that change
>   reaches it — and the owner reads it whenever they like. Nothing we ship or instruct
>   tells an agent to read it to choose, propose, prefer, order or start work: an agent
>   that lists entries as candidates, offers to fix one the change in hand does not
>   touch, or opens a unit from one unasked, answers "what next", which this rule
>   forbids. The owner may open a unit for an entry, in their own words.
> - **It is one file, written only as an entry is added or deleted.** No tool we ship
>   numbers, files or closes entries, derives anything from them, or shows them anywhere
>   else with counts, filters, statuses or controls.

In the same bullet, the "In:" / "Out:" sentence gains: In — "a register line saying a
cleanup job misses the files of deleted chats, with its evidence, found by unit F-12";
Out — "that line with `P1`, `@bob`, `due:`, a status, a count of open defects, a wish
filed as a defect, or a routine that reads the register at session start to suggest what
to fix".

The header line becomes "Status: APPROVED (by Antonio Pinto — v6 2026-07-27, v7
amendment 2026-07-31, v8 amendment 2026-08-01, v9 amendment 2026-10-17, **v10 amendment
<date>**)", and `## Provenance` gains:

> - **v10 — <date of approval>, APPROVED by Antonio Pinto.** Amends Non-Goal 1: admits
>   the known-defects register under six conditions. It advances the Goal "keep
>   understanding durable across sessions", the Core Problem (a defect seen and not
>   written is lost) and the team-lead Actor's "one source of truth". Owner request
>   2026-11-21 (`audit/requests/REQUEST_finding_scope.md` R3, R4), ruled apart from
>   F-107, which depends on it. Disposition: `solutions/PROPOSAL_vision_v10_known_defects.md`.

## Precedent ledger (`vision/rulings.md`), on approval

- **r66** — "keeps one hand-written file of facts about defects found and not fixed —
  what, where, evidence, who found it and when — with no priority, status, id, count or
  assignment; the fixing change deletes the line; read for the places a change in hand
  touches, never to choose work" — ADMIT; deciding line "Non-Goal 1, the known-defects
  register (v10)". Distinction lines: from **r9** (outputs a selection of documents by
  state, REJECT) — r9 selects work by state to answer what to do next; r66 holds facts
  about the product and is read only for the place a change already touches. From
  **r33** (nothing lists deferred claims) — r33 marks a spec claim where it lives;
  r66 is where a defect with no unit is kept at all. From **r39** (owner's post-merge
  report as a REVIEW_LOG kind) — r39 records the report of a merged change's defect; r66
  keeps the defect until a change fixes it.
- **r65** is unchanged in substance; F-107's design moves its residual destination.

## Disclosure (what the ruling turns on)

- **Non-Goal 1 territory**: the register is a collection of open problems. What decides
  that it does not cross: it answers no "what next / in what order / by whom" — no
  ordering field, no status, no count, no assignee; reads are bound to the place a change
  already touches; nothing we ship tells an agent to take work from it.
- **Non-Goal 3 (ceremony)**: no level gains a mandatory step. Writing an entry replaces
  the declared-residual line F-106 already writes (same cost, one place instead of each
  analysis); reading is the entries for the places a change touches, inside the
  orientation the change already does. The exact cost is stated in F-107's design for
  the owner's acceptance.
- **The user's guarantee**: nothing metered; the register is a local file.
- **No coupling**: it copies no other tool's format.
