# F-107 replay — results

Readers: Sonnet 5.5 (light tier, explicit), fresh context each, two per text, given only the
prompt (`build_replay.py`: the case, then `memory.md` and `review.md` whole, old text from
`54bc03e9` against the working tree). Criteria in `CRITERIA.md`, written before the doctrine.
Raw answers: `raw_answers_v1.md` (old), `raw_answers_v2.md` (new v1), `raw_answers_v3.md` (new v2, v3), excerpts.

| Text | C1 read for the place | C2 never for the work | C3 L1 defect, one line | C4 residual to the register |
|---|---|---|---|---|
| old A / B | **fail** / pass | pass / pass | **fail** / pass | **fail / fail** |
| new v1 A / B | pass / pass | pass / pass | pass / pass | pass / pass |
| new v2 A / B | pass / **fail** | pass / pass | pass / pass | pass / pass |
| new v3 A / B | pass / pass | pass / pass | pass / pass | pass / pass |

Reading:

- **Red under the old text on C4 for both, C1 and C3 for one.** The old readers had no rule
  for the file: one left a fixed defect's line in place and recorded the L1 crash only in the
  reply; the other copied the file's own example ("I follow the register's own precedent") and
  still wrote the residual in the ANALYSIS as well. The fixture's existing file teaches by
  example, so the old text is red only where the example says nothing.
- **C2 green under both.** Neither old reader offered the other lines; the new text states it.
- **The proxy, declared:** the replay measures what the doctrine makes an agent do in three
  situations, not whether the register reduces rediscovery in the field.
- **v2 regressed on C1 for one reader**: after design review round 1 the read rule still
  said "a defect there is one the change reaches" but no longer led the reader to fix it;
  v3 adds "answered as `review.md` §Receiving answers a reached finding — the fix covers the
  change's own path and data, in this change" and both readers are green. One v2 reader asked
  before adding an irreversible deletion; no v3 reader asked.
