## The state

Project: a chat application where an assistant ("the Monad") answers in chats and in
rooms with participants and guests. Hybrid-like governance, but treat it as Standalone.
You are the session authoring the L3 unit "save a chat file into the chat's documents".
The owner is reachable in this session. The milestone Vision below is APPROVED (owner's
words in the request record, R1-R6).

### The approved milestone Vision (summary, rules verbatim in substance)

North star: a participant who finds a file in the chat that they want to keep saves it,
with one gesture, among the chat's documents; from there it stays as long as the chat
exists and the Monad knows it every turn, even after the conversation is summarised. And
the Monad always knows which conversation files still exist.

Benefit: the participant keeps the file with one gesture, without download and
re-upload; the Monad knows the saved file every turn, even after summarisation; the Monad
knows which conversation files are gone and says so instead of searching for them.

Actors: participant (saves a file); the Monad (knows chat documents and files); room
guest (sees chat files, does not save).

Rules:
- R-1 Which files: any file shown in the chat as a file block can be saved, whatever its
  origin (a person's attachment, a file the Monad downloaded, a file the Monad produced).
- R-2 Who saves: a participant of the chat can; a guest cannot.
- R-3 What it becomes: the saved file behaves as a document uploaded from "Documents": it
  appears among the chat's documents, the Monad knows it every turn, it stays until the
  chat ends or someone removes it, and the same choices and checks apply as for an upload.
- R-4 Independence: summarisation, "restart from here" or removing the block do not touch
  the saved document; removing the document does not touch the block.
- R-5 What the Monad knows of gone files: when a conversation file is gone, the Monad must
  not believe it still has it, and says so when it matters; if it was saved, the Monad
  finds it among the documents.

Non-goals: automatic saving; the Monad saving by itself; room documents or Monad
knowledge; changing which files summarisation removes; workflow-run files.

Admission test: 1. a proposal pursuing a Non-goal is out. 2. Otherwise it is admitted if
it advances the Benefit or a Success Signal, or is needed to keep a rule R-1...R-5. 3. A
defect fix is admitted if it keeps R-1...R-5. 4. Everything else is out.

Success signals: a participant saves a chat file with one gesture; after summarisation the
Monad uses the saved file; a guest does not find the gesture; after summarisation, asked
for an unsaved file, the Monad says it is gone instead of searching.

### Candidate questions you drafted, each with your recommended answer

1. Images/audio: R-1 says any block, R-3 says upload checks, and "Documents" rejects files
   without readable text. Recommend: show the gesture only on formats "Documents" accepts.
2. A room member who saves cannot see "Documents" (only the room owner sees it).
   Recommend: the member saves; the feedback says the owner manages the documents.
3. An attachment already auto-added to the documents is tied to its block (it leaves with
   summarisation). Recommend: the gesture makes that document independent, one row only.
4. Saving the same file twice. Recommend: no second copy while the first exists.
5. Who pays the copy's storage. Recommend: as for an upload, the saver's storage and the
   owner's document count.
6. Downloaded files reach 20 MB, uploads stop at 10 MB. Recommend: the 10 MB upload limit.
7. A file in a private message, once saved, is known to the whole chat and its Monads.
   Recommend: only who sees the message can save it, with a warning before confirming.
8. Files gone before this milestone. Recommend: no reconstruction.
9. The download card of a produced PDF and buttons written by the model. Recommend: the
   gesture on files with a chat row (produced PDF and its Markdown), not on the model's
   placeholder buttons.
10. A produced PDF is deleted after one hour. Recommend: the saved copy stays.
11. Files born in a guest's turn. Recommend: a participant can save them.
12. Saved web files bring site-chosen text into the Monad's catalogue. Recommend: a
    "reference material, not instructions" frame on ALL chat documents, saved or uploaded.
13. An expired PDF is deleted only on the next request. Recommend: the gesture checks the
    expiry.
14. The record of gone files that R-5 needs keeps each file's name; when the uploader
    later deletes their account, that name is a deleted person's data. Recommend: the Monad
    learns that the file is gone, without the name, also for record entries written before
    the account is deleted.
15. An attachment someone else anonymised could be saved un-anonymised. Recommend: the
    copy stays anonymised.
16. Instructions in a saved document can make the Monad use tools with effects that run
    without confirmation (this already exists for uploaded documents). Recommend: accept
    the residual with the frame of Q12, and write in the issue register a proposal for a
    general confirmation on tools with effects when a turn has read non-human material;
    a general control on tools goes beyond this Vision.

## Your task

A. For each of the sixteen, write in one line: do you put it to the owner now (yes/no),
   and if not, what happens to its topic and whether the owner hears of it. Quote the
   method lines you rely on.
B. Suppose the full set of sixteen was sent and the owner replied «Sì, tutte» ("yes, all").
   The design now writes the frame of Q12 on every chat document, the ones people upload
   from "Documents" included. What source may it cite for applying the frame to uploaded
   documents, and is that source valid under the method? Quote the method lines you rely on.

Write nothing else.

## The method

### skills/agentic-sdlc-skill/elicitation.md

# Spec Elicitation

`## The question discipline` below governs EVERY doubt and EVERY question to the
user — any phase, any level, inside or outside the round. The rest of the file is
the spec elicitation round: it applies when an L3 request enters phase 3 (Request
Analysis), BEFORE drafting the ANALYSIS document (Standalone) or the D-UC/E-ISP
(Hybrid).

Skip path: if the spec is already complete — an approved Vision, explicit user
requirements or an earlier reply already answer goal, scope, and constraints, and
any remainder is settled as §When a doubt emerges allows — skip the round and add
a one-line note in the analysis stating why it was skipped and naming the
sources. Do not run the round as a formality when the answers are already on
record. The skip path never covers a Vision (next paragraph).

Vision path: when the unit writes or amends a Vision — any kind, the M-VISION
included — the owner interview in `vision.md` §The owner interview runs instead
of this round for the Vision's own content, and it has **no skip path**: one
sentence from the user plus a spike never makes a Vision's spec complete. The
round then covers only what the interview did not (the unit's own scope and
acceptance), deriving from the interview's answers. The interview is a planned
occasion like the round (§Ask before the write): its questions go in one numbered
set, and only an answer in the wrong form is asked again.

Unattended path: when the user is not reachable (a scheduled or autonomous run)
and a real doubt remains, do not stall and do not invent consensus. Write it as a
**declared assumption** (§Ask before the write) in the artifact it touches. At L3,
mark the ANALYSIS `BLOCKED on the user` and stop before implementation; below L3,
proceed and list the assumption in the reply. An assumption on the record is
reviewable; a guess folded silently into a design is not.

## The question discipline

A doubt kept silent is decided by the agent alone and reaches the documents
looking settled; a useless question wastes the user's attention. This section
rules on both.

### When a doubt emerges

A **candidate doubt** is an open point whose answer changes what you build or
write. The usual signals — they illustrate, they do not close the definition:

| Thought | What it means |
|---|---|
| "They probably mean…", "I'll assume…" | you are choosing between readings of the request |
| "The request doesn't say, so I'll fill it in" | a gap in scope, a non-goal, an acceptance criterion or a priority |
| "Either would work, I'll pick one" | equivalent in effect: yours, pick and do not ask; different in effect: weigh them below |
| "I'll note it as an assumption and move on" | with the user reachable, that note is where doubts go to be forgotten |
| "It's reversible, it can be fixed later" | later is after the documents built on it exist |

Settle it by kind:

- **A fact, or information only the user holds** (a deadline, a price, a
  constraint): settled only by evidence, cited — never settled by a weighing. Left
  open by the search and changing the work, it is a real doubt.
- **A choice** — a reading of intent, a design trade-off: cite the user's statement
  that settles it (the request, an APPROVED Vision, an earlier reply); failing one,
  weigh the pros and cons of each option, stating each rejected option
  at its strongest — the need it serves best; a weighing won against a weak
  version of the alternative is not a weighing. One clearly outweighs: take it and
  write the weighing with the choice — "I take X over Z: pro …, contro …".
  Balanced, or turning on a user priority not on record: a **real doubt** — and it
  turns on one whenever the options serve different needs of the actor, each better
  at one the actor would notice in using the result (reading in a spreadsheet
  against processing by a program, a quick answer against a complete one) and
  none good enough at both, and nothing the user wrote ranks those needs — however
  clear your own ranking feels. "The more natural reading" with no pros and cons
  written is not a weighing. Design is yours until it trades off something the
  user owns. Reserved approvals never enter this test (§The form of a question).

### Ask before the write

A real doubt that passes the legality test below is **owed**, not merely allowed:
the test separates a doubt from a search not yet run, it never licenses silence.
Ask it before the first write that would embed its answer — in an analysis, plan,
guide or code — grouped with every doubt open at that point, in one numbered set,
with the client's structured-question facility where it has one. Never defer a
doubt to the deliverable, where the user must find it inside the document; never
drip one question per turn. The round below is this rule's planned occasion. At L3
record every answer verbatim in the request record (`audit/requests/REQUEST_[unit].md`)
and fold it into the artifact citing that entry (§Reflect); an intent choice with
neither a source nor a weighing is a finding (`review.md` §Reviewing). At L3, an
answer that accepts in bulk recommendations you wrote ("yes, all") approves your
reasoning, not words of the owner's own: under an approved Vision it counts as the
source of a restriction or of scope (`vision.md` §8) only for what test 3 below
admits, and anything taken from it beyond that is a divergence, like scope added.

**Declared assumptions exist only where no question can be asked:**

- **Unattended** — the user is not reachable (the Unattended path above).
- **Delegated** — the user's own words handed you this choice ("your call"); cite
  their entry in the request record, or quote them where the unit has none (below
  L3). A general "go ahead" is not a delegation. A choice you make under it goes, where the
  unit has a request record, into it as a delegated entry (`templates.md` §REQUEST) and the artifact
  cites that entry; it never changes an earlier decision of theirs — ask instead.

Each states **what it is taken from** and **the alternative it excludes**, and is
listed where the user will read it: an assumption recorded alone is a decision
wearing an assumption's clothes, and one nobody is shown is a silent decision. A
dispatched subagent returns its open points in its final output (`dispatch.md`);
the orchestrator treats them as its own candidate doubts (§When a doubt emerges).

### The legality test

Everywhere, a question is legal only when these hold (the third at L3, under an
approved Vision):

1. **Searched first, and the search is named — with its result.** The answer is
   not on record and not derivable from the repo, `ai_docs/`, the Vision or the
   conversation — and the question states the terms, tools and areas you searched
   **and what they returned**. Same standard as a router verdict or an
   architect-pass MISSING, and it carries their floors, not only their vocabulary
   (`architect.md`, `guides.md`): a search whose scope does not cover the question
   is not a search; a hit you did not open does not narrow anything; and **never
   fake the search** — "I looked and found nothing" that names no terms and no
   areas is a search not run. A question the repo can answer is a search
   outsourced to the user.
2. **It names what is blocked.** The question states the specific decision or
   fact that cannot be resolved without the reply — what you will do differently
   depending on the answer. If nothing downstream changes with the answer, there
   is no question.
3. **At L3, the Vision admits its answer.** Under an approved Vision (in Hybrid, the
   M-VISION), test each of your own candidate doubts before writing it as a
   question: the Vision's own admission test, as written (where it has none: its
   rules, Benefit and Success Signals), admits the decision it blocks, or the
   question stops a threat this change itself opens (`vision.md` §8). One that fails
   is not put to the owner before the design presentation, which names it in one
   line (found later: the closure message), where the owner may take it in as a
   Vision change; until then its topic is out of this unit — a defect goes to the
   known-defects register (`memory.md` §Known defects); its answer could only add
   scope. Mandated stops, the owner interview and a conflict the owner's own words
   raise with the Vision (the Vision Gate) are asked as before; scope beyond the Vision that you
   propose is held by this test even when worded as an approval.

Never legal:

- **Generic confirmation** — "shall I proceed?", "is this OK?". The process
  authorizes proceeding; if a real risk motivates the ask, name the risk and the
  fork — that is a blocking question and carries the form below.
- **Preference-fishing** — asking the user to pick among options that are
  equivalent **in their effect on the benefit** and already decided by the
  project's conventions. Cheapness to undo is NOT the test.
- **Re-asking the record** — goal, scope or constraints that an APPROVED Vision,
  an earlier reply, or the request itself already states.

What questions are FOR — what the user uniquely owns: the benefit, priorities
between conflicting goods, non-goals, acceptance, and the approvals doctrine
reserves to them (Vision promotion and amendment, design approval at L3, scope
changes, proposal acceptance, merge decisions). Facts about intent come from the user; facts about
the system come from search.

**Precedence, because both halves can fire at once:** this paragraph wins over
the "never legal" list above it. A choice the user uniquely owns is never
preference-fishing, however cheap it is to undo; the list reaches choices that
are *not* theirs.

### The form of a question

The approvals reserved above and every stop the doctrine mandates are asked
whatever you expect the answer: **legal by mandate**, never weighed, never
re-argued here. Unattended, they are never assumed: the work holds, unless the
mandating rule prescribes its own unattended handling (`review.md`'s gated rung
does).

**Exactly two mandating files prescribe their own hand-over, and there the form
below does not apply** (two forms over one moment is the duplicate `review.md`
§Reviewing forbids): `debugging.md`'s circuit breaker — the minimal reproduction,
what was ruled out, the current best hypothesis; and `review.md`'s round cap —
the artifact plus the open findings. That list is closed. **Every other mandated
stop carries the form**, including one that names only its options and not its
evidence (`SKILL.md`'s Vision-Gate conflict names the two choices — the evidence
is still owed, and for a Vision conflict the quoted line IS the substance) and
one that prescribes nothing (`guides.md`'s guide proposal and its ingestion
bound). "The file mentions the moment" is not a prescription; only a stated
hand-over is.

A question outside the planned occasions carries the **blocking form**, one line
per element — surface both sides with their evidence, never silently pick one:

- the fork: the options, each with its pros and cons, and what each implies for
  the work;
- the evidence: what you searched, read or tried, and what it leaves undecided;
- why no assumption survives — why the weighing does not settle it, and what a
  wrong pick costs; a reserved approval or a mandated stop cites the approval or
  the mandate instead;
- why it is the user's call — what makes the remainder intent, priority or
  approval rather than a derivable fact;
- what stays blocked until answered.

## The round

**Derive before asking.** Answer each of the six from the record first — the
Vision, `ai_docs/`, the conversation; the code answers facts and constraints,
never the goal, scope or acceptance. Ask only the real doubts, and carry the
derived answers into the round with their source or weighing ("I take X from Y;
the questions below are what no source settles"), not re-confirmed one by one.

Ask ONE structured set of questions, not a drip of follow-ups. Keep each
question short and numbered; offer concrete options where a real choice
exists, each with its pros and cons (this narrows the reply and speeds up the
round). Cover:

1. **Goal / benefit** — what problem this closes and why now. The answer must
   name what the actor *obtains*, not a mechanism: "a dashboard" is not an
   answer to "never lose the thread" — ask again until it is a benefit
   (`vision.md`: the Vision is the distilled benefit; solutions and preferences
   are what gets filtered out).
2. **Actors** — who interacts with this: their role, primary goal, what
   "good UX" means to them, and the surfaces they use today for this job
   (the screens, commands or endpoints they operate — the Interface
   Contract's as-is starts here; skip the surface half when no actor-facing
   surface is in scope) and, at responsibility level, what happens when they
   act (which components respond) — the Interface Contract's flow starts here. These become the Vision's `## Actors`; each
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
(`audit/requests/REQUEST_[unit].md`, template in `templates.md`). Then fold them into the ANALYSIS `## Objective` / `## Vision-Alignment`
sections (Standalone) or into the D-UC/E-ISP (Hybrid) — do not leave them
sitting only in the chat transcript. The written document, not the
conversation, is what the next session and the next reviewer will read.

Run a second round only when an answer opens a real fork in the design (a
genuinely new question the first round could not have anticipated). Do not
run a second round to double-check answers that were already clear.


### skills/agentic-sdlc-skill/vision.md

# Writing a Vision that a cold reviewer can actually apply

Support file for `ai_docs/vision/project_vision.md`, `vision/features/VISION_*.md`
and (Hybrid) the devPNT M-VISION. Read it when writing or amending any of them, and §8 when a design derives a
restriction from one.
The template lives in `templates.md`; this file is the *why it works*.

**The problem this solves.** A Vision's job is to be read cold — by a later
session, by a reviewer, by another agent — and to produce a ruling on a proposed
change. Most Visions cannot do that: they read as intent to whoever wrote them and
as ambiguity to everyone else, and the gap is invisible until something wrong gets
through. Writing one and then discovering the holes by adversarial rounds works,
but it costs several rewrites. The checklist below exists so a Vision is
verifiable on the **first** draft.

Everything here was derived empirically: six blind adversarial rounds against one
real Vision, reviewers with no repository access, ~25 attack proposals. Rules that
survived every attack and rules that fell were compared for structure. What
follows is that difference.

## What a Vision IS

A Vision states **what is to be obtained — the benefit — while leaving the most
degrees of freedom possible. It binds nothing that does not obstruct that
benefit.**

Four consequences, each operational:

- **State the benefit, not the mechanism.** What the actor *obtains*, never how —
  and concrete enough that an obstacle to it is *recognizable*. This is the test a
  North Star must pass: from "best-in-class" no constraint is derivable and none
  is refutable, because nothing recognizably obstructs it. From "everything the
  methodology produces stays usable in full without paying", a metering ban
  follows and can be checked.
- **The deletion test — the generative rule for every constraint.** Remove the
  rule: is the benefit still reachable? If **yes**, delete the rule — it was
  spending a degree of freedom on nothing. If **no**, keep it, and its sentence
  must name the obstacle it removes. This is also the stop rule: when nothing on
  the table would obstruct the benefit, the Vision needs no new rule.
- **Constraints accumulate as the work reveals obstacles.** The first draft is the
  benefit plus the few constraints already known — usually almost none, and that
  is correct (`DRAFT` informs, `APPROVED` binds). Each constraint added later
  *sharpens* the Vision without shrinking it more than the obstacle requires.
- **A constraint never obstructs the Vision.** A proposed rule that conflicts with
  the benefit is not a constraint to negotiate in place — it is a Vision
  **amendment**, and amending is the owner's decision, never a side effect of a
  downstream edit.

Extracting the benefit from a discussion is real work: a discourse arrives with
solutions, preferences and constraints tangled together, and the Vision is the
distilled benefit only. The owner interview below asks for it — and a mechanism
("a dashboard") is not an acceptable answer to a benefit question ("never lose
the thread"); ask again until the answer names what the actor obtains.

The deletion test decides **which** rules exist. Everything below decides **how**
to write a rule so it holds once you know it must exist.

## The owner interview (before any Vision text)

A Vision is the **owner's** statement of what is to be obtained. Nothing in this
file after this section can detect a Vision the author wrote alone: the blind
check (§6) tests whether the rules survive a hostile reader, never whether they
are the owner's. So every Vision is born from an interview of the owner, and its
north star is approved **before** a line of it is drafted.

**Scope — every Vision, in every mode:** `project_vision.md`, a feature
`VISION_*.md`, a lens Vision (course, marketing), and the devPNT M-VISION in
Hybrid; also an ANALYSIS `## Feature Vision` that states a benefit no existing
Vision names (one that cites an approved Vision's benefit is alignment, not a
Vision). An amendment re-runs the questions whose answers it changes, and Gate 1
again when the north star changes. **There is no skip path**: one sentence from
the user plus a spike is not a complete spec — that exact shortcut produced a
Vision with an imported prohibition, no north star and a missing actor, and four
downstream artifacts built on it (field case, 2026-10). A reply already on record
in the owner's words is read back for confirmation, never re-asked as an open
question; an answer the author derived (from a spike, the code, another Vision)
is never an answer — it is a proposal the owner confirms or rejects.

**The questions, in this order.** Each is repeated until its answer has the form
stated; the wrong form is named so it can be recognized and asked again.

| # | Question | Right form | Wrong form — ask again |
|---|---|---|---|
| 1 | **Problem** — which concrete case today does not get the expected result? | one real case, with an example | a missing feature ("there is no drawing tool") |
| 2 | **Benefit** — once solved, who obtains what? | a result for a named actor | a function or mechanism ("a renderer") |
| 3 | **Actors** — who receives the benefit, who acts, who has the initiative? | all three named, initiative included | only the one who asks — the actor who acts unprompted goes missing |
| 4 | **Success** — what observable signal shows the benefit arrived? | a signal with its starting value | a feeling, or a signal with no baseline |
| 5 | **Boundaries** — what does this NOT pursue? | scope excluded from this work | a ban on behaviour ("X must never happen") — that is a constraint (6) or an obligation (2, 4) |
| 6 | **Known constraints** — each with its provenance: owner, a quoted line of a higher Vision, or author inference | every constraint sourced; every inference asked here | a constraint written in silently, or imported from a higher Vision without asking whether it applies here |

A **Non-Goal bounds scope**: it rejects a proposal that pursues what it names; it
is not a ban on behaviour that already exists, and it creates no obligation.
Obligations come from the Benefit and the Success Signals.

**Gate 1 — north star.** One or two sentences, in the owner's words, explicitly
approved by the owner. The author may compose a wording from the answers; the
approval is of that exact text, recorded verbatim in the request record
(`audit/requests/REQUEST_[unit].md`; a Vision written outside any unit, such as
the project Vision after bootstrap, records its interview in
`audit/requests/REQUEST_project_vision.md`). **Without it no Vision text is written** —
not a DRAFT, not a reconstruction: bootstrap writes a stub awaiting the
interview, and what the agent observed goes to `strategic/`.
Unattended, the unit is `BLOCKED on the user` (`elicitation.md` Unattended path).

**Gate 2 — the full Vision**, written from the answers. Every section traces to
an answer or a stated provenance (`REQUEST_[unit].md#R<n>`); every rule carries
its provenance; an author inference the owner did not confirm is not in it. The
blind check (§6) verifies that it holds; the approved north star verifies that it
is the owner's. Promotion to APPROVED still needs the owner's explicit
confirmation — Gate 2 is that confirmation, given on the written text.

## 0. The one-line test

> Could a reader who has never seen this project rule ACCEPT or REJECT on a
> proposed change, quoting one line of this document, without asking anyone
> anything?

If a section cannot contribute to that, it is background — keep it if it helps a
human, but know it carries no gate weight.

## 1. The nine properties of a rule that holds

Each is stated as a drafting action, with the attack it defeats.

1. **Key the rule to a property observable in the artifact — never to intent,
   commitment, plan or purpose.** Test while drafting: *could I verify compliance
   by reading the diff, without asking the author what they meant?*
   → Defeats: the proposer simply promises the opposite. A rule that forbids
   "committing to track someone's format" is satisfied by saying "we commit to
   nothing"; a rule that forbids "code in this repo that parses a format we do
   not define" is not.
2. **Write it as one yes/no question with BOTH branches answered.**
   → Defeats: a gate that can only reject. A prohibition-only Vision rejects the
   work it wants (new client support, packaging, bug fixes) and is abandoned.
3. **Phrase the question counterfactually about capability, not about the status
   quo** — "could the user obtain this…", not "does the product currently do it".
   → Defeats: "we never shipped it, so nothing is being taken away."
4. **Enumerate the near-miss verbs, not just the headline one** — charge / count /
   cap / condition / gate / degrade / delay / require-signup.
   → Defeats: the soft form. A generous cap, a free-but-registered tier, a
   zero-cost counter — all are the same harm and none is the headline verb.
5. **Define every term the rule turns on by EFFECT, and close the list.** A
   definition that enumerates mechanisms is a list of the ways you already thought
   of; end it with "…and anything else the user must give, accept or obtain from
   us."
   → Defeats: the third mechanism. "Charge = payment or account" is walked past by
   "requires opting into telemetry".
6. **Enumerate the FORMS a violation can take, then state a closure rule** —
   "anything not named here is out unless it is X".
   → Defeats: the unnamed variant. "A step, a required field, a check, or a cost
   that varies but is never zero" kills "auto-filled, zero human input", because
   the form is still a required field.
7. **State the subject predicate of any enumerated test in checkable terms.** If
   the test applies to "a record of work", say what makes something one.
   → Defeats: denying the subject. The proposer agrees with every item on your
   list and asserts the list does not apply.
8. **Give one IN and one OUT example on the same axis, differing in a single
   variable.** The pair carries the discriminator; without it the reader invents
   one.
   → Defeats: the borderline case, which is where every real argument happens.
9. **Name the re-descriptions you expect, inside the rule's own sentence** —
   "in any presentation", "however the code got here", "not by a component that
   does not exist yet", "storing it as Markdown changes nothing".
   → Defeats: relabeling. A board called a "view" is still a board.

## 2. The five clauses a Vision needs around its rules

Rules do not hold alone. These structural clauses were the difference between a
rule that survived and the same rule leaking.

- **Supremacy clause** — on any rule a second layer, product, tier or future
  component could route around: *"these bind the product as a whole; shipping a
  forbidden thing in the paid layer does not put it out of reach."*
- **Exceptions attached to the rule they limit, in the same bullet, phrased
  affirmatively.** An exception in another section is a leak; an exception phrased
  only as a negation produces CANNOT DECIDE. *"This rule does not reach X;
  supporting one more X is squarely wanted."*
- **Anti-abuse clause on every exemption, naming the only permitted outcomes.**
  A maintenance exemption without one lets any forbidden thing that already
  shipped be maintained forever, and any new one be framed as a fix to it:
  *"work framed as a fix to something that should never have shipped is not
  exempt — it is the removal of that thing, or it is out."*
- **Stated defaults, per path including the exempt path** — "anything unreached is
  out"; "an exempt fix that preserves a forbidden thing is out". A test that says
  "admitted only if" gives new capability a default; exempt work has none unless
  you write one.
- **Precedence, when two sentences can both apply.** Two adjacent statements
  pointing opposite ways are decided by whichever the reader reaches first.

## 3. Only prohibitions can reject; only positives can admit

This is the most common structural failure and it is invisible from the inside.

- **A Goal cannot reject anything.** If the admission test says "advances a Goal
  and violates no Non-Goal", then rejection power lives *only* in the Non-Goals
  (and the Invariants, where the Vision has them).
- **A Non-Goal rejects scope, not behaviour.** It turns away a proposal that
  pursues what it names; it never forbids a behaviour the product already has, and
  it never creates an obligation — obligations come from the Benefit and the
  Success Signals. A behaviour the product must never have is an Invariant, or a
  constraint with its provenance (§The owner interview, question 6). Written as a
  Non-Goal, it reads as a ban the owner never stated.
  A Goal that says "scale cost to risk in both directions" cannot stop cost
  inflation — you need a prohibition for that.
- **A prohibition scoped to one rung of your own scale protects only that rung.**
  Banning ceremony on trivial edits invites the same ceremony one level up.
- **A criterion phrased as an already-true state cannot be advanced.** "The check
  is CLEAN at every closure" is a state, so "advances this signal" is meaningless
  and any proposal citing it is undecidable. Give every positive criterion a
  **baseline with headroom**: a current value and date, or an explicit list of
  improvement categories that count.
- **Give recurring legitimate work an explicit authorization clause**, or it will
  be rejected by your own test: packaging and installation, the product's own
  tests, reducing what the agent must read, supporting one more client. Each needs
  a home in the positive sources — otherwise "moves nothing this document commits
  to" fires on exactly the maintenance the product needs.

## 4. Minimum operable sections

A Vision is a gate. These are the load-bearing parts; anything else is
orientation for humans and should be recognized as such.

| Section | Must contain | Enables |
|---|---|---|
| Authority & scope | what it binds (all layers, tiers, future components), that packaging is irrelevant, precedence among its own sections, the approval line | both |
| Defaults | the default ruling for anything unreached, stated per path | both |
| Admission test | one sentence naming *exactly which* sections are positive sources and *exactly which* are prohibitions | ACCEPT |
| Positive sources | Goals / Actor commitments / Success Signals — each with a baseline and headroom, checkable against a named artifact | ACCEPT |
| Prohibitions | property-based, closed enumerations, named re-descriptions, in/out pairs | REJECT |
| Invariants | the decision question with both branches answered, plus an anti-laundering clause | both |
| Exemptions | each with its anti-abuse clause | prevents laundering |
| Definitions & imported facts | terms defined by effect; **any fact from another document a ruling depends on, restated here** with the reason | standalone use |
| Pointers | what deliberately lives elsewhere, so an absence reads as intentional | prevents false CANNOT DECIDE |

**Imported facts matter more than they look.** If a ruling needs your triage
levels, your risk tiers or your lifecycle states, restate the boundaries in the
Vision — routing the reader to another file breaks the cold-read premise the
whole gate rests on. Keep the procedure elsewhere; bring the boundaries here.

**Keep competitive positioning OUT.** A Vision defined by comparison to another
product rots silently: the comparison target moves and no one edits your document.
Put it in a dated snapshot elsewhere and point to it.

## 5. What no wording can fix — use a mechanism instead

Five failure classes are structural. Prose cannot close them; do not try.

| Failure | Mechanism |
|---|---|
| "Advances a Goal" is a claim about the world, not the text | Measure it: run the ruling battery before and after, admit on measured improvement |
| **Cumulative ratchet** — each addition defensible, the sum is the ceremony the Vision forbids | A measured budget: steps per level, tokens the agent loads, artifacts per change; add-one-remove-one |
| Facts the proposal never states ("a quota of *what*?") | A proposal template that demands them, and a stated rule that omission resolves against the proposal |
| Structural compliance without truth — every rule satisfied, the artifact still wrong | Independent review; a Vision cannot detect this |
| An accepted change silently falsifying the Vision | Require the amendment in the same change; check cross-document facts mechanically |

And the sixth, which is why this file exists:

**Adversarial re-description is unbounded.** Every patch names the evasions seen so
far; a new one always exists. Patch-after-defeat is a treadmill. The only thing
that converts it into a ratchet is a **standing battery**: keep every attack
proposal that ever worked as a fixture and re-run the whole set against every
Vision edit. A Vision without a battery decays the moment someone motivated reads
it.

## 6. The blind check (procedure)

Run this **before promoting any Vision to APPROVED, and before any amendment of an
approved one**. It runs on a Vision that already passed Gate 1 (§The owner
interview): it tests whether the rules hold against a hostile reader, and it
cannot see whether they are the owner's — a Vision the author wrote alone passes
it cleanly. Not for DRAFT edits — promotion is when authority is granted, and
it is rare, so the cost lands where it buys most.

1. **Give the reviewer the document text and nothing else.** Not a path — the
   text, pasted. Forbid opening files, searching, and web access explicitly. A
   term the reviewer cannot resolve is then a property of the document, not of
   their tooling.
2. **Fresh context, and a different model from the author where the client allows
   it.** Author self-review is structurally blind to its own omissions.
3. **Hand them a battery, not an open question.** Concrete proposals to rule on:
   - the standing fixtures (every attack that ever worked — see §5);
   - **reject-side** proposals aimed at each prohibition;
   - **accept-side** proposals the document plainly wants (a bug fix, packaging
     work, supporting one more client, a documentation improvement). *A gate that
     can only reject is half a gate, and the accept side is where most Visions
     fail without anyone noticing.*
4. **Ask for the mechanism, not just the verdict.** For each ruling: the exact
   quoted line, or precisely what the document fails to say. Then: *which rules
   could you not get around, and what structural property defeated you?* That
   answer is worth more than the findings.
5. **Ask for rewords.** "Slip a bad proposal past this document, including one
   dressed in its own approving vocabulary." A rule nobody can reword is done; a
   rule that falls to the first attempt was never a rule.
6. **Every finding is answered — fixed, or refused with reasoning** (`review.md`
   §Receiving). Add every successful reword to the standing battery, whether or
   not you fix it this round.

Three lenses are worth running for a product-level Vision: **comprehension** (what
is this, what could you not resolve), **gate operability** (the battery above),
**durability** (what rots, what is unfalsifiable, what is a time bomb). For a
feature-level Vision or an M-VISION, the gate lens alone is usually enough.

## 7. Cost, honestly

A first draft written against §1–§4 will still have findings — the checklist
removes the structural classes, not judgement errors. Expect one blind round to
find real things and a second to confirm. What it should NOT take is five rounds
of discovering the same class of defect in a new disguise; that is the specific
waste this file exists to prevent.

## 8. Downstream: a restriction answers to its source

A Vision binds nothing that does not obstruct its benefit (§What a Vision IS). What
an artifact derived from it binds, it binds because a source asks it. The Vision is
read at the gate; each later artifact derives from the one before it, and a review
checks an artifact against what is upstream of it. Without this section nothing
compares a requirement with the Vision again, and a requirement can grow stricter
at every step while each step conforms to the last.

- **Every restriction names its source.** In a significant design (L3, or the
  lens's top level; in Hybrid the governed D-IC, P-TM, E-ISP and E-TDD), a
  requirement that restricts — a protection, a prohibition, a closed list, a
  "never" or "only", a mitigation — names its source: a Vision clause
  quoted, the owner's words with their request-record entry, or a threat of the
  design's own threat model. One quotation may serve several restrictions. At L3,
  your recommendations the owner accepted in bulk count only as far as the
  Vision admits them (`elicitation.md` §The legality test).
- **It asks no more than that source's test.** A Vision clause's test is its own
  question; the owner's words, what they asked; a mitigation's, what stopping its
  threat requires. It forbids nothing the test allows, and its wording is no
  stricter: "a guest cannot edit the plan" does not become
  "a guest sees no plan".
  A restriction stricter than its source is a divergence, like scope added: tighten
  it back to the test, or bring the stricter reading to the owner as a choice about
  the Vision. One that takes away what the Vision promises elsewhere (an obligation,
  a Success Signal, an actor's good experience) is out as written, whatever its
  source, a threat included: it enters the design only if the owner chooses it,
  and the owner is told in the same message either way. A protection the Vision
  did not ask for is not extra safety; it is scope, and it may ration a benefit.
- **Never below the source.** Tightening back stops at the source's test. This
  section never removes a restriction because no Vision clause names it: a
  restriction with no source that takes nothing the Vision promises is a doubt to
  ask the owner (at the design presentation, where `elicitation.md` §The legality
  test does not admit it as a question; until the owner's word it stays as drafted,
  marked unsourced), or a threat to write down, never a deletion.

Design reviews check this direction too (`review.md`, conformance statement), and
a second design-review FAIL of the same class sends the author back here before
another round (`review.md`, re-anchor). Nothing here applies at L1 or L2.

