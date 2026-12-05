"""F-111 probe: record WHICH fields a Codex apply_patch hook receives, never content.
Prints nothing and always exits 0, so it never blocks or changes a tool call.
Install with matcher ^apply_patch$ only. Appends one JSON line per call to
%USERPROFILE%/codex_hook_capture/payloads.jsonl.

Exact rule, applied to the whole payload at every depth (dicts and every list item,
up to 12 levels; deeper levels are recorded as "<deep>"):
1. Every key name is recorded.
2. A value is recorded only when it is a scalar and its key is an id key or one of
   NAMED. An id key ends in "id"/"ids" after "_" or at the start ("session_id",
   "id", "parent_ids") or is camelCase ("threadId", "agentIds"). Any other value
   is recorded as its type, e.g. "<str>".
3. A key containing key/token/secret/password/auth/cookie/credential never has its
   value recorded.
4. tool_input is replaced by: its type, its key names, and the file names in its
   patch headers ("*** Add/Update/Delete File:" and "*** Move to:"). Never the
   patch text.
5. CODEX* environment variables: names always; the value only when the name ends
   in "_ID" and rule 3 does not exclude it."""
import json, os, re, sys, time
from pathlib import Path

NAMED = {"transcript_path", "cwd", "hook_event_name", "tool_name",
         "source", "kind", "role", "depth"}
ID_KEY = re.compile(r"(^|_)ids?$|[a-z0-9]Ids?$")
SECRET = re.compile(r"key|token|secret|password|auth|cookie|credential", re.I)
PATCH_FILE = re.compile(r"^\*\*\* (?:(?:Add|Update|Delete) File|Move to): (.+)$", re.M)
MAX_DEPTH = 12


def keep(key):
    k = str(key)
    return (k in NAMED or bool(ID_KEY.search(k))) and not SECRET.search(k)


def keep_env(name):
    return name.upper().endswith("_ID") and not SECRET.search(name)


def patch_files(v):
    texts = []
    def walk(x):
        if isinstance(x, str):
            texts.append(x)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)
        elif isinstance(x, list):
            for y in x:
                walk(y)
    walk(v)
    return [f.strip() for t in texts for f in PATCH_FILE.findall(t)]


def shape(obj, key=None, depth=0):
    if depth > MAX_DEPTH:
        return "<deep>"
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "tool_input":
                out[k] = {"_type": type(v).__name__,
                          "_keys": sorted(v) if isinstance(v, dict) else None,
                          "_patch_files": patch_files(v)}
            else:
                out[k] = shape(v, k, depth + 1)
        return out
    if isinstance(obj, list):
        return [shape(x, key, depth + 1) for x in obj]
    if obj is None:
        return None
    if key is not None and keep(key):
        return obj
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
