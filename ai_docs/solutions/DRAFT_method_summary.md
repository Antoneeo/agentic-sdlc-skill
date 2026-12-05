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

## 2. Coordinator — to discuss

**What it does.** Keeps the shared files, holds leases on exclusive resources, reads
the parts' state and checks their claims, tells the owner what is done, left and needs
them, asks. Does not do a unit's work, and never hands a unit or its design to a
subagent **[F-110]**.
**Tools.** The shared files; the commands in `coordination.md` §2; messages between
sessions.
**Rules.** `coordination.md`.
**Checked.** Not checked.

## 3. Session that owns a unit (a part, under coordination) — to discuss

**What it does.** The whole method for its unit: triage with the router verdict,
guides read whole, questions, analysis and design written by itself, reviews,
implementation, closure.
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
