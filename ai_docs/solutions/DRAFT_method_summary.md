---
description: Draft for the owner (F-110, R12/R14-R17) of the method summary by role - what each role does, its tools, where its rules are written, how their application is checked; not yet shipped, not yet placed.
status: DRAFT
---
# How this method works, by role

For each role: what it does, the tools it has, where its rules are written, and how
their application is checked. Each line points to the rule it summarizes; the rule
binds, this page does not replace it. **[F-110]** / **[F-111]**: what those units add,
not yet in force. "Not checked" means the rule rests on the text alone.

## 1. Owner — accepted by the owner (REQUEST_capability_wide_view.md#R18)

**What they do.** Approve the Vision. Approve an L3 design before code is written,
after the agent's independent design review. Accept the ceremony cost a change adds.
Merge into main. Publish. Name the coordinating session, when there is one. Answer the
questions that reach them. The project's `## Team` (`team.md`) may hand other
decisions to the agent; these stay with the owner.

**Where to look.**
- *Standalone:* the unit's `solutions/ANALYSIS_[feature].md` holds analysis, design,
  plan and state — Vision alignment, use cases, specification, capability ledger,
  impact, what must stay true, threats, action plan, test strategy, diary. Its page in
  the docs site (`scripts/docs_site.py --open`) links the request record, the merge
  brief and the end-to-end test; the site also shows `audit/reviews/REVIEW_LOG.md`.
  Open work across the project: the workstream registry (`audit/handoff.md`).
  Direction: `vision/roadmap.md`.
- *With devPNT:* the unit's governed documents (M-VISION, D-UC, D-IC, P-TM, E-ISP,
  E-TDD) and the Master and Action plans, in devPNT's interface; approvals in its
  Proposals tab. The request record and `REVIEW_LOG.md` stay on disk. There is no
  single file for the unit (owner's ruling R17: to change, in a separate devPNT
  session).

**Tools.** The conversation; the request record (`audit/requests/REQUEST_[feature].md`),
where the agent writes the owner's words verbatim and the owner may correct any
quotation; the docs site; devPNT's interface in Hybrid.

**Where the rules are written.** `vision.md` (the owner interview, the blind check, a
Vision promoted to APPROVED only on the owner's explicit word); `review.md` §When a
review is due (the design approval); the reading guide's `## Team` (`team.md`, who
decides what); `coordination.md` §Trigger and roles (naming the coordinator).

**How their application is checked.**
- `validate` notes an L3 in implementation with no `design approved` entry in its
  request record, and one with no design-review row in `REVIEW_LOG.md` — advisories,
  never a block.
- Every artifact that relies on the owner's words cites the request-record entry
  (`REQUEST_[feature].md#R<n>`); reviews check the citation against the quotation.
- Not checked: that a decision reserved to the owner was not taken by the agent
  without asking. It rests on `team.md` and on the reviews reading the record.

## 2. Coordinator — under discussion with the owner (R18-R21)

**What it does.** Keeps the shared files (the shared unit's request record, `## Team`,
`.gitattributes`); holds leases on exclusive resources; answers "what is the state of
the work"; checks a part's claims when it stops; tells the owner what is done, left and
needs them; asks. It does not do a unit's work, and never hands a unit or its design
to a subagent — only to a part **[F-110]**.

**Rules of engagement — messages between coordinator and parts [F-110].** Every
message costs both sessions a turn, so only these travel:
- *The owner talks to each part directly* about that part's unit. The coordinator is
  not a relay, and decisions on the whole shared unit are given to the coordinator.
- *A part writes to the coordinator only* (1) when it stops, with the stop message
  (`coordination.md` §5); (2) once, verbatim, owner words it received that settle the
  shared unit; (3) to ask for or release a lease; (4) with a question only the
  coordinator can settle (a shared file, a conflict between units). Never progress
  reports, never copies of its conversation with the owner.
- *The coordinator writes to a part only* (1) to assign a unit, in one brief — unit,
  scope, request-record entries, constraints; the part looks up its guides itself;
  (2) to grant a lease; (3) to warn of a conflict with another unit; (4) to relay an
  owner decision the part did not receive directly.
- *Automatic end-of-turn notices* from the client are not messages: the coordinator
  acts on none of them and answers none.
- *State lives in files, not in messages*: a message names the path (HANDOFF, request
  record, `REVIEW_LOG.md`) and pastes no content.

**Answering "what is the state of the work" [F-110].**
1. Run `sdlc_check.py status`: every worktree and branch of the shared unit, read
   without switching checkouts, with what each document declares of itself — the
   HANDOFF row (unit, level, branch, status, next step, updated), the ANALYSIS status,
   the request record's last entry, the unit's last `REVIEW_LOG.md` verdict — grouped
   by status, blocked units first. Nothing computed: no count, rank or age.
2. Answer from that table, saying it is the state the parts *declare*.
3. A unit that waits on the owner is BLOCKED and its next step names the step it waits
   on ("design approval", "decision on the export format"), so it is at the top, in
   its own words. Guidance asks for the step, never for a name or a role (Vision,
   state view).
4. Verify on the diff only what is about to be accepted or reported finished.
5. Open a worktree only for a part that stopped without a stop message. Never ask a
   part for its state by message.

**It checks that no unit stops without an owner's choice [F-110] (R22, R23).** The
rule binds every session (§3); the coordinator enforces it:
- a stop message whose `Needs the owner:` is empty, on a unit not done, gets one reply:
  continue to the end;
- a BLOCKED unit whose next step names no owner choice is resumed the same way;
- a held lease, a conflict between units, a broken environment are the coordinator's
  to settle, not reasons for a part to wait;
- a part that stopped without a stop message is resumed, and the owner is told in one
  line (this replaces "whether to resume the part is the owner's call",
  `coordination.md` §5).

**Tools.** The shared files; `sdlc_check.py status` **[F-110]**; the commands in
`coordination.md` §2; messages between sessions within the rules above.
**Rules.** `coordination.md`.
**Checked.** `status` validates each HANDOFF as the registry check does, so a
malformed one shows. Not checked: that the coordinator does no unit's work, and that
messages stay within the rules of engagement.

## 3. Session that owns a unit (a part, under coordination) — to discuss

**What it does.** The whole method for its unit: triage with the router verdict,
guides read whole, questions, analysis and design written by itself, reviews,
implementation, closure.

**It does not stop without an owner's choice [F-110] (R22, R23).** It waits only for
a choice or a clarification only the owner can give: the Vision and what it
includes, the product's direction, an approval reserved to the owner (an L3 design,
ceremony cost, merge, publication). Once the Vision is approved and closed, those are
the doubts that remain. Everything else it decides as the method and `team.md` let it,
and it carries the work to the end. Alone or under a coordinator, the same rule.
**Tools.** The guide router and guides; `sdlc_check.py` (`recall`, `constraints`,
`plan`, `check`); devPNT's tools where present; subagents.
**Rules.** `SKILL.md` and its support files.
**Checked.** Hooks: session orientation, per-turn reminder, verdict check before an
edit, constraint recall before an edit; the design and closure reviews; the owner's
approval; `check` at closure.

## 4. Subagent executing an approved task — to discuss

**What it does.** The task in its brief; reads every guide the brief names whole and
reports the lines read; reads a guide its brief missed when its task reaches a
capability that guide treats **[F-110]**.
**Tools.** The brief (`plan brief`) and the guides it names.
**Rules.** `dispatch.md`, `guides.md` §0.
**Checked.** The session checks the lines-read report (F-100); the closure review
reads the work. No hook until **[F-111]**.

## 5. Subagent that finds facts or runs probes — to discuss

**What it does.** Locates and verifies facts, runs probes and test batteries, reports
with citations.
**Tools.** Read-only access, plus running probes.
**Rules.** `dispatch.md` §What may be delegated at all.
**Checked.** The session verifies the citations. Not checked mechanically.

## 6. Reviewer — to discuss

**What it does.** Judges a design or a diff independently: fresh context, read-only.
**Tools.** Read-only access and the analysis tools.
**Rules.** `review.md`.
**Checked.** Its verdict must state where each requirement is met (a PASS on "found
nothing" is not valid); every review logs a `REVIEW_LOG.md` row; `validate` notes an
L3 with no design-review row.
