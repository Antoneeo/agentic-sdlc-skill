---
id: F-103
feature: The skills credit their author
description: F-103 - the four skills state who made them (Antonio Pinto, a free-time project, open source, over 50,000 npm downloads as of November 2026) at the install step and when the user asks; one shared ABOUT.md is the single source, README and install message carry it, tests keep them equal.
status: COMPLETED
level: L3
start_date: 2026-11-20
end_date: 2026-11-20
domain: code
---
# Feature Analysis: The skills credit their author

**Level: L3 (user-visible behaviour in four distributions) · lens: code · router:
`GUIDE_skill_family_changes.md` → read (identical copies count once; behaviour change keeps
L3).** Request record: `audit/requests/REQUEST_author_attribution.md` (R1–R3). devPNT not used
for this repository: Standalone. Elicitation: the three open choices were put to the owner in
one structured set and answered (R2); goal and wording come from R1; design approved (R3).

## Objective

The owner, verbatim (R1): "voglio essere almeno riconosciuto come l'autore di questa creazione.
Vorrei che l'agente mi menzionasse." Before this unit the name existed only as metadata — `author:` in the
four `SKILL.md` frontmatters and in the four `package.json` — and nothing told the agent to
say it; the install step printed nothing about the author (probe: install run in a throwaway
home, `grep -c "Antonio Pinto"` = 0). After this unit, a person who installs a skill reads who
made it, and a person who asks the agent who made it gets the owner's statement.

## Feature Vision

Benefit (R1): the owner is recognized as the author of the family. Actors: the **installer**
(runs `npm install -g …` then `<pkg>-install-skill`, README §Installation) and the **user**
of an agent session who asks who made the skill or what it is. Non-goals, from R2's choice
"Install + su richiesta": the agent does not volunteer the credit in sessions, the session
orientation (`orient`) does not carry it, and nothing is written into the user's projects
(the rejected "once per project" and "every session" options). The project Vision is not
touched: this unit adds a credit line, not a capability of the method.

## Use Cases / User Needs

- UC1 — installer: after the install step, reads one paragraph naming the author, the
  free-time origin, the licence and the download figure. Names: install step — EXISTS
  (`scripts/postinstall.js`, bin `<pkg>-install-skill`).
- UC2 — user: asks the agent "who made this skill?" / "chi ha creato questa skill?" / "what is
  this?" and the agent answers with the statement, in the user's language. Names: SKILL.md —
  EXISTS; `ABOUT.md` — NEW.
- UC3 — reader of the npm/GitHub page: sees the same statement in the README. README — EXISTS.

Each traces to the benefit in R1. Grounding: no METAPHOR names.

## Functional Spec

- FS1. The statement is one paragraph, single source, in English:
  "The Agentic SDLC skill family (agentic-sdlc, kb-agentic, mkt-agentic-sdlc,
  course-creator) was created by Antonio Pinto as a free-time project. It is open source
  (Apache-2.0) and has been downloaded over 50,000 times on npm (as of November 2026)."
  "free-time project" renders the owner's "nel suo tempo libero" without a pronoun.
- FS2. The figure is stated as **downloads**, dated, never as people: npm counts downloads
  (CI and reinstalls included), so "persone" cannot be verified; a dated figure never turns
  false. The owner gave the current count (R2: "49.890 ci siamo quasi.. prevedo che sarà vera
  già da domani"); the claim ships only at the owner's release, by which time the owner
  expects it true — **residual for the owner: confirm the npm total ≥ 50,000 before
  publishing** (named in the merge brief). I take "downloads" over "persone": pro, the claim
  is checkable and true; contro, it is not the owner's word. The owner confirmed it at approval
  (R3: "metti downloads e non persone").
- FS3. The installer is shown the statement once per install run, for each of the four
  skills. When the statement cannot be read, the install shows nothing about it and still
  succeeds.
- FS4. Asked who made the skill or what it is, the agent answers with the statement, in the
  user's language, keeping the figure with its date. It never states it unasked.
- FS5. The project page each package publishes shows the statement verbatim.
- Acceptance: AC1 install output contains the statement (test, ×4). AC2 the README statement
  equals the single source, line endings normalized (test, ×4). AC3 the skill's entry file
  points the agent at the source (existing orphan test + new test of the line). AC4 the source
  is identical in the four (shared manifest). AC5 the source ships in each package (`files`).
  AC6 orient output unchanged (no orient edit; session-start battery green). AC7 replay
  (economy subagent, entry file + source only): asked in Italian who made the skill, it gives
  the statement in Italian with the date; given an ordinary task, it does not mention the
  author.

## Interface Contract

- Install output, `<pkg>-install-skill` / `postinstall.js` (as-is: client detection lines,
  then "To initialize a project…" and a dashed rule). To-be: a blank line and the statement,
  read from `ABOUT.md`, printed before the closing rule (code, kb, mkt) or after the final
  line (course, which has no rule). Same `console.log` idiom; no new idiom.
- Agent answer (as-is: no instruction; an agent may read `author:` from frontmatter if it
  thinks to). To-be: one `**Author.**` line in `SKILL.md` sends the agent, on the question, to
  `ABOUT.md`. Flow: user question → agent → `SKILL.md` line → `ABOUT.md`.
- README (as-is: title, what's-new region). To-be: an `attribution` region below the title,
  bounded by `<!-- attribution:begin -->` / `<!-- attribution:end -->`, same marker idiom as
  the existing `whats-new` region.

## Capability Ledger

| Capability | Verdict | Where |
|---|---|---|
| Keep one file identical across the four distributions | EXISTS | `scripts/shared_files.py` `SHARED_FILES` + `shared_manifest.json` + `test_drift.py` |
| Assert package-level facts from the shared battery | EXISTS | `test_skill_invariants.py` class with the NOTICE/LICENSE tests (package root = `SKILL_DIR.parents[1]`) |
| Assert install output in a stubbed home | EXISTS (code, kb, mkt) / PARTIAL (course) | `scripts/test_clients.js` runs postinstall as a child process in code, kb, mkt; course's battery calls `installOwned` only — its new test builds the stubbed home the way its `init` test does |
| Mirror a region from a source file into a README | EXISTS, not reused | `scripts/md_region.js` writes the what's-new region from the CHANGELOG; here a test equality is enough, the README region is hand-copied once and guarded |

## Guide check

Covered by a CURRENT guide: `GUIDE_skill_family_changes.md` (counting copies) — applied. No
high-complexity component is modelled here: no comprehension guide owed.

## Impact

| File (×4 unless noted) | Change |
|---|---|
| `skills/<lens>/ABOUT.md` | NEW, shared: heading, the statement inside `<!-- attribution:begin/end -->`, when to state it |
| `skills/<lens>/scripts/shared_files.py` | add `"ABOUT.md"` to `SHARED_FILES` (shared file) |
| `skills/<lens>/scripts/shared_manifest.json` | regenerated by `--update` |
| `skills/<lens>/scripts/test_skill_invariants.py` | NEW tests: statement region present; README region equal; `SKILL.md` line; `files` lists `ABOUT.md` (shared file) |
| `skills/<lens>/SKILL.md` | one identical `**Author.**` line near the top |
| `README.md` | `attribution` region below the title |
| `package.json` | `files` += `skills/<lens>/ABOUT.md` |
| `scripts/postinstall.js` | print the region read from `SKILL_SOURCE/ABOUT.md`, try/catch |
| `scripts/lib.js` | NEW `attributionStatement(skillDir)` → the region text, `''` on any failure; exported |
| `scripts/test_clients.js` | NEW test: helper returns the statement and `''` for a missing file; postinstall stdout contains the statement |
| `skills/<lens>/scripts/sdlc_check.py` (mkt: `mkt_check.py`) | profile `support_files` += `"ABOUT.md"` (`test_every_support_file_on_disk_is_declared`) |
| `CHANGELOG.md` | `[Unreleased]` entry |

### Preservation constraints

| # | Symbol | Consumers | Must stay true |
|---|---|---|---|
| P1 | `SHARED_FILES` (shared_files.py) | `test_drift.py`, `--update` | every entry exists in all four; manifest identical ×4 |
| P2 | postinstall.js output | `test_clients.js` existing assertions (wiring counts), users | existing lines unchanged; install never fails on the new block |
| P3 | `test_support_files_wired`, `test_every_support_file_on_disk_is_declared` | battery | every `*.md` beside SKILL.md referenced by SKILL.md and declared in the profile |
| P4 | orient output / budget (`ORIENT_MAX_TOTAL_CHARS`) | session-start hook | untouched |

### Populations at rest

None of the triggers fires (no invariant moves read/write time, no migration ban, no column
format, no redact/filter/authorize function touched). Already-installed skills get the line at
their next install step.

## Security and Threat Model

- T1 — a false or stale public claim: mitigated by the dated "downloads" wording (FS2) and the
  owner's pre-release check (residual, merge brief).
- T2 — a credit line felt as advertising in users' sessions: eliminated by construction (FS4
  "never volunteers"; no orient line, R2).
- T3 — install broken by the new block: try/catch, nothing printed on failure (FS3, P2).
- T4 — copies drift (README says one thing, install another): AC2, AC4, test-guarded.
No external input, no network, no filesystem write beyond existing install behaviour.

## Action Plan

1. Branch `feat/author-attribution` in its own worktree (F-101 files on main untouched).
2. RED: invariant tests + `test_clients.js` test in the code lens; run, see red.
3. `ABOUT.md`, `SHARED_FILES`, SKILL.md line, README region, `files`, postinstall (code lens);
   GREEN.
4. Copy shared files to kb/mkt/course; per-distribution SKILL.md, README, package.json,
   postinstall, test_clients.js (course: a new stubbed-home child-process test, as its `init`
   test); `shared_files.py --update` ×4. The probe's needle and AC1 follow FS1's wording: a
   reword of the statement updates both.
5. Full batteries ×4 (Python + node), CHANGELOG ×4, closure docs, `index`, `check`, commit.

## Test Strategy

Python battery ×4 (`python -m unittest discover -s scripts -p "test_*.py"` in each skill
dir) and `node scripts/test_clients.js` ×4. Harness `harness_author_attribution/`:
`probe_install.js` runs the four install steps in a throwaway home — baseline red (4/4
MISSING), green after. AC7 replay prompts and their baseline/after answers are recorded in
`harness_author_attribution/REPLAY.md`.

## Diary / Current State

- 2026-11-20 — Request recorded (R1), three doubts answered (R2). npm API: four packages sum
  47,685 downloads (2025-05-19..2026-11-19); owner reports 49,890.
- 2026-11-20 — Design review PASS (8 WARN fixed, scoped re-review PASS); owner approved (R3).
  Implementation on `feat/author-attribution`: the two files the review had not listed — the
  `lib.js` helper and the profile `support_files` declaration — added to the Impact.
- 2026-11-20 — Closed. Python batteries code 700, kb 1032, mkt 716, course 706 green;
  `test_clients.js` 77/53/53/5 green; `probe_install.js` 4/4 SHOWN (baseline 4/4 MISSING);
  AC7 replay green on both cases. Closure review PASS (3 WARN: two test-env stubs fixed, diary
  updated; CV npm total left to the owner). Open for the owner: merge, and confirm the npm
  total ≥ 50,000 before publishing.
