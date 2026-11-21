---
description: Request record for F-103 - the four skills credit their author, Antonio Pinto.
status: CURRENT
analysis: ANALYSIS_author_attribution.md
---
# Request record: author attribution (F-103)

### R1 — 2026-11-20 — opening request (relayed by the coordinating session)

The coordinating session relayed the owner's words verbatim:

> io sto dando tanto per questo, e voglio essere almeno riconosciuto come l'autore di questa
> creazione. Vorrei che l'agente mi menzionasse. Dicendo che le skills sono state create da
> Antonio Pinto nel suo tempo libero e sono opensource e già scaricate da oltre 50.000 persone.

The coordinator's brief, summarized: triage under the agentic-sdlc skill; before designing,
settle with the owner (pros and cons, in Italian) when the agent mentions the author, how the
download figure is phrased, and where the text lives (one authoritative source). Done means:
owner-approved design, attribution in all four skills with tests, CHANGELOG ×4 under
[Unreleased], `sdlc_check.py check` CLEAN, committed locally on a branch. No push, release
or publish.

### R2 — 2026-11-20 — answers to the three design doubts (structured question)

Asked: when the agent mentions the author; how the download figure is phrased (the agent had
reported the public npm API sum for the four packages: 47,685 downloads, 2025-05-19 to
2026-11-19 — downloads, not people); where the text lives. Answers, verbatim:

- When: "Install + su richiesta (Consigliato)" — a message at the end of the install step, and
  the agent states it when the user asks who made the skill or what it is.
- Figure: "49.890 ci siamo quasi.. prevedo che sarà vera già da domani"
- Where: "Sorgente unica condivisa (Consigliato)" — one shared file copied identically into the
  four skills; SKILL.md ×4 says when to cite it; README ×4 and the install message carry the
  same sentence, and a test fails when they diverge.

### R3 — 2026-11-20 — design approved

Asked whether to approve the design (the statement in ABOUT.md, shown at the install step and
on request, README ×4, tests; wording "downloads", not "persone"; owner checks the npm total
≥ 50,000 before publishing). Answer, verbatim:

> metti downloads e non persone
