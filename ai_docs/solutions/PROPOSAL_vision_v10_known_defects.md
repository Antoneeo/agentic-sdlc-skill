---
description: Proposed v10 amendment of project_vision.md Non-Goal 1 - admit a known-defects register (one hand-kept file of facts about defects found and not fixed, no priority, status, id, count or assignment; the fixing change deletes the line; nothing tells an agent to pick work from it). Owner request R3/R4 of REQUEST_finding_scope.md, unit F-107; ruled apart, before any design; three blind rounds; approved and applied 2026-11-21 (REQUEST_known_defects.md R5).
status: CURRENT
---
# Proposal: Vision v10 — the known-defects register

**Status: approved and applied, 2026-11-21** (`audit/requests/REQUEST_known_defects.md` R5, «Approvo»). The text below is now in `vision/project_vision.md`; r66 and the r65 note are in `vision/rulings.md`; round 13 and its fixtures are in `audit/reviews/BLIND_VISION_REVIEW_2026-07-27.md`. Blind round 1 (fresh context, a different model from the author, the full candidate Vision and ledger only): PASS-conditional, four BLOCK (planned feature as defect, place inflation, security evidence in the file and r65, deletion at L1) and seven WARN, all reworded. Confirming round 2, same reviewer resumed: PASS-conditional, one BLOCK (the reading ban forbade the register's own writes) and four WARN, reworded; no attack got a reject-side item admitted. The standing fixtures stay rejected. At the owner's request (REQUEST_known_defects.md R4) the last condition gained an advisory path check; round 3, same reviewer: PASS-conditional, one BLOCK (a missing path read as licence to delete an entry) and three WARN (advisory never a failure, naming by path only, entries with no path), reworded after the round cap and not re-reviewed.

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

> **One kept form is admitted too, the known-defects register** (v10). One file per
> project, kept by the agent, where a defect found and not fixed is written so that it is
> not lost: a defect a change found outside its scope, or one the owner reports. It is not
> a collection of documents' state; it holds facts about the product. It is admitted only
> while all of these hold:
> - **Each entry is a fact about the product, in one line**: what is wrong, stated as the
>   behaviour observed; where; the evidence; and which unit found it, or that the owner
>   reported it, with the date it declares. Nothing else: no priority, severity rank,
>   score, estimate, effort, age, status, id, number, count, total, assignee, owner, due
>   or target date, sprint or tag. A statement of consequence, reach or importance
>   ("exploitable remotely", "affects every user", "urgent") is urgency and is left out;
>   so is a name or an order. An entry is kept verbatim; such text in it is that entry's
>   defect. For a security defect the entry names the place and the kind only, and points
>   to where the finding is recorded; the evidence stays out of the file. An owner's
>   report is its own evidence.
> - **Only defects.** A defect is behaviour or content of what the project delivers that
>   contradicts what its documents state it does today, or that is faulty on its face (a
>   wrong result, a crash, data lost, a security hole). What a Vision, roadmap, plan,
>   design or use case says it will or should do is intent, never the measure of a
>   defect. An improvement, a wish, a missing feature, an idea, a question, a task or a
>   to-do is not a defect and is never entered: those are work items. A kind of defect a
>   lens already keeps in its own place stays there and is not entered: a marked
>   specification claim, a declaration a knowledge base records as diverging. A unit's
>   declared residual and an owner's report are entered; the entry points to where each
>   is recorded.
> - **An entry exists or it does not.** There is no lifecycle: no open, in progress,
>   deferred, won't-fix or closed. The change that fixes the defect deletes its line and
>   says so — in its analysis where it has one, otherwise in its reply. An entry proved
>   wrong is deleted by the change that proves it; the owner's documented decision that
>   the behaviour is intended, with the documents changed to say so, is such a proof. An
>   entry may be corrected so it stays true (a moved path, a partial fix), by restating
>   what is still wrong and where, never by adding what was done or is being done. Nothing is
>   archived, counted or reported as closed.
> - **Its order is fixed**: by where, in lookup order of the path, and within one path in
>   the order entered; that order carries no meaning, and nothing reads it as one. No
>   other order, grouping, heading, filter or view. Where no path is known, the entry
>   gives the place as reported and comes after the paths, and the check below does not
>   report it.
> - **It is read for the place, never for the work.** The entries read are those whose
>   path is a file a change in hand modifies or reaches, or holds data or input that
>   change reaches
>   — so a defect there is known when the change reaches it; a wider meaning of place is a
>   wider capability, ruled again. The owner reads it whenever they like. Nothing we ship
>   or instruct has an agent read it, or puts its entries in an agent's context, at any
>   other moment or for any other purpose than writing, correcting or deleting an entry,
>   or answering the owner's own question about a place they name: an agent that lists
>   entries as candidates, relays them "for awareness", offers to fix one the change in hand does not reach, or
>   opens a unit from one unasked, answers "what next", which this rule forbids. The owner
>   may open a unit for an entry, in their own words. Reading is admitted at every level
>   and owed at none by this rule; any duty to read is ruled with the capability that
>   ships it, under the ceremony Non-Goal.
> - **It is shown nowhere but as the file itself.** Nothing we ship, generate or instruct
>   numbers, files or closes entries, derives anything from them (a count, an age, a
>   list for a place the reader did not name), or shows them in any other surface — the
>   state view, an orientation, a report — verbatim or not. A plain rendering of the file
>   as one document among the project's others is the file itself. One check is
>   admitted: a validator we ship may report, as an advisory and never a failure, an
>   entry whose path no longer exists in the project, naming it by its path only, so that
>   its path is corrected, or it is deleted as the rule above allows: fixed or proved
>   wrong. A missing path proves neither; where the agent cannot show which, it asks the
>   owner. Any stronger form is ruled under the ceremony Non-Goal. It reports nothing
>   else about the register — no count, no age, no entry whose path exists, nothing
>   about what an entry says.

In the same bullet, the paragraph "What separates this from the tracker that stays out"
gains, after its second sentence: "The register is not a tracker for the same reason: what
it holds is a fact about the product, written when the methodology finds it, not a unit
of work; nothing in it is opened, numbered, assigned, scheduled or closed, and an entry
leaves only when the defect does or is proved not to be one." The "In:" / "Out:" sentence gains: In - "a register
line saying a cleanup job misses the files of deleted chats, with its evidence, found by
unit F-12"; Out - "that line with `P1`, `@bob`, `due:`, a status, a count of the entries,
a wish or a planned feature filed as a defect, or a routine that reads the register at
session start".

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

- **r66** — "keeps one file per project of facts about defects found and not fixed —
  what is wrong as observed, where, the evidence (for a security defect: place, kind and a
  pointer, no evidence), which unit found it or that the owner reported it, and the date —
  with no priority, status, id, count or assignment; the fixing change deletes the line;
  read only for the files, data or inputs a change in hand reaches, to write an entry, or
  to answer the owner about a place they name; shown nowhere but as the file" — ADMIT;
  deciding line "Non-Goal 1, the known-defects register (v10)". Distinction lines: from **r9** (outputs a selection of documents by
  state, REJECT) — r9 selects work by state to answer what to do next; r66 holds facts
  about the product and is read only for the place a change already touches. From
  **r33** (nothing lists deferred claims) — r33 marks a spec claim where it lives;
  r66 is where a defect with no unit is kept at all. From **r39** (owner's post-merge
  report as a REVIEW_LOG kind) — r39 records the report of a merged change's defect; r66
  keeps the defect until a change fixes it.
- **r65** - its basis gains "deciding line superseded in part by v10 (owner, <date>): a
  residual may also be written in the known-defects register (r66); nothing else lists,
  orders, counts or assigns residuals". F-107's design rules where the residual line goes.
- r66's distinction lines also cover **r2/r3** (collected or chosen state of documents or
  units: r66 holds facts about the product, read as a lookup on a place the reader's change
  already reaches, never to choose) and **r38** (a lens's own place for a kind of defect
  keeps it).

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
