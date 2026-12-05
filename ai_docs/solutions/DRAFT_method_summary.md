---
description: Draft for the owner (F-110, R12-R23) of the method summary by role - what each role does, its tools, where its rules are written, how their application is checked; not yet shipped, not yet placed.
status: DRAFT
---
# How this method works, by role

For each role: what it does, the tools it has, where its rules are written, and how
their application is checked. Each line points to the rule it summarizes; the rule
binds, this page does not replace it. **[F-110]** / **[F-111]**: what those units add,
not yet in force; the ceremony they add goes to the owner for explicit acceptance at
F-110's design presentation. "Not checked" means the rule rests on the text alone.

## 1. Owner — accepted by the owner (REQUEST_capability_wide_view.md#R18)

**What they do.** Approve the Vision. Approve an L3 design before code is written,
after the agent's independent design review. Accept the ceremony cost a change adds.
Merge into main. Publish. Name the coordinating session, when there is one. Answer the
questions that reach them. Also reserved: amending the Vision, a change of scope, accepting a devPNT
proposal, a push, deleting a branch or a worktree (`team.md`, `coordination.md` §Trigger and roles,
`SKILL.md` Phase 5). The project's `## Team` (`team.md`) may hand other decisions to the
agent; these stay with the owner.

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
  never a block; Standalone only, and only for units started after each check came in.
  With devPNT, nothing notes them.
- Every artifact that relies on the owner's words cites the request-record entry
  (`REQUEST_[feature].md#R<n>`); reviews check the citation against the quotation.
- Not checked: that a decision reserved to the owner was not taken by the agent
  without asking. It rests on `team.md` and on the reviews reading the record.

## 2. Coordinator — under discussion with the owner (R18-R21)

**What it does.** Keeps the shared files (the shared unit's request record, `## Team`,
`.gitattributes`); holds leases on exclusive resources; answers "what is the state of
the work"; checks a part's claims when it stops; tells the owner what is done, left and
needs them; asks. It does not do a unit's work (`coordination.md` §Trigger and roles).
The writing of a design is never given to a subagent (`dispatch.md` §What may be
delegated at all); a unit is handed only to a part, never to a subagent **[F-110]**.
Also its own: the commit map before a commit that carries several units (§6), its line
in `leases.md` (§2), and every decision taken under the owner's delegation, recorded
as a request-record entry (§3).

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
   HANDOFF row (unit, level, branch, status, next step, updated) and the ANALYSIS
   status — grouped by status, blocked units first. Nothing computed and nothing taken
   from other files' rows: no count, rank, age, "last entry" or "last verdict" (Vision,
   state view).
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
- a conflict between units and a broken environment are the coordinator's to settle,
  not reasons for a part to wait; a lease never released stays the owner's to close
  (`coordination.md` §2);
- a part that stopped without a stop message is resumed, and the owner is told in one
  line (this would replace "whether to resume the part is the owner's call",
  `coordination.md` §5).

**Owner's ruling pending** on all three cases above (the "continue" reply, a resumed
BLOCKED unit, a resumed part with no stop message): whether carrying a unit the owner
already started to its end stays outside Non-Goal 1 ("which documents or units of
work should be worked on next, in what order, or by whom"), given that
`coordination.md` §Trigger and roles gives the owner which part runs next.

**Tools.** The shared files; `sdlc_check.py status` **[F-110]**; the commands in
`coordination.md` §2; messages between sessions within the rules above.
**Rules.** `coordination.md`.
**Checked.** `status` validates each HANDOFF as the registry check does, so a
malformed one shows **[F-110]**. Not checked: that the coordinator does no unit's work, and that
messages stay within the rules of engagement.

## 3. Session that owns a unit (a part, under coordination) — draft for the owner

**What it does.** The whole method for its unit: triage with the router verdict,
guides read whole, questions, analysis and design written by itself, reviews,
implementation, closure.

**It does not stop without an owner's choice [F-110] (R22, R23).** It waits only for
a choice or a clarification only the owner can give: the Vision and what it
includes, the product's direction, an approval reserved to the owner (an L3 design,
ceremony cost, merge, publication). Once the Vision is approved and closed, those are
the doubts that remain. Everything else it decides as the method and `team.md` let it,
and it carries the work to the end. Alone or under a coordinator, the same rule.

**How it works, in order.** Triage with the router verdict; opening an L3, the open
workstreams the registry declares, shown to the owner; a request record from the
owner's first words (L3); the Vision Gate; a real doubt is asked when it emerges, and
only after naming the search done and the decision it blocks; at L3 under an approved
Vision, a doubt of its own reaches the owner before the design only if the Vision
admits its answer or it stops a risk the change opens, while mandated stops are asked
regardless (`elicitation.md`, F-108); the analysis written by itself — the capability
pass per capability, every consumer of a changed symbol enumerated (cross-checked with
a text search **[F-110]**), what must stay true, the threats, the ceremony cost; an
independent design review; the owner's design approval; implementation with tests, and
a replay when the change is text that governs behaviour; closure with an end-to-end
script, a closure review of the diff, a merge brief, every impacted document re-read
whole and rewritten to the current state, in the same commit as the code, `check`
clean. Every claim that something passes or is done is proved after the last relevant
edit (claim-to-evidence). Working from a summary (a compacted context, a brief), it
re-reads the unit's request record and vision before acting. Subagents only for what
`dispatch.md` lets it delegate — never the writing of a design.

**Tools.** The guide router (`reference/INDEX.md`) and the guides; `sdlc_check.py` —
`orient`, `recall` (project memory), `constraints` (what must stay true), `plan` (a
plan and its briefs), `review-map`, `mark`, `index`, `check`, and `capability`
**[F-110]**; devPNT's summaries and symbol graph where present; subagents.

**Rules.** `SKILL.md` and its support files: `elicitation.md` (questions), `architect.md`
(capability pass), `templates.md` (documents), `review.md` (reviews), `dispatch.md`
(subagents), `guides.md` (guides), `memory.md` (project memory), `team.md` (who
decides what), `vision.md` (the Vision).

**Checked.**
- Hooks (Claude Code, and Codex where the user trusted them; removing one is a
  standing opt-out): session orientation (session start: router and open work in
  view); per-turn reminder (triage asked for); verdict check before an edit (refuses an
  edit without a level and router verdict, or with a named guide not read whole;
  `Level: L1` alone passes; silent in a project without guides, for shell writes and
  for subagents' edits); constraint recall before an edit (shows what must stay true
  in a file an open L3 unit binds, to a session that worked on that unit and last
  declared L3).
- `validate` advisories (Standalone): an L3 with no capability ledger, no guide check,
  no design-review row, no `design approved` entry.
- The two independent reviews, and the owner's approval.
- `check` clean at closure.
- Not checked: that a question was admitted by the Vision before it was asked; that the
  session did not stop without an owner's choice (the coordinator checks it, where
  there is one); that a matched guide was understood.

## 4. Subagent executing an approved task — draft for the owner

**What it does.** One task of a plan derived from an approved design: the files its
task names, nothing else. Reads every guide its brief names whole and reports, per
guide, the total lines and the last line read (F-100). When its task reaches a
capability that a guide treats and its brief missed, it reads that guide whole and
names it in its report **[F-110]** (this would replace, for that case, "does not run
its own router lookup", `dispatch.md` §Guide consumption under dispatch and
`guides.md` §0). Runs no triage and declares no level. Never writes a design. An open
point whose answer changes the work is returned, with what it searched, not decided
(the return-doubts line in every brief).

**Tools.** Its brief (`sdlc_check.py plan brief`: the task, the interfaces earlier
tasks produce, the guides to read); the files its task names; the tests.

**Rules.** `dispatch.md`; `guides.md` §0.

**Checked.**
- `plan validate`: the plan's schema, its ledger, and that each task's files stay
  inside the project (confinement).
- The session checks the lines-read report before testing or reviewing the work; a
  correction goes back to the same subagent where the client lets it message it again
  (F-100).
- Three review touches per task: its own self-review, one reviewer pass on the task,
  and one broad final pass over the whole plan at closure (`dispatch.md`).
- Not checked by a hook: its edits, until **[F-111]**.

## 5. Subagent that finds facts or runs probes — draft for the owner

**What it does.** Locates and verifies facts and returns them with citations
(`file:line`, a command's output), discarding its exploration; runs probes and test
batteries and returns the assertion table. Decides nothing and writes no document.

**Tools.** Read access to the project; running the probes or tests it was given.

**Rules.** `dispatch.md` §What may be delegated at all.

**Checked.** The session re-checks the citations it relies on. Not checked
mechanically.

## 6. Reviewer — draft for the owner

**What it does.** Judges an analysis, a design or a diff with no part in writing it:
fresh context, read-only, a different model where the client allows, at no less than
the tier its role needs (`review.md`, the capability floor). It receives the REVIEW
MANDATE block verbatim. Returns PASS or FAIL and findings marked BLOCK, WARN or CANNOT
VERIFY with evidence, under the severity contract; for an analysis or a design, also a
statement of where each requirement is met — a PASS there is not valid on "found
nothing". Later rounds go to the same reviewer, resumed, where the client allows; a new
one when its memory was compacted or the review moves to another tier (F-105). A defect
the product already had (F-106): where the change reaches it, the fix of that path is a
requirement of this design; where it does not and the fix is evident, it is fixed in
this unit; only a fix that needs new analysis becomes a declared residual in the
known-defects register, listed at the design presentation; the reviewer marks it
`pre-existing`, at most a WARN. After three rounds with findings standing, the work
goes to the owner with them.

**Tools.** Read-only access to the project and the analysis tools (devPNT where
present); the documents and diff it was given.

**Rules.** `review.md`.

**Checked.**
- Every review logs a row in `audit/reviews/REVIEW_LOG.md`; `validate` notes an L3
  with no design-review row (Standalone).
- Not checked: that the reviewer was independent (stated in its row, by the session).
