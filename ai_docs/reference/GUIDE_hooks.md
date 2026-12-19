---
description: Consult before changing hook installation, ownership, Codex event normalization or client diagnostics.
status: CURRENT
source_kind: code
source: F-091 hook implementation on baseline 74c1833f, captured 2026-11-04; F-113 update check, refreshed 2026-12-19
distilled_from: ai_docs/reference/.sources/hooks-f73631d5.md
source_hash: f73631d5332e0bee69aeba70fdf74e6080b78648f3feea29c47f301b744efa2a
topics: [hooks, installation, codex]
capabilities: [hook-wiring]
covers: [scripts/lib.js]
---
# Guide: hook lifecycle and event interpretation

For a maintainer locating the authoritative component before editing. This guide maps
implemented contracts; acceptance evidence belongs to ANALYSIS_codex_hooks,
ANALYSIS_skill_update_check and their harnesses. It does not certify client trust or native execution.

## Installation owner
[source: hooks-f73631d5.md#postinstall]
[source: hooks-f73631d5.md#init]
[source: hooks-f73631d5.md#wirecodexhook]
[source: hooks-f73631d5.md#hookhandler]
[source: hooks-f73631d5.md#hooksources]

`scripts/lib.js` owns client paths, hook profiles, markers and merging. The main
postinstall wires five Codex user-level handlers after skill copy: orient, remind,
verdict, constraints and the update check. Init configures orientation only, reusing
the user-level writer. Claude takes its original branch; its settings target and
commands stay unchanged. Sibling Node installers keep their own scope: never replace
their lib.js wholesale with this package's copy. The kb and marketing installers wire
two Claude-only constant hooks on their own machinery (`wireGlobalSpecHook`): the
per-turn reminder and the update check.
[source: hooks-f73631d5.md#sibling-update-hook]

[source: hooks-f73631d5.md#update-hook]

The update check (F-113, Vision v12) is a fifth constant-command spec, `UPDATE_HOOK`:
SessionStart, `update-check --hook; exit 0`, its own `update-hook-wired` marker, removed
with the others by `removeGlobalCommandHooks`. Its presence is recognized family-wide,
so one entry serves every installed lens; uninstalling the lens that owns it ends the
check until another lens reinstalls. It shares SessionStart with orientation and is
told apart by its subcommand on both clients: orientation finders match ` orient`,
this one ` update-check`.

[source: hooks-f73631d5.md#consent-label]

Each generated Codex handler carries a distinct statusMessage explaining its purpose; the installed desktop also uses it as the consent-row title.

Codex uses CODEX_HOME/hooks.json and absolute installed-validator paths. JSON/TOML
user and current-project sources are inspected before writing. Existing runtime-equivalent (event/matcher/type/complete argv),
disabled, removed, malformed or unverifiable configurations are preserved and
reported. Inspecting a definition is not proof it is trusted or executing.

## Ownership and removal
[source: hooks-f73631d5.md#removeglobalhookentries]
[source: hooks-f73631d5.md#decodehookinvocation]

Each hook keeps its per-target opt-out marker. Reinstall never repairs a removal
silently, including deletion of an entire recorded TOML file. Cleanup decodes the fixed invocation and removes entries only when their
validator belongs to a removed skill root, including marker-listed historical
targets. Foreign commands remain. Explicit preuninstall is documented because npm
versions can skip the lifecycle callback. No trust store is edited.

## Runtime boundary
[source: hooks-f73631d5.md#wrapper]
[source: hooks-f73631d5.md#hook-edits]
[source: hooks-f73631d5.md#transcript-events]
[source: hooks-f73631d5.md#shell-read-paths]
[source: hooks-f73631d5.md#-codex-literal-calls]

The fixed wrapper carries base64 JSON argv, uses the same interpreter for the
validator and preserves stdout/JSON deny while normalizing child exit status.
Two PreToolUse handlers mean two wrappers plus two validators per native patch.

[source: hooks-f73631d5.md#update-check-core]

`update-check --hook` prints its one constant line only on a `startup` source, for
releases not yet marked shown, and may spawn `update-check --fetch` detached (null
stdio, cwd the agent-global root, `NoDefaultCurrentDirectoryInExePath=1`, the session
directory handed over so npm resolution skips it) when a day
has passed since the last attempt; it never waits for it. The fetch's npm argv is
fixed, carries `--no-update-notifier --fetch-retries=0`, and no shell runs. The hook
is fail-open and always exits 0, so the `; exit 0` suffix only covers a validator too
old or missing to know the subcommand.
The wrapper cannot repair an absent interpreter. Command definitions require
human trust and local orchestration; native execution is a separate acceptance gate.

`hook_edits` accepts complete native apply_patch syntax, keeps all Add/Update/Delete
paths and both Move paths, and rejects unknown/incomplete carriers as a whole.
The existing verdict/constraints rules then inspect each edit. Recall shares a
15-line output budget; it never issues permissionDecision or allow.

`transcript_events` preserves Claude records and normalizes recognized Codex
assistant output_text and tool calls. User/tool/reasoning content cannot declare
a router. Historical host cwd/workdir resolve literal Get-Content/cat read hints.
Only the bounded literal exec wrapper grammar is recognized; no JavaScript or shell
input is executed. Unknown carriers stay fail-open and retain written duties.

A subagent's edit (F-111) is located by `subagent_transcript` — Claude Code
`agent_id` or a `subagents/` transcript — and checked against the guides `brief_guides`
reads from its orchestrator's messages. A Codex subagent (`apply_patch`, or a
`rollout-*` transcript, with `agent_id`; the `_codex` marker survives the patch
recursion) stays silent: Codex Desktop stores the brief encrypted (R7).
`brief_guides` shares `_transcript_lines` with `transcript_events` but stays apart from
`transcript_facts`, so a user record never declares (P4). Recall for a Claude Code
subagent judges the orchestrating session's file beside the `subagents/` folder.

## Diagnosis and preservation
[source: hooks-f73631d5.md#-codex-hook-config]
[source: hooks-f73631d5.md#-orient-hook-commands]
[source: hooks-f73631d5.md#-orient-entry-live]

Orientation inspects Codex user hooks.json/config.toml and project sources, labels
the client explicitly and resolves the known wrapper. A configured/resolvable
validator is not a trusted hook. Policy, malformed sources and execution environment
can prevent dispatch despite a valid definition. Observable disabling is applied across Codex sources; disabled handlers/groups are excluded. Malformed sources are unverified. Duplicate messages count configured definitions, never delivered copies.

Before changing this area read F-091 P1–P6 in ANALYSIS_codex_hooks, F-085 P1–P10 in
ANALYSIS_working_model and F-113 P1–P6 in ANALYSIS_skill_update_check: single path resolver, attributed cleanup, per-hook markers,
Claude semantics, read-only/context-only recall, no allow, bounded parsing and
identical shared Python copies remain binding.

## Preservation constraints

Unreleased F-091 and F-113 constraints; the authoritative tables remain in the ANALYSIS files.

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `scripts/lib.js::CLIENTS`, `scripts/lib.js::skillTarget` | postinstall, init, preuninstall, test_clients | Un solo resolver dei percorsi; nessuna anticipazione della migrazione F-082. | E1; text_references.txt  [source: solutions/ANALYSIS_codex_hooks.md#P1] |
| P2 | `scripts/lib.js::wireGlobalOrientHook`, `scripts/lib.js::wireOrientHook`, `scripts/lib.js::removeGlobalOrientHooks` | postinstall/test_clients; init/test_clients; preuninstall/test_clients rispettivamente | Opt-out per target, preservazione delle configurazioni altrui, firme pubbliche retrocompatibili. | E1; text_references.txt  [source: solutions/ANALYSIS_codex_hooks.md#P2] |
| P3 | `scripts/lib.js::wireGlobalRemindHook`, `scripts/lib.js::wireGlobalVerdictHook`, `scripts/lib.js::wireGlobalRecallHook`, `scripts/lib.js::removeGlobalCommandHooks` | postinstall/test_clients; preuninstall/test_clients per remove | Marker distinti; nessun raddoppio o ampliamento del permesso; uninstall attribuito per root. | Test clients esistenti; text_references.txt  [source: solutions/ANALYSIS_codex_hooks.md#P3] |
| P4 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::transcript_facts`, `skills/agentic-sdlc-skill/scripts/sdlc_core.py::transcript_work` | verdict_reason; constraints_hook_context; relativi test diretti | Claude conserva il proprio comportamento; user/tool output non diventano dichiarazioni assistant. | E2, E5; text_references.txt  [source: solutions/ANALYSIS_codex_hooks.md#P4] |
| P5 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::_orient_hook_commands`, `skills/agentic-sdlc-skill/scripts/sdlc_core.py::orient_wiring`, `skills/agentic-sdlc-skill/scripts/sdlc_core.py::orient_hook_state` | orient_wiring/orient_hook_state; cmd_orient/print_orient_hook_note; test_session_start/test_skill_invariants | La diagnosi distingue client, assenza, morto e non verificabilità; nessuna attestazione di trust. | E3; text_references.txt  [source: solutions/ANALYSIS_codex_hooks.md#P5] |
| P6 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py` e copie esplicitate nella mappa | entry point software, KB, marketing e Course | Copie condivise identiche; entry point+core+knowledge sufficienti senza nuovi file runtime obbligatori. | Contratti delle entry point; futura prova hash sulle quattro copie  [source: solutions/ANALYSIS_codex_hooks.md#P6] |
| F-113 P1 | `scripts/lib.js::removeGlobalCommandHooks`, `scripts/lib.js::decodeHookInvocation` | `scripts/preuninstall.js`, `scripts/test_clients.js`; `removeGlobalHookEntries`, `wireCodexHook`, `orientHookValidator`, `findOrientHook`, `findCommandHook` | an entry is removed only when its validator lies under a removed root, on Claude and Codex; foreign entries and markers stay | grep over repo, worktrees excluded  [source: solutions/ANALYSIS_skill_update_check.md#P1] |
| F-113 P2 | `scripts/lib.js::wireGlobalCommandHook`, `scripts/lib.js::wireCodexHook` | `wireGlobalRemindHook`, `wireGlobalVerdictHook`, `wireGlobalRecallHook`, `scripts/postinstall.js`, `scripts/test_clients.js` | a target holding the spec's marker and no entry is never re-wired; an own entry is recognized as `already` | lib.js 778–854 read  [source: solutions/ANALYSIS_skill_update_check.md#P2] |
| F-113 P3 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::cmd_orient` | `knowledge.py::kb_cmd_orient`, the orient hook, `test_session_start.py`, `test_golden_regression.py`, `test_agent_home.py`, `test_docs_root.py`, `test_merge_safety.py`, `test_skill_invariants.py`, `test_kb_capture.py` | unchanged: no subprocess, no write, fail-open, bounded | not modified by this design  [source: solutions/ANALYSIS_skill_update_check.md#P3] |
| F-113 P4 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py` and its three copies | entry points of code, kb, mkt, course | identical copies (manifest hash) | `cmp`: identical  [source: solutions/ANALYSIS_skill_update_check.md#P4] |
| F-113 P5 | `distributions/kb-agentic-skill/scripts/lib.js::removeGlobalRemindHooks`, `distributions/mkt-agentic-sdlc/scripts/lib.js::removeGlobalRemindHooks` | their `preuninstall.js`, `test_clients.js` | remind removal unchanged | kb preuninstall 24–31 read  [source: solutions/ANALYSIS_skill_update_check.md#P5] |
| F-113 P6 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::_decode_hook_invocation` | `_orient_entries_in`, `_orient_entry_live` | Codex orient diagnosis unchanged for the four existing subcommands | 2875–2885 read  [source: solutions/ANALYSIS_skill_update_check.md#P6] |
