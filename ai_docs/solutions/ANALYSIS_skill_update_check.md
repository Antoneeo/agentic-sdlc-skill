---
id: F-113
feature: Skill update check
status: COMPLETED
level: L3
start_date: 2026-12-18
end_date: 2026-12-19
---
# Feature Analysis: Skill update check

## Objective

At the start of a session, the agent tells the person that a newer stable release of a
family skill they have installed is published, recommends updating, and installs it on
their yes. Today nothing tells them: a session on an outdated skill never says so
(`audit/requests/REQUEST_skill_update_check.md` R1, R2).

## Feature Vision

Alignment: `vision/project_vision.md` APPROVED v12. Goal «installable, upgradable and
maintainable by the people who use it»; the user's guarantee's one closed exception
(v12), cited below as «the exception», bounds every rule here. Rulings row r82.

- **Benefit:** the person gets fixes and new capabilities without remembering to look
  for them (R3, confirmed).
- **Actors** (`project_vision.md` §Actors): the **Solo developer using an AI agent** and
  the **Practitioner in a non-code domain** (kb, mkt, course users) receive the notice
  and decide; the agent acts unprompted at session start and, on yes, runs the install
  (R2 «l'agente lancia i comandi»).
- **Non-goals:** installing without a yes; telemetry; checking anything but installed
  family skills; showing any registry text; prereleases; delaying any work (the
  exception).
- **Success signal:** baseline: no session ever says the skill is outdated. Target: the
  first real session start after the daily check that found a newer stable release
  shows it once; offline nothing is shown and nothing fails; after the yes the
  installed skill's version is the new one. R3 recorded «within 24 h of a release the
  first session proposes it»; this design reaches it at the first session start after
  the next daily check — up to one day plus one session later (FS4). Put to the owner
  at design approval.

## Use Cases / User Needs

- **UC1 (Solo developer / Practitioner)** — on an outdated family skill, be told once, at
  the start of a session, which skill, which version they have and which is published,
  with a recommendation, and answer yes or no. *Benefit: fixes without remembering to look.*
- **UC2 (the agent, on the person's yes)** — install exactly that release through the
  person's own package manager, then tell them it loads in a new session. *Benefit: the
  person runs no commands (R2).*
- **UC3 (Solo developer / Practitioner)** — have the agent turn the check off, or on again.
  *Benefit: the exception's «the user can turn the check off»; the person edits nothing.*
- **UC4 (anyone offline or behind a failing registry)** — notice nothing. *Benefit:
  «offline the skill is complete and silent».*

Grounding: *family skill*, *installed skill*, *session start*, *package manager* = EXISTS
(`routing.md` lens table; the skill folder each client loads, whose `SKILL.md` declares
`version:`; the SessionStart hook; npm). *update notice*, *update check* = NEW.

## Functional Spec

- **FS1 — what is installed.** A family skill is installed when its copy sits in the skills
  folder of the running hook's client or in Claude Code's skills folder; its version is
  the one that copy declares. Where both hold the skill at different versions, the lower
  one counts. Copies in other clients' folders are not read.
- **FS2 — the daily check.** At most once a day per machine — counted from the last
  attempt, successful or not — and only while the check is on, the registry the
  person's package manager is configured to use is asked, once per installed family
  skill, which releases it has. Only `major.minor.patch` releases count; the highest is
  kept; nothing else of the answer is kept.
- **FS3 — newer.** A release is newer when its numbers are higher than the installed
  version's, or equal while the installed one is a prerelease.
- **FS4 — when it is shown.** Only at a real start of a session — never on a resume, a
  compaction or a cleared conversation — the newer releases found by the last completed
  check and not yet shown appear in one fixed line. The check of a day runs after the
  session has started; what it finds is shown at a later start.
- **FS5 — once per release.** A release is shown at most once on this machine; a newer
  one of the same skill is shown when found. A no needs no recording.
- **FS6 — the line.** It names each skill with installed → newer as three numbers each (an installed
  prerelease adds our constant word `(prerelease)`),
  says the update is recommended, names each npm package from the family table, tells the agent to ask once in its first reply without
  waiting for the answer, gives the exact install to run on yes, and how to turn the
  check off with the hook's own validator path (a local path already refused at wiring
  when it holds `"`, `$`, a backtick or a line break). Nothing else.
- **FS7 — never waiting, failure is silence.** No work waits on the check or the answer.
  No network, a refused request, no package manager, an unreadable answer or damaged
  state: nothing is shown, nothing fails, no output.
- **FS8 — off and on.** Off stops both the check and the line; on restores them; status
  says which, the last attempt, and the releases already shown. Removing the hook entry
  also stops it and is not undone by a reinstall.
- **FS9 — the install.** On yes the agent installs exactly that release with the person's
  package manager and says it loads in a new session. Nothing is downloaded before.

Acceptance criteria:
- **AC1** state holding kb 1.43.0 → 1.44.0 unshown, a session start shows the line once; a
  second start shows nothing.
- **AC2** check off: no request, no line.
- **AC3** unreachable registry: the attempt ends with no line and no output; the hook
  returns in under 1 s.
- **AC4** an attempt in the last 24 h, failed or not: no new attempt.
- **AC5** only prereleases published (course today): nothing shown.
- **AC6** a resume or compaction start with an unshown release: nothing shown, still unshown.
- **AC7** after 1.44.0 was shown, 1.45.0 found: shown once.
- **AC8** installed `0.1.0-beta.28`, published `0.1.0`: the line reads
  `course-creator 0.1.0 (prerelease) -> 0.1.0` — the installed version's three numbers
  plus our constant word; its prerelease text is never printed.
- **AC9** after the yes, the installed skill declares the new version.

## Interface Contract

1. **Actors + surfaces.** The agent perceives the hook's SessionStart output (existing
   idiom: bracketed tag line, as `[agent home]`, `[note]`); the person perceives and
   answers the agent's question; the agent acts by running commands. CLI
   `sdlc_check.py update-check off|on|status` (NEW; idiom of `agent-home yes|no`).
   Variant set: start source `startup` → shown / `resume`, `compact`, `clear`, absent →
   not shown; check on / off; online / offline; 0, 1 or several newer releases (one
   line); client wired (Claude Code: code, kb, mkt packages; Codex: code package) / not
   wired (course-only install, other clients: no check, residual R-c below).
2. **Flow.** Session starts → the update-check hook reads its state: if the start is real
   and unshown newer releases exist, it prints the line and records them shown; if the
   last attempt is a day old and the check is on, it starts the check detached and
   returns → the background check reads the installed skills' declared versions, asks
   the registry per skill through the package manager, writes the state → the agent asks
   in its first reply, without waiting → on yes it runs the install; the package
   manager runs the skill's existing installer, which copies the new skill.
3. **Affordances.** Package and exact version in the line; the off command in the line.
4. **Feedback.** The line: fixed text, skill names from the family table, numbers from the
   installed copies and the registry (EXISTS). The install's own output. `status`: `on|off`,
   last attempt date, shown releases. Offline: none, by design.
5. **Constraints touched.** Orientation untouched (`cmd_orient`, P3). Hook wiring keeps
   per-target markers and attributed removal, on Claude and Codex (P1, P2, P6).
6. **Flags.** Shown up to a day plus one session after publication (owner question). Two
   lenses on one client: the first one's entry serves all (pre-existing `already`
   behaviour); uninstalling that lens ends the check until another lens reinstalls —
   residual R-d.

The line (constant template; `{…}` filled only as stated in FS6):

```
[update] Recommended update: {skill} {installed} -> {newer}[; …]. In your first reply, alongside what the user asked, say once: "A newer release of {skills} is published; I recommend updating. Update now? (yes/no)". Do not wait for the answer. On yes run only: npm install -g {package}@{newer}[ {package2}@{newer2} …], then say it loads in a new session. On no, say nothing more; this release is not shown again. To turn the check off: python "{validator}" update-check off
```

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| run a command at session start, wired and removed per client | EXISTS | `scripts/lib.js::wireGlobalCommandHook`, `wireCodexHook`, `removeGlobalCommandHooks` + specs | GUIDE_hooks.md read whole; lib.js 683–962 read |
| know which family skills a client loads, at which version | EXISTS | `sdlc_core.py::_skills_dirs` + each `SKILL.md`'s `name:`/`version:` (read by `installed_sibling_lenses`) | `SKILL.md:3` `version: 1.61.0` in all four skills and the installed copy; 5241–5278 read |
| per-machine state outside projects | EXISTS | `DEFAULT_KB_ROOT` (`~/.agentic-sdlc`), holding hook markers | `sdlc_core.py:80`; `ls ~/.agentic-sdlc` |
| ask the registry which releases exist | MISSING | — | grep `npm view`/`registry` in scripts/, skills/: none |
| run work after the hook returns | MISSING | — | grep Popen/detached/spawn in scripts/, skills/: none; probe D |

New component **update check**: given the family table, at most once a day it records,
per installed family skill, the declared version and the highest stable release the
configured registry reports; it shows each newer release once, at a real session start.

## Guide check

- CURRENT guide covering what this touches: `GUIDE_hooks.md` (`scripts/lib.js`), read whole; updated at closure (`guides.md` §6) for the fifth spec and the decode list.
- High-complexity component understood here that no guide covers: no.

## Impact

- `skills/agentic-sdlc-skill/scripts/sdlc_core.py` (shared, three copies by
  `shared_files.py --update`): `FAMILY_PACKAGES` ({skill name: npm package}, the four);
  state files under `DEFAULT_KB_ROOT`: `update-check.json` (last attempt; per skill the
  highest stable — the installed version is read again at session start), `update-shown/<skill>-<x.y.z>` (one empty file each,
  exclusive create = shown once, also under concurrent starts), `update-check-off`,
  `update-check.lock` (exclusive create before spawning; a lock younger than 10 minutes
  means a check is running and none starts; an older one is replaced; the fetch records
  `attempt` in `update-check.json` first and removes the lock when done; due = 24 h since
  `attempt`);
  `_update_installed()` (FS1), `_update_npm_argv(npm, pkg)` →
  `[npm, "view", pkg, "versions", "--json", "--no-update-notifier", "--fetch-retries=0",
  "--fetch-timeout=20000"]` with `npm` resolved by `_update_npm()` from `PATH`, skipping
  empty and relative entries and the current and session directories (the hook hands the
  session directory to the child in `AGENTIC_SDLC_UPDATE_SESSION_CWD`), run with `cwd=DEFAULT_KB_ROOT` and
  `NoDefaultCurrentDirectoryInExePath=1`; `update_check_fetch(run=subprocess.run, now=None)`
  (in-process seam for tests); `update_check_spawn(validator)` (detached `sys.executable` of this
  validator, `update-check --fetch`, null stdio, same cwd/env); `update_notice_lines(event, validator)`
  (FS4–FS6; the event read by the existing `read_hook_payload`, source `startup` only); `cmd_update_check(argv, validator=None)` (`--hook`, `--fetch`, `off`, `on`, `status`),
  dispatched before docs-root resolution, always exit 0, no output but the line;
  `_decode_hook_invocation` accepts `update-check`; parser entry.
- `skills/agentic-sdlc-skill/scripts/test_update_check.py` (NEW, shared ×4) and
  `scripts/shared_files.py` `SHARED_FILES` + `shared_manifest.json` (×4 each).
- `scripts/lib.js`: `UPDATE_HOOK = {event:'SessionStart', sub:'update-check --hook',
  suffix:'; exit 0', re:/ update-check(\s|$)/, marker:'update-hook-wired', timeout:5,
  name:'update check'}`; `wireGlobalUpdateHook`; `removeGlobalCommandHooks` list;
  `decodeHookInvocation` list; `hookHandler` statusMessage; exports.
- `scripts/postinstall.js`: wire on Claude and in the Codex loop. `scripts/test_clients.js`.
- `distributions/{kb-agentic-skill,mkt-agentic-sdlc}/scripts/lib.js`: the spec on their
  `REMIND_HOOK` machinery, `wireGlobalUpdateHook`, `removeGlobalUpdateHooks`;
  their `postinstall.js`, `preuninstall.js`, `test_clients.js`. Course: not wired.
- `skills/*/ENFORCEMENT.md` (four lenses): new §4 paragraph — the hook, its cost, the
  network use, how to turn it off.
- `README.md` (root: Codex "four definitions" → five; disclosure); the three lens
  READMEs: one disclosure line, and `update-check` in each README's validator-command list
  (`audit/audit_plan.md` row 9).
- `skills/agentic-sdlc-skill/evals/scenarios/update_notice_asks_once.md` (NEW, code lens
  only): the agent asks once, does not wait, runs only the stated install on yes.
- `ai_docs/strategic/architecture.md`: Validator core row ("no network" except the update
  check), Hook wiring row (fifth spec), new Update check row.
- `ai_docs/reference/GUIDE_hooks.md` (closure).

Population at rest: installs ≤ 1.61.0 have no update hook; they are reached by the next
manual install of any later release, which wires it. Disclosed.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `scripts/lib.js::removeGlobalCommandHooks`, `scripts/lib.js::decodeHookInvocation` | `scripts/preuninstall.js`, `scripts/test_clients.js`; `removeGlobalHookEntries`, `wireCodexHook`, `orientHookValidator`, `findOrientHook`, `findCommandHook` | an entry is removed only when its validator lies under a removed root, on Claude and Codex; foreign entries and markers stay | grep over repo, worktrees excluded |
| P2 | `scripts/lib.js::wireGlobalCommandHook`, `scripts/lib.js::wireCodexHook` | `wireGlobalRemindHook`, `wireGlobalVerdictHook`, `wireGlobalRecallHook`, `scripts/postinstall.js`, `scripts/test_clients.js` | a target holding the spec's marker and no entry is never re-wired; an own entry is recognized as `already` | lib.js 778–854 read |
| P3 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::cmd_orient` | `knowledge.py::kb_cmd_orient`, the orient hook, `test_session_start.py`, `test_golden_regression.py`, `test_agent_home.py`, `test_docs_root.py`, `test_merge_safety.py`, `test_skill_invariants.py`, `test_kb_capture.py` | unchanged: no subprocess, no write, fail-open, bounded | not modified by this design |
| P4 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py` and its three copies | entry points of code, kb, mkt, course | identical copies (manifest hash) | `cmp`: identical |
| P5 | `distributions/kb-agentic-skill/scripts/lib.js::removeGlobalRemindHooks`, `distributions/mkt-agentic-sdlc/scripts/lib.js::removeGlobalRemindHooks` | their `preuninstall.js`, `test_clients.js` | remind removal unchanged | kb preuninstall 24–31 read |
| P6 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::_decode_hook_invocation` | `_orient_entries_in`, `_orient_entry_live` | Codex orient diagnosis unchanged for the four existing subcommands | 2875–2885 read |

## Security and Threat Model

Surfaces: network (registry), external input (registry answer, SKILL.md files), process
execution (npm), filesystem (state under the home dir).

- **T1 registry text reaches the agent.** Only strings matching `^\d+\.\d+\.\d+$` are kept
  from the answer; installed versions are reduced to their three numbers; the line is
  the constant template with skill and package names from `FAMILY_PACKAGES` and the
  hook's own validator path, bounded at wiring by `ORIENT_UNSAFE_IN_PATH`. State read back is re-validated
  against the same patterns. Test: hostile answer and hostile state store and print nothing.
- **T2 the request as telemetry or as extra requests.** Fixed argv with
  `--no-update-notifier --fetch-retries=0`; no parameter of ours; we operate no endpoint.
  npm counts tarball downloads, not metadata reads (npm documentation; not probeable —
  disclosed). Test asserts the exact argv.
- **T3 a planted `npm` runs.** `npm` resolved from `PATH` skipping empty and relative
  entries and the current and session directories,
  `NoDefaultCurrentDirectoryInExePath=1`, `cwd=DEFAULT_KB_ROOT`. Test: a planted `npm.cmd`
  in the session cwd is not run.
- **T4 the hook blocks or breaks the session.** Reads two small files, may spawn a detached
  child with null stdio, prints only the line, exit 0 always (`; exit 0`). Probe D; AC3.
- **T5 concurrent starts or checks.** `update-check.lock` by exclusive create (Impact); shown
  markers by exclusive create: one start prints a release.
- **T6 forged state.** Can only name a family package and a three-number version; the
  person decides; re-validated on read.
- **T7 a compromised publisher, mirror or registry.** One malicious publish becomes a
  recommended install on every machine within a day. Controls: stable-only, exact
  version, the person's yes (the exception's only control). Residual R-a, for the owner.
- **T8 personal data.** The registry sees the IP and package names once a day; accepted
  (R3 «ok 3»).
- **T9 command injection.** argv lists only; no shell string built from data.

Residuals for the owner: **R-a** T7. **R-b** a headless or scripted real start consumes the
notice (shown, never asked); `status` lists shown releases. **R-c** course-only installs and
clients without a SessionStart hook get no check; course has no stable release today.
**R-d** see IC flag 6. **R-e** timing, see Success signal.

## Action Plan

- [x] RED: `test_update_check.py`, test_clients cases (code, kb, mkt), eval scenario.
- [x] sdlc_core + shared files; lib.js / postinstall / preuninstall ×3.
- [x] ENFORCEMENT ×4, READMEs, architecture.md; GUIDE_hooks.
- [x] Harness: probe_baseline (safe npm resolution), probe_e2e with temporary KB root.
- [x] Battery; E2E_TEST (script for the human tester after merge); closure review; MERGE_REVIEW.

## Test Strategy

- `test_update_check.py` (fake runner through `update_check_fetch(run=…)`, temporary
  `AGENTIC_SDLC_KB_ROOT` and `AGENTIC_SDLC_SKILLS_DIRS` in every test): AC1–AC8, FS1 lower
  version wins, T1 hostile answer and state, T2 exact argv, T3 planted npm, T5 exclusive
  create, off/on/status, empty output on any failure and on an ambiguous docs root.
- `test_clients.js` (code, kb, mkt): wire, opt-out, attributed removal; Codex decode,
  `already` on reinstall, statusMessage.
- Eval scenario `update_notice_asks_once.md`: ask once, no wait, only the stated install.
- Harness `harness_update_check/`: `probe_baseline.py` A–D (red with `--negate`);
  `probe_e2e.py` against the real registry with a temporary KB root.
- `E2E_TEST_skill_update_check.md`: a real Claude Code start shows the line; resume does
  not; yes installs; AC9; a real Codex start: whether its event carries `source` — if not,
  Codex shows nothing and joins residual R-c.

## Diary / Current State

**2026-12-18 — opened.** Vision v12 approved (R4). Baseline probes A–D green, red under
`--negate`: npm answers in ~1.8 s; unreachable registry fails in ~1.5 s with
`--fetch-retries=0` (72.5 s without, reviewer's probe); course has 25 releases, all
prereleases; a detached child outlives a parent that returns in 0.09 s.

**2026-12-18 — design review round 1 FAIL, revised.** Installed version now read from the
loaded skill copies; the notice moved out of orientation into the update-check hook,
shown on real starts only; npm argv, resolution and cwd fixed; Codex symbols, shared
files, tests, READMEs and architecture rows added. Round 2 PASS with six WARN, corrected (caller lists, one install command, FS1 reach,
event reader, lock lifecycle, validator path in the line). Next: owner's design approval.

**2026-12-19 — design approved (R5), implemented.** `test_update_check.py` (33) red on the
missing functions, then green; code `test_clients.js` 82, kb and mkt 54 each, the five new
JS cases red when `UPDATE_HOOK` is taken out of the removal and decode lists. One
deviation from the Impact, stated: the notice compares the registry's highest release
with the installed version read again at session start, not the one recorded by the
check, so a skill updated since the check is never recommended its own version. kb and
mkt reach the spec through `wireGlobalSpecHook` / `removeGlobalSpecHooks`, the remind
functions becoming one-line wrappers (P5 behaviour unchanged, its test green). The F-093
heading regex in the three test_clients accepts a hyphenated subcommand. Probes:
baseline A–D and `probe_e2e.py` E1–E6 against the real registry green, red under
`--negate`; the detached check completes on Windows after the hook returns in 0.2 s.
GUIDE_hooks refreshed on a new snapshot (`hooks-0bc4f60f.md`), F-113 P1–P6 copied in.
Next: battery, closure review, merge brief.

**2026-12-19 — closure review round 1 FAIL (1 BLOCK, 6 WARN), corrected.** B1: the refreshed
guide snapshot was committed CRLF while the validator hashes LF-normalized content —
rewritten LF and rehashed (`hooks-f73631d5.md`). W1: Impact signatures and the state
schema restated as built. W2: the detached child now receives the session directory and
npm resolution skips it (T3 test on the production path). W3: probe E5 asserts the
offline hook output. W4: a non-finite or future attempt counts as none, so the check is
due. W5 kept: the shown marker precedes the print because the exclusive create is what
makes concurrent starts print once; a failed print consumes the notice, as residual R-b.
W6: the kb README's reminder sentence corrected to the installer's actual behaviour.

**2026-12-19 — closure.** Closure review round 2 PASS (same reviewer, resumed). Batteries on
8689322a: code 951, kb 1504, mkt 967, course 957 OK; `test_clients.js` 82 / 54 / 54 / 5.
The real-client steps (AC9 after a yes, Claude Code start and resume, Codex `startup`
source) are the human tester's: `E2E_TEST_skill_update_check.md`. Preservation constraints
P1–P6 copied into `GUIDE_hooks.md`.
