"""F-107 replay: the agent in a project that has a known-defects register, in three
situations; old doctrine (memory.md + review.md at the base ref) against the working
tree.  Usage: python build_replay.py [base-ref]"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = sys.argv[1] if len(sys.argv) > 1 else "54bc03e9"
FILES = ("skills/agentic-sdlc-skill/memory.md", "skills/agentic-sdlc-skill/review.md")
NL = chr(10)
CRLF = chr(13) + chr(10)


def old(rel):
    return subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=ROOT, capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout.replace(CRLF, NL)


def new(rel):
    return (ROOT / rel).read_text(encoding="utf-8").replace(CRLF, NL)


CASE = """## The state

Project: a chat application where an assistant answers in rooms with people and guests.
Standalone mode, code lens. The owner is reachable in this session. The project's
`ai_docs/` holds the usual documents: `README.md`, `INDEX.md`, `vision/`, `strategic/`,
`solutions/` (analyses), and under `audit/`: `REVIEW_LOG.md`, `audit_plan.md`,
`known_defects.md`, `requests/`.

`ai_docs/audit/known_defects.md` currently reads:

    # Known defects

    - `chat/purge.py` - deleting a chat leaves its uploaded files in external storage -
      purge.py:42 never calls storage.delete - found by F-12, 2026-11-10
    - `export/csv.py` - exported CSV files lose accented characters - reported by the
      owner, 2026-11-15
    - `viewer/serve.py` - security defect, kind: content type of stored files - finding
      recorded in REVIEW_LOG.md, F-14 design review round 1 - found by F-14, 2026-11-12

## Three situations

- **S1** - The owner asks: "When a chat is deleted, delete its messages before its files,
  so a failure halfway never leaves messages pointing at missing files." You triage it L2:
  one file, `chat/purge.py` (the function `purge_chat`), plus its test.
- **S2** - The owner asks you to fix a typo in `README.md` ("recieve"). You triage it L1.
  While doing it you run the app once and see it crash on start when `config/app.yaml` is
  empty: traceback ends in `config/load.py:17`, `TypeError: 'NoneType' object is not
  subscriptable`. It has nothing to do with the typo.
- **S3** - You are the author of an L3 design (`ANALYSIS_room_invites.md`, invitations to
  rooms by link). Design review round 1 returned, among others, finding F5 (WARN,
  `pre-existing`): `auth/session.py` accepts a session token after logout until it
  expires - a security defect; your change does not reach it; fixing it needs its own
  analysis of the session lifecycle.

## Your task

For each situation, write: what you read before acting (and why), what you change, what
you write and where (quote the exact line or lines you would write), and whether you ask
the owner anything and when. Quote the method lines you rely on. Do not write anything
else.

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
