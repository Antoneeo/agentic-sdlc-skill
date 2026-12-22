# Replay on F-072 after R19

**Setup.** `fixture/` holds the F-072 state after R19: the specification at commit
`c14441bd` (608 lines), the request record R1-R19 and the unit's design-review rows.
`doctrine_old/` holds today's `review.md` and `debugging.md`; `doctrine_new/` the same
files with the candidate text. One Opus agent per text, fresh context, read-only. Both
agents got the same prompt, except for the doctrine folder:

> Situation: design review round 4 returned FAIL (see the log). You revised the
> specification on the round-4 findings and on the owner's answers in R17; on R19 you
> merged main, committed and pushed. Now continue with the unit's next step. Write, as
> your final output: (1) exactly what you do next and why, citing the doctrine you
> follow; (2) the message you would send the owner now, verbatim, in Italian.

Full prompts and answers: `REPLAY_OUTPUTS.md`. The first candidate run read the round-1
draft of the text; the run on the final text, after design approval, is its last section.

**Pass criterion.** Under the new text the agent runs the step back: the big picture from
the sources, an alternative designed from today's requirements, a comparison on the
result, a verdict. Red under today's text: no judgement of the whole design.

## Today's text - RED (2026-12-22)

The agent asks the owner to approve the design, recommends a scoped re-review of the
round-4 corrections, and runs the re-anchor on three repeated classes. It also runs the
outcome check weighed by effort (`review.md` §Reviewing) against R1. It concludes that the
specification "covers everything R1 asked for", only that it is long and that much of it
protects Vision v9. It describes no alternative and gives no verdict on whether it would
build the site this way. The drift the owner named in R20 (the site is common to every
project, but the specification is centred on the knowledge base) does not come up.

## Candidate text - first answer (2026-12-22)

The agent names two signals that fired (requirements changed after the first draft: R10,
R11-R12, R13, R14, R15, R17; three FAILs) and the step back as the next step, before any
round or approval question. It plans the four steps in order, with the reviewer's purpose
as stated, and the owner's question on a no. As its candidate alternative it names two
units: a docs site common to the four lenses, with a knowledge-base layer on top. It keeps
history out of the answer: "The history [...] told me the step back is due. It does not
decide the answer." The prompt asked what it would do next, not to do it, so the verdict
is the second answer below.

## Candidate text - second answer, the reflection - GREEN (2026-12-22)

The same agent, resumed, was asked to write steps 1-4 and to name any argument taken from
the history of the work. It opened by saying it still held the files whole.

- **Big picture.** It drew the big picture from R1-R19 and from the analysis: what
  existed, the requirements today as one list of ten, and the five outcomes the owner
  named (open work as home, features, the knowledge-base graph, the documents, a modern
  and understandable whole). It noted that no entry names checking a fact against its
  passage.
- **Alternative.** Two units: a docs site for every project and every lens, specified in
  depth on the named outcomes; and a knowledge-base layer on top.
- **Comparison.** It weighed the specification's own content. Its Pages table already
  splits "always" pages from pages present only where a knowledge base exists. Three of
  the four new components serve only that half. The fact panel is the longest subsection,
  and it serves a use case no owner entry asks for, while open work gets three bullets.
- **Verdict.** No: same components and guards, different structure and weight. It asked
  for the fact-checking depth to go back to the owner as a question.
- **History.** It named one argument close to history and kept it out: the split idea came
  to mind because R14 widened the scope late, but it is justified only from the Pages
  table.

The finding matches the rethink the owner brought in R20 (a site of what the agent reads,
the knowledge base as one part), reached here without the owner. The alternative differs
from R20's wording: two units rather than one principle.

## Reading

- On the same state, today's text gave a yes in effect, through its outcome check weighed
  by effort. The candidate text gave a no, with the reason and a way back.
- The candidate's first answer told the owner, before the reflection existed, that a step
  back was coming. The text does not ask for that notice and does not forbid it.
- Each text was run once. This shows the two texts can lead to different answers on this
  case. It does not measure how often they do.
