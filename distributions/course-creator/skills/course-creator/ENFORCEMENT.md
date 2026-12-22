# Mechanical enforcement (optional, recommended for teams)

Prompt-level rules depend on the model's discipline and degrade with long contexts, compaction and competing instructions. Three levels of increasing guarantee:

## 1. Interactive validation (default, no setup)

The agent runs a single gate at closure (Phase 5):

```
python "<skill_dir>/scripts/sdlc_check.py" check
```

(`check` = validate + stale in one command -- the SPINE's stale: the kb
`## claims` section prints only under the overlay's own `stale` command,
while `check` carries the same findings as warn lines.) Exit code ≠ 0
⇒ the feature is not declared closed. This is the minimum level the
skill expects.

### The time cycle (F-044): superseded citations, expired windows, chains

Three read-only checks share one collector and never touch exit-code
semantics beyond ordinary warnings:

- **Citation staleness (WARN, in `check`/`graph`).** A living document
  citing a `SUPERSEDED` claim id without naming EVERY successor id warns
  per (document, id). Self-clearing: a full-re-read revision that
  replaces the id, or an append-only correction naming the successors,
  both end the warn -- history is never rewritten to satisfy a check.
  Exempt: generated files (header marker, any lens), `corpus/given/` and
  its sidecars, `status: SUPERSEDED` tombstones. The owning topic file
  self-clears by construction (its state cell carries the successors).
  WARN and not ERROR by owner ruling: the vision demands the supersede
  be VISIBLE where cited, not that closures block on unrelated debt.
- **Expired windows (report-only).** A `valid` window whose half-open
  `until` has passed marks the claim EXPIRED in `stale`'s `## claims`
  and the orient count -- never a state write, never a check warning:
  expiry is honest self-declaration with no successor whose naming
  could clear a warn, so a warn would be an unfixable ratchet.
- **Chain cascade + walkability (WARN, in `check`/`corpus`).** A
  superseded `given/` artifact reaches every transitive derivation
  through both `derived_from` carriers (note frontmatter and sidecars);
  a `derived_from` entry that resolves to nothing warns STANDING --
  supersession or not -- because a chain must be walkable before
  anything falls.

The consolidated view is `sdlc_check.py stale` (the overlay intercepts
the spine command, preserves its output, flags and exit code --
`--hybrid` included -- and appends `## claims` only when nonempty). The
orient append prints one count line at session start, only when dirty
and always fail-open. Event-driven by design: reconciliation §2 runs `stale` at the unit's
closure, once for every supersession since the last one; nothing polls per turn.

## 2. Check in CI (recommended for teams)

Copy all four course validator files into the repository: `scripts/sdlc_check.py`, `scripts/sdlc_core.py`, `scripts/knowledge.py`, and `scripts/course_check.py`, keeping them side by side under `tools/`. Then add to the pipeline:

```
python tools/sdlc_check.py validate --strict
```

The validator ships as **four files**: the domain entry point, `sdlc_core.py`, `knowledge.py` and `course_check.py`. Keep all four together. The core alone still runs but omits shared-memory/KB checks and domain-specific overlays; it is not an equivalent CI gate. `check` includes the knowledge surface when present.

```
python tools/sdlc_check.py graph --root .
python tools/sdlc_check.py corpus --root .
```

(Both are no-ops printing `nothing to check` on a tree without `topics/`/`corpus/`, so the step is safe to add unconditionally; `check` already includes them.)

Effect: an unregenerated index, invalid frontmatter, a missing security section or incoherent states **block the pipeline** instead of relying on the agent's memory. `--strict` also fails on warnings and on a missing `ai_docs/`, so a wrong working directory cannot produce a green pipeline. This works because documents travel in the same PR as the code (Phase 5 rule).

Note: the copy in the repo is the authoritative one for CI; update it when you update the skill — all four files, together.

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
            "command": "python \"C:\\Users\\<user>\\.claude\\skills\\course-creator\\scripts\\sdlc_check.py\" gate --hook --protected \"src/auth;src/crypto\""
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
- **Hybrid/devPNT projects**: add `--hybrid` to the gate command. Governed designs live in the devPNT DB, so the gate also unlocks when an approved E-TDD shadow (`ai_docs/solutions/SHADOW_*tdd*.md`, exported before implementation — in this package that clause is the whole statement of the duty; the sibling lenses keep it in their `hybrid.md`, which kb does not have) is present. Without the flag the gate would block legitimate governed work. The flag is deliberately explicit: never auto-detected.

### Verdict check: `verdict` (PreToolUse -- manual for this lens)

`sdlc_check.py verdict --hook` refuses an Edit, Write, MultiEdit or NotebookEdit when the
session transcript shows no guide-router verdict since the user's latest message (a line that opens with `router: …` or with the level, `Level: L2 · router: …`, `Level: Spike · router: …`; or one that opens with a level-1 declaration)
or a guide the verdict names was not read WHOLE: the session's reads of it (Read spans, a literal `cat`/`Get-Content`, `get_file_content`) must cover its first to its last line; Grep, `head`, `sed` or a brief naming it read nothing (F-094); it is silent in projects without guides and
whenever it cannot tell. A subagent's edit is checked against the guides its orchestrator
named to it, read whole by that subagent; no verdict is asked of it (F-111). The code package (`agentic-sdlc`) wires it machine-wide on
Claude Code; this package does not. To wire it by hand, add a `PreToolUse` entry with
matcher `Edit|Write|MultiEdit|NotebookEdit` and command
`python "<skills dir>/course-creator/scripts/sdlc_check.py" verdict --hook; exit 0` — the `; exit 0`
keeps a missing or older validator from exiting 2, which would block every edit. Cost
and residuals: `ai_docs/vision/rulings.md` r34, r85.

## 4. SessionStart hook (orientation, recommended default)

Emits the `ai_docs/` orientation to stdout at session start, in the order an arriving agent needs it: the Rule-Zero triage line, the lens choice when sibling lenses are installed, the guide router (`reference/INDEX.md`, one line per guide), the workstream registry (`audit/handoff.md`, one line per workstream, then the project-wide notes), the reading guide (`README.md`), then pointers to the manifest (`INDEX.md`) and to the full files — so the agent begins already oriented instead of reading them only if it remembers to. The whole output stays under 9,500 characters: Claude Code injects a hook's output up to 10,000 and, above that, only a 2,000-character preview, which is how the router once never reached a session (F-075). A section that does not fit is cut at a line with a pointer to its file, and a note says when one client runs the hook from two settings entries. It is **fail-open**: a missing or unreadable doc is skipped, and it always exits 0 — a broken or empty `ai_docs/` never blocks the session. It is **zero-execution** (it reads and prints, never runs anything).

The orientation also carries one constant line for a session that works from a summary: re-read the open unit's request record and vision before answering about it (`SKILL.md`). It is printed at every start, right after the triage line, and reads nothing from the hook event; on a client that re-runs this hook after a compaction it therefore arrives when it applies. Whether a client re-runs it is the client's behaviour, not this hook's.

While the reading guide has no `## Team` section and a request record exists under `audit/requests/`, the orientation carries one more constant line: the team is not defined, ask the owner the four team questions in `team.md` before starting or resuming a top-level unit. Owner-accepted growth (`ai_docs/vision/rulings.md` r50).

**Wire it on every project that has `ai_docs/` and a Python interpreter.** It was opt-in until v1.16.0 and the field result was the defect this level exists to prevent: the guide router stayed unread unless the user asked for it by hand, so guides were written and never consulted. Prompt-level placement (Rule Zero declares the router verdict; Phase 1 reads the router) carries the process on its own — this hook is the backstop that survives long contexts, compaction and a session that never enters Phase 1 explicitly. Skip it only where Python is unavailable, and know what you are trading.

**`init` wires it for you (F-036).** Running `init` on a project that has a docs root
and a Python interpreter now installs this hook itself — it was a manual step until
2026-08-25, and the field result was exactly the defect this level exists to prevent: an
agent worked a governed project without ever meeting the router. The snippet below is
the fallback for the cases init declines, and the list is exhaustive: **any client
other than Claude Code** (Codex and Gemini keep the manual snippet — no fixture in the
repository pins their hook schema, and writing one in an unverified shape is how a
wired-but-dead hook is born), no Python, the skill not installed yet, a settings file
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
            "command": "python \"C:\\Users\\<user>\\.claude\\skills\\course-creator\\scripts\\sdlc_check.py\" orient"
          }
        ]
      }
    ]
  }
}
```

Codex — in `.codex/hooks.json`, the same `SessionStart` → `{"type":"command","command":"… orient"}` shape (this replaces the legacy static-echo protocol some fixtures still carry).

Gemini CLI — wire the same command into its startup-hook mechanism if present; otherwise the step simply degrades to the manual Phase-1 reads (no capability lost).

**Usage notes:**
- The hook assumes the working directory is the project root (standard Claude Code hook behavior); it also accepts `--root <path>`.
- **Hybrid/devPNT projects**: add `--hybrid` — the hook then appends a one-line pointer to run `devpnt_mcp_get_bootstrap` for the Master Plan / Knowledge Layer and does not replicate them; the filesystem orientation (router + handoff + README) still emits.
- Like the CI gate (§2), if you copied `sdlc_check.py` into the repo, the hook references that copy — keep it current when you update the skill.

### Update check: `update-check --hook` (SessionStart -- not wired by this lens)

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
- This beta wires no hook: a course-only install gets no check. Another lens of the family wires it, and the check then covers this skill too; this beta has published no stable release yet.

### Per-turn reminder: `remind` (UserPromptSubmit -- manual in this beta)

`orient` fires once, at session start; a long session drifts after it, and a session
that never loads the skill never had the protocol at all. Measured (F-046, 2026-09-06):
a release ran against a `GUIDE_release.md` the session never consulted, because
`SKILL.md` -- where the duty is written -- had not been read. `sdlc_check.py remind` prints
ONE constant line at every prompt, and its first duty is that one: decide whether the
skill governs the work in front of you and, if it does, load it once.

Cost: 393 characters, ~66 tokens per prompt, paid on every turn including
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

This beta installer wires the Claude Code session orientation hook. It does not
wire the per-turn reminder automatically. To opt into the reminder, add the
following entry manually; removing it disables the reminder:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python \"C:/Users/<user>/.claude/skills/course-creator/scripts/sdlc_check.py\" remind"
          }
        ]
      }
    ]
  }
}
```

## 5. Skill eval battery (release gate)

**Skill development only.** `test_*.py` and `evals/` are deliberately absent from the npm `files` allowlist — they never reach an installed consumer, so this section applies to whoever builds the skill, not to a project that uses it. (Consumers get `sdlc_check.py`; §1–§4 are theirs.)

The skill self-tests its own doctrine invariants. Two layers over one scenario corpus:

**Static battery — the deterministic release gate.** Run before any publish:

```
python -m unittest discover -s skills/course-creator/scripts -p "test_*.py"
```

It aggregates the three test files (`test_plan.py` + `test_session_start.py` + `test_skill_invariants.py`) and asserts the skill's invariants: the M4 triggers/hook/worktree doctrine is present and wired, support-file pointers resolve, and the generated indexes are idempotent. A non-zero exit **blocks the release** — a failing eval is always a real regression, never flakiness: the battery is stdlib-only, makes no model/network/subprocess call (deterministic by construction). If `test_indexes_idempotent` fails, run `sdlc_check.py index` and re-run.

**Behavioral corpus — opt-in, non-CI.** `evals/scenarios/*.md` (declarative, model-neutral) + `evals/run_behavioral.py` seed a fixture and print a prompt + pass criteria for a human/agent to run and self-assess. Because live adherence is nondeterministic, this layer **never gates** — it is the reproducible way to check that, e.g., the consult trigger actually fires on a seeded repo (the "demonstrably" artifact).

**Optional CI** (same shape as §2, not mandatory): add a `run:` step invoking the `unittest discover` command above.

**T10 note:** if you copied `sdlc_check.py` and the `test_*.py` battery into the repo for CI, that copy is authoritative — keep it current when you update the skill.

## `benefit` is a report, never a CI gate

`sdlc_check.py benefit` reports what the review gates caught and what the
doctrine costs to read. It always exits 0 and emits no warning: **never wire
it into CI**. It is the criterion by which future units are judged, and a
measurement that can fail a build becomes a target -- a targeted measurement
stops measuring. Run it when deciding whether a proposed rule is worth its
ceremony, not on every push.
