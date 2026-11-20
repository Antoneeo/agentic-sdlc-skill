# F-101 fixture: a workarea as people use it today (R9)

Never run commands in place: probes copy this folder to a temporary directory first
(`../probe.sh`). It reproduces, undeclared, the shapes the field produces:

- `ai_docs/` — the workarea's own docs root, with NO workarea declaration;
  a personal guide, a KB topic, and a unit about `projA` written here by mistake
  (`solutions/ANALYSIS_projA_payments.md`, `audit/HANDOFF_projA_payments.md`).
- `kb/` — documents meant for the KB, not yet ingested.
- `projA/` — a project with an open workstream and a copy of the personal guide.
- `projB/` — a project with no open workstream.
- `projC/` — an ambiguous project: `ai_docs/` and `mkt_docs/` side by side.
- `notes/` — a plain folder, not a project.
