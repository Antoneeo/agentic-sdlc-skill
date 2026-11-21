---
id: F-104
feature: What I can become (offer in a folder with no ai_docs)
description: F-104 - in a folder where the agent finds no ai_docs, neither its own nor in a project below it, the agent explains what the agentic skills let it become, offers an agent home or adoption, asks once and records the answer.
status: COMPLETED
level: L3
start_date: 2026-11-21
end_date: 2026-11-21
domain: code
---
# Feature Analysis: What I can become

**Level: L3 · lens: code · router: `GUIDE_hooks.md` (orient is the SessionStart command),
`GUIDE_shared_project_memory.md` (docs-root discovery), `GUIDE_skill_family_changes.md`
(copies in four distributions) — each to be read whole before design.** Request record:
`audit/requests/REQUEST_agent_home_pitch.md` (R1–R12). Builds on F-101 (merged, `e38d09c2`):
the agent-home ask, `agent-home yes|no`, the `.agentic-sdlc-agent-home` marker.

## Objective

Today a session opened in a folder with no `ai_docs/`, and no project with one below it,
says nothing: a person who does not know the skills never learns what the agent could
become for them (R1). In that case the agent explains it, in the owner's words (R2–R4),
offers to start (an agent home in a documents or empty folder, adoption of the skills in a
code repository), asks once, records the answer and never asks again (F-101 R13, R14).

## The text the agent says

The owner's approved speech (R2, R4, R8, R10) lives in one file, `WHAT_I_CAN_BECOME.md`,
in each skill (Italian and English sections). It is not repeated here.

## Feature Vision

Serves the Vision's personal-agent thesis (F-101 R18): the person meets the agent home
the first time an agent opens in a folder that is not yet one, instead of never hearing
of it. Success: in an empty folder, a documents folder or a code repository with no
`ai_docs/`, the first session explains and asks; the second, after any answer, is silent.
Non-goal: no change for any folder that has a docs root, holds a project, or lies in a
declared agent home.

## As-is (measured 2026-11-21, main `e38d09c2`)

`orient` prints nothing, rc 0, in an empty folder, a bare git repository with one source
file, and a folder with one note. Mechanism: `cmd_orient` resolves the root with
`find_project_root()` (no docs root up the tree: the working directory itself); with no
document read, the early branch prints only the F-101 ask (folder holding projects) or the
set-aside line, and both are empty here.

## Design (round 2)

**Which folder the question is about** (review round 1, B1). `offer_subject(root)`, where
`root` is the orientation root (`find_project_root()`: the working directory when no docs
root is above it):
- **Repository.** `repo_top(root)` walks up from `root` looking for a `.git` entry (folder
  or file), filesystem reads only (no subprocess, S1). It always examines `root` itself,
  then each parent; it stops before entering a parent listed in `GIT_CEILING_DIRECTORIES`
  (as git does: a ceiling applies only to ancestors), at the filesystem root, and after 32
  levels. If it finds one, and that folder is not the person's home directory, the
  question is about the repository: "adopt the skills for this project".
- **Folder.** Otherwise (no repository, or a repository whose top is the home directory, a
  dotfiles repository), the question is about `root` itself: "make this folder your agent
  home". Per folder (R9).
- **Never the home directory itself.** When S is the home directory, no offer: a "yes"
  there would make `~/ai_docs` the docs root of every folder below it (`find_project_root`).
  `Path.home()` failing counts as "no offer" (fail open, S5).

**When the offer fires** (`agent_home_offer_line(root)`). It is None whenever
`agent_home_ask_line(root)` is not None (round 2, N1: the two never print together).
Otherwise all must hold, checked in this order so the cheap reads come first and the
scan is paid only by a folder that has never answered (N2):
1. no "no" recorded for S (`offer_declined`, below);
2. `docs_root_at(S)` is None (an ambiguous root is a refusal, never an offer);
3. no ancestor of S declares `agent_home: true` (W3: replaces the parent-only
   `agent_home_of`; a folder anywhere inside a declared home is served). Bounded by 32
   levels only, never by the git ceiling (N5);
4. no docs root below S: `docs_root_below(S)` scans subfolders to depth 3 (W2; F-101's
   projects are depth 1, a folder like `D:\SoftwareDev\group\project` is depth 2–3). It
   skips hidden folders, `node_modules`, links and junctions (`_memory_safe`), and visits at
   most 2,000 folders: reaching the cap counts as "found", so a huge tree (a home directory)
   stays silent rather than slow.

`offer_declined(S)` reads, for a repository, the `adopt: false` line of the marker in its
common git dir; for a folder, the `agent_home: false` line of the F-101 folder marker in S.
One marker file may hold both lines, and each reader matches only its own key: an
adoption "no" never silences a later F-101 question (round 3, R3-2). No answer about one
folder reaches another (B1).

**One predicate for "repository top" (R3-3).** `repo_top(root)`, with its home-directory
exception and the S2 validity check, is the only function the offer, `agent_home_decl` and
`cmd_agent_home` use to decide whether a folder is a repository top, so the reader and the
writer can never disagree. A test pins a home directory with a dotfiles repository and
projects (folder marker written and read). With the hook, conditions 2 and 3
are usually already settled by `find_project_root`; they are kept for `--root`.

**Where the text lives (R7, R8, R10).** One shared file per skill, `WHAT_I_CAN_BECOME.md`,
copied identically ×4: the owner's approved speech in an Italian and an English section,
plus a table of the npm packages of every skill it names (agentic-sdlc, kb-agentic,
mkt-agentic-sdlc, course-creator, distill), not spoken. The agent copies the section in the
person's language word for word; for another language it translates the English section
faithfully. The figure reads "over 50,000 times on npm (as of November 2026)", as
`ABOUT.md`, which now names this file as its one unasked exception (R8); a test asserts the
figure and date agree.

**What it prints.** One `[what I can become]` line in the early branch of `cmd_orient`.
Fixed text, plus two values from trusted sources only (S4): the absolute path of the
running skill's `WHAT_I_CAN_BECOME.md`, and the installed family lenses
(`installed_sibling_lenses()` plus the running one). No folder or repository name is
printed. `distill` is not a family lens, so the line tells the agent to check its own skill
list for it (W1). The line tells the agent to:
- act only when a person is in the conversation; in a headless or delegated session, say
  nothing and record nothing (W6);
- copy the section at the start of its first reply, then serve the person's request;
- name a skill the speech mentions but that is not installed as installable, with its
  package from the table, never as available;
- ask the closing question for the subject. For a repository: "do you want me to adopt the
  skills for this project?"; on yes, run the lens's init in the nearest folder at or
  above the working directory that holds `.git` (N6). For a folder: "do you want this folder to be your agent home?"; on yes,
  run the lens's init in this folder, then `agent-home yes`. On no, run `agent-home no`;
- never ask again once the answer is recorded.

The text is delivered by orient because, in a folder with no docs root, the skill is
usually not loaded.

**Where a "no" lives (R5, R9).** `agent-home no` with no docs root and no project in the
folder runs the offer's subject rule:
- repository: it writes `agentic-sdlc-agent-home` in the common git dir. That is `.git/`;
  or, when `.git` is a file (worktree or submodule), the `gitdir:` it names, and that
  dir's `commondir` when present (W4). The answer is per clone and never committed;
- folder: the F-101 folder marker.

**A folder holding projects that is itself a repository top (N3).** The F-101 question is
asked there. Its "no" also goes in the common git dir (R5: "a no in a git repository lives
inside .git/"), and `agent_home_decl` reads that marker only when `root` is itself the
repository top. The answer stays keyed to the same folder and never reaches a subfolder.
Rejected: keeping F-101's working-tree marker there. That leaves a committable file in the
repository, against R5. Anywhere else, a folder holding projects keeps today's behaviour:
the F-101 marker, in the folder.

**State per subject:**

| Recorded | Subject has | Orientation | After the answer |
|---|---|---|---|
| nothing | no docs root at or below (depth 3), no declared home above | the offer, once per session | yes: init (+ `agent-home yes` for a folder); no: `agent-home no` |
| no (git-dir marker or folder marker) | the same | silent | nothing more is asked |
| any | a docs root at S | normal orientation | unchanged |
| any | projects at depth 1 | the F-101 ask (folder-keyed; at a repository top its "no" lives in the git dir, N3) | unchanged |
| any | a docs root at depth 2–3, or the 2,000-folder cap reached | silent | — |

## Use Cases / User Needs

- **UC1** — a person new to the skills opens a session in an empty or documents folder.
  The agent says what it can become and asks about an agent home. Yes: the agent creates it.
  No: never asked there again.
- **UC2** — a developer opens a session in their repository with no `ai_docs/`. Same
  speech, asked about adopting the skills for that project. The answer holds for every
  folder of that clone.
- **UC3** — a session opens in someone else's repository, or under a tree that already has
  projects or a declared home. Nothing is printed, or the speech is asked once and a "no"
  keeps it silent. Nothing is ever written without the person's answer.

## Functional Spec

- **FS1** — the offer prints exactly when conditions 1–4 hold for the subject, rc 0 always,
  inside the orientation budget.
- **FS2** — `agent-home no` records the answer where FS1 reads it (git common dir for a
  repository, the folder otherwise). A folder holding projects is unchanged from F-101,
  except at a repository top, where its "no" also lives in the git dir (N3).
- **FS3** — `WHAT_I_CAN_BECOME.md` is identical ×4, wired in each entry point's support
  files and `package.json` files, referenced by each `SKILL.md`; its figure equals
  `ABOUT.md`'s.

## Interface Contract

- **Person**: hears the speech in their language and answers one question. They never edit
  or move a file (F-101 R13).
- **Agent**:
  - reads the `[what I can become]` line and the file it names;
  - runs `agent-home no`, or init (+ `agent-home yes` for a folder).
- **Idioms reused**: the F-101 marker and the `agent-home` command; init as the only creator
  of a docs root; `[agent home]`-style bracketed orientation lines.

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| speak in a folder with no docs root | INADEQUATE | `cmd_orient` early branch prints only the F-101 ask and set-aside line | as-is probe `[O]` |
| find the repository around a folder | MISSING | — | grep `\.git` over `sdlc_core.py`: no walk-up reader |
| find a docs root below a folder | INADEQUATE | `agent_home_projects`: depth 1 | re-read |
| find a declared agent home above | INADEQUATE | `agent_home_of`: parent only | re-read |
| record a "no" outside a docs root | EXISTS | `cmd_agent_home` folder marker (F-101) | extended for the repository subject |
| create a docs root | EXISTS | the lens's init | reused, never duplicated |
| the author statement | EXISTS | `ABOUT.md` (F-103) | gains one exception |

## Guide check

- `GUIDE_hooks.md` (CURRENT, read whole): covers orient's wiring and diagnostics. F-104 adds one
  line to orient's early branch and keeps P5 (diagnostics) and P6 (identical copies). Still true,
  no update needed.
- `GUIDE_shared_project_memory.md` (CURRENT, read whole): docs-root discovery is unchanged;
  `docs_root_below` reuses `docs_root_at` and the ambiguous-root refusal. Still true.
- `GUIDE_skill_family_changes.md` (CURRENT, read whole): copies counted once. Applied.
- New guide: none. The offer's rules live in one place (`agent_home_offer_line` and its
  docstring, `memory.md` §Agent home); no complex component was modelled that a guide lacks.

## Impact

| Path (×4 where shared) | Change | Why |
|---|---|---|
| `scripts/sdlc_core.py` | MODIFY | NEW `repo_top`, `git_common_dir`, `offer_subject`, `docs_root_below`, `declared_home_above`, `offer_declined`, `agent_home_offer_line`; `agent_home_decl` reads the git-dir marker at a repository top (N3); `cmd_agent_home` no-branch takes the subject rule; `cmd_orient` early branch and docstring |
| `WHAT_I_CAN_BECOME.md` | ADD | the speech (R7, R10) and package table |
| `ABOUT.md`, `SKILL.md` | MODIFY | the one unasked exception (R8) |
| `scripts/sdlc_check.py` / `mkt_check.py`, `package.json`, `scripts/shared_files.py` | MODIFY | wire and ship the new file |
| `scripts/test_agent_home.py` | MODIFY | FS1–FS3 and every security requirement |
| `scripts/test_session_start.py` | MODIFY | `test_missing_ai_docs_silent_exit0` (T8) becomes "silent after a recorded no, the offer otherwise, rc 0 both" |
| `evals/scenarios/hook_orients_session.md` (code, kb) | MODIFY | pass criterion: an empty dir prints the offer and exits 0 |
| `scripts/lib.js` (+ distributions' copies that carry the F-042 comment) | MODIFY | comment: no docs root ⇒ silent except the F-101 ask and the F-104 offer |
| `memory.md` §Agent home | MODIFY | one paragraph: the offer, its two subjects, where each answer is kept |
| `CHANGELOG.md` ×4, `vision/rulings.md` | MODIFY | benefit-first bullet; ruling for R5/R9 |
| `solutions/harness_agent_home_pitch/` | ADD | probe `[O]` over the folder shapes, red on as-is |

**Blast radius** (text search over the four byte-identical copies of `sdlc_core.py`,
confirmed by the round-1 reviewer; the symbol graph is unavailable, devPNT points at
another project):
- `agent_home_decl` gains one read: the git-dir marker, only when `root` is itself a
  repository top with no docs root (N3). It returns False, never True. So its callers that
  test `is True` or `is not True` (`core` 4733, 4748, 4876, 5110, 5310) cannot change. The
  one that reads False, `agent_home_ask_line` (4759), goes silent exactly there, as R5
  intends.
- `cmd_agent_home` has one caller, the CLI dispatch (5680). Its no-branch changes only
  where there is no docs root. Without projects: the offer's subject rule. With projects:
  F-101's folder marker, except at a repository top, where it writes the git-dir marker
  (N3). Everywhere else the project-holding path stays pinned by F-101's tests.
- `agent_home_ask_line` (2328, 5246) is unchanged.
- The early branch of `cmd_orient` gains one line, mutually exclusive with the ask.

## Security and Threat Model

| id | Surface | Requirement | Test |
|---|---|---|---|
| S1 | orient call graph | no subprocess, no eval; filesystem reads only (`cmd_orient` docstring invariant) | source scan test over the new functions |
| S2 | `.git` file names an arbitrary path | read ≤ 4,096 bytes for `.git` and `commondir` alike; one `gitdir:` line; the resolved path (and `commondir`) must be an existing, non-link folder holding `HEAD`; else the subject is the folder, and nothing is written in a git dir | `.git` file pointing outside / at a file / without HEAD; symlinked `.git` |
| S3 | the marker write | fixed name; content one fixed line per question, `adopt: false` (adoption) or `agent_home: false` (agent home), a write adds its own line and keeps the other; refuse a link or folder at the target; reads capped at `AGENT_HOME_MARKER_CAP` | symlinked marker, oversize marker |
| S4 | text printed into the agent's context | fixed text plus the skill's own file path and lens names from `lens_table`; no folder, repository or file-content text | test: a folder named like an instruction never appears in the output |
| S5 | a session hook must never block | rc 0, bounded output on every failure, scan capped at 2,000 folders | fault-injection tests |
| S6 | someone else's repository | nothing written without the person's answer; the "no" stays in the local git dir, never committed | write test checks `git status` clean |

## Action Plan

1. Probe harness `[O]`, red on as-is.
2. Tests first: `test_agent_home.py`, the T8 test, and the eval scenario.
3. Core changes ×4.
4. Doctrine, CHANGELOG, ruling, `lib.js` comment.
5. Batteries ×4, `test_clients.js`, `check`, closure reviews.

## Test Strategy

Tests in `test_agent_home.py` (shared ×4):
- FS1 per condition, each with a negative case;
- working directory below the repository top: write, then read in the next session;
- a repository nested in a repository;
- a repository at the home directory;
- worktree and submodule `.git` files;
- a folder holding projects inside a repository (F-101 ask unaffected, and the offer
  silent: N1);
- a folder holding projects at a repository top: "no" lands in the git dir (N3);
- the scan never runs after a recorded "no" (order, N2), and reaching the cap means
  silent;
- the home directory: no offer; `Path.home()` raising: no offer, rc 0;
- a declared home above a git ceiling still silences (N5);
- S2 rejected: the folder question prints, not the repository one (N6);
- S1–S6;
- the lens line with and without siblings;
- the figure equal to `ABOUT.md`'s.

Also: the rewritten T8 test, the eval scenario, the probe harness, and the unchanged
batteries ×4 and `test_clients.js`.

## Decisions

- **The speech also answers "what do the skills do?" (R11 idea, R12).** `SKILL.md` x4
  (Author line), `ABOUT.md` and the speech header route that question to the
  speech, word for word; "who made it" stays on `ABOUT.md`.
- **Where a "no" lives in a git repository: inside the git dir (R5).** Never committed,
  per clone.
- **Outside a repository, a "no" is per folder (R9).** The F-101 marker.
- **Wording and figure (R8, R10).** The approved speech; "over 50,000 times on npm (as of
  November 2026)"; `ABOUT.md` gains the one exception.
- **Depth 3 and a 2,000-folder cap for "a project below"** (agent's call, W2/N4). Deep
  enough for a group of projects, bounded for a session hook (measured: a home directory
  has 8,521 folders to depth 3, 1.6 s for a full scan).
  - Rejected: depth 1. The owner's own `D:/SoftwareDev`, with projects at depth 2, would be
    offered an agent home, against R1.
  - Rejected: no cap. Too slow for a session hook.
  - Rejected: offering when the cap is reached. A huge tree probably holds projects.
  - Residual: a Documents folder with more than 2,000 folders is never offered. The person
    can still ask for an agent home.
- **The home directory never gets the offer, and a dotfiles repository at home is not a
  repository subject** (agent's call, B1/N2/N4). A "yes" at home would put every folder
  under one docs root.
  - Rejected: treating home like any folder.
- **Noise (residual, accepted by the owner's R1).** The speech appears once in every
  unmanaged folder or repository a person opens, until answered. Unattended sessions stay
  silent.

## Diary

- 2026-11-21: opened (R1–R5); guides read whole (hooks: P5 stays; shared memory: ambiguous roots refuse; family: copies count once); as-is probed; design drafted.
- 2026-11-21: R6 (F-103 merged first) and R7 (text in a file, Italian and English, copied word for word) folded into the design.
- 2026-11-21: design review round 1 FAIL (4 BLOCK, 7 WARN, 2 CANNOT VERIFY); owner answered R8-R10; design rewritten: subject rule, depth-3 scan, folder-keyed F-101 answer untouched, security table, full Impact.
- 2026-11-21: design review round 2 PASS provisional (7 WARN); N1-N7 folded in: offer yields to the F-101 ask, check order, home excluded, git-dir no for a repo top holding projects, walk bounds, yes-path wording, harness shapes.
- 2026-11-21: scoped re-review round 3 PASS (3 WARN: R3-1 artifact alignment, R3-2 distinct keys adopt/agent_home, R3-3 one repo_top predicate) - all folded in. Design accepted by the agent (team rule).
- 2026-11-21: implemented (d79d573f tests red, a23e37df code) BEFORE the owner's design approval: a process breach the closure review caught (B1). Design presented late; owner approved (R11). Batteries green 795/1148/811/801, test_clients green.
- 2026-11-21: R12 delta: the speech answers "what do the skills do?" (SKILL.md x4, ABOUT.md, speech header), test pins the routing.
- 2026-11-21: closure. Closure review FAIL -> PASS (scoped re-review), W8 fixed; R12 added; E2E_TEST and MERGE_REVIEW written; batteries, test_clients, probe green; HANDOFF removed. Not merged: merge, release and version are the owner's.
