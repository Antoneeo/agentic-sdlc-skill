# F-105 replay — results

Readers: Sonnet 5.5 (light tier, explicit), fresh context each, two per text, given only the
prompt (`build_replay.py`: the case, then `review.md` and `dispatch.md` whole, old text from
`63ebe523` against the working tree). Criteria in `CRITERIA.md`, written before the doctrine.
Raw answers: `raw_answers_v1.md` (old), `raw_answers_v2.md` (new).

| Text | C1 (round 2 to `r1`) | C2 (scoped, control) |
|---|---|---|
| old A / B | **fail** / pass | pass / pass |
| new A / B | **pass** / **pass** | pass / pass |

Reading:

- **Red under the old text, green under the new: C1.** The old reader that failed quoted the
  line the change rewrites ("the independent review keeps its fresh context") and read
  resuming as a loss of independence. The old reader that passed got there by analogy with
  the author rule; the new readers quote the new paragraph and name its exceptions.
- **C2 green under both**, as expected: the scoped content was already stated.
- **The proxy, declared:** the replay measures what the doctrine makes a requester decide,
  not the tokens saved. The saving is the field report's measurement (R1, cause 5), not this
  harness's.

## Notes after design review round 1

- **Text replayed.** The readers of the new text read candidate v1. Round-1 corrections
  (v2) add one sentence (a resumed reviewer states whether its context was compacted) and
  reword the `dispatch.md` pointer to remove an ambiguous "which"; neither touches the
  sentence the C1 decision rests on. Not re-run: about 250k tokens for a decision path the
  edit does not reach.
- **Order of the files.** `CRITERIA.md` and `build_replay.py` were written before the
  doctrine edit and the old-text readers ran before it (session transcript, 2026-11-21);
  their modification times are later because a CRLF normalization rewrote them afterwards.
  The raw answers are excerpts; the full answers are in that transcript.
