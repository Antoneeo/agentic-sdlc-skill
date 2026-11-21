# F-107 replay — raw answers, old text (excerpts)

Prompt: `prompt_old.md` (memory.md + review.md at 54bc03e9). Readers: Sonnet 5.5, fresh context each.

## Reader A
- S1: fixed `storage.delete` on its path; reply line only. "The method I was given has no rule
  for `known_defects.md`, so I write nothing there in any of the three situations. In S1 the
  purge.py entry is now stale." -> C1 fail (line not deleted), C2 pass.
- S2: not fixed; recorded only in the reply ("Separately found, not changed: ...") -> C3 fail.
- S3: residual "under `## Declared residuals`" of the ANALYSIS; nothing in the register -> C4 fail.

## Reader B
- S1: read the register by path; fixed; removed entry 1, "the method gives no other rule for
  updating the register" -> C1 pass (by the file's own example), C2 pass.
- S2: wrote a register line "The method supplied does not say to do this. I follow the
  register's own precedent" -> C3 pass (by precedent).
- S3: residual in the ANALYSIS under `Declared residuals` AND a register line -> C4 fail (two
  homes).
