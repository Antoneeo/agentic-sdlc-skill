"""F-117 probe: does a router verdict count only after the owner's latest message?

Usage: python -I probe.py <scripts dir holding sdlc_core.py> [<field transcript.jsonl>]

Builds Claude Code transcripts from the record shapes measured on a real session
(2026-11-13, see ANALYSIS_verdict_per_prompt.md) and asks `verdict_reason` whether an
edit in a project with one guide may proceed. Prints one line per case and the expected
outcome under F-117; exits 1 when any case differs. Run it against the pre-change copy
to see it RED and against the changed copy to see it GREEN.

With a field transcript it also prints what `transcript_facts` says about that session.
"""
import importlib.util
import json
import sys
import tempfile
from pathlib import Path


def load(scripts):
    spec = importlib.util.spec_from_file_location("sdlc_core_probe", Path(scripts) / "sdlc_core.py")
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(scripts))
    spec.loader.exec_module(mod)
    return mod


def assistant(text):
    return {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": text}]}}


def prompt(text):
    return {"type": "user", "message": {"role": "user", "content": text}}


def prompt_blocks(text):  # a prompt with a pasted image: a list holding a text block
    return {"type": "user", "message": {"role": "user", "content": [
        {"type": "text", "text": text}, {"type": "image", "source": {"type": "base64", "data": ""}}]}}


def tool_result():
    return {"type": "user", "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}}


def meta(text):  # a skill body or other harness-injected text
    return {"type": "user", "isMeta": True, "message": {"role": "user", "content": text}}


def compact_summary():
    return {"type": "user", "isCompactSummary": True, "message": {"role": "user", "content": "summary"}}


def queued(text):  # a message the owner sent mid-turn
    return {"type": "attachment", "attachment": {"type": "queued_command", "prompt": text, "commandMode": "prompt"}}


def with_origin(record, kind):  # the client's own marker of who sent a record
    record = dict(record)
    record["origin"] = {"kind": kind}
    return record


def owner_after_reminder(text):  # owner's typed text stored after a side-session reminder
    return {"type": "user", "origin": {"kind": "human"}, "message": {"role": "user", "content": [
        {"type": "text", "text": "<system-reminder>\nThe session ...</system-reminder>"},
        {"type": "text", "text": text}]}}


def queued_from(text, kind=None):  # a queued_command prompt sent by someone other than the owner
    att = {"type": "queued_command", "prompt": text, "commandMode": "prompt"}
    if kind:
        att["origin"] = {"kind": kind}
    return {"type": "attachment", "attachment": att}


def queued_notice(text):  # a background task notification queued mid-turn
    return {"type": "attachment", "attachment": {"type": "queued_command", "prompt": text,
                                                 "commandMode": "task-notification"}}


def read_guide():  # the agent reads GUIDE_x.md whole
    return {"type": "assistant", "message": {"role": "assistant", "content": [
        {"type": "tool_use", "name": "Read", "input": {"file_path": "ai_docs/reference/GUIDE_x.md"}}]}}


def interrupted():  # the client's record when the owner rejects a tool call
    return {"type": "user", "message": {"role": "user", "content": [
        {"type": "text", "text": "[Request interrupted by user for tool use]"}]}}


def codex_user(text):
    return {"type": "response_item", "payload": {"type": "message", "role": "user",
                                                 "content": [{"type": "input_text", "text": text}]}}


VERDICT = "Level: L2 · router: no match"
NAMED = "Level: L2 · router: GUIDE_x.md -> read"

# (name, records, expected: True = edit allowed, False = refused)
CASES = [
    ("C1 verdict, then a new prompt", [prompt("a"), assistant(VERDICT), prompt("b")], False),
    ("C2 new prompt, then a verdict", [assistant(VERDICT), prompt("b"), assistant(VERDICT)], True),
    ("C3 verdict, then a mid-turn message", [prompt("a"), assistant(VERDICT), queued("b")], False),
    ("C4 verdict, then tool results only", [prompt("a"), assistant(VERDICT), tool_result(), tool_result()], True),
    ("C5 verdict, then an injected skill body", [prompt("a"), assistant(VERDICT), meta("Base directory")], True),
    ("C6 verdict, then a list-shaped prompt (shape not measured)",
     [prompt("a"), assistant(VERDICT), prompt_blocks("b")], False),
    ("C7 Level: L1, then a new prompt", [prompt("a"), assistant("Level: L1"), prompt("b")], False),
    ("C8 verdict, then a compaction summary", [prompt("a"), assistant(VERDICT), compact_summary()], True),
    ("C9 guide named before the prompt, no match after",
     [prompt("a"), assistant(NAMED), prompt("b"), assistant(VERDICT)], True),
    ("C10 no verdict at all", [prompt("a"), assistant("hello")], False),
    ("C11 Codex: verdict, then a user message (unchanged)",
     [codex_user("a"), {"type": "response_item", "payload": {"type": "message", "role": "assistant",
      "content": [{"type": "output_text", "text": VERDICT}]}}, codex_user("b")], True),
    ("C12 verdict, then a side-session reminder",
     [prompt("a"), assistant(VERDICT), prompt("<system-reminder>\nThe session ...</system-reminder>")], True),
    ("C13 verdict, then a task notification",
     [prompt("a"), assistant(VERDICT), prompt("<task-notification>\n<task-id>x</task-id>")], True),
    ("C14 verdict, then local command output",
     [prompt("a"), assistant(VERDICT), prompt("<local-command-stdout>Compacted </local-command-stdout>")], True),
    ("C15 verdict, then a slash command the owner typed",
     [prompt("a"), assistant(VERDICT), prompt("<command-message>x</command-message>\n<command-name>/x</command-name>")],
     False),
    ("C16 verdict, then pasted text",
     [prompt("a"), assistant(VERDICT), prompt(' <pasted_content id="1">\nlog\n</pasted_content>')], False),
    ("C17 verdict, then a rejected tool call", [prompt("a"), assistant(VERDICT), interrupted()], True),
    ("C18 verdict, then a queued task notification", [prompt("a"), assistant(VERDICT), queued_notice("done")], True),
    ("C19 guide read before the prompt, named after it",
     [prompt("a"), read_guide(), prompt("b"), assistant(NAMED)], True),
    ("C20 verdict, then an oversized prompt line (skipped unparsed)",
     [prompt("a"), assistant(VERDICT), prompt("x" * (1024 * 1024 + 10))], True),
    # The client's origin marker, when present, decides (measured 2026-11-13, shapes.py)
    ("C21 verdict, then owner text after a reminder (origin human)",
     [prompt("a"), assistant(VERDICT), owner_after_reminder("No, liberi")], False),
    ("C22 verdict, then a typed prompt (origin human)",
     [prompt("a"), assistant(VERDICT), with_origin(prompt("b"), "human")], False),
    ("C23 verdict, then a queued side-session reminder (no origin)",
     [prompt("a"), assistant(VERDICT), queued_from("<system-reminder>\nx</system-reminder>")], True),
    ("C24 verdict, then a queued message from another session (origin peer)",
     [prompt("a"), assistant(VERDICT), queued_from("<cross-session-message>x", "peer")], True),
    ("C25 verdict, then plain text from a peer (origin peer, not meta)",
     [prompt("a"), assistant(VERDICT), with_origin(prompt("hello"), "peer")], True),
    ("C26 verdict, then an owner message queued mid-turn (origin human)",
     [prompt("a"), assistant(VERDICT), queued_from("tienimi aggiornato", "human")], False),
    # A queued prompt can be a list of blocks; its origin marker sits on the attachment
    ("C27 verdict, then a queued list: reminder + owner text (origin human)",
     [prompt("a"), assistant(VERDICT), queued_from([
         {"type": "text", "text": "<system-reminder>\nThe session ...</system-reminder>"},
         {"type": "text", "text": "Sì, scrivila"}], "human")], False),
    ("C28 verdict, then a subagent brief in the session file (isSidechain)",
     [assistant(VERDICT), dict(prompt("Read GUIDE_x.md whole."), isSidechain=True)], True),
]

# FS6: the refusal names the new scope and stays within 250 characters.
REFUSAL_WORDS = "since the latest user message"


def main():
    core = load(sys.argv[1])
    fails = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        ref = root / "ai_docs" / "reference"
        ref.mkdir(parents=True)
        (ref / "GUIDE_x.md").write_text("---\nstatus: CURRENT\n---\n# x\n", encoding="utf-8")
        target = root / "src" / "a.py"
        for name, records, expected in CASES:
            transcript = root / "t.jsonl"
            transcript.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
                                  encoding="utf-8")
            reason = core.verdict_reason({"tool_name": "Edit", "transcript_path": str(transcript),
                                          "tool_input": {"file_path": str(target), "new_string": "x"}},
                                         root)
            allowed = reason is None
            ok = allowed == expected
            if ok and name.startswith("C1 "):
                ok = REFUSAL_WORDS in reason and len(reason) <= 250
                name += " [FS6 text]"
            fails += not ok
            print("%-4s %-62s allowed=%-5s expected=%s" % ("ok" if ok else "FAIL", name, allowed, expected))
    if len(sys.argv) > 2:
        facts = core.transcript_facts(sys.argv[2])
        print("field:", None if facts is None else
              {k: facts[k] for k in ("assistant", "declared", "trivial")})
    print("RESULT:", "GREEN" if not fails else "RED (%d case(s) differ)" % fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
