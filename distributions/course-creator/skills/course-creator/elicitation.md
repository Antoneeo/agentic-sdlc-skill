# Spec Elicitation

`## The question discipline` below governs EVERY doubt and EVERY question to the
practitioner — any phase, any level, inside or outside the round. The rest of the
file is the spec elicitation round: it applies when an L3 request enters phase 3 (Request
Analysis), BEFORE drafting the ANALYSIS document (Standalone) or the D-UC/E-ISP
(Hybrid).

Skip path: if the spec is already complete — an approved Vision or explicit
user requirements already answer goal, scope, and constraints — skip the
round and add a one-line note in the analysis stating why it was skipped.
Do not run the round as a formality when the answers are already on record.
The skip path never covers a Vision (next paragraph).

Vision path: when the unit writes or amends a Vision — any kind, the M-VISION
included — the owner interview in `vision.md` §The owner interview runs instead
of this round for the Vision's own content, and it has **no skip path**: one
sentence from the user plus a spike never makes a Vision's spec complete. The
round then covers only what the interview did not (the unit's own scope and
acceptance), deriving from the interview's answers. The interview is a planned
occasion like the round (§Ask before the write): its questions go in one numbered
set, and only an answer in the wrong form is asked again.

Unattended path: when the user is not reachable (a scheduled or autonomous run,
and a bootstrap Vision is a stub awaiting the owner interview, so the skip
path above cannot apply on a project's first L3) and a real doubt remains, do not stall and do not
invent consensus. Write it as a **declared assumption** (§Ask before the write)
in the artifact it touches. At L3, mark the ANALYSIS `BLOCKED on the user` and
stop before implementation; below L3, proceed and list the assumption in the
reply. An assumption on the record is reviewable; a guess folded silently into a
design is not.

## The question discipline

A doubt kept silent is decided by the agent alone and reaches the documents
looking settled; a useless question wastes the practitioner's attention. This
section rules on both. The process *plans* questions in three places — the round
below, the owner interview for a Vision (`vision.md` §The owner interview), and the
Capture Moment sweep at a user-signed closing (`SKILL.md`) — each a planned
occasion that keeps its own form.

### When a doubt emerges

A **candidate doubt** is an open point whose answer changes what you write or
record. The usual signals — they illustrate, they do not close the definition:

| Thought | What it means |
|---|---|
| "They probably mean…", "I'll assume…" | you are choosing between readings of the request |
| "The request doesn't say, so I'll fill it in" | a gap in scope, a non-goal, an acceptance criterion or a priority |
| "Either would work, I'll pick one" | equivalent in effect: yours, pick and do not ask; different in effect: weigh them below |
| "I'll note it as an assumption and move on" | with the practitioner reachable, that note is where doubts go to be forgotten |
| "It's reversible, it can be fixed later" | later is after the documents built on it exist |

- **A fact, or information only the practitioner holds** (a date, a figure, a
  constraint): settled only by evidence, cited — never settled by a weighing. Left
  open by the corpus and changing the work, it is a real doubt.
- **A choice** — a reading of intent, a structuring trade-off: cite the
  practitioner's statement that settles it (the request, an APPROVED Vision, an
  earlier reply); failing one, weigh the pros and cons of each option, stating each
  rejected option at its strongest — the need it serves best; a weighing won against
  a weak version of the alternative is not a weighing. One clearly outweighs: take
  it and write the weighing with the choice — "I take X over Z: pro …, contro …".
  Balanced, or turning on a priority of theirs not on record: a **real doubt** — and
  it turns on one whenever the options serve different needs of the actor, each
  better at one the actor would notice in using the result (a quick answer against
  a complete record) and
  none good enough at both, and nothing the practitioner wrote ranks those needs —
  however clear your own ranking feels. "The more natural reading" with no pros and
  cons written is not a weighing. Reserved approvals never enter this test
  (§The form of a question).

### Ask before the write

A real doubt that passes the legality test below is **owed**, not merely allowed:
the test separates a doubt from a search not yet run, it never licenses silence.
Ask it before the first write that would embed its answer, grouped with every
doubt open at that point, in one numbered set, with the client's
structured-question facility where it has one. Never defer a doubt to the
deliverable, where the practitioner must find it inside the document; never drip
one question per turn. At L3 record every answer verbatim in the request record
(`audit/requests/REQUEST_course_<slug>.md`) and fold it into the artifact citing that
entry; an
intent choice with neither a source nor a weighing is a finding (`review.md`
§Reviewing). At L3, an answer that accepts in bulk recommendations you wrote ("yes,
all") approves your reasoning, not the practitioner's own words: under an approved
Vision it counts as the source of a restriction or of scope (`vision.md` §8) only
for what test 3 below admits, and anything taken from it beyond that is a
divergence, like scope added.

**Declared assumptions exist only where no question can be asked:**

- **Unattended** — the practitioner is not reachable (the Unattended path above).
- **Delegated** — their own words handed you this choice; cite their entry in the
  request record, or quote them where the unit has none (below L3). A general
  "go ahead" is not a delegation. A choice you make under it goes, where the
  unit has a request record, into it as a delegated entry (`templates.md` §REQUEST) and the artifact
  cites that entry; it never changes an earlier decision of theirs — ask instead.

Each states **what it is taken from** and **the alternative it excludes**, and is
listed where the practitioner will read it — an assumption nobody is shown is a
silent decision. A dispatched subagent returns its open points in its final output
(`dispatch.md`); the orchestrator treats them as its own candidate doubts
(§When a doubt emerges).

### The legality test

Everywhere, a question is legal only when these hold (the third at L3, under an
approved Vision):

1. **Searched first, and the search is named — with its result.** The answer is
   not on record and not derivable from the corpus, the topic graph, `ai_docs/`,
   the Vision or the conversation — and the question states the terms, tools and
   areas you searched **and what they returned**. Same standard as a router
   verdict or a taxonomy-pass MISSING, and it carries their floors: a search
   whose scope does not cover the question is not a search; a hit you did not
   open narrows nothing; and **never fake the search** — "I looked and found
   nothing" that names no terms and no areas is a search not run. A question the
   corpus can answer is a search outsourced to the practitioner.
2. **It names what is blocked.** The question states the specific decision or
   fact that cannot be resolved without the reply — what you will do differently
   depending on the answer. If nothing downstream changes, there is no question.
3. **At L3, the Vision admits its answer.** Under an approved Vision, test each of
   your own candidate doubts before writing it as a question: the Vision's own
   admission test, as written (where it has none: its rules, Benefit and Success
   Signals), admits the decision it blocks, or the question stops a threat this
   change itself opens (`vision.md` §8). One that fails is not put to the
   practitioner before the design presentation, which names it in one line (found
   later: the closure message), where the practitioner may take it in as a Vision
   change; until then its topic is out of this unit — a defect goes to the
   known-defects register (`memory.md` §Known defects); its answer could only add
   scope. Mandated stops, the owner interview and a conflict the practitioner's own
   words raise with the Vision (the Vision Gate) are asked as before; scope beyond the Vision that you
   propose is held by this test even when worded as an approval.

Never legal:

- **Generic confirmation** — "shall I proceed?", "is this OK?". The process
  authorizes proceeding; if a real risk motivates the ask, name the risk and the
  fork — that is a blocking question and carries the form below.
- **Preference-fishing** — asking the practitioner to pick among options that
  are equivalent in their effect on the benefit and already decided by the
  project's conventions. Cheapness to undo is NOT the test.
- **Re-asking the record** — goal, scope or constraints that an APPROVED
  Vision, an earlier reply, or the request itself already states; or a fact a
  claim row already carries with its source.

What questions are FOR — what the practitioner uniquely owns: the benefit,
priorities between conflicting goods, non-goals, acceptance, the approvals
doctrine reserves to them, and **rulings on contested claims — where their
answer counts only as a fact they know (`basis:`), never as a preference**
(`source_check.md` §Source conflicts). Facts about intent come from the practitioner; facts
about the documents come from the corpus. **Precedence:** a choice the
practitioner uniquely owns is never preference-fishing; the list above reaches
choices that are *not* theirs.

### The form of a question

The approvals reserved above and every stop the doctrine mandates are asked
whatever you expect the answer: **legal by mandate**, never weighed, never
re-argued here. Unattended, they are never assumed: the work holds, unless the
mandating rule prescribes its own unattended handling (`review.md`'s gated rung
does).

**Only `review.md`'s round cap prescribes its own hand-over**, the artifact plus
the open findings, except that a step back answered no at the cap asks its question in the blocking form instead (`review.md` §When a review is due). That list is closed. Source conflicts follow `source_check.md` §Source conflicts
and use the general blocking form below; no unavailable KB procedure is needed
for a Standalone course. A question outside the
planned occasions carries the **blocking form**, one line per element:

- the fork: the options, each with its pros and cons, and what each implies for
  the work;
- the evidence: what you searched, read or tried, and what it leaves undecided;
- why no assumption survives — why the weighing does not settle it, and what a
  wrong pick costs; a reserved approval or a mandated stop cites the approval or
  the mandate instead;
- why it is the practitioner's call;
- what stays blocked until answered.

## The round

Ask ONE structured set of questions, not a drip of follow-ups. Keep each
question short and numbered; offer concrete options where a real choice
exists, each with its pros and cons (this narrows the reply and speeds up the
round). Cover:

1. **Goal / benefit** — what problem this closes and why now. The answer must
   name what the actor *obtains*, not a mechanism: "a dashboard" is not an
   answer to "never lose the thread" — ask again until it is a benefit
   (`vision.md`: the Vision is the distilled benefit; solutions and preferences
   are what gets filtered out).
2. **Actors** — who interacts with this: their role, primary goal, and what
   "good UX" means to them. These become the Vision's `## Actors`; each
   use-case below attaches to one (actor = who they are, use-case = what
   they do). Skip only when an approved Vision already names them.
3. **Scope boundaries** — what is explicitly included in this unit of work.
4. **Non-goals** — what is explicitly excluded, so scope does not silently
   creep in later.
5. **Constraints** — technical, compatibility, and security constraints that
   bound the solution space.
6. **Acceptance signals** — how you and the user will both recognize the
   work is done and correct.

## Reflect

At L3, append the answers verbatim to the request record first
(`audit/requests/REQUEST_course_<slug>.md`, template in `templates.md`). Then fold them into the ANALYSIS `## Objective` / `## Vision-Alignment`
sections (Standalone) or into the D-UC/E-ISP (Hybrid) — do not leave them
sitting only in the chat transcript. The written document, not the
conversation, is what the next session and the next reviewer will read.

Run a second round only when an answer opens a real fork in the design (a
genuinely new question the first round could not have anticipated). Do not
run a second round to double-check answers that were already clear.

## Course-specific elicitation

Ask which explanation should become possible for the named learner, what they already know with evidence, where they will use the knowledge, which surfaces they use today, and, when a tool or agent is involved, which acts are theirs and which the tool performs for them. Distinguish an unknown fact from an unknown learner prerequisite. Ask for the benefit before selecting modules.
