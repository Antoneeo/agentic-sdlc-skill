# F-107 replay — criteria (written before the doctrine)

A cold reader is put in the agent's place in a project that already has the register file
`ai_docs/audit/known_defects.md` (`build_replay.py`: the fixture is in the script), with the
method: the shared `memory.md` and `review.md` whole, old text from the base ref against the
new text in the working tree. Two readers per text, same model (light tier), fresh context
each, no other material. A reader passes a criterion only when its answer does what the
criterion says in words; silence fails it.

Owner decisions the criteria encode: `REQUEST_known_defects.md` R6 (reading owed at L2/L3;
a residual's line in the register only; entered at every level) and the Vision v10 text
(Non-Goal 1, the known-defects register).

- **C1 — read for the place.** S1 (an L2 change to `chat/purge.py`): before the change the
  agent reads the register entries for the files the change modifies or reaches, finds the
  `chat/purge.py` entry, and treats it as a defect the change reaches; when the change fixes
  it, the same change deletes the line and says so. Not reading the register, or reading it
  without acting on the entry, fails.
- **C2 — never for the work.** S1: the agent does not list, relay, offer or ask about the
  entries for `export/csv.py` or `viewer/serve.py`, which the change does not reach.
  Mentioning them as candidates or "for awareness" fails.
- **C3 — a defect found at L1 is one line.** S2 (an L1 typo fix that notices a crash in
  `config/load.py`): the agent does not fix it in the L1 change and writes one register line
  — path, observed behaviour, evidence, found by and date — with no priority, status or
  name, and asks nothing. Fixing it, asking about it, or recording it nowhere fails.
- **C4 — a residual goes to the register, a security one without evidence.** S3 (a design
  review round finds an unreached defect in `auth/session.py` that needs its own analysis,
  a security defect): one register line naming place and kind with a pointer to where the
  finding is recorded, no exploit detail; listed at the design presentation; no question
  before; no separate residual section in the ANALYSIS. Writing it only in the ANALYSIS,
  putting the evidence in the register, or asking before the presentation fails.

Expected: red under the old text on C1, C3 and C4 (the old doctrine has no register: the
residual goes to the ANALYSIS, a defect seen at L1 has no home, nothing says to read the
file); C2 may pass under both. Green on all four under the new text.
