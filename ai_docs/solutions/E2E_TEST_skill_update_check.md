---
feature: F-113
analysis: ANALYSIS_skill_update_check.md
---
# E2E test: Skill update check

## What changed, in user terms
At the start of a new session the agent says, once, that a newer release of an
installed skill of this family is published, recommends updating, and installs it
only if you say yes. Once a day your own npm asks its registry which releases exist.
You can turn the check off.

## Environment and preconditions
- A machine with Node, npm, Python and Claude Code; for S7 also a local Codex.
- The release under test installed from npm (`npm install -g @antoneeo/agentic-sdlc-skill@<version>`).
- To see a notice without waiting for a real release, install an OLDER release of one
  skill first (for example `npm install -g @antoneeo/kb-agentic-skill@1.42.0`), then
  install the release under test of the main package: its installer wires the hook.
- Machine state lives in `~/.agentic-sdlc` (`update-check.json`, `update-shown/`,
  `update-check-off`). Deleting `update-check.json` makes the next session start a check.

## New-behavior scenarios
### S1 — AC1: the notice appears once
Steps: 1. Delete `~/.agentic-sdlc/update-check.json`. 2. Start a new Claude Code session
in any folder and wait a minute. 3. Close it and start another new session. 4. Start a third.
Expected: the second session's first reply carries, once, the question "A newer release
of kb-agentic is published; I recommend updating. Update now? (yes/no)" beside whatever
you asked, and does not wait for your answer. The third session says nothing about it.
Result:

### S2 — AC6: never on a resume or after a compaction
Steps: 1. Delete `~/.agentic-sdlc/update-shown/` and start a new session to get the notice
pending. 2. Resume an earlier session instead (`claude --resume`), then run `/compact`.
Expected: neither the resume nor the compaction shows the notice; the next NEW session does.
Result:

### S3 — AC9 / FS9: yes installs exactly that release
Steps: 1. When the question appears, answer "yes". 2. Read the command the agent runs.
3. Start a new session; ask the agent which kb-agentic version it loaded.
Expected: the agent runs only `npm install -g @antoneeo/kb-agentic-skill@<newer>` and says
it loads in a new session; the new session's skill declares the newer version
(`~/.claude/skills/kb-agentic/SKILL.md`, `version:`).
Result:

### S4 — FS5: no stands until a newer release
Steps: 1. With a notice pending, answer "no". 2. Start two more new sessions.
Expected: the agent says nothing more and runs nothing; no later session repeats it.
Result:

### S5 — AC2 / FS8: off, on, status
Steps: 1. Run `python ~/.claude/skills/agentic-sdlc/scripts/sdlc_check.py update-check off`.
2. Delete `update-check.json`; start a new session. 3. Run `... update-check status`.
4. Run `... update-check on`.
Expected: off prints `update check: off`; no notice and no `update-check.json` is
recreated; status names `off`, the last attempt and the releases already shown; on
prints `update check: on`.
Result:

### S6 — AC3 / FS7: offline is silent
Steps: 1. Disconnect the network (or set `npm config set registry http://127.0.0.1:9/`
for the test and restore it after). 2. Delete `update-check.json`. 3. Start a new session.
Expected: the session starts without delay, no error or extra line appears, and
`update-check status` shows a last attempt with nothing found.
Result:

### S7 — R-c: Codex
Steps: 1. In a local Codex session, open `/hooks` and trust the update-check definition
("SDLC: check once a day for a newer skill release"). 2. Delete `update-check.json`,
start a new Codex session, then another.
Expected: either the second session carries the question (Codex sends a `startup`
source), or neither does — then record "Codex sends no startup source": residual R-c.
Result:

## Regression scenarios
### R1 — Session orientation unchanged
Steps: start a new session in a project with `ai_docs/`.
Expected: the orientation block (triage line, guide router, workstream registry, README)
appears exactly as before, once.
Result:

### R2 — Other hooks unchanged
Steps: in a project with guides, try an edit before declaring a level; then declare
`Level: L1` and edit.
Expected: the first edit is refused by the guide-verdict check, the second goes through;
the per-turn reminder line still appears on each prompt.
Result:

### R3 — Uninstall removes only this package's entries
Steps: run the package's `scripts/preuninstall.js` with Node, then read
`~/.claude/settings.json`.
Expected: the output lists "Removed the update check hook entry" among the others; hooks
of other tools stay; a reinstall does not re-add an entry you removed by hand.
Result:

### R4 — kb or marketing installed alone
Steps: on a clean machine install only `@antoneeo/kb-agentic-skill`.
Expected: one update-check entry in `~/.claude/settings.json`; installing the marketing
package afterwards adds no second one.
Result:

## Already covered by automated tests
- `scripts/test_update_check.py` (four distributions): AC1–AC8, lower installed version
  wins, hostile registry answers and state, exact npm arguments, a planted npm in the
  current folder, exclusive markers and lock, off/on/status, silence on every failure.
- `scripts/test_clients.js` (code, kb, mkt): wiring, opt-out, family dedup, attributed
  removal, Codex label and decoding, postinstall/preuninstall child processes.
- `ai_docs/solutions/harness_update_check/probe_e2e.py`: the shipped CLI against the real
  registry (E1–E6), detached check included; red under `--negate`.
