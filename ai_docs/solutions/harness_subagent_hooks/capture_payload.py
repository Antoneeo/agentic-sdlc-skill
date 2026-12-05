"""F-111 probe: record WHICH fields a Codex apply_patch hook receives, never content.
Read-only for the session: prints nothing, always exits 0, so it never blocks or
changes a tool call. Install with matcher ^apply_patch$ only.

What is kept (allowlist), per call:
- every top-level payload key name, and its value type;
- the value only for a key ending in "id"/"ids" (session_id, agent_id...) or one of
  transcript_path, cwd, hook_event_name, tool_name, source, kind, role, depth;
- from tool_input: only the file paths in the patch headers, never the patch body;
- CODEX* environment variable NAMES; a value only when the name ends in "_ID".
Appends one JSON line to %USERPROFILE%/codex_hook_capture/payloads.jsonl."""
import json, os, re, sys, time
from pathlib import Path

# Exact rule: a value is kept only for a key that ends in "id"/"ids" or is one of
# NAMED; for an env var only when its name ends in "_ID". Nothing else is kept.
NAMED = {"transcript_path", "cwd", "hook_event_name", "tool_name",
         "source", "kind", "role", "depth"}
ID_KEY = re.compile(r"(^|_)ids?$", re.I)
SECRET = re.compile(r"key|token|secret|password|auth|cookie|credential", re.I)
PATCH_FILE = re.compile(r"^\*\*\* (?:Add|Update|Delete) File: (.+)$", re.M)


def keep(key):
    return (key in NAMED or bool(ID_KEY.search(key))) and not SECRET.search(key)


def keep_env(name):
    return name.upper().endswith("_ID") and not SECRET.search(name)


def shape(obj, depth=0):
    """Key names and types everywhere; scalar values only under identifier-like keys."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "tool_input":
                text = json.dumps(v, ensure_ascii=False)
                out[k] = {"_type": type(v).__name__,
                          "_keys": sorted(v) if isinstance(v, dict) else None,
                          "_patch_files": PATCH_FILE.findall(
                              text.encode().decode("unicode_escape", errors="ignore"))}
            elif isinstance(v, (dict, list)) and depth < 3:
                out[k] = shape(v, depth + 1)
            elif v is None or keep(k) and isinstance(v, (str, int, float, bool)):
                out[k] = v
            else:
                out[k] = "<" + type(v).__name__ + ">"
        return out
    if isinstance(obj, list):
        return {"_list_len": len(obj),
                "_first": shape(obj[0], depth + 1) if obj and depth < 3 else None}
    return "<" + type(obj).__name__ + ">"


out = Path.home() / "codex_hook_capture"
try:
    out.mkdir(exist_ok=True)
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        payload = shape(json.loads(raw))
    except ValueError:
        payload = {"unparsed_len": len(raw)}
    env = {k: (v if keep_env(k) else "<set>")
           for k, v in os.environ.items() if k.upper().startswith("CODEX")}
    rec = {"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "env": env, "payload": payload}
    with (out / "payloads.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
except Exception:
    pass
sys.exit(0)
