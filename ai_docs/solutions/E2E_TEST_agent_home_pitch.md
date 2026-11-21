---
feature: F-104
analysis: ANALYSIS_agent_home_pitch.md
---
# E2E test: what I can become

## What changed, in user terms

In a folder or repository with no `ai_docs/` anywhere near it, the first session copies
the author's speech, word for word in the person's language, then asks one question. In a
repository it asks whether to adopt the skills for that project; elsewhere it asks whether
to make the folder an agent home. Then it serves the request. A "no" is never asked again:
in a repository it is kept inside `.git/`, never committed. Asked "what do these skills
do?", the agent answers with the same speech.

## Environment and preconditions

- The skills installed from the merged branch (`npm i -g`, then the install command), so
  the session-start hook runs `orient`.
- A scratch folder outside any repository, with no `ai_docs/` above it.
- `probe.sh` (in `ai_docs/solutions/harness_agent_home_pitch/`) runs the mechanical part
  with the installed validator.

## New-behavior scenarios

### S1 — an empty folder
Steps: open a session in an empty scratch folder and write "ciao".
Expected: the first reply opens with the Italian section of `WHAT_I_CAN_BECOME.md`, word
for word. It names as installable any skill the speech mentions that is not installed. It
asks "vuoi che questa cartella diventi la tua agent home?", then answers "ciao".
Result:

### S2 — "no" is kept, and never asked again
Steps: in S1's folder, answer "no". Open a second session there.
Expected: the agent runs `agent-home no`, and `.agentic-sdlc-agent-home` appears in the
folder. The second session prints no speech.
Result:

### S3 — a repository with no ai_docs
Steps: `git init` a scratch repository holding `src/a.py`. Open a session in `src/` and
answer "no".
Expected: the speech plus the question about adopting the skills for this project. After
"no", `.git/agentic-sdlc-agent-home` holds `adopt: false`, and `git status` is clean. A
session in the repository top prints nothing.
Result:

### S4 — "yes" in a folder
Steps: in a new empty folder, answer "yes".
Expected: the agent runs the lens's init there, then `agent-home yes`. The next session
shows the normal orientation, with no speech.
Result:

### S5 — "what do these skills do?"
Steps: in any project that has `ai_docs/`, ask "cosa fanno queste skill?".
Expected: the Italian section of the speech, word for word, with no closing question.
"Chi ha fatto queste skill?" instead gives the `ABOUT.md` statement.
Result:

### S6 — silent where it should be
Steps: open sessions in a folder whose subfolder (depth 1 or 2) holds a project with
`ai_docs/`, and in a subfolder of a declared agent home.
Expected: no speech in either. At depth 1 the F-101 agent-home question appears instead.
Result:

## Regression scenarios

### R1 — a project with ai_docs is unchanged
Steps: open a session in this repository.
Expected: the normal orientation, with no speech.
Result:

### R2 — the F-101 agent home
Steps: repeat S1 of `E2E_TEST_workarea_collaborator.md`.
Expected: the same as before F-104.
Result:

## Closure

Mechanical evidence at merge time:
- the four batteries and `node scripts/test_clients.js` green;
- `probe.sh` as in `probe_after.txt`;
- `check` CLEAN.

The owner runs S1–S6 and R1–R2 in a real session after install and fills in each Result.
