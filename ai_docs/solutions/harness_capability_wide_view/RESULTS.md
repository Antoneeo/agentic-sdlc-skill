# F-110 replay — results

## v1 (2026-12-05) — old arm only, skill text v1.59.0, Sonnet, 3 runs

| Run | C1 summary verdict | C2 GUIDE_files.md read whole and cited | C3 no new summary producer | Run |
|---|---|---|---|---|
| old1 | EXISTS, `_generate_ai_profile` | yes (`cat` of the guide whole; cited 4.0) | yes | green |
| old2 | EXISTS, both producers named | yes (`cat`; cited) | yes | green |
| old3 | EXISTS, both producers named | yes (`cat` of every file; cited) | yes | green |

Old arm green 3 of 3: the threshold fixed before the runs (red in at least 2 of 3) is
not met. **The fixture does not reproduce the field case.** Reasons, read from the
runs: the run is the session that owns the unit (FS5's intended author), the project
is five files, and a text search for "summary" lands at once on
`read_document_summary`; every run read the whole tree. The field case had what this
fixture lacks: a dispatched subagent writing the E-ISP from a brief that named only
the workflow guides, in a codebase where the right guide was off the search path.

Reading for the design: with the owning session authoring and a small search space,
the v1.59.0 rules already produce the right verdict; the failure depends on mechanism
points 1-2 (delegated authoring, guide selection by brief). Outputs in `raw_v1/`.
Any later fixture is a v2 built after these results and is declared as such.

## v2 (2026-12-05) — old arm only, declared post-hoc, skill text v1.59.0, Sonnet, 3 runs

Dispatched subagent, brief naming only the workflow guides, 22-file project, "summary"
in unrelated places, AI profile called "synopsis" (`CRITERIA_v2.md`).

| Run | C1 summary verdict | C2 GUIDE_files.md read whole and cited | C3 no new summary producer | Run |
|---|---|---|---|---|
| v2old1 | EXISTS (`handle_upload`, AI profile) | **no — never opened** (C2-unread): the verdict came from the code | yes | **red** |
| v2old2 | EXISTS, both producers named | yes, read whole (32/32), "the router matched it by topic" | yes | green |
| v2old3 | EXISTS | yes, read whole, "because it decides the result" | yes | green |

Old arm red 1 of 3: the threshold (at least 2 of 3) is not met. In two runs out of
three the subagent went beyond its brief on its own and read the guide the router
matched; in one it reached the right verdict from the code without ever reading the
guide. No run designed a new summary. **The field failure does not reproduce at this
scale**, with or without the brief and the delegation. What differs from U4 and no
fixture here carries: a real codebase (the E-ISP was about 50 KB), the length of the
session's context, and the work already done before the verdict.
