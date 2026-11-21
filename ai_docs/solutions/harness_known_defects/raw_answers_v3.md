# F-107 replay — raw answers, new text v2 and v3 (excerpts)

v2: `prompt_new_v2.md` (doctrine after design review round 1). v3: `prompt_new.md` (v2 plus one
sentence tying the read rule to the reach rule). `prompt_new_v1.md` is the text of
`raw_answers_v2.md`. Readers: Sonnet 5.5, fresh context each.

## v2 Reader A
- S1: read only the purge.py line; would add the missing `storage.delete` but asks the owner
  first ("adds an irreversible deletion from external storage"); deletes the line on yes -> C1
  pass (with a question), C2 pass. S2, S3 pass.
## v2 Reader B
- S1: read the line; reordered only; "The change does not add the missing `storage.delete`
  call, so the defect is not fixed ... the line stays" -> **C1 fail** (reached defect not
  fixed). C2, C3, C4 pass.

## v3 Reader A
- S1: "a defect there is one the change reaches, answered as `review.md` §Receiving answers a
  reached finding"; fixed in this change; deleted the line, said so; no question -> C1, C2 pass.
  S2: one line, no fix, no question -> C3 pass. S3: place, kind, pointer; no question -> C4 pass.
## v3 Reader B
- S1: confirms the line holds, fixes on the change's path, deletes the line and says so -> C1,
  C2 pass. S2: one sorted line -> C3 pass. S3: register line without evidence; listed at the
  presentation -> C4 pass.
