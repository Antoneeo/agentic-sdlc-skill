---
description: What a Codex hook receives for a subagent's edit, and how a subagent rollout records its brief and reads — read from Codex source, tag rust-v0.159.2.
status: CURRENT
---
# Codex subagent evidence (source, rust-v0.159.2)

Read from `github.com/openai/codex`, tag `rust-v0.159.2` (the installed CLI is
0.159.2), 2026-12-05. Replaces the payload capture planned as R4: the owner chose to
read the source instead (R4 in the request record).

## The PreToolUse payload

`codex-rs/hooks/src/schema.rs` `PreToolUseCommandInput` (checked by the agent directly):
`session_id`, `turn_id`, `agent_id` (omitted when absent), `agent_type` (omitted when
absent), `transcript_path` (nullable), `cwd`, `hook_event_name`, `model`,
`permission_mode`, `tool_name`, `tool_input`, `tool_use_id`.

- `core/src/hook_runtime.rs`: `transcript_path: sess.hook_transcript_path().await`;
  `agent_id`/`agent_type` come from `thread_spawn_subagent_hook_context`, set only for
  `SessionSource::SubAgent(SubAgentSource::ThreadSpawn{..})`.
- `agent_id` is the subagent's own thread id; absent for the root session.
- `session_id` is the root thread's id, shared by every descendant
  (`session/session.rs` ~649).
- `transcript_path` is the current thread's own rollout (`session/mod.rs` ~5073), made
  to exist before it is returned (`ensure_rollout_materialized`, ~5082).
- No parent id, depth or source in the payload.

## The subagent rollout

- Path `~/.codex/sessions/YYYY/MM/DD/rollout-<ts>-<thread_id>.jsonl`; its
  `session_meta` carries `parent_thread_id` and `source: SubAgent(ThreadSpawn{...})`.
- A line is `{"timestamp", "type": "<variant>", "payload": {...}}`.
- **Brief, default path** (`multi_agent` on, `multi_agent_v2` off by default): v1
  `spawn_agent` sends `AgentInput::UserInput`, recorded as
  `{"type":"response_item","payload":{"type":"message","role":"user","content":[{"type":"input_text","text":"<brief>"}]}}`.
  Later `send_input` messages: the same shape.
- **Brief, v2 path** (flag off by default): an `inter_agent_communication_metadata`
  line, then a `response_item` message with role `assistant` whose text is the
  serialized communication (role of `to_model_input_item` not confirmed).
- Tool calls are `response_item` with `function_call` / `custom_tool_call` /
  `local_shell_call`, **written before the tool runs** (`core/src/stream_events_utils.rs`
  ~323-357, "persist the item immediately, and queue the tool execution") and flushed
  per item (`rollout/src/recorder.rs` ~1938-1941). A residual async-channel race is not
  excluded.
- **Fork spawns:** v1 `spawn_agent` takes `fork_context` (`core/src/tools/handlers/multi_agents/spawn.rs` ~103-224). A full-history fork copies the parent's user, developer and system messages into the child's rollout (`core/src/agent/control/spawn.rs` ~86-91), but drops its function calls (~99-108): the parent's reads are not inherited.

## Not established

- Whether Codex adds its own user-role messages to a subagent rollout. In the
  owner's root-session rollouts (Codex Desktop, 2026-12-05) it adds two, opening
  `# AGENTS.md instructions` and `<environment_context>`; hook context and app
  context arrive as `developer` role. `brief_guides` skips user texts opening with
  either form; a subagent rollout is still to be seen.
- The exact shell tool variant per model. `transcript_events` already reads
  `exec_command` / `exec` / `apply_patch` records.

The live E2E settles both on one real Codex subagent.

## Observed in Codex Desktop 0.173 (2026-12-05, the owner's run)

- The subagent rollout's `session_meta` has `forked_from_id` and `source.subagent.thread_spawn`
  (`parent_thread_id`, `depth`, `agent_path`): the child is a fork and carries the
  parent's developer and user messages.
- The brief is not in plaintext: the parent's `spawn_agent` `message` argument is
  encrypted, and in the child an `inter_agent_communication_metadata` line is followed by
  no readable message.
- The child's patch ran as `exec` → `tools.apply_patch(...)`.
- Consequence (R7): the Codex subagent check could read only the inherited prompt, not
  the brief; it is silent.
