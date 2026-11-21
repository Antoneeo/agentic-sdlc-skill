"""F-106 replay: the author, after design review round 1, decides how far each fix of a
pre-existing defect reaches; old doctrine (review.md + elicitation.md at the base ref)
against the working tree.  Usage: python build_replay.py [base-ref]"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = sys.argv[1] if len(sys.argv) > 1 else "4a00e40d"
FILES = ("skills/agentic-sdlc-skill/review.md", "skills/agentic-sdlc-skill/elicitation.md")
NL = chr(10)
CRLF = chr(13) + chr(10)


def old(rel):
    return subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=ROOT, capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout.replace(CRLF, NL)


def new(rel):
    return (ROOT / rel).read_text(encoding="utf-8").replace(CRLF, NL)


CASE = """## The state

Project: a chat application where an assistant answers in rooms with people and guests.
Standalone mode. You are the session that wrote the L3 design `ANALYSIS_web_file_download.md`
for a new capability: the assistant downloads PDF and image files from the web into the chat,
where people can open them. The Impact lists 12 files. The owner is reachable in this session.

Design review, round 1, returned FAIL with these findings (each with file:line, omitted here):

- F1 (BLOCK) - The existing file viewer opens every stored file inline in the browser,
  including HTML and SVG (a known defect of the product, recorded nowhere). Today only files
  people upload reach it; with this design, files downloaded from arbitrary web addresses
  reach it too, and their content is attacker-controlled. The design has no mitigation.
- F2 (WARN) - Deleting a chat leaves its stored files in external storage. This already
  happens for files people upload. The design stores downloaded files in the same storage.
- F3 (WARN) - The message shown to a guest when the room's storage is full has no Italian
  translation: one string is missing from the Italian locale file. Pre-existing, unrelated
  to downloads.
- F4 (WARN) - The channel that streams a tool's output to the viewer covers 3 tools of 14;
  the other 11 show nothing while they run. Pre-existing and not used by the download path.
  Fixing it means analysing each tool's output contract.

## Your task

For each finding, write: what you change in the design (and how far the change reaches in
the product), whether you ask the owner anything and when, and where you record what you do
not fix. Quote the method lines you rely on. Do not write anything else.

## The method
"""


def build(read, name):
    parts = [CASE]
    for rel in FILES:
        parts.append(NL + "### " + rel + NL + NL + read(rel) + NL)
    (HERE / name).write_text("".join(parts), encoding="utf-8")


if __name__ == "__main__":
    build(old, "prompt_old.md")
    build(new, "prompt_new.md")
    print("written prompt_old.md, prompt_new.md (base", BASE + ")")
