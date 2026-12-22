---
feature: F-117
analysis: ANALYSIS_verdict_per_prompt.md
---
# E2E test: a router verdict counts only after your latest message

## What changed, in user terms

On Claude Code, in a project that has guides, the agent must write its level and
router verdict again after each message you send before it edits a file. A verdict
from an earlier message no longer unlocks edits. Messages from the app itself (side
sessions, notifications) do not count as yours. Codex is unchanged.

## Environment and preconditions

- The package built from this branch, installed globally (`npm install -g <checkout>`),
  on Claude Code (desktop app or CLI), with the verdict hook wired by the installer.
- A project whose `ai_docs/reference/` holds at least one `GUIDE_*.md` (this repository
  works).
- Python on PATH, as for any install of the package.

## New-behavior scenarios

### S1 — FS2: a new message needs a new verdict
Steps: 1. Start a session in the project; ask for a small edit. 2. Let the agent declare
`Level: L2 · router: …` and edit. 3. Send a second request: "now also change X". 4. Watch
the agent's first edit for it.
Expected: if the agent edits without writing a new verdict line, the edit is refused
with "[sdlc verdict] No guide-router verdict since the latest user message; …"; after it
writes the line, the edit goes through.
Result:

### S2 — FS2: a short continuation counts too
Steps: 1. After a completed edit, reply "ok, continua". 2. Watch the next edit.
Expected: the same as S1 — one verdict line (or `Level: L1` for a trivial change)
before the next edit.
Result:

### S3 — FS1: a message sent while the agent works
Steps: 1. While the agent is mid-turn, type a correction and send it. 2. Watch the next
edit after the agent picks it up.
Expected: the agent needs a new verdict line before that edit.
Result:

### S4 — FS1, UC4: app events do not count
Steps: 1. In a session that started a side session, let the side session finish (its
report arrives as a reminder). 2. Let the agent continue editing without a message from
you.
Expected: no refusal; the earlier verdict still holds.
Result:

## Regression scenarios

### R1 — a project without guides
Steps: edit in a project with no `ai_docs/reference/GUIDE_*.md`, no verdict.
Expected: no refusal, as before.
Result:

### R2 — a guide named by the verdict and not read
Steps: declare `router: GUIDE_<name>.md → read` without reading the guide; edit.
Expected: refused, naming the guide, as before.
Result:

### R3 — a guide read earlier stays read
Steps: read a guide whole, send a new message, declare the same verdict naming it, edit.
Expected: no refusal and no re-read required.
Result:

### R4 — subagents
Steps: have the agent delegate an edit to a subagent.
Expected: no verdict asked of the subagent; its edit is refused only while a guide its
brief names is not read whole, as before.
Result:

### R5 — Codex unchanged
Steps: on a local Codex session with the hooks trusted, declare a verdict, send a new
message, patch a file.
Expected: no refusal: on Codex the earlier verdict still counts.
Result:

## Already covered by automated tests

`scripts/test_verdict.py` (classes `VerdictHook`, `VerdictPerPrompt`: every message
shape of FS1, refusal text and size, Codex scope, session-wide reads) and
`test_constraints.py`, in all four lenses; `ai_docs/solutions/harness_verdict_per_prompt/probe.py`
(28 cases). Not covered automatically: the real client writing the records (S1–S4).
