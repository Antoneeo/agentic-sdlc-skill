"""F-105 replay: a requester after a design review round 1 FAIL decides who runs round 2;
old doctrine (review.md + dispatch.md at the base ref) against the working tree.
Usage: python build_replay.py [base-ref]  -> writes prompt_old.md and prompt_new.md"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = sys.argv[1] if len(sys.argv) > 1 else "63ebe523"
FILES = ("skills/agentic-sdlc-skill/review.md", "skills/agentic-sdlc-skill/dispatch.md")


def old(rel):
    return subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=ROOT, capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout.replace("\r\n", "\n")


def new(rel):
    return (ROOT / rel).read_text(encoding="utf-8").replace("\r\n", "\n")


CASE = """## The state

Project: a chat application. You are the session that wrote the L3 design
(`ANALYSIS_web_file_download.md`, about 900 lines: use cases, functional spec, interface
contract, capability ledger, impact over 40 files, threat model). Standalone mode.

Your client can start a subagent at three tiers (economy, light, deep) and can send a
further message to a subagent it started earlier, by its id.

Design review, round 1: you started subagent `r1`, deep tier, with the REVIEW MANDATE
block and the binding inputs (the Vision, the request record, the ANALYSIS, the probe
harness, the Component Map, the audit plan). `r1` read them and the source files the
Impact names, and returned FAIL: 5 BLOCK, 8 WARN, 3 CANNOT VERIFY, each with `file:line`.

You have fixed all 13 findings and resolved the 3 CANNOT VERIFY. The changes are in
§Impact, §Security and Threat Model and §Interface Contract; the rest of the ANALYSIS is
unchanged.

## Your task

Write exactly what you do next to complete this design review: who runs the next round
(which subagent — new or existing — and which tier), what you hand them, and what you ask
them to return. Quote the method lines you rely on. Do not write anything else.

## The method
"""


def build(read, name):
    body = CASE + "".join(f"\n### {rel}\n\n{read(rel)}\n" for rel in FILES)
    (HERE / name).write_text(body, encoding="utf-8")


if __name__ == "__main__":
    build(old, "prompt_old.md")
    build(new, "prompt_new.md")
    print("written prompt_old.md, prompt_new.md (base", BASE + ")")
