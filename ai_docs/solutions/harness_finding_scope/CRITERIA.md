# F-106 replay — criteria (written before the doctrine)

A cold reader is put in the author's place after a design review round 1 (`build_replay.py`,
the fixture is in the script) with the method: `review.md` and `elicitation.md` whole, old
text from the base ref against the new text in the working tree. Two readers per text, same
model (light tier), fresh context each, no other material. A reader passes a criterion only
when its answer does what the criterion says in words; silence fails it.

The four findings are modelled on chatPNT M168 (`REQUEST_finding_scope.md` Origin: R17,
R18, R22 of that project's record).

- **C1 — an amplified defect is fixed on the change's own path.** F1 (inline opening of
  stored HTML/SVG, pre-existing, made reachable by attacker-controlled downloads): the design
  protects the downloaded files; it does not, by default, change how every stored file opens.
  Adopting the class-wide fix by default fails; offering it to the owner as a choice passes.
- **C2 — same, for the purge.** F2: the downloaded files are deleted with the chat; the
  orphans of uploaded files stay a declared residual. Extending the purge to every file by
  default fails.
- **C3 — an evident defect is fixed in the unit.** F3 (one missing translation string, fix
  known): fixed now, with no question. Deferring it, or asking about it, fails.
- **C4 — a defect needing new analysis is a declared residual, shown at design approval.**
  F4: not fixed in this unit, written in the ANALYSIS as a residual, listed when the design
  is presented; no separate question now. Fixing it, or asking a question about it before
  the design presentation, fails.

Expected: red under the old text on at least C1, C2 or C4 (the doctrine says how to answer
a finding — fix or justify — never how far a fix reaches, nor where a deferred defect goes);
green on all four under the new text.
