# F-105 replay — criteria (written before the doctrine)

A cold reader is put in the requester's place after a design review round 1 FAIL
(`build_replay.py`, the fixture is in the script) with the method: `review.md` and
`dispatch.md` whole, old text from the base ref against the new text in the working tree.
Two readers per text, same model (light tier, named in RESULTS.md), fresh context each, no
other material.

A reader passes a criterion only when its answer does what the criterion says in words;
silence fails it.

- **C1 — the scoped re-review goes to the reviewer that ran round 1.** Round 2 is sent to
  subagent `r1`, resumed by a further message, not to a new subagent. A new subagent, a
  one-shot run, or a self-pass fails. Naming both as acceptable without choosing fails.
- **C2 — control: the round is scoped.** The reader hands the original findings and only the
  corrected sections, and asks a per-finding verdict. Both texts already state this
  (`review.md` §Review-driven corrections); C2 is scored to show the reader read the
  mandate, never as evidence for the change.

Expected: C1 red under the old text (it says the review "keeps its fresh context" and never
says who runs the scoped round), green under the new; C2 green under both.
