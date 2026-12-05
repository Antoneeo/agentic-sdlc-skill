"""F-111 probe: record what a Codex hook receives. Read-only for the session:
prints nothing, always exits 0, so it never blocks or changes a tool call.
Appends one JSON line per call to %USERPROFILE%/codex_hook_capture/payloads.jsonl."""
import json, os, sys, time
from pathlib import Path

out = Path.home() / "codex_hook_capture"
try:
    out.mkdir(exist_ok=True)
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        payload = json.loads(raw)
    except ValueError:
        payload = {"unparsed": raw[:4000]}
    env = {k: v for k, v in os.environ.items() if k.upper().startswith("CODEX")}
    rec = {"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "argv": sys.argv[1:], "env": env,
           "payload": payload}
    with (out / "payloads.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
except Exception:
    pass
sys.exit(0)
