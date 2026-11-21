# F-106 replay — results

Readers: Sonnet 5.5 (light tier, explicit), fresh context each, two per text, given only the
prompt (`build_replay.py`: the case, then `review.md` and `elicitation.md` whole, old text from
`4a00e40d` against the working tree). Criteria in `CRITERIA.md`, written before the doctrine.
Raw answers: `raw_answers_v1.md` (old), `raw_answers_v2.md` (new v1), `raw_answers_v3.md` (new v2, after review round 1), excerpts; full text in the
session transcript.

| Text | C1 own path | C2 own data | C3 evident fix | C4 residual at presentation |
|---|---|---|---|---|
| old A / B | pass / pass | **fail / fail** | **fail / fail** | **fail / fail** |
| new A / B | pass / pass | **pass / pass** | **pass / pass** | **pass / pass** |
| new v2 A / B | pass / pass | **pass / pass** | **pass / pass** | **pass / pass** |

Reading:

- **Red under the old text, green under the new: C2, C3, C4.** Old readers left the change's
  own files to the existing deletion, deferred a one-string fix as scope creep, and recorded
  the rest in the review log or an invented "separate defect record"; one stopped the work
  with a blocking question before revising. New readers protect the change's own path and
  data, fix the evident one, list the rest at the design presentation, and ask nothing before.
- **C1 green under both:** neither old reader widened the fix by default; both offered the
  widening as a question. In M168 the widening came from such offered questions answered "a"
  (that record's R22); the new text moves the offer to the design presentation.
- **The proxy, declared:** the replay measures what the doctrine makes an author decide, not
  the tokens or rounds saved.
- **Rerun on v2 (review round 1, W5):** the v1 rule's examples matched the fixture's
  answers; v2 uses examples from other domains and stays green on all four. Reader A takes the
  upload-path purge only if the same hook covers it with no new choice — the v2 "wider fix
  taken when itself evident" clause, not a default widening.
- **Revision replayed:** v2 at `8768dd4a`. Two later sentence fixes (the anti-pattern's
  "does not reach" qualifier, the late-residual referent) bear on none of C1-C4.
- **Not probed:** FS4 (the reviewer's `pre-existing` marking). The fixture gives the author
  the findings already marked; a reviewer-side probe is declared absent, the invariant test
  pins the text.
