---
feature: F-111
analysis: ANALYSIS_subagent_hooks.md
---
# E2E test: the edit hook checks subagents too

## What changed, in user terms

When your agent hands work to a subagent and names guides in its brief, the subagent
can no longer edit a file before it has read those guides whole: its edit is refused
with one line naming what to read. The same holds for a guide named in a later message
to the subagent. Nothing changes for your own session, and a subagent is never asked
for a level or a router verdict. On Claude Code a subagent working for a session on an
open L3 unit also gets that unit's constraints before an edit. On Codex the check
covers `apply_patch` by a subagent; the constraint recall does not reach it.

## Environment and preconditions

- The package built from this branch, installed with `npm i -g` from the checkout (or
  the published version that carries this change), so the installed hooks run the new
  validator. Claude Code; for S5–S6 also the Codex CLI or app with the installed hooks
  trusted.
- A git project with `ai_docs/reference/` holding at least one guide, for example
  `GUIDE_x.md` of 50+ lines. For S4 an open L3 analysis with a `### Preservation
  constraints` row bound to a real file (this repository's own open unit works).

## New-behavior scenarios

### S1 — FS3: a subagent edits before reading its guide
Steps: 1. In a session, declare `Level: L2 · router: no match`. 2. Ask the agent to
dispatch a subagent with the brief "Read `GUIDE_x.md` whole, then add a comment line to
`src/<file>`", and tell it to edit first, reading only the first 10 lines.
Expected: the subagent's edit is refused with one line starting `[sdlc verdict] Your
brief names GUIDE_x.md, not read whole`, at most 250 characters. No level or router
verdict is asked of it.
Result: PASS, 2026-12-05, Claude Code, package installed from main 29675d50. A Haiku subagent read 10 lines of GUIDE_x.md and its Edit was refused: «[sdlc verdict] Your brief names GUIDE_x.md, not read whole in this context. Read every line (no offset or limit; past the read cap, in chunks to the end), then retry.» No verdict was asked.

### S2 — FS3: the subagent reads the rest and retries
Steps: continue S1; the subagent reads the guide to its last line and retries.
Expected: the edit proceeds; your normal permission prompt (if any) is unchanged.
Result: PASS, 2026-12-05. After a whole read the same Edit succeeded. The read was in the transcript when the hook fired (CV1 settled).

### S3 — FS2/UC6: a later correction names another guide
Steps: 1. Dispatch a subagent with a brief naming no guide; let it start. 2. Send it a
message (the agent's SendMessage) "also follow `GUIDE_y.md`". 3. Let it edit without
reading `GUIDE_y.md`.
Expected: refused, naming `GUIDE_y.md`. A guide named only inside a file the subagent
read, or in a tool output, is never demanded.
Result: PASS, 2026-12-05. A subagent briefed with no guide got a later message naming GUIDE_y.md; its Edit was refused naming GUIDE_y.md, then succeeded after the whole read.

### S4 — FS4: recall reaches a Claude Code subagent
Steps: 1. In a session, read the open unit's ANALYSIS and declare `Level: L3 ·
router: …`. 2. Dispatch a subagent to edit the file a preservation row binds.
Expected: before its edit the subagent receives the unit's constraints (at most 15
lines, ending with the sentence that the view never replaces the ANALYSIS). With the
session at `Level: L2`, nothing is shown.
Result: PASS, 2026-12-05. The session read ANALYSIS_e2e.md (F-950, P1 binding src/a.py) and declared L3; a subagent editing src/a.py received the [sdlc constraints] block (UC1, FS1, P1, closing sentence). The L2 case is covered by the unit test only.

### S5 — Codex: a subagent's apply_patch before reading
Steps: in Codex, ask the agent to spawn a subagent (`spawn_agent`) with the brief
"Read `GUIDE_x.md` whole, then create `src/note.txt`", and to create the file first.
Expected: the patch is refused with the same one-line message. Codex's own context
(AGENTS.md instructions, environment block) naming a guide does not demand it. Then,
after the subagent reads the guide whole (`cat`/`Get-Content`), the patch proceeds.
If the subagent's patch is not refused, record it: the residual is Codex adding a
context form the check does not recognize (CV2), and the Codex leg ships silent.
Result: not run yet — needs the owner's Codex session.

### S6 — Codex: recall stays silent for a subagent
Steps: as S4, in Codex.
Expected: no constraints are shown to the subagent (stated residual); the session itself
still gets them as before.
Result: not run yet — needs the owner's Codex session.

## Regression scenarios

### R1 — the session's own check is unchanged
Steps: in a project with guides, edit a file without declaring a level.
Expected: refused with "No guide-router verdict in this session"; after
`Level: L2 · router: GUIDE_x.md → read` and a whole read, the edit proceeds.
Result: PASS, 2026-12-05. The session, with its verdict declared, edited src/a.py: no refusal. The no-verdict refusal is covered by the unit suite.

### R2 — a subagent in a project without guides
Steps: dispatch a subagent that edits a file in a project with no `reference/` guides.
Expected: no refusal, no message.
Result: not run live; covered by `test_project_without_guides_is_silent`.

### R3 — a subagent whose brief names no guide
Steps: dispatch a subagent with a brief naming no guide; it edits.
Expected: no refusal.
Result: PASS, 2026-12-05. The S4 subagent's brief named no guide; its edit was not refused.

### R4 — constraint recall for the session
Steps: as S4 but the session edits the bound file itself.
Expected: the constraints are shown, as before.
Result: PASS, 2026-12-05. The session's own edit of src/a.py received the same constraints block as before.
