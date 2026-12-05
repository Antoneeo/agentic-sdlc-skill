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
