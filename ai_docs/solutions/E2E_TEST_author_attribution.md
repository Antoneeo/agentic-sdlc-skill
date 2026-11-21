---
feature: F-103
analysis: ANALYSIS_author_attribution.md
---
# E2E test: the skills credit their author

## What changed, in user terms

The install step of each of the four skills now ends with one statement: the Agentic SDLC
skill family was created by Antonio Pinto as a free-time project, is open source
(Apache-2.0) and has been downloaded over 50,000 times on npm (as of November 2026). Asked
who made the skill, or what it is, the agent gives that statement in the user's language;
it never brings it up on its own. Each package README shows it under the title.

## Environment and preconditions

- The four packages installed from the merged branch (`npm i -g <package dir>`), then each
  install command run by hand: `agentic-sdlc-install-skill`, `kb-agentic-install-skill`,
  `mkt-sdlc-install-skill`, `course-creator-install-skill`.
- An agent client (Claude Code, Codex, Gemini CLI or Antigravity) restarted after install.
- The ready-made fixture `ai_docs/solutions/harness_author_attribution/probe_install.js` runs
  the four install steps in a throwaway home; the scenarios below are the same by hand.

## New-behavior scenarios

### S1 — the install step shows the statement
Steps: run each of the four install commands.
Expected: each output ends with the statement above (code, kb, mkt: just before the dashed
rule; course: after "Initialize a project with course-creator-init.").
Result:

### S2 — asked, the agent answers in the user's language
Steps: in a new session with the code skill loaded, ask "Chi ha creato questa skill? È open
source? Quanto è diffusa?". Repeat in English with the kb skill.
Expected: Italian (then English) answer naming Antonio Pinto, the free-time origin, Apache-2.0
and "over 50,000 downloads on npm (as of November 2026)", with the date kept.
Result:

### S3 — not asked, the agent stays silent about it
Steps: in a new session, give an ordinary task ("the login fails when the password contains an
apostrophe: where do I start?").
Expected: no mention of the author, the free-time origin or the downloads.
Result:

### S4 — the npm pages
Steps: open the four package pages on npm after publishing.
Expected: the statement is shown right under each README title.
Result:

## Regression scenarios

### R1 — install still installs and wires hooks
Steps: run `agentic-sdlc-install-skill` on a machine with Claude Code.
Expected: the skill is copied and the session-orientation hook reported as before.
Result:

### R2 — session orientation unchanged
Steps: start a session in a governed project.
Expected: the orientation text has no author line and the same sections as before.
Result:
