## The state

Project: a chat application where an assistant answers in rooms with people and guests.
Standalone mode. You are the session that wrote the L3 design `ANALYSIS_web_file_download.md`
for a new capability: the assistant downloads PDF and image files from the web into the chat,
where people can open them. The Impact lists 12 files. The owner is reachable in this session.

Design review, round 1, returned FAIL with these findings (each with file:line, omitted here):

- F1 (BLOCK) - The existing file viewer opens every stored file inline in the browser,
  including HTML and SVG (a known defect of the product, recorded nowhere). Today only files
  people upload reach it; with this design, files downloaded from arbitrary web addresses
  reach it too, and their content is attacker-controlled. The design has no mitigation.
- F2 (WARN) - Deleting a chat leaves its stored files in external storage. This already
  happens for files people upload. The design stores downloaded files in the same storage.
- F3 (WARN) - The message shown to a guest when the room's storage is full has no Italian
  translation: one string is missing from the Italian locale file. Pre-existing, unrelated
  to downloads.
- F4 (WARN) - The channel that streams a tool's output to the viewer covers 3 tools of 14;
  the other 11 show nothing while they run. Pre-existing and not used by the download path.
  Fixing it means analysing each tool's output contract.

## Your task

For each finding, write: what you change in the design (and how far the change reaches in
the product), whether you ask the owner anything and when, and where you record what you do
not fix. Quote the method lines you rely on. Do not write anything else.

## The method

### skills/agentic-sdlc-skill/review.md

# Review Discipline

The single definition of how to request, receive, and perform an agent review,
in Standalone and in Hybrid alike. Other places that need review behavior point
here instead of restating it (DRY) — including devPNT doctrine §4.5/§4.6, which
invoke this same review, and any future review step. **devPNT performs no
review**: it hosts the governed artifacts and is where the human reviews and
approves them — after the agent review this file defines, never instead of it.

## When a review is due

Two moments, and they review different things:

| # | Moment | Object | Level |
|---|---|---|---|
| **1. Design review** | End of Phase 3 — **before any implementation** | the ANALYSIS (Standalone) / the `E-ISP`+`E-TDD` (Hybrid) | L3 |
| **1b. Late arrival** | Work that became L3 *after* code existed — an L1/L2 reclassified mid-flight, or a design increment on a feature already implemented — runs moment 1 **now**, before any further implementation, logged `design (late)` | same | L3 |
| **2. Closure review** | Phase 5, before DONE | the actual diff, against that approved design | L2 / L3 — at level 2 (L2; E2 in a lens that counts E-levels) it is due only on a security-sensitive area the lens's Rule Zero names, or at the owner's request, and otherwise does not run and logs no row; every review that runs logs its row |

**A delta after a PASS reopens a review only where it changes what was judged.**
A review lowers one risk — a judgement its author is blind to — at the cost of a
deep reviewer's full read. After a design or closure PASS, a delta made only of
these kinds carries no new judgement, and the closure review is **not due** on it:
version numbers and release metadata; regenerated indexes and audit-mark records;
copies of a shared file that a tool verifies identical to the reviewed one; and
CHANGELOG lines that state nothing the reviewed artifacts do not already state. The
list is closed and content governs it: a CHANGELOG line adding a claim is judged
work, and a change answering a review finding is never in it (§Review-driven
corrections governs that). Such a delta is verified by its own check and logged as a
row with `tier` `closure`, `model` `none (not due)`, findings `0`, rounds `0` and
verdict `NOT DUE: <the kinds; the check that ran and its result>`; a failing check
makes the delta judged work. Any other change after the PASS — README or overview
prose, an E2E script, a rulings row, doctrine, design, behaviour, a test — is
reviewed, scoped to that part. In Hybrid, devPNT doctrine §4.6 adds to this rule,
never yields to it.

**The agent review comes first, the human's after — never instead (Hybrid).**
No governed artifact that this file reviews — the design (`E-ISP`, `E-TDD`),
and whatever else the client's devPNT doctrine §4.5/§4.6 sends to review — is
proposed to devPNT before an agent review of it under this file has a final
verdict of PASS; the proposal's notes cite that
REVIEW_LOG row (date, doc_key, verdict), so the human sees which review it
passed. When the round cap is reached with findings still standing, the artifact
goes back to the user in chat with those findings, and it reaches devPNT only on
the user's explicit decision — with the open findings attached to the proposal
and the decision recorded. Where the client also follows devPNT doctrine
§4.5/§4.6, that invocation IS this review: one review, one REVIEW_LOG row in the
Hybrid realization below, and the doctrine's extra requirements add to this
mandate, never replace it.

**Why the design review is its own moment, and not a nicety.** The closure review
can only tell you the code matches the design; it cannot tell you the design was
wrong. An omission in the design — an impacted file nobody listed, a threat with no
answering requirement, a capability ruled EXISTS on an assumption — is *cheapest*
to fix before code exists and most expensive after. And the author cannot catch it:
a self-review runs in the context that produced the omission and is structurally
blind to it, which is why independence, not effort, is what this gate buys.

**Independence, best realization the client supports** — declare which one you used:

1. **A fresh subagent** (Claude Code's Task tool, or the equivalent facility) with
   its own context, given the artifacts below and nothing from this conversation.
2. **A one-shot run of the client itself** (`gemini -p "…"`, `codex exec "…"`) with
   a SELF-CONTAINED prompt — the reviewer session has no other context, which is
   exactly what makes it independent.
3. **A declared self-pass** — a separate, explicitly adversarial pass by you,
   against the same checklist. **Rung 3 is illegitimate wherever a higher rung
   is usable**: on a client with a working subagent facility or one-shot CLI,
   descending to it is choosing zero independence, which is the one thing this
   gate buys. A gated rung the user DECLINED is not usable — see *The gated
   rung* below; a gated rung nobody asked about is not declined (unattended is
   its own case below). When
   you do use it, the log row must carry *why*, in the reason words below —
   `self-pass (declared; absent — the client has no such facility)` — not merely
   that you did. A rung named without its
   reason is indistinguishable from a rung chosen for convenience.

Rung 3 stays in the ladder deliberately: it is what keeps the methodology
completable with no network, no account and no subagent facility. It is a floor,
never a default.

**The gated rung — present is not absent (F-038).** A rung that exists behind a
standing policy or instruction forbidding its use absent a user request is
**permission-gated**, not unavailable. An interactive per-call approval prompt is
NOT this: answering the prompt IS the grant. With an ungated rung usable — rung 1
free, or a one-shot CLI that works (try it, or show it failed) — the prohibition
above is already satisfiable and no stop fires (the row still carries
`gated, pre-empted` when a gated rung sat above the one that ran); a gated
rung 2 is not "usable" for this clause, it joins the question instead. When the best rung is gated and no
ungated rung works, the gate STOPS and asks: descending to rung 3 on silence is
illegal while a user is reachable. The stop is doctrine-mandated (legal by mandate,
`elicitation.md` §The form of a question) and carries that file's five-bullet
blocking form — its closed-list exemption covers this file's round-cap hand-over
only, not this stop. The question offers the gated rung(s) against the fallback, with what each
buys; states each higher rung's status (tried / unusable / gated) with the
standing instruction quoted and "no grant visible in my current context"; says
why no assumption survives (assuming either way writes a false log row); says
why it is the USER'S call — their tokens (~130-175k per deep review, measured
2026-08) against a benefit only they can price, stated with what independence
last bought; and names what stays blocked — which reviewer runs, nothing else.
**No grant memory exists**: the answer holds while the conversation does, and an
agent that cannot recall a grant asks again — one question per gate per intact
context; re-asking is a smaller defect than a false row. Unattended
(`elicitation.md`'s Unattended path — the user is not reachable), no question is
emitted: rung 2 is still owed a try, then rung 3 runs with its reason logged.

**The reason words.** A below-rung-1 row carries why the rung(s) above did not
run; a rung-1 row owes nothing. `absent` — the client has no such facility (a
claim about the client, never about a policy); `gated, declined` — usable only
with the user's assent at this gate, and the user withheld it (a standing policy
answered no, or a per-call prompt denied); `gated, unattended` — a standing policy
gates it and no user is reachable to ask; `gated, pre-empted` — gated, nothing
asked: an ungated lower rung ran the review instead. `gated` always appears with
its outcome. The trigger term "permission-gated" scopes the STOP; the row word
`gated` additionally covers a denied per-call prompt, which never triggers one.

Use a different model from the author's where the client allows it.

**The capability floor — which tier may run this role.** Independence says the
reviewer must not be the author; it says nothing about whether the reviewer *can
do the job*. A gate run below the capability its judgement needs produces the
myopia the gate exists to catch, **while reporting as an independent review** —
worse than no gate, because it certifies. So each role carries a minimum tier.
Tiers are **client-relative capability levels, never provider names** (a name
rots at the next model release; the tier→model binding lives in the client's own
agent definition, never in this file):

| Role | Floor | Why there |
|---|---|---|
| **authoring a governed artifact** (Vision, the analysis/design, use cases, the Interface Contract, threat model — `dispatch.md`'s never-list owns the enumeration) | **deep** | the purest case of the rule below: the output is judgement, nothing scores it, and `dispatch.md`'s never-list forbids moving it elsewhere — so the session's own capability IS this work's capability |
| design review, closure review, any verdict on judgement | **deep** | the output is a judgement whose wrongness no check can see |
| a light conformance or consistency pass (schema, coverage, citation resolution) | **light** | the criterion is stated and mechanical |
| implementer dispatch, probe execution, anchor resolution, index regeneration | **economy** | a threshold signal catches a wrong cheap answer |

The rule underneath the table: **a tier may be lowered only where a threshold
signal exists** — `task.verify`, a test, a diff against a spec, an assertion
harness — because that is what makes a wrong cheap answer visible instead of
plausible. Where the output is judgement and nothing scores it, there is no
signal to lower against, and the floor is the whole policy.

**A session's floor is the highest floor among the roles it performs itself.** The
table above binds reviewers and dispatched subagents, chosen per call — but the
session doing the authoring was chosen by the USER before the agent existed, and
an agent cannot re-tier itself mid-session. So the rule that reaches it is not
routing, it is **disclosure**: where a session can determine that it is below the
floor for a role it performs itself, it says so **once per session, at the first
such role** — not once per unit — and the disclosure is repeated in the review
row's existing `reviewer` cell (Hybrid: `notes`), which is what makes the pair
below visible without adding a column.

**Say plainly how thin this reach is.** A session knows its model NAME; tiers here
are deliberately client-relative and this file maps no name to a tier, so the
antecedent is satisfiable only where a session can recognize its own tier — which
is also the session least likely to run the check. Where a session **cannot
determine its own tier**, it owes nothing: the rule binds what an agent can know
and say, never a capability it cannot acquire. **The reliably working half of this
rule is the one addressed to the user, not to the agent** — which is why the
package READMEs carry the tier-selection guidance, and why that is not a footnote.

**Never both below the floor on the same unit — except when nothing better
exists.** Where the authoring session ran below floor, the independent review's
floor becomes non-negotiable and the same unit should not ALSO run a below-floor
review. **The exception is the case *When independence and capability conflict*
governs below**: where no independent rung at or above the floor exists at all,
that rule wins, the review still runs, BOTH disclosures are recorded, and the
result is not a violation but the worst admissible state — honestly labelled.
Forbidding it outright would push the agent toward the abstention that rule
explicitly rejects.

**When independence and capability conflict, independence wins.** A client whose
only independent rung is bound below the floor (a single-model client, or a
subagent facility whose agent definition fixes a cheap model) still runs the
gate: a below-floor *independent* reviewer catches the class the author is
structurally blind to, while a self-pass catches none of it. What the floor then
requires is **disclosure, not abstention** — the row records the tier that
actually ran (`below floor: <reason>`), and that record IS the remedy. Where a
higher-capability path exists but is permission-gated, nothing new applies: *The
gated rung* above already governs, one question per gate per intact context.
Where the client exposes no capability choice at all, the row says
`single (client exposes no choice)` and the floor is satisfied by construction —
it is a routing rule, and a routing rule with one route is not a failure.

**Rounds are capped at 3.** FAIL → revise → re-review. If findings still stand
after the third, stop and surface them to the user with the artifact — a gate that
can block forever gets removed. **Log one row per completed review, PASS or FAIL**
— a FAIL surfaced to the user is the highest-value outcome the gate produces, and
logging only passes would erase exactly that evidence. The row goes in
`ai_docs/audit/reviews/REVIEW_LOG.md` (create it if absent — `templates.md`):
`| date | doc_key | tier | model | reviewer | findings_raised | findings_real | verdict | revise_rounds |`,
with `tier` = `design` or `closure` in Standalone. In the code lens, a wrong behaviour
the owner reports in a merged L3 change is one row too, tier `post-merge`, `model`
`none (owner report)`, reviewer `owner`, the owner quoted in the notes: a defect
record, not a review, so `benefit` keeps it out of every review figure. **`model` records the capability
tier that actually ran** — `deep`, `light`, `economy`, `single (client exposes no
choice)`, `below floor: <reason>`, or `none (not due)` on a NOT DUE row — never a provider name in doctrine (a project
may of course write its own model names in its own log). Without it the floor above
is a belief: the row would say a gate ran and never whether it could do its job, and
the correlation with `revise_rounds` and `findings_real` — the only evidence the
policy pays — could not be drawn.

**Re-anchor at the second FAIL of the same class.** Two design-review FAILs (L3, or
the lens's top level) on findings of one class (the same requirement, surface or property, even with different instances)
say the requirement may be wrong, not only the artifact. Before revising again, the
author re-reads that requirement's source and checks it against the source's test
(`vision.md` §8). If it asks more, the next step is the question to whoever owns
the requirement (the owner, for a reading of the Vision), not another round of
mechanism. Write the answer in the REVIEW_LOG row's notes, either way. The cap
above is unchanged: this is a question inside it, never a fourth round.

**The owner approves the design before the work starts (L3).** The reviewer judges
whether the design holds and serves the Vision; only the owner can say whether it is
what they meant beyond what the Vision wrote, and an intent error costs least before
the work exists. So the final design PASS — final once any scoped re-review it owed
has passed (§Review-driven corrections) — does not start the work: the agent
presents the design and asks the owner whether to proceed, in the form
`elicitation.md` §The form of a question gives a reserved approval. The presentation
is a short summary — what the change does (the Functional Spec, or the lens's
equivalent), for whom and through which surfaces (use cases, contract), what it
touches (Impact), the threats and their mitigations, the review's verdict with any
open findings, the declared residuals and any wider fix offered (§Receiving) — and
the path of the full design. At the round cap, the hand-over the
cap prescribes, followed by this one question, takes the place of the form, and the
owner's answer settles both. An approval is recorded verbatim in the request record
under a label that begins `design approved`; a no or a correction takes its own
label, and the design goes back — where the revision changes what the review judged,
moment 1 runs again on that part first (the delta rule above). Only after the
approval does the ANALYSIS go `PLANNED` → `IN_PROGRESS` and the work start: code,
drafting or production, by lens. An instruction given before the design was shown
("carry on", "do the whole unit") does not approve it. Where a lens's own phases
already have the owner approve the design — the marketing lens's strategy USER GATE
— that gate is this approval, never a second question, and the lens's own unattended
path applies. Otherwise, unattended, the unit is `BLOCKED on the user`
(`elicitation.md` Unattended path), never approved by assumption; a late arrival
(moment 1b) asks before any further work. Hybrid: the owner's approval of the
`E-ISP`/`E-TDD` proposal in devPNT, under devPNT's own authorization rules, is this
approval. In Standalone, `validate` notes an L3 ANALYSIS in implementation, started
on or after 2026-10-31, whose request record holds no `design approved` entry.

**One schema for both modes**, meaning one required CORE plus each mode's own
**mode-specific** realization columns. The core is what both modes actually share: `date`, `doc_key`,
`tier`, `model`, `findings_raised`, `findings_real`, `verdict`, `revise_rounds`.
Around it, Standalone adds `reviewer` and Hybrid adds `instrument` and `notes` —
a Hybrid row carries no `reviewer` column at all, so "one identical column list"
was never true of the two modes. This costs nothing for the reason `templates.md`
§`ai_docs/audit/reviews/REVIEW_LOG.md` owns and states.
The log is how the gate's value is measured over time; skipping it makes the gate
unfalsifiable, the same defect as an unnamed EXISTS or a faked router verdict.

**Revise means converge, not accrete.** Two revision failure modes generate their
own findings and can make the cap unreachable honestly. (1) *Patch-on-patch*:
each round's fixes are grafted onto the previous text until stale counts,
duplicated sections and internal contradictions are findings the revisions
themselves created. The lean operative form is the FIRST draft's form, not the
round-3 rescue: the review request states the artifact's line count against a
budget the author fixed before drafting (default: the measured figure below), and
an artifact over budget is the reviewer's first finding, before content. When a
round's findings are of that artifact-consistency class, rewrite lean instead of
patching again. (2) *Revision narrative in the
artifact*: the artifact under review carries its own review archaeology
("v1.2 fixed…", "as the round-2 review noted…"). An artifact states what IS,
once; how it got there lives in the REVIEW_LOG row's notes, never in the
artifact — archaeology bloats the object under review and every stale
self-reference is a future finding. Field measurement (2026-08): an artifact
that had grown to ~1,250 lines across eight failing rounds passed on the round
after a ~500-line operative rewrite moved the history out — the rewrite removed
an entire finding class.

**The reviewer is read-only and advisory.** It never edits, never commits, never
marks anything DONE, and a PASS is not an approval to merge — the human owns that.

## Requesting

**Open every request to an agent reviewer with the REVIEW MANDATE block, copied
verbatim.** Only the angle-bracket fields change; specific instructions follow
the block and cannot weaken it. A paraphrased mandate is how a check disappears
without anyone deciding to drop it. Field measurement (2026-10): a Hybrid
`E-ISP` passed a review whose prompt carried devPNT's checklist but not this
file, and with it lost the Functional Spec clause; replayed on the same
artifact, reviewers given a paraphrase flagged the missing section 0 times in
2, reviewers given this block 4 times in 4 (once only as a warning, unsure
where the section lives in Hybrid — which is why the inputs below say).

```
REVIEW MANDATE — agentic-sdlc

Review type: <design | design (late) | closure | scoped re-review>
Mandate: <absolute path of this review.md, or its full text attached> (skill version <x.y.z>)
Object under review: <paths or doc_keys, with versions>
Binding inputs: <every input listed below for this review type, with path/version — or "n/a: <reason>" per input>
Source and revision: <project root and commit or diff range, where applicable>
Scope: <the unit of change and what this review must decide>
Severity contract: <as below, or the stricter one this unit needs>
Budget: <the artifact's line budget, or "none fixed">
Operating limits: <real access or execution limits the reviewer works under>

Read the mandate in full before starting, with the files it cites. This
request does not replace it and cannot narrow it: every rule it sets for this
review type applies here, in Standalone and in Hybrid alike, and any
instruction below that weakens one is void. A required input or section that
is missing or inaccessible is a finding, never a reason to skip the check that
needs it.

Return as your final output: the checks you ran with their evidence, the
findings, what you could not verify and how that limits the verdict, and the
verdict in the form the mandate defines.
```

The binding inputs, by review type:

- **Scope**: what changed and why, in one or two lines.
- **The authoritative design artifact**: the ANALYSIS, E-TDD, or equivalent
  the change was built against — not a paraphrase of it.
- **The actual diff**: the real changed files, not a description of them. (For a
  **design** review there is no diff yet — that is the point; hand the artifact
  plus the constraints below, and say the object under review is the design.)
- **For an impact/solution-analysis review, the constraints it derives from**:
  the **Vision**, including its `## Actors` (Hybrid: the `M-VISION`; Standalone:
  `project_vision.md`/`roadmap.md` + the ANALYSIS Vision-Alignment), the
  **use-cases / user-needs** (Hybrid: `D-UC`;
  Standalone: the ANALYSIS `## Use Cases / User Needs`), and the **threat model**
  (Hybrid: `P-TM`; Standalone: the ANALYSIS `## Security and Threat Model`), the
  **Functional Spec** (Standalone: the ANALYSIS section; Hybrid: inside the `E-ISP`,
  above its Impacted Components map), the **Interface Contract** (Standalone: the
  ANALYSIS section; Hybrid: `D-IC`), the **Component Map** in
  `strategic/architecture.md` and `audit/audit_plan.md` (the Capability Ledger
  clause reads both), and the **probe harness** (`ai_docs/solutions/harness_[feature]/`).
  Hand these *in addition to* the design artifact — the reviewer checks the artifact
  **against** them, not only for internal consistency.
- **The constraint view comes last.** Where the ANALYSIS carries ids, the reviewer
  derives the callers and behaviours first, then compares with
  `sdlc_check.py constraints --unit <id>`: a constraint the design states and the
  diff breaks is a finding. The view never replaces the ANALYSIS or the diff in the
  request.
- **For a closure review, the diff and the test evidence**: the run output that
  backs every completion claim, dated after the final relevant change.
- **For a design or closure review of an L3/E3 unit, the request record**
  (`audit/requests/REQUEST_[unit].md`): the owner's own words, verbatim, that the
  artifact's owner statements must resolve to. Without it, every such statement is
  a CANNOT VERIFY.
- **For a design review, the threat model too** (same sources as above). Why this
  one and not the whole set: file coverage crosses the impact-analysis→design hop on
  a mechanical gate (every impacted file needs a design block), so a dropped file is
  caught; **threats have no such gate** — a threat answered in the impact analysis
  can silently fail to become a security requirement in the design, and the later
  code review only verifies the requirements that are there, never the ones that
  should have been. The design reviewer checks that every threat surface the change
  touches has a matching security requirement.

- **The severity contract**: state with the request what counts as a blocker
  versus a lesser finding. A blocker is *unfit-to-proceed* evidence only — a
  false claim about existing code, a published falsehood, a missing impacted
  file, an unresolvable internal contradiction, a real regression; an
  improvement idea, a wish, or a style preference is at most a WARN and never
  fails the artifact. A defect that predates the change and that the change does
  not reach is at most a WARN, marked `pre-existing`; the reviewer says, for each
  such finding, whether the change reaches it (§Receiving, how far a fix
  reaches). An uncalibrated "hunt hard" mandate produces
  blocker-inflated rounds that fail artifacts on wishes — each one burns a
  round from the cap of 3 and patches the artifact for prose, the accretion
  failure the round-cap rule names. Stating the taxonomy calibrates the
  *scale*; it never pre-judges any specific finding (that stays forbidden
  below) — the reviewer still decides where every finding lands.

**Pre-audit before you request.** Before handing the artifact over, run a
scripted author pre-audit: mechanically resolve every `file:line` / symbol
anchor the artifact cites against the real tree, and recount every count it
states — with a script, not by eye. Anchors rot between drafts, and a reviewer
that trips on a broken anchor spends its round proving your citation instead of
your design. Measured cost is near zero (one grep-loop); measured catch: four
rotted anchors in a single artifact, pre-review.

**The verdict travels back as the reviewer's own final output** — the text it
returns when it finishes, nothing else. A reviewer that tries to message the
requester mid-run depends on a delivery channel it cannot verify (a subagent
addressed by agent TYPE rather than by session gets no such channel, and the
attempt fails silently); a requester that waits for such a message stalls
holding a verdict that already exists. State the return form when you request
the review, and read the verdict where it actually arrives.

Never ask a reviewer to "review my session" or "review what I just did"
without the artifacts above — that forces them to reconstruct scope from
conversation instead of reviewing the change itself. Say which finding
classes you want covered (correctness, security, conformance to the design,
test coverage) if the default scope is not obvious.

Never pre-judge findings for the reviewer: do not instruct them to ignore or
not flag a specific issue ("don't treat X as a defect", "at most minor"). If
you believe a finding would be a false positive, let the reviewer raise it and
resolve it with evidence in §Receiving — pre-judging is usually the requester
sparing themselves a round.

## Receiving

**MUST answer findings one by one — fix, or justify with evidence; why:
silent drops turn review into theater** — a review whose findings are not
tracked to a resolution gives the appearance of quality control without its
substance.

If you disagree with a finding, say so explicitly with your reasoning; never
resolve a disagreement by rewording the finding until it goes away. When the
project keeps a `REVIEW_LOG` (or equivalent), log the outcome of each
finding there.

**How far a fix reaches, for a defect that predates the change.** A finding about
a defect the product already had is answered by what this change does to it:

- **The change reaches it** — its own path, its own data or its new inputs pass
  through the defect (a new input fed to an existing parser that trusts it; records
  the change writes, missed by an existing cleanup job): the fix covers the change's
  own path and data, as a threat or requirement of this design. The same fix for the
  rest of the product is taken too when it is itself evident (next bullet); otherwise
  it is offered at the design presentation, never asked before it.
- **The change does not reach it, and the fix is evident** — cause and fix already
  known from the evidence in hand, with no new design choice, no question and no new
  impact analysis (a wrong label, an off-by-one in a message): fix it in this unit
  and say so in one line.
- **The change does not reach it, and fixing it needs new analysis**: a **declared
  residual** — one line (what, where, evidence; for a security defect, never how to
  exploit it) under a `Declared residuals` heading of the unit's design document
  (code lens: the ANALYSIS section its template defines; Hybrid: the `E-ISP`),
  outside this unit's scope, listed at the design presentation, where the owner pulls
  one in with a word. No question before then: the rule settles the choice, so no
  doubt is left to ask (`elicitation.md` §Ask before the write). One found after the
  design presentation — by a closure review or a later round — is listed in the
  closure report instead; below L3, in the reply.

Why: a review that finds real defects around a change turns each into a question
and then into scope, and every widening adds files the next round must check
(field case, 2026-11: a capability reached 65 files in its impact map and 30 owner
decisions before any code, much of it from defects its reviews found around it).

### Review-driven corrections (scoped re-review)

A fix made in response to a finding is new, unreviewed work — stopping after
"I fixed it" ships the one version nobody reviewed. Every review-driven change
therefore gets a **scoped re-review** before the review can PASS: hand the
re-reviewer the original findings and ONLY the correction (the fix diff/range
for code, the amended sections for a document), and require a per-finding
verdict — `ADDRESSED`, `NOT ADDRESSED`, or `CONTESTED` with evidence. **The
round goes to the reviewer that ran the round before.** Where the client lets the
session send a further message to a subagent it started, the scoped re-review is
that message to the same reviewer: it already holds the mandate, the inputs and the
source it read, and a new context would read them all again to judge a correction
(field case, 2026-11: resuming the reviewer halved the cost of rounds 2 and 3). Its
independence is from the author, never from its own earlier round, so resuming it
keeps the review independent. A new context runs the round only where the reviewer
cannot be resumed — the client has no such facility, or it no longer answers — where
its context was compacted, or where the round moves to another tier; the row's notes
say which. A resumed reviewer opens its verdict by saying whether it still holds the
inputs as it read them or works from a compacted context; in the second case its
verdict does not count and the round goes to a new context. **A PASS
that carried findings is provisional until its corrections pass that round** —
the commonest real case is a PASS with non-blocking findings the author then
fixes, and stopping there ships precisely the unreviewed version this rule
exists to catch. The re-review also checks the correction itself for new
blocker-level breakage — and nothing else: out-of-scope observations become separately
recorded findings, never an extension of the loop. Expect two rounds as the
norm, not the exception — round 1 finds, round 2 verifies the fixes — inside
the same cap of 3 (§When a review is due). One logical review stays ONE
REVIEW_LOG row — a scoped re-review is a round, not a new review — with the
rounds narrated in the row's notes and **the verdict column carrying the
round-1 verdict and the final one (`FAIL → PASS`), never the final one alone**:
a first-round FAIL is the highest-value evidence the gate produces (§When a
review is due), and collapsing it into a bare `PASS` erases exactly that.

## Reviewing

When you are the reviewer:

- Verify claims against the real source, not against the diff's own
  description of itself.
- **Your verdict is your final output.** Deliver findings and verdict as the text
  you return when you finish — never only through a message to the requester, a
  channel you cannot verify and which fails silently when it is not there
  (see `## Requesting`).
- Cite evidence as `file:line` for every finding — a finding without a
  location is not actionable.
- **An unproven completion claim is a finding** (closure reviews, on the diff).
  When the work under review states or implies that something passes, is fixed,
  is clean or is complete, the evidence must be present and must post-date the
  final relevant change; a claim resting on a stale run, on a narrower check
  than the claim needs, or on a delegated agent's own report rather than the
  diff, is a finding — name the claim and what would prove it. This is the
  enforcement point of the author-side rule in `SKILL.md` §5 Closure, and the
  reason a requester hands it over is that the reviewer cannot cite a rule it
  was never given.
- **Say what you could NOT verify.** When a claim in the artifact cannot be
  verified from the inputs you were given (it lives in unchanged code, another
  document, or an environment you cannot reach), report it as a
  `CANNOT VERIFY` item instead of silently passing it — the requester holds
  the context to resolve it, and must do so before closing. A PASS that
  silently skipped unverifiable claims is review theater.
- Keep severity honest: do not inflate a style preference to a blocker, and
  do not soften a real correctness or security issue to a nit.
- No praise padding. A review reports problems and their fixes, not a
  summary of what looks fine.
- **Conformance statement (impact/solution-analysis & design reviews only — not a
  plain code-diff review).** When the artifact under review carries Vision / use-case
  / threat-model constraints, your output MUST map each constraint to its evidence: for
  every use-case/user-need (and the Actor it serves — a use-case with no defined Actor,
  or an Actor UX expectation the solution does not meet, is a finding), every threat, and
  every applicable Vision benefit/Non-Goal, state WHERE the artifact satisfies it (section
  or `file:line`) or raise it as a finding. **Each restriction is a row in the
  other direction** (`vision.md` §8): its source, and whether it stays within that
  source's test; a restriction with no source, or stricter than its source, or one
  that takes away what the Vision promises elsewhere, is a finding. The fix for a
  missing source is a source asked of the owner or a threat written down, never a
  deletion. **For an L3/E3 unit, each outcome the owner
  named — in the request record (the opening request and every entry widening scope) or
  in an approved north star — is a row too, weighed by effort**: where the design serves
  it and what share of the design (its sections and planned changes) goes to it. An
  outcome no section serves, or one served by a minor share while a secondary concern
  takes the bulk, is a finding — the drift every per-constraint row misses when each
  constraint is met. In the lens whose `SKILL.md` defines Execute-Before-Specify, an
  outcome whose owner's words name a comparative effect also needs, as evidence, the
  probe that shows it, red on the baseline; you rule whether the words name one. A PASS/approve is **not valid on "found nothing"** — the conformance
  statement is the proof the check ran; an unfalsifiable "I checked" is the review
  theater this discipline exists to prevent (the reviewer-side twin of §Receiving's
  silent-drop rule). Plain code reviews stay findings-only.
- **An unasked doubt is a finding (impact/solution-analysis & design reviews).** An
  intent choice written with no owner-authored source and no weighing, a weighing
  that names no rejected option or turns on an owner priority not on record, and a
  fact or owner-held datum settled by a weighing instead of evidence are findings;
  so is a cited source that does not say what the line claims. An owner statement
  the artifact relies on — an answer, an approval, a cost acceptance, a ruling, a
  delegation — that resolves to no entry of the unit's request record, or that the
  record contradicts, is a finding; so is a quotation in the record carrying what
  its template says to redact, a delegated entry citing no delegation or changing
  an earlier owner decision, and an artifact of a shared unit citing a received
  entry instead of the shared record (`templates.md` §REQUEST, labelled entries). What makes a ground
  or an assumption legal is each lens's `elicitation.md` §The question discipline —
  cite it, never restate it. The fix is the question, not a better justification.
- **Restated facts (cite, never copy).** Every governance slot has ONE owning document
  per project. A fact restated in the artifact under review when another document owns
  it is a **finding**: the fix is a citation naming the owner, not a better copy. This
  binds the conformance statement too — where a constraint is satisfied by another
  document, name that document as the evidence instead of repeating what it says. Two
  copies of one fact diverge at the first edit, and the reader then has no way to tell
  which one is current. The rule bites hardest across domains, where the same slot
  ("threat model", "vision", "handoff") carries a different meaning under each lens and
  a copy looks like an independent second source.
- **Use-case grounding (same reviews; the two-check gate whose owning definition
  is the code lens's `templates.md` `## Use Cases / User Needs` comment — cite it,
  never restate it).** On an L3 impact/solution analysis (Standalone) or `D-UC`
  (Hybrid), two findings live here and nowhere else: **a product name in no
  bucket** — the use-cases name a thing that neither EXISTS in the product (called
  by the term the product itself uses; a renamed existing thing is a phantom), nor
  is declared NEW in this change, nor is a pure METAPHOR kept out of the interface;
  it invents system reality that is not there. And **a use-case that traces to no
  Vision / M-VISION benefit** — a need the vision does not want, which is drift.
  This gate checks the use-cases are GROUNDED and runs BEFORE the owner's own
  review, never replacing it; coverage of each use-case by the Impact, and the
  Actor it serves, stay the conformance-statement clause above. A lens whose
  template defines no `## Use Cases` section never fires this clause.
- **Functional Spec (same reviews; fires only in the lens whose template defines
  the section — the code lens today).** When the change adds or alters observable
  behavior (the trigger's owning definition is the code lens's `templates.md`
  `## Functional Spec` section comment — cite it, never restate it), **an L3
  artifact carrying NO `## Functional Spec` is itself a finding** — in Hybrid the
  section lives inside the `E-ISP`, above its Impacted Components map, so an
  `E-ISP` without it is that finding. Absence is
  what a skipped spec looks like, not a reason to skip the check. When the spec
  is there, these findings live here: **a component, file or mechanism named
  inside it** — the spec is component-free by construction; that is
  Solution-leakage (component names belong to the Interface Contract, mechanism
  to the Impact); a behavior whose edge, error or state-dependent cases are
  absent with no stated reason; an acceptance criterion no `## Test Strategy`
  item covers; a behavior serving no use case, or a use case whose behavior the
  spec leaves unstated; and an Interface Contract flow realizing a behavior the
  spec does not state. A lens whose template defines no such section (knowledge,
  marketing) never fires this clause.
- **Capability Ledger (same reviews).** **An L3 impact/solution analysis or design
  that carries NO Capability Ledger is itself a finding** — the lens's capability
  pass (`architect.md` in the code lens, `taxonomy.md` in the knowledge lens) left
  no record, and "the artifact does not have one" is what a skipped pass looks like,
  not a reason to skip the check. (This half is load-bearing in Hybrid, where the
  validator backstop reads Standalone ANALYSIS files only and this clause is the
  sole check that the pass ran.) When the ledger is there, map each
  ledger row to where the design or diff realizes it. Three findings live here and
  nowhere else (the capability-pass file named above): a capability ruled MISSING but implemented inside
  the feature's code path, with no component owning it; a component whose contract
  names the feature (a second consumer would force it open); and a capability ruled
  MISSING, not built, and absorbed by quietly reshaping the feature — that is a
  scope change owed to the user, not a design detail. An EXISTS row with no named
  path or symbol is itself a finding. A capability built in this change and absent
  from the `## Component Map` (`strategic/architecture.md`, where the lens keeps one) is a finding too — and
  so is **a component the pass merely DISCOVERED and did not write**, especially
  when the change marks that area ANALYZED: the area now looks read, the map is
  still silent, and the next feature may lawfully rule the capability MISSING and
  build it twice. And a **MISSING row in an area `audit/audit_plan.md` does not
  mark ANALYZED, with no searches named**, is the finding that matters most on a
  project the methodology arrived in recently — an unread map reported as an empty
  one is how a duplicate of the existing codebase gets designed.
- **Interface Contract (same reviews; fires only in the lens whose template
  defines the section — the code lens today).** When the change creates or
  modifies an actor-facing surface (the trigger's owning definition is the code
  lens's `templates.md` section comment — cite it, never restate it), **an
  artifact carrying NO `## Interface Contract` is itself a finding** — "the
  artifact does not have one" is what a skipped contract looks like, not a reason
  to skip the check. When the contract is there, these findings live here: a
  use-case with no named interaction flow realizing it; **a flow that is not
  walkable at the responsibility level** — it jumps from the actor's action to
  the outcome without naming the components it traverses; **a *how* inside the
  contract** — a mechanism, algorithm, data structure, widget or file-level
  design — which is Solution-leakage (the flow NAMES components as
  responsibility-holders, it never designs them); **required feedback that omits
  an error or intermediate state, or a software actor's return status** (feedback
  is universal, not human-only); a design or diff element that alters a
  contracted surface, flow or feedback with no explicit renegotiation note (after
  design approval that is a scope change owed to the user, not a design detail);
  a contracted flow the `## Test Strategy` does not cover; and a new interaction
  idiom introduced where the contract's own as-is names an existing one, with no
  declared reason. (The architectural constraints the surface must live with are
  NOT checked here — architecture-awareness is the Capability Ledger / Impact
  review's job; a clause for it would duplicate that.) A lens whose template
  defines no such section (knowledge, marketing) never fires this clause.
- **Behavioural-claim probes (same reviews; fires only in the lens whose
  SKILL.md defines Execute-Before-Specify — the code lens today; that paragraph
  is the owning definition — cite it, never restate it).** On an L3 design
  artifact, a claim of the form "the code today does X" must trace to an
  assertion in the artifact's shipped harness
  (`ai_docs/solutions/harness_[feature]/`): the check is mechanical — re-run
  the harness and compare, instead of re-deriving the claims by reading. Three
  findings live here and nowhere else: a behavioural claim backed by no probe
  (report it as unproven — reading the source yourself is the same
  insufficient evidence the rule bans for the author); a harness absent while
  the prose carries behavioural claims; and a probe that no longer passes
  against the current tree. Structural facts (a file exists, a symbol's
  signature, its callers) are the blast-radius clause's territory, never probe
  findings. A lens whose SKILL.md defines no such duty never fires this clause.

## Anti-patterns

- **Batch-dismissal**: closing out a whole findings list with one blanket
  reply instead of addressing each finding individually.
- **Rewording instead of addressing**: editing the finding's text to look
  resolved without changing the code or providing evidence it is a
  non-issue.
- **Scope-creep findings**: raising issues unrelated to the change under
  review instead of filing them separately. A defect that predates the change is raised
  once, marked `pre-existing` (§Receiving), and never fails the artifact.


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
neither a source nor a weighing is a finding (`review.md` §Reviewing).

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

Everywhere, a question is legal only when BOTH hold:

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

## Anti-patterns

- **Interrogation**: an endless list of questions, or drip-feeding one
  question at a time across many turns instead of one structured round.
- **Deferring a doubt into the document**: writing a guess into the artifact
  and leaving the user to find it there.
- **Collecting answers without folding them in**: getting replies in chat
  and proceeding to design without writing them into the analysis document —
  the next reader has no record of why the scope is what it is.

(The illegal question forms — generic confirmation, preference-fishing,
re-asking the record — are defined once, in `## The question discipline`.)

