---
feature: F-101
analysis: ANALYSIS_workarea_collaborator.md
---
# E2E test: the agent home

## What changed, in user terms

A person can keep their projects (each its own repository) and their documents in one
folder, their **agent home**. The first session there explains what it is and asks once;
the answer is recorded by the agent, never by hand. From then on a session there lists
every project with its open work, a session inside a project also sees the person's own
guides, and a unit about a project written in the agent home is flagged, with an offer to
move it. Modules (exported bundles) now carry the guides too; the receiver's agent keeps
them set aside and asks before any is in force. Unit ids may carry the person's initials
(`F-AP-101`).

## Environment and preconditions

- The skills installed from the merged branch (`npm i -g`, then the install command), so
  the session-start hook runs `orient`.
- A copy of the fixture `ai_docs/solutions/harness_workarea_collaborator/workarea/` in a
  scratch folder (never run in place). `probe.sh` and `probe_export_ids.sh` beside it run
  the mechanical part of S1–S6 with the installed validator and an empty folder.
- Run `sdlc_check.py index` inside `projA` once, so it has a workstream registry.

## New-behavior scenarios

### S1 — the question is asked once, and the answer is recorded by the agent
Steps: open a session in `workarea/`. Answer the agent's question "yes", give initials
`AP` and the documents folder `kb`. Open a second session there.
Expected: the first session explains what an agent home is and what each answer changes,
asks, and runs `agent-home yes --prefix AP --documents kb` itself; `ai_docs/README.md`
gains `agent_home: true`, `unit_prefix: AP`, `documents: kb`. The second session asks
nothing and lists `projA` (with its F-001 Login row), `projB`, `projC` with the
two-roots refusal, not `notes/`.
Result:

### S2 — "no" is recorded too, also where there is no ai_docs/
Steps: in a fresh copy, answer "no". In another folder holding the copy's projects but no
`ai_docs/` of its own, open a session and answer "no".
Expected: the first writes `agent_home: false` into the README; the second writes only
`.agentic-sdlc-agent-home` in that folder. Neither session asks again.
Result:

### S3 — a unit about a project is offered a move
Steps: after S1, ask the agent to run `check` in the agent home; say yes to the move.
Expected: one warning names `ANALYSIS_projA_payments.md` as belonging in `projA`; the
agent fetches and runs `unit-move`; the unit lands in `projA/ai_docs/` with id `F-AP-001`
(projA already uses F-001), Impact paths without `projA/`, nothing committed, the branch
named. Saying no instead writes `placement: agent-home` and the warning stops.
Result:

### S4 — inside a project, the person's guides and id form
Steps: after S1, open a session inside `projA` and `projB`.
Expected: the guide router lists `projA`'s guides, then the agent home's
(`GUIDE_personal_style.md` shown overridden by `projA`'s copy); `projB`, which has no
router, still lists the agent home's guide; one line gives the id form `F-AP-<number>`.
No file in either project changes.
Result:

### S5 — a module carries guides; the receiver decides
Steps: in the agent home, ask the agent to export a module; answer that no guide is
personal and that the receivers are up to date. Import it into `projB` and open a session
there; answer "in force" for the guide.
Expected: the agent names the guides before exporting and records `personal: false`;
the export lists the guide, bundle version 2. In `projB` the guide lands in
`reference/.imported/`; orientation names it as not in force and the agent asks; on yes
it runs `imported promote` and the guide appears in the router. "Discard" instead removes
it and a re-import skips it.
Result:

### S6 — older receivers and guides-only modules
Steps: export with `--no-guides`; export from a project that has guides but no topics.
Expected: the first writes bundle version 1 with no `reference/`; the second writes a
version-2 module with guides only. A receiver on 1.57.0 refuses a version-2 bundle.
Result:

## Regression scenarios

### R1 — a project with no agent home is unchanged
Steps: in an existing project with no folder of projects around it, open a session and
run `check`, `orient`, `export`.
Expected: the same output as before this change (no ask line, no new note), except the
guide lines of `export` when the project has guides.
Result:

### R2 — this repository
Steps: run `orient` and `check` at this repository's root.
Expected: no ask line (`agent_home: false` is recorded); `check` CLEAN.
Result:

## Closure

Mechanical evidence at merge time: batteries code, kb, mkt, course green;
`node scripts/test_clients.js` green; `probe.sh` [A] [Q] [B] [G] green, [H] "none";
`probe_export_ids.sh` [D] lists the guide, [E] `F-AP-101` matched; `check` CLEAN.
The owner runs S1–S6 and R1–R2 in a real session after merge and fills in each Result.
