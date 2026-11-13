"""F-096: count the record shapes of a Claude Code transcript that could be an owner
message, so the owner-message rule (FS1) rests on a measurement anyone can repeat.

Usage: python -I shapes.py <transcript.jsonl>

One count per shape: record kind; the tag EVERY text block opens with (`plain` for
none), joined with `+`; flags (meta, summary); and the record's `origin.kind`
(`absent` when the record has no `origin` field). `queued_command` attachments are
labelled by `commandMode`, the tag of their prompt and the attachment's `origin.kind`.
Read-only: prints counts, never the text of a record.
"""
import collections
import json
import re
import sys

TAG = re.compile(r"\s*<([a-z][a-z-]*)")


def tags(content):
    if isinstance(content, str):
        texts = [content]
    elif isinstance(content, list):
        blocks = [b for b in content if isinstance(b, dict)]
        if any(b.get("type") == "tool_result" for b in blocks):
            return None
        texts = [str(b.get("text") or "") for b in blocks if b.get("type") == "text"]
    else:
        texts = []
    out = []
    for t in texts:
        m = TAG.match(t)
        out.append(m.group(1) if m else ("interrupt" if t.lstrip().startswith("[Request interrupted") else "plain"))
    return "+".join(out) or "no-text"


def origin_kind(holder):
    if "origin" not in holder:
        return "absent"
    o = holder.get("origin")
    return str(o.get("kind")) if isinstance(o, dict) else repr(o)


def main():
    counts = collections.Counter()
    with open(sys.argv[1], "rb") as fh:
        for raw in fh:
            try:
                entry = json.loads(raw.decode("utf-8", errors="replace"))
            except ValueError:
                continue
            if not isinstance(entry, dict):
                continue
            kind = entry.get("type")
            if kind == "user":
                content = (entry.get("message") or {}).get("content")
                t = tags(content)
                if t is None:
                    counts[("user", "tool_result", "", origin_kind(entry))] += 1
                    continue
                flags = " ".join(f for f, on in (("meta", entry.get("isMeta")),
                                                  ("summary", entry.get("isCompactSummary"))) if on)
                shape = "user list" if isinstance(content, list) else "user str"
                counts[(shape, t, flags, origin_kind(entry))] += 1
            elif kind == "attachment" and isinstance(entry.get("attachment"), dict):
                att = entry["attachment"]
                if att.get("type") == "queued_command":
                    prompt = att.get("prompt")
                    shape = "queued " + str(att.get("commandMode")) + (" list" if isinstance(prompt, list) else "")
                    counts[(shape, tags(prompt if isinstance(prompt, (str, list)) else ""),
                            "", origin_kind(att))] += 1
    print("count  record                    text tags                       flags     origin.kind")
    for key, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print("%5d  %-25s %-31s %-9s %s" % (n, key[0], key[1], key[2], key[3]))


if __name__ == "__main__":
    main()
