"""F-111 probe: does the verdict hook check a Claude Code subagent's edit?
Builds, in a temp folder, a project with one guide and a session laid out as Claude
Code lays it out (<session>.jsonl, <session>/subagents/agent-<id>.jsonl), then asks
`verdict_reason` about a subagent edit whose brief names the guide.
Expected after F-111: refused while the guide is unread, silent once read whole.
On the baseline both cases are silent (red). Usage: python probe_subagent_verdict.py <scripts dir>"""
import json, sys, tempfile
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import sdlc_core  # noqa: E402

def rec(kind, content, **kw):
    return json.dumps({"type": kind, "isSidechain": True, "message": {"role": kind, "content": content}, **kw})

with tempfile.TemporaryDirectory() as d:
    root = Path(d) / "proj"
    ref = root / "ai_docs" / "reference"
    ref.mkdir(parents=True)
    guide = ref / "GUIDE_files.md"
    guide.write_text("\n".join(f"line {i}" for i in range(1, 41)) + "\n", encoding="utf-8")
    (root / "src").mkdir()
    sess = Path(d) / "sessions" / "s1"
    (sess / "subagents").mkdir(parents=True)
    main = Path(d) / "sessions" / "s1.jsonl"
    main.write_text(json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "Level: L3 · router: no match"}]}}) + "\n", encoding="utf-8")
    sub = sess / "subagents" / "agent-a1.jsonl"
    brief = rec("user", "Implement task 2. Read ai_docs/reference/GUIDE_files.md whole before editing.")
    def run(lines):
        sub.write_text("\n".join(lines) + "\n", encoding="utf-8")
        payload = {"tool_name": "Edit", "transcript_path": str(main), "agent_id": "a1",
                   "tool_input": {"file_path": str(root / "src" / "a.py"), "new_string": "x"}}
        return sdlc_core.verdict_reason(payload, root, "ai_docs")
    partial = rec("assistant", [{"type": "tool_use", "name": "Read", "input": {"file_path": str(guide), "limit": 10}}])
    whole = rec("assistant", [{"type": "tool_use", "name": "Read", "input": {"file_path": str(guide)}}])
    a = run([brief, partial])
    b = run([brief, whole])
    print("unread  ->", "REFUSED" if a else "silent")
    print("read    ->", "REFUSED" if b else "silent")
    print("RESULT:", "green" if (a and not b) else "red")
