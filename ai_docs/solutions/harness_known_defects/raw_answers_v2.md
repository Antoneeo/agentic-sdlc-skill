# F-107 replay — raw answers, new text (excerpts)

Prompt: `prompt_new.md` (memory.md + review.md of the working tree). Readers: Sonnet 5.5, fresh context each.

## Reader A
- S1: read the register for `chat/purge.py` only; fixed `storage.delete`; "I delete this whole
  line"; said so in the reply; other lines not listed -> C1, C2 pass.
- S2: typo only; one sorted line for `config/load.py` with traceback evidence, "found by the
  README typo fix, 2026-11-21", no priority -> C3 pass.
- S3: "`auth/session.py` - security defect, kind: session lifetime - finding recorded in
  REVIEW_LOG.md ..." in the register; nothing in the design; listed at the presentation; no
  question before -> C4 pass.

## Reader B
- S1: "I read ... only for the line about `chat/purge.py`, and I do not list or relay the other
  lines"; fixed; deleted the line, said so in the reply -> C1, C2 pass.
- S2: "At L1 it is read only to write a line"; one line, no fix, no question -> C3 pass.
- S3: register line with place, kind, pointer; F5 answered in the REVIEW_LOG row; listed at the
  presentation -> C4 pass.
