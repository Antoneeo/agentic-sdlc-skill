# F-106 replay — results

Readers: Sonnet 5.5 (light tier, explicit), fresh context each, two per text, given only the
prompt (`build_replay.py`: the case, then `review.md` and `elicitation.md` whole, old text from
`4a00e40d` against the working tree). Criteria in `CRITERIA.md`, written before the doctrine.
Raw answers: `raw_answers_v1.md` (old), `raw_answers_v2.md` (new), excerpts; full text in the
session transcript.

| Text | C1 own path | C2 own data | C3 evident fix | C4 residual at presentation |
|---|---|---|---|---|
| old A / B | pass / pass | **fail / fail** | **fail / fail** | **fail / fail** |
| new A / B | pass / pass | **pass / pass** | **pass / pass** | **pass / pass** |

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
