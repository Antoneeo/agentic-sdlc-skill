# Mechanical enforcement (optional, recommended for teams)

Prompt-level rules depend on the model's discipline and degrade with long contexts, compaction and competing instructions. Three levels of increasing guarantee:

## 1. Interactive validation (default, no setup)

The agent runs a single gate at closure (Phase 5):

```
python "<skill_dir>/scripts/sdlc_check.py" check
```

(`check` = validate + stale in one command.) Exit code ≠ 0 ⇒ the feature is not declared closed. This is the minimum level the skill expects.

## 2. Check in CI (recommended for teams)

Copy all three validator files into the repository: `scripts/sdlc_check.py`, `scripts/sdlc_core.py`, and `scripts/knowledge.py`, keeping them side by side. Then add to the pipeline:

```
python tools/sdlc_check.py validate --strict
```

The validator ships as **three files**: the domain entry point, `sdlc_core.py` and `knowledge.py`. Keep all three together. The core alone still runs but omits shared-memory/KB checks and domain-specific overlays; it is not an equivalent CI gate. `check` includes the knowledge surface when present.

Effect: an unregenerated index, invalid frontmatter, a missing security section or incoherent states **block the pipeline** instead of relying on the agent's memory. `--strict` also fails on warnings and on a missing `ai_docs/`, so a wrong working directory cannot produce a green pipeline. This works because documents travel in the same PR as the code (Phase 5 rule).

Note: the copy in the repo is the authoritative one for CI; update it when you update the skill — all three files, together.

**Projects whose docs root is not `ai_docs/`.** Pass `--docs-dir <name>` (e.g. `--docs-dir mkt_docs`) on any subcommand, or set `AGENTIC_SDLC_DOCS_DIR`. Without either, the validator walks up from the working directory and takes the nearest root it recognizes. If it finds two side by side — the shape of a half-finished migration — it refuses and names both rather than validating half a project and printing a verdict. `ai_docs/` remains the default and the recommended root: the parameter exists so a legacy tree can be read and migrated, not so a second one can be kept.

## 3. PreToolUse hook (gate on writes)

Blocks Edit/Write on protected paths when no `ANALYSIS_*.md` is `IN_PROGRESS`. In the project's `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python \"C:\\Users\\<user>\\.claude\\skills\\agentic-sdlc\\scripts\\sdlc_check.py\" gate --hook --protected \"src/auth;src/crypto\""
          }
        ]
      }
    ]
  }
}
```

Semantics: exit code 2 + message on stderr ⇒ the write is blocked and the message is shown to the agent, which must create the ANALYSIS (Phase 3) before retrying.

**Usage warnings:**
- The gate is deliberately coarse: applied to all of `src/` it would also block the legitimate L1/L2 tasks foreseen by the Triage. Use it **only on security-critical directories** (`--protected "src/auth;src/crypto"`), where "never without analysis" is the desired policy.
- The paths in `--protected` are prefixes relative to the root of the project the hook judges (below), separated by `;`. With nested docs roots (a monorepo whose package has its own), that is the nearest one above the edited file: write the prefixes relative to it.
- `ai_docs/`, `tests/` and `test/` are always excluded from blocking.
- The hook judges the project, and the docs root, holding the edited file: the session's working directory can move with a `cd`, so it is never the reference. With no docs root above the file, it is the session's own project, as before. `--root <path>` overrides it; `gate --file` resolves the same way, and two docs roots side by side leave the gate silent.
- **Hybrid/devPNT projects**: add `--hybrid` to the gate command. Governed designs live in the devPNT DB, so the gate also unlocks when an approved E-TDD shadow (`ai_docs/solutions/SHADOW_*tdd*.md`, exported before implementation — see `hybrid.md` §Shadow discipline) is present. Without the flag the gate would block legitimate governed work. The flag is deliberately explicit: never auto-detected.

### Verdict check: `verdict` (PreToolUse -- wired by default)

Rule Zero makes the agent declare the level with the guide-router verdict and read the
guide it names before acting. A field agent edited without doing either and said nothing
had stopped it (F-076). `sdlc_check.py verdict --hook` reads the session transcript
Claude Code hands every hook and refuses an Edit, Write, MultiEdit or NotebookEdit when:

- since the user's latest message, no line of the agent's own text opens with `router:` or declares
  the level with it on the same line (`Level: L2 · router: …`, `Level: Spike · router: …`;
  a markdown opener such as `##`, `-`, `•` or `1.` is allowed; inside a sentence it is none), and no
  line that opens with a level-1 declaration (`Level: L1`, or another lens's level 1 such
  as `E1`; a level quoted inside a sentence declares nothing), or
- a guide the verdict names, present in `reference/`, was not read WHOLE: the session's
  reads of it must cover its first to its last line (F-094). A Read counts for the lines it
  returns (from `offset`, 1-based, for `limit` lines, 2000 without one), so a guide past
  2000 lines is read in consecutive chunks to the end; a literal Bash/PowerShell `cat` or
  `Get-Content` counts whole (`-TotalCount N`: N lines), and so does `get_file_content`.
  Grep, `head`, `sed`, or a subagent brief naming the guide read nothing.

A user message (F-117, r85) is a record the client marks `origin.kind: human` — on the
queued attachment for a message sent mid-turn — or, from an older client with no such
marker, a user text that opens with no tag, or with a paste or a slash command the user
typed. Side-session reminders, task notifications, messages from other sessions, local
command output, tool results (an answer given in a question dialog among them) and a
rejected tool call are not: the verdict stands across them. A guide read whole earlier
in the session still counts as read. On Codex a verdict anywhere earlier in the session
still counts.

A verdict whose text after `router:` begins with `no match` or `absent` names no guide.
The project judged, and its docs root, are the ones holding the edited file, wherever the
session's working directory has moved. The refusal is one line, shown to the agent, saying how to unblock. It is silent — the
edit proceeds — in a project without guides, for a file outside the project, and
whenever it cannot tell (no or oversized transcript, unknown format, ambiguous docs root,
any error). It never approves an edit: compliance leaves the user's normal permission
flow in place.

A subagent's edit on Claude Code (F-111) — one the client marks with `agent_id`, or one
whose transcript is in a session's `subagents/` folder — is checked against the guides
its orchestrator named to it, in the brief or in a later message (not in a file it read,
a tool's output or a system note), each read whole by that subagent in its own transcript. No
level or router verdict is asked of it. The refusal names the unread guides (beyond
three, "and N more"), at most 250 characters. Silent when its transcript cannot be found
or read, or no project guide is named; a transcript that merely holds subagent records,
without an id, keeps the session's rule.

Cost (owner-accepted, `ai_docs/vision/rulings.md` r34 and r85, the "no ceremony ratchet"
Non-Goal on r19's precedent): ~0.2–0.5 s per edit and zero tokens when compliant; one
refusal of at most 250 characters and one retry when not. Each user message that leads
to an edit costs one verdict line (~15 tokens), continuations ("ok", "go on") included;
L1 pays only `Level: L1`, which Rule Zero already asks for. Residuals: writes made with
Bash are not checked; a guide a subagent's brief missed is not checked (no mechanical
source names it); a Codex subagent's edit is not checked (Codex Desktop stores the brief
encrypted, so the guides it names cannot be read); on Codex a verdict anywhere earlier in
the session counts; a guide read before a compaction still counts as read; a user message
in a shape the check does not recognise (a future client format, a renamed `origin` kind)
leaves the earlier verdict standing, and so does an answer given in a question dialog,
even one that starts a new unit; a quote that itself opens a line (a blockquote, a
backticked form, a line in a code fence) still counts as a declaration.

Installing the package wires it machine-wide on Claude Code; **removing that hook entry
is a standing opt-out.** The command ends in `; exit 0`: a validator that cannot run
`verdict` — gone after an uninstall, or older after a downgrade — would exit 2, and exit
2 on PreToolUse blocks every edit. To wire it by hand:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit|NotebookEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python \"C:\\Users\\<user>\\.claude\\skills\\agentic-sdlc\\scripts\\sdlc_check.py\" verdict --hook; exit 0",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

### Constraint recall: `constraints --hook` (PreToolUse -- wired by default)

Before an Edit, Write, MultiEdit or NotebookEdit, `sdlc_check.py constraints --hook`
adds to the agent's context the constraints that bind the file: the UC/FS/T items and
the `### Preservation constraints` rows of an open L3 unit of the code domain, at most
15 lines, then the command for the rest and the sentence naming what the view could not
extract. It fires only when the session read or wrote that unit's ANALYSIS, request
record or handoff and the last level it declared (a line opening with the level word)
is L3; editing the unit's own ANALYSIS with a path a P row binds counts too. The project
is the one holding the edited file, never the hook's working directory.

It informs and never decides: its JSON carries `additionalContext` only, never a
`permissionDecision`, so the user's permission flow is the one without it. It is silent
everywhere else and whenever it cannot tell (oversized or unreadable transcript, any
error), and always exits 0. For a Claude Code subagent marked with `agent_id` the session
judged is its orchestrating one (F-111); any other subagent, every Codex subagent
included, gets no recall. A file written from the shell never reaches
it: for that file the agent runs `constraints --file` itself (SKILL.md Phase 4).

The same hook also adds a note when a guide's `covers:` names the edited file and the
editor has not read that guide whole (F-110): `[sdlc note] GUIDE_x.md covers <path>
and was not read whole here.` At most three, before the constraints, which keep their
own 15 lines. Only at a declared L2 or L3 (the session's level; for a Claude Code
subagent, its orchestrating session's), with the reads taken from the editor's own
transcript; silent at L1, with no level declared, on a file no guide covers, and for a
Codex subagent. A note, never a refusal. Cost: the hook reads the guides' frontmatter
on every edit of a project with guides, and the transcripts only when a guide covers
the file.

Cost: up to 15 lines of context on a bound edit at L3 (owner-accepted,
`REQUEST_working_model.md` R12 (b)), zero tokens at any other level; and about 0.25 s
per edit in every project, the hook's own process (owner-accepted, R15). Installing the package wires it machine-wide on
Claude Code beside the verdict check; **removing that hook entry is a standing
opt-out.** The command ends in `; exit 0` for the verdict check's reason. To wire it by
hand, add this entry under `PreToolUse`, in its own group with the verdict check's
matcher (the installer writes a separate group):

```json
{
  "type": "command",
  "command": "python \"C:\\Users\\<user>\\.claude\\skills\\agentic-sdlc\\scripts\\sdlc_check.py\" constraints --hook; exit 0",
  "timeout": 10
}
```

## 4. SessionStart hook (orientation, recommended default)

Emits the `ai_docs/` orientation to stdout at session start, in the order an arriving agent needs it: the Rule-Zero triage line, the lens choice when sibling lenses are installed, the guide router (`reference/INDEX.md`, one line per guide), the workstream registry (`audit/handoff.md`, one line per workstream, then the project-wide notes), the reading guide (`README.md`), then pointers to the manifest (`INDEX.md`) and to the full files — so the agent begins already oriented instead of reading them only if it remembers to. The whole output stays under 9,500 characters: Claude Code injects a hook's output up to 10,000 and, above that, only a 2,000-character preview, which is how the router once never reached a session (F-075). A section that does not fit is cut at a line with a pointer to its file, and a note says when one client runs the hook from two settings entries. It is **fail-open**: a missing or unreadable doc is skipped, and it always exits 0 — a broken or empty `ai_docs/` never blocks the session. It is **zero-execution** (it reads and prints, never runs anything).

The orientation also carries one constant line for a session that works from a summary: re-read the open unit's request record and vision before answering about it (`SKILL.md` Phase 1). It is printed at every start, right after the triage line, and reads nothing from the hook event; on a client that re-runs this hook after a compaction it therefore arrives when it applies. Whether a client re-runs it is the client's behaviour, not this hook's.

While the reading guide has no `## Team` section and a request record exists under `audit/requests/`, the orientation carries one more constant line: the team is not defined, ask the owner the four team questions in `team.md` before starting or resuming a top-level unit. Owner-accepted growth (`ai_docs/vision/rulings.md` r50).

**Wire it on every project that has `ai_docs/` and a Python interpreter.** It was opt-in until v1.16.0 and the field result was the defect this level exists to prevent: the guide router stayed unread unless the user asked for it by hand, so guides were written and never consulted. Prompt-level placement (Rule Zero declares the router verdict; Phase 1 reads the router) carries the process on its own — this hook is the backstop that survives long contexts, compaction and a session that never enters Phase 1 explicitly. Skip it only where Python is unavailable, and know what you are trading.

**`init` wires it for you (F-036).** Running `init` on a project that has a docs root
and a Python interpreter now installs this hook itself — it was a manual step until
2026-08-25, and the field result was exactly the defect this level exists to prevent: an
agent worked a governed project without ever meeting the router. The snippet below is
the fallback for the cases init declines, and the list is exhaustive: **a client without an implemented hook profile** (Gemini and Antigravity keep manual
setup; Codex uses user-global wiring as described below), no Python, the skill not installed yet, a settings file
that is not valid JSON or carries a `hooks`/`SessionStart` shape the writer does not
recognise (it never rewrites one it cannot read), a validator path holding a character
that cannot be placed in a command safely, or a settings file it cannot write. `init`
prints which case applied, per client — a silent skip is what let "documented default
that nobody installs" survive in the first place.

**Older and agent-bootstrapped projects are silently unwired -- `check` now tells you (F-041).**
`init` wires the hook at init time only: a project initialized before F-036, or whose
docs root was bootstrapped by the agent (which runs `index`, never `init`), never
received it retroactively -- and until F-041 nothing said so. `check` now prints, right after its summary line, a
one-line `[note]` when no orientation hook is detectable (`.claude/settings.json`,
`.claude/settings.local.json`, `.codex/hooks.json`), and a DISTINCT note when a hook is
wired but the validator it names does not resolve (the wired-and-DEAD state below --
silence there would bless the worst of the three states). The notes are informational
only: never the exit code, never a `validate` warning -- CI (`validate --strict`) does
not see them, because the wired hook legitimately lives in the git-ignored
`settings.local.json`. Known residuals, accepted as honest: a client with no hook
mechanism (Gemini today) keeps the note -- read it as the manual-reads reminder; a
`.codex/hooks.json` wired in a shape other than the documented one keeps it too.

**A review log git would not merge cleanly -- `check` names it (F-090).** When the docs
root holds `audit/reviews/REVIEW_LOG.md` and git reports no `merge` attribute for it (no
committed `.gitattributes` line covers it: a project set up before the stanza, a custom
docs root, a project below the repository root, a course project), `check` prints one
`[note]` with the exact line to add at the repository root. Same contract as above:
informational, never the exit code, never a `validate` warning. Personal attribute files
(except the per-clone `.git/info/attributes`) are ignored, so the note matches what a
teammate's clone does; a deliberate driver other
than `union` is respected. Session orientation does not run it: it stays zero-execution.

**Installing the package wires the hook machine-wide (F-042).** On Claude Code
with Python, `npm i -g` (and every update) wires a SessionStart orient hook into
the USER-level settings (`$CLAUDE_CONFIG_DIR/settings.json` when set, else
`~/.claude/settings.json`), covering every project on the machine -- `orient` is
fail-open, so projects without a docs root see nothing -- except a folder
holding projects that records no answer to whether it is the person's agent
home, where `orient` asks once (`memory.md` §Agent home); it still writes nothing. The install itself is
the consent: no question is asked. **Removing that hook entry is a standing
opt-out**: a per-target marker (`<agentic-sdlc root>/orient-hook-wired`,
default `~/.agentic-sdlc/`) remembers each settings file ever wired, and no
install or update ever re-adds a removed hook; deleting the marker file is the
re-enable gesture. `npm uninstall` removes the entries it can attribute to the
removed skill (and only those), so no hook is left pointing at deleted files.
Notes: the global command carries no `--hybrid` (a machine-global hook cannot
know per-project mode -- on Hybrid projects only the devPNT pointer line is
absent); a project wired per-project AND globally prints its orientation twice
-- remove one of the two entries; `init` reports "covered by the machine-global
hook" instead of wiring a project-level duplicate.

**Which settings file, and why it is not always the shared one.** The command names a
validator, and where that validator lives decides where the hook may be written:

| Case | Command | File |
|---|---|---|
| The repo vendors the validator (§2) | repo-relative | `.claude/settings.json` — portable, commit it |
| The validator is only in your skills directory (the normal case) | absolute | `.claude/settings.local.json` — machine-specific, git-ignored; each teammate runs `init` once |

Committing an absolute `C:\Users\<you>\...` path into the shared file hands every teammate a hook naming
a directory they do not have. `init` picks the file for you, and adds
`.claude/settings.local.json` to `.gitignore` when it uses the local one.

**A hook that is wired and DEAD is the worst of the three states**: it emits nothing at
every session AND it looks installed. `init` checks that an existing hook's validator
still resolves and reports it as BROKEN with the corrected command, rather than
reporting "already wired". It never rewrites the entry — it may be hand-tuned.

Wire it via each client's SessionStart mechanism — the same command everywhere (add `--hybrid` on devPNT/Hybrid projects):

Claude Code — in the project's `.claude/settings.json`:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python \"C:\\Users\\<user>\\.claude\\skills\\agentic-sdlc\\scripts\\sdlc_check.py\" orient"
          }
        ]
      }
    ]
  }
}
```

Codex — use `agentic-sdlc-install-skill` to configure the user-level hooks, then review them with `/hooks`. No new project-relative command is generated; existing manual project sources are inspected before wiring.

Gemini CLI — wire the same command into its startup-hook mechanism if present; otherwise the step simply degrades to the manual Phase-1 reads (no capability lost).

**Usage notes:**
- The hook assumes the working directory is the project root (standard Claude Code hook behavior); it also accepts `--root <path>`.
- **Hybrid/devPNT projects**: add `--hybrid` — the hook then appends a one-line pointer to run `devpnt_mcp_get_bootstrap` for the Master Plan / Knowledge Layer and does not replicate them; the filesystem orientation (router + handoff + README) still emits.
- Like the CI gate (§2), if you copied the validator into the repo, the hook references that copy — keep all three files current when you update the skill.

### Update check: `update-check --hook` (SessionStart -- wired by default)

Once a day per machine, and only while it is on, the person's own npm asks the
registry it is configured to use which releases each installed skill of this family
has (`npm view <package> versions --json`, one request per skill). Nothing else is
sent; nothing we ship or run receives, counts or is told of the request. Only the
highest stable `major.minor.patch` release is kept. At the next real start of a
session -- never on a resume, a compaction or a cleared conversation -- a newer
release not yet shown appears in one constant line: the skill, the installed and
the newer numbers, the recommendation, and the exact install. The agent asks once,
does not wait for the answer, and installs only on the person's yes. A no stands
until a newer release is published. This is the Vision's one closed network
exception (v12); owner-accepted cost: one notice and one yes/no per newer release
per machine, also on small sessions (`ai_docs/vision/rulings.md` r82).

The check runs detached, so no session waits on it; offline, a refused request or no
npm means no line and no output. State lives under `~/.agentic-sdlc`
(`AGENTIC_SDLC_KB_ROOT`): `update-check.json`, `update-shown/`, `update-check-off`.

- Turn it off: `python <skill_dir>/scripts/sdlc_check.py update-check off` (`on` restores it,
  `status` says which, the last attempt and the releases already shown).
- Removing the hook entry also stops it and is never re-added by a reinstall.
- Wired on Claude Code and, by this package, on Codex. One entry serves every installed lens.

### Per-turn reminder: `remind` (UserPromptSubmit -- wired by default)

`orient` fires once, at session start; a long session drifts after it, and a session
that never loads the skill never had the protocol at all. Measured (F-046, 2026-09-06):
a release ran against a `GUIDE_release.md` the session never consulted, because
`SKILL.md` -- where the duty is written -- had not been read. `sdlc_check.py remind` prints
ONE constant line at every prompt, and its first duty is that one: decide whether the
skill governs the work in front of you and, if it does, load it once.

Cost: 566 characters, ~95 tokens per prompt, paid on every turn including
trivial ones. That is admissible only because the owner accepted it explicitly
(`ai_docs/vision/rulings.md` r19, the "no ceremony ratchet" Non-Goal's second door) --
and the acceptance was for a FLAT cost. Hence the contract, guarded by
`scripts/test_remind.py`: the line is **constant per machine and reads nothing repo- or session-controlled** (so nothing repo-
or session-controlled rides into the agent's context through it, and the cost cannot
grow with the session), it is **one line under 600 characters** (r32 raised r19's 500 to carry the lens choice; **700** when sibling lenses are installed,
because it then names each installed lens and its domain, read each turn from the skills
directories -- names only, matched against `routing.md`'s table, r44), and it **can never
break a prompt** (argv ignored whole, always exit 0). A trivial turn pays a yes/no
judgement, never a load.

Installing the package wires it machine-wide on Claude Code, alongside the orientation
hook and never instead of it; **removing that hook entry is a standing opt-out.** To
wire it by hand:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python \"C:\Users\<user>\.claude\skills\agentic-sdlc\scripts\sdlc_check.py\" remind"
          }
        ]
      }
    ]
  }
}
```

## 5. Skill eval battery (release gate)

**Skill development only.** `test_*.py` and `evals/` are deliberately absent from the npm `files` allowlist — they never reach an installed consumer, so this section applies to whoever builds the skill, not to a project that uses it. (Consumers get `sdlc_check.py` + `sdlc_core.py`; §1–§4 are theirs.)

The skill self-tests its own doctrine invariants. Two layers over one scenario corpus:

**Static battery — the deterministic release gate.** Run before any publish:

```
python -m unittest discover -s skills/agentic-sdlc-skill/scripts -p "test_*.py"
```

It aggregates the test files (`test_plan.py` + `test_session_start.py` + `test_skill_invariants.py` + `test_domain_rules.py` + `test_golden_regression.py`) and asserts the skill's invariants: the M4 triggers/hook/worktree doctrine is present and wired, support-file pointers resolve, and the generated indexes are idempotent. A non-zero exit **blocks the release** — a failing eval is always a real regression, never flakiness: the battery is stdlib-only and makes no model or network call. One test does spawn a subprocess — `test_golden_regression.py` runs the shipped validator over a frozen corpus, which is the only way to compare what a user actually sees; it is local, offline and deterministic. If `test_indexes_idempotent` fails, run `sdlc_check.py index` and re-run. If `test_golden_regression` fails, the validator's behaviour on an unchanged project changed: treat that as a regression until someone declares it intended.

**Behavioral corpus — opt-in, non-CI.** `evals/scenarios/*.md` (declarative, model-neutral) + `evals/run_behavioral.py` seed a fixture and print a prompt + pass criteria for a human/agent to run and self-assess. Because live adherence is nondeterministic, this layer **never gates** — it is the reproducible way to check that, e.g., the consult trigger actually fires on a seeded repo (the "demonstrably" artifact).

**Optional CI** (same shape as §2, not mandatory): add a `run:` step invoking the `unittest discover` command above.

**T10 note:** if you copied the validator (all three files) and the `test_*.py` battery into the repo for CI, that copy is authoritative — keep it current when you update the skill.

## `benefit` is a report, never a CI gate

`sdlc_check.py benefit` reports what the review gates caught and what the
doctrine costs to read. It always exits 0 and emits no warning: **never wire
it into CI**. It is the criterion by which future units are judged, and a
measurement that can fail a build becomes a target -- a targeted measurement
stops measuring. Run it when deciding whether a proposed rule is worth its
ceremony, not on every push.

## Codex local hook profile (F-091)

The main software package configures five user-level handlers at installation or
update: SessionStart/orient, SessionStart/update-check, UserPromptSubmit/remind, and
native apply_patch PreToolUse/verdict plus constraints. `CODEX_HOME` selects the configuration home;
the validator's absolute path comes from the same skill resolver as installation.
Project init inspects existing sources and configures user-level orientation only
when needed. Claude's writers, shell commands, settings paths and opt-out rules
are unchanged. Sibling installers retain their own existing scope.

Restart a supported local Codex client and open `/hooks` to inspect/trust the
exact definitions. The installer never grants trust or changes client feature or
managed-policy settings. A changed definition can require another review. Hook
scripts require local orchestration; cloud-orchestrated sessions retain the manual
skill duties even when some tools execute locally. Configuration inspection alone
cannot certify native execution, trust or a supported client version.

The generated command is a fixed Python stdlib carrier with marker
`agentic-sdlc-hook-v1` and base64 JSON data (client, absolute validator, argv).
It forwards stdin/stdout, preserves a JSON denial and normalizes a child's nonzero
exit code without shell-specific exit syntax. The carrier and legacy commands
are both recognized for attribution and cleanup. Orientation sets an unlimited
client context threshold only because the validator itself caps output at 9,500
characters. Other outputs keep the client's normal limits.

No shell write interception is added. Codex read hints recognize bounded literal
Get-Content/cat commands and supported literal exec wrappers; dynamic scripts,
unknown transcript formats and inaccessible/oversized inputs remain fail-open.
Multiple patch targets and both move paths are checked; recall shares 15 lines.
No hook grants permission. Existing user hooks, opt-out markers, malformed config
and inline TOML are preserved. Inline configuration inspection needs stdlib
`tomllib`; when unavailable the installer reports unverified instead of guessing.

Removing a generated entry opts out that hook for that target; upgrades do not
re-add it. To clean up while the package still exists, run its explicit
`scripts/preuninstall.js` with Node, then uninstall the npm package. Some npm
versions do not invoke preuninstall automatically. Cleanup removes only entries
attributable to removed skill roots, and does not edit the Codex trust store.
