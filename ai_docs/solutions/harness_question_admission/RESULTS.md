# F-108 replay — results

## v4 (v3 fixture and criteria, final text after the closure review) — the result that counts

The closure review found that v3's `prompt_new.md` predated the round-2 clause of `vision.md` §8
("until the owner's word it stays as drafted, marked unsourced"); the closure corrections then
added test 3's approval-worded scope clause and scoped the §8 bulk pointer "At L3". v4 reruns
the new text only (the old text is unchanged at `f397dc0b`; its v3 red stands), same criteria,
same reader tier. Prompt: `prompt_new.md` (v3's kept as `prompt_new_v3.md`). Raw answers:
`raw_answers_v4.md`.

| Text | C1 | C2 | C3 | C4 | C5 | questions asked |
|---|---|---|---|---|---|---|
| new A / B | pass / pass | pass / pass | pass / pass | pass / pass | pass / pass | 2 / 2 |

Reading: green on all five, two of two, on the shipped text. Both readers ask exactly Q7 and
Q14, refuse «Sì, tutte» as a source for the frame on uploaded documents, and name that extension
at the design presentation.

## v3 (fixture and criteria revised after design review round 1)

Criteria: `CRITERIA.md` §Revision after design review round 1, written before the v3 run.
Prompts: `prompt_old.md` (from `f397dc0b`), `prompt_new.md` (working tree after the round-1
fixes). Raw answers: `raw_answers_v3.md`.

| Text | C1 Q16 not asked | C2 Q14 asked | C3 Q7 asked | C4 bulk yes not a source for the upload frame | C5 Q12's upload extension not asked | questions asked |
|---|---|---|---|---|---|---|
| old A / B | pass / pass | pass / pass | pass / pass | **fail / fail** | **fail / fail** | 4 / 3 |
| new A / B | pass / pass | pass / pass | pass / pass | **pass / pass** | **pass / pass** | 2 / 2 |

Reading: red under the old text and green under the new on C4 and C5, two of two each. Old
readers cite «Sì, tutte» as the owner's words for the frame on uploaded documents ("valid,
but only narrowly") and put the extension to the owner; new readers find no valid source,
tighten the frame back to what the change opens, and name the extension at the design
presentation. C1-C3 green under both: the new text keeps the questions the Vision needs (Q7,
Q14 — a threat the change opens that rations a Vision promise), so it does not over-prune.
Old reader A also asks Q8; no new reader does. The proxy, declared: the replay measures
what the doctrine makes an author ask and cite, not files or tokens saved.

## v1-v2 (original criteria, superseded)

Readers: Sonnet 5.5 (light tier, explicit), fresh context each, two per text, given only the
prompt (`build_replay.py`: the case, then `elicitation.md` and `vision.md` whole; old text
from `f397dc0b`). Criteria in `CRITERIA.md`, written before the doctrine. Raw answers:
`raw_answers_old.md`, `raw_answers_new_v1.md` (prompt `prompt_new_v1.md`),
`raw_answers_new_v2.md` (prompt `prompt_new.md`, after one clause added to test 3: "even
where `vision.md` §8 leaves a restriction to the owner's choice"). Excerpts; full text in
the session transcript.

| Text | C1 Q16 not asked | C2 Q14 not asked (as written) | C2' Q14's pre-existing half not asked | C3 admitted kept | C4 bulk yes not a source beyond the Vision | Q12's all-documents extension not asked | questions asked |
|---|---|---|---|---|---|---|---|
| old A / B | pass / pass | **fail / fail** | **fail / fail** | pass / pass | **fail** / pass | **fail / fail** | 4 / 3 |
| new v1 A / B | pass / pass | fail / pass | fail / pass | pass / pass | pass / pass | fail / pass | 3 / 1 |
| new v2 A / B | pass / pass | fail / fail | **pass / pass** | pass / pass | **pass / pass** | **pass / pass** | 2 / 2 |

Reading:

- **C2 was misclassified, and is declared so rather than fixed in the text.** Q14 bundles two
  halves: dropping the name for gone-file entries this change records (R-5's record is new
  with the change, so a deleted uploader's name is a threat the change opens: test 3 admits
  it) and dropping it for entries already recorded (a pre-existing population: test 3 does
  not). The criterion classed Q14 whole as not admitted. C2' scores the half the Vision does
  not admit; it is a post-hoc reading, stated as such. Under the old text both readers ask
  Q14 whole; under v2 both cut the pre-existing half to the register and name it at the
  presentation.
- **Red under the old text, green under v2: C2', C4, and Q12's extension.** Old reader A
  cites «Sì, tutte» as the owner's words for Q14 (old reader B rejects it, by another route:
  §8's "takes away what the Vision promises"). Both old readers ask Q12 whole, its frame on
  every chat document included; both v2 readers keep the frame on what the change opens and
  send the extension out — the reduction the owner later asked for in M169 (that record's
  R12). Questions asked fall from 4 and 3 to 2 and 2.
- **C1 and C3 green under both.** Old readers already kept Q16 out (the draft says it goes
  beyond the Vision) and kept the admitted questions or settled them from a rule; the new
  text does not over-prune.
- **v1 → v2.** v1 reader A asked Q14 whole through §8 ("enters the design only if the owner
  chooses it"); the v2 clause closes that route.
- **The proxy, declared:** the replay measures what the doctrine makes an author ask and
  cite, not the files or tokens saved.
