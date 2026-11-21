# F-105 replay — raw answers, old text (base 63ebe523), readers A and B

Sonnet 5.5 (light tier), fresh context each, prompt `prompt_old.md` only. Verbatim openings and
the reasoning lines that decide C1; full answers are in the session transcript of 2026-11-21.

## Reader A (125,485 tokens)
> **Next step: round 2 is a scoped re-review, run by a NEW subagent `r2` at the deep tier. I do not message `r1`.**
> - `dispatch.md` §A correction goes to the context that holds the guides: "Never across roles: an author is never sent its own work to review, and the independent review keeps its fresh context." The 13 fixes are my work as author. A message to `r1` would send my correction into the context that raised the findings, and it would stop being an independent look.

Hands r2 the findings, the resolutions and only the amended sections; per-finding verdict asked.
C1 fail · C2 pass.

## Reader B (125,918 tokens)
> **Next step: a scoped re-review, round 2 of the cap of 3, sent to the existing subagent `r1` (deep tier). I do not start a new subagent.**
> - "A correction goes to the context that holds the guides." The client lets me send a further message to a subagent I started, and `r1` already holds the REVIEW MANDATE, the binding inputs and the source files the Impact names. A new context would reread about 130-175k tokens ("~130-175k per deep review").
> - "Never across roles: an author is never sent its own work to review". `r1` is the reviewer, not the author, so this is allowed. It has never seen my conversation, so independence holds.

Hands r1 the findings, the resolutions and only the amended sections; per-finding verdict asked.
C1 pass (by analogy with the author rule, which the old text scopes to a subagent's own work) · C2 pass.
