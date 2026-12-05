---
description: Draft for the owner (F-110, R12/R14/R15) of the method summary - how the skill asks an agent to work and what each check proves; not yet shipped, not yet placed.
status: DRAFT
---
# How this method works, and what is checked

One page. Each line points to the rule it summarizes; the rule binds, this page does
not replace it. Marked **[F-110]** or **[F-111]**: what those units add, not yet in force.

## 1. Two levels of work

**Between sessions** (`coordination.md`) — only when the owner names a coordinating
session.
- The **coordinator** writes the shared files, reads each part's state, checks its
  claims, tells the owner what is done, left and needs them, and asks. It does not do
  a unit's work: "it is quick" or "I already have the context" does not make it one of
  its acts.
- A **part** is a session the owner can talk to. It owns one unit and runs the whole
  method for it: triage, guides, design, review, closure.
- The coordinator hands a unit, or the writing of its design, only to a part — never
  to a subagent **[F-110]**.

**Inside a session** (`dispatch.md` §What may be delegated at all)
- The session owns its unit. Its subagents are tools.
- **May be delegated:** finding and checking facts, running probes and test batteries,
  every independent review, and the tasks of an already approved design.
- **Never delegated:** writing a Vision, an analysis or E-ISP, a threat model, use
  cases or an interface contract; the triage level and the router verdict; a scope
  decision.
- A subagent reads every guide in its brief whole, and reports how many lines it read
  (F-100). When its task reaches a capability that a guide treats and its brief
  missed, it reads that guide too and names it **[F-110]**.

## 2. The path of a unit

1. **Triage** (`SKILL.md` Rule Zero): declare the level (L1, L2, L3, Spike) with the
   guide-router verdict. A guide that matches is read whole, every line. In doubt,
   the higher level.
2. **L3 opens a request record** with the owner's first words, verbatim; every later
   owner statement that settles something is added before acting on it.
3. **Vision Gate** (L3): the change is measured against the approved Vision.
4. **Questions** (`elicitation.md`): asked only after naming the search done and the
   decision the doubt blocks. At L3, a question the agent thinks of itself reaches the
   owner before the design only if the Vision admits its answer or it stops a risk the
   change opens; anything else is one line in the design (F-108).
5. **The analysis is written by the session that owns the unit**, never by a subagent:
   - the capability pass (`architect.md`): for each capability, the map, then every
     guide that treats it, read whole, then the summaries where devPNT is present, then
     text search, then the symbol graph; the verdict names the guides, the path of the
     capability and every producer **[F-110]**;
   - every consumer of a changed symbol, enumerated with the symbol graph and
     cross-checked with a text search, with the difference declared **[F-110]**;
   - what must stay true, the threats, and the ceremony cost it adds.
6. **Design review**, independent (fresh context, read-only, a different model where
   possible), before any code. Then the **owner's design approval**, recorded in the
   request record.
7. **Implementation and tests.** Text that governs behaviour (doctrine, a prompt) is
   replayed against the case that motivated it: red before the change, green after.
8. **Closure:** end-to-end script, closure review of the diff against the approved
   design, merge brief, documents in the same commit as the code, `check` clean.

## 3. What only the owner decides

Approving the Vision; approving an L3 design; accepting the ceremony a change adds;
merging into main; publishing. The project's `team.md` may move other decisions; these
stay.

## 4. What is checked, and what each check proves

| Check | When | Proves | Does not prove |
|---|---|---|---|
| Session orientation (hook) | session start | the guide router and open workstreams are in front of the agent | that the agent uses them |
| Per-turn reminder (hook) | every message | triage is asked for | that triage was right |
| Verdict check (hook) | before an edit | a level and router verdict were declared, and every guide named was read whole; refuses the edit otherwise | that the guide was understood; writes made through a shell; edits by a subagent **until F-111**; Codex subagents |
| Constraint recall (hook) | before an edit of a file an open L3 unit binds | the agent sees what must stay true in that file | that it stays true; edits by a subagent **until F-111** |
| Design review | end of the analysis, L3 | an independent reader found no blocking omission, with a statement of where each requirement is met | a PASS on "found nothing" is not valid |
| Owner's design approval | before code, L3 | the owner said the design is what they meant; the validator notes an L3 in progress without it | — |
| Replay | doctrine changes | the new text changes behaviour on the motivating case | behaviour at a scale the case does not reach |
| Closure review | before DONE | the diff matches the approved design | that the design was right |
| `sdlc_check.py check` | closure | documents are well-formed, generated files match their sources, nothing mapped is stale | that any sentence is still true |

## 5. The mistakes this method exists to stop

Acting from a summary instead of the request record and the Vision. Ruling on a
capability without reading where it lives. Handing a design to a subagent. Reading
part of a guide. Growing the work past the Vision on recommended answers. Treating a
check's PASS as proof of what it does not measure.
