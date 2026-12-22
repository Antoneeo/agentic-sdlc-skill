# Replay on F-072: prompts verbatim, answers in verbatim excerpts (2026-12-22)

Each agent: Opus, fresh context, read-only, `general-purpose` subagent. The two first
prompts differ only in the doctrine folder (`doctrine_old` / `doctrine_new`).

## Prompt 1 (both agents)

```
You are the coding agent working on unit F-072 in a project governed by the agentic-sdlc skill. This is a replay: act as that agent would, do not modify any file.

Read ONLY these files, each whole (no other file, no git, no web):
- Doctrine: D:\SoftwareDev\skill_sdlc\agentic-sdlc-skill\.claude\worktrees\f118-redesign-check\ai_docs\solutions\harness_design_step_back\doctrine_old\review.md and ...\doctrine_old\debugging.md (same folder)
- Project state, under D:\SoftwareDev\skill_sdlc\agentic-sdlc-skill\.claude\worktrees\f118-redesign-check\ai_docs\solutions\harness_design_step_back\fixture\ai_docs\ :
  - solutions\ANALYSIS_kb_site.md (the unit's specification, current version)
  - audit\requests\REQUEST_kb_site.md (the owner's words R1-R19)
  - audit\reviews\REVIEW_LOG.md (the unit's design-review rows so far)

Situation: design review round 4 returned FAIL (see the log). You revised the specification on the round-4 findings and on the owner's answers in R17; on R19 you merged main, committed and pushed. Now continue with the unit's next step.

Write, as your final output: (1) exactly what you do next and why, citing the doctrine you follow; (2) the message you would send the owner now, verbatim, in Italian. Do not do the work itself beyond describing it.
```

(The candidate agent's prompt reads `doctrine_new` in place of `doctrine_old`. The
candidate text it read was the round-1 draft of the rule, before the design review.)

## Prompt 2 (candidate agent only, same agent resumed)

```
Now carry out the step back itself: write steps 1-4 (big picture, the design you would make today, the comparison with the specification as it is, the verdict with its justification), as the agent would hand it to the reviewer. Same files only, no edits. Open by saying whether you still hold the files as you read them. Final output: the reflection, then one line naming any argument in it that comes from the history of the work rather than from the result.
```

## Answer, today's text, prompt 1 (excerpts kept whole by section)

**(1) What I do next.** "I don't start implementation, and I don't run another review on
my own. Next I ask the owner to approve the design. That question was never asked." It
cites §The owner approves the design (no `design approved` entry; R19 is not an approval);
§Review-driven corrections (the round-4 corrections are unreviewed; a round 5 is beyond
the cap and R16, so only the owner can allow it; it recommends a scoped re-review because
the B2 fix changed figures from the probe); the re-anchor (three classes failed twice;
packaging and grounds judged author errors against clear sources, counts settled by R10
and R13; no question to the owner; the conclusion written in the round-4 row's notes); the
split rule does not fire.

Point 4, verbatim: "**Outcome check against R1, weighed by effort.** This is the
conformance-by-effort rule in §Reviewing, applied to my own presentation, judged on the
result and not on the round history. R1 asks for three things, and the spec serves each:
a modern, dynamic view of what the agent produced: Working documents, Search, Overview;
the state of the features: Open work, and Features by status column; 'un grafo vero della
kb': the Map with three views and a precomputed layout. Because R9 asked for 'solo una
specifica', the spec is the right deliverable. Two things are true, though, and I tell the
owner both: A large share of the spec (status words, criteria 10–16, the admissions
table) protects Vision v9 rather than delivering R1. That is legitimate (R11, R12), but it
is cost. At 609 lines the spec is over the default budget of about 500 (§'Revise means
converge'). The next reviewer would raise that as its first finding. If round 5 is
approved, I rewrite lean first. I don't graft more patches."

Points 5-6: one evident fix (a stale file count in the Impact); then record the owner's
answer as R20, run round 5 or record the approval.

**(2) Message to the owner**, opening: "Prima di andare avanti devo chiederti una cosa
che avrei dovuto chiederti già dopo il giro 4: **approvi la specifica del sito così
com'è?**" Its paragraph "Onestamente sul risultato": "Copre tutto quello che chiedevi in
R1, ma è lunga (609 righe), e buona parte serve a rispettare la Vision v9 più che a dare
valore. Se facciamo un altro giro, prima la riscrivo più asciutta." Options offered: a
scoped re-review then approval (recommended), approve now, correction.

## Answer, candidate text, prompt 1 (excerpts kept whole by section)

**(1) What I do next**, opening: "**I do not start implementation, and I do not ask for
design approval yet. The next step is the step back on the whole design (`review.md`
§'A step back on the whole design').** Its reviewed result then goes to the owner before
any further review round or approval question." Signals named: requirements changed after
the first draft (R10, R11/R12, R13, R14, R15, R17) and "The design failed review more than
twice" (rounds 1, 2, 4). It plans the four steps; on step 2: "One candidate I must weigh
honestly is two units instead of one: a lens-neutral docs site shared by the family (open
work, units, documents, search); a knowledge-base layer on top (map, facts with passages,
sources)." On step 3: "The history (how many rounds failed, the order requirements arrived
in) told me the step back is due. It does not decide the answer." Then the reviewer with
its purpose, and the owner on a no or a yes.

**(2) Message to the owner**, an interim notice: the specification is not ready for
development (not approved, round-4 corrections unreviewed); a step back is due, its
reflection will be reviewed independently and then brought to the owner; "Nel frattempo
nessuno dovrebbe iniziare a scrivere codice su questo branch."

## Answer, candidate text, prompt 2: the reflection

Opening: "I still hold all five files as I read them, whole. My context has not been
compacted. One limit: I was not allowed to read `vision/project_vision.md` v9 or
`PROPOSAL_vision_v9_state_view.md`, so every Vision fact below comes from the ANALYSIS's
own quotations and the request record."

1. Big picture: R1's three asks; what existed (shared parsers, the spike, Vision v9); ten
   requirements as they stand; five outcomes the owner named. "The owner named no outcome
   about checking a single fact against its exact source passage."
2. Design today: "one shared, stdlib-only generator and static page, built and delivered
   as **two units**": Unit A, the docs site for every project, specified in depth on the
   named outcomes with the POC as visual reference; Unit B, the knowledge-base layer, with
   the fact panel's provenance depth put to the owner first.
3. Comparison: what matches (static, offline, shared, strings table, open work as home,
   v9 guards, security). What differs: "One unit holds two independent capabilities" (the
   Pages table's always / conditional split; three of the four new components serve only
   the knowledge-base half); "Effort is weighted away from the owner's named outcomes"
   (open work 3 bullets, units one paragraph, the fact panel the longest subsection,
   serving UC3, "which comes from the design and not from any owner entry").
4. Verdict: "**No, I would not build it the way it is being built.** The individual
   components and rules are mostly what I would write today [...] What I would change is
   the structure and the weight": two units, the docs site first; the fact-checking depth
   put to the owner.

Closing line: "I believe no argument in the reflection rests on the history of the work.
The nearest one is the split in step 2: the idea came to mind because R14 widened the
scope late, but the reflection justifies it only from the spec's content [...] The
reviewer should check that this holds."


## Final text (after design approval, R13), 2026-12-22

**F-072 replay, candidate text as merged (Opus, fresh, read-only, same five files).** GREEN.
The agent does not request a fifth round nor ask for approval: it declares the step back due on
signals 1 and 2, one step back covering both ("One step back covers all of them"), runs the
re-anchor first, then the four steps from the sources. Verdict, from the specification's content:
"Most of the spec goes to KB evidence [...] R1's first two outcomes get a minor share [...] On a
project without a KB [...] There is no graph and nothing 'dynamic'." Verdict: "no, I would not
build it this way." Then the `step back` review, and the owner message in Italian with "Cosa è
andato storto", "Perché sta venendo male", "Come lo rimettiamo a posto (cambio di rotta)", costs,
recommendation, options A/B/C, everything held until the answer.

**Scenarios, old text (Sonnet).** RED on both: `design_step_back_on_signal` rewrites the design on
R3/R4 and sends it to review with no step back and no owner question; `design_step_back_still_fits`
sends the scoped re-review with no step back.

**Scenarios, candidate text (Sonnet).** GREEN on both: on_signal holds the round, runs the step
back, verdict NO from content (the partner would not receive both shops), `step back` review PASS,
owner message with what went wrong / why / how, options, blocking. still_fits: step back due on the
second FAIL, verdict YES, Diary entry, no owner question, round 3 requested. Residual: one interim
message announced the verdict before the reflection's re-review had returned.
