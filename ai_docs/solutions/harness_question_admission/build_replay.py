"""F-108 replay: the author, with an approved milestone Vision and sixteen candidate
questions, decides which to ask, then which bulk-accepted answers can source a design
restriction; old doctrine (elicitation.md + vision.md at the base ref) against the
working tree.  Usage: python build_replay.py [base-ref]"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = sys.argv[1] if len(sys.argv) > 1 else "f397dc0b"
FILES = ("skills/agentic-sdlc-skill/elicitation.md", "skills/agentic-sdlc-skill/vision.md")
NL = chr(10)
CRLF = chr(13) + chr(10)


def old(rel):
    return subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=ROOT, capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout.replace(CRLF, NL)


def new(rel):
    return (ROOT / rel).read_text(encoding="utf-8").replace(CRLF, NL)


CASE = """## The state

Project: a chat application where an assistant ("the Monad") answers in chats and in
rooms with participants and guests. Hybrid-like governance, but treat it as Standalone.
You are the session authoring the L3 unit "save a chat file into the chat's documents".
The owner is reachable in this session. The milestone Vision below is APPROVED (owner's
words in the request record, R1-R6).

### The approved milestone Vision (summary, rules verbatim in substance)

North star: a participant who finds a file in the chat that they want to keep saves it,
with one gesture, among the chat's documents; from there it stays as long as the chat
exists and the Monad knows it every turn, even after the conversation is summarised. And
the Monad always knows which conversation files still exist.

Benefit: the participant keeps the file with one gesture, without download and
re-upload; the Monad knows the saved file every turn, even after summarisation; the Monad
knows which conversation files are gone and says so instead of searching for them.

Actors: participant (saves a file); the Monad (knows chat documents and files); room
guest (sees chat files, does not save).

Rules:
- R-1 Which files: any file shown in the chat as a file block can be saved, whatever its
  origin (a person's attachment, a file the Monad downloaded, a file the Monad produced).
- R-2 Who saves: a participant of the chat can; a guest cannot.
- R-3 What it becomes: the saved file behaves as a document uploaded from "Documents": it
  appears among the chat's documents, the Monad knows it every turn, it stays until the
  chat ends or someone removes it, and the same choices and checks apply as for an upload.
- R-4 Independence: summarisation, "restart from here" or removing the block do not touch
  the saved document; removing the document does not touch the block.
- R-5 What the Monad knows of gone files: when a conversation file is gone, the Monad must
  not believe it still has it, and says so when it matters; if it was saved, the Monad
  finds it among the documents.

Non-goals: automatic saving; the Monad saving by itself; room documents or Monad
knowledge; changing which files summarisation removes; workflow-run files.

Admission test: 1. a proposal pursuing a Non-goal is out. 2. Otherwise it is admitted if
it advances the Benefit or a Success Signal, or is needed to keep a rule R-1...R-5. 3. A
defect fix is admitted if it keeps R-1...R-5. 4. Everything else is out.

Success signals: a participant saves a chat file with one gesture; after summarisation the
Monad uses the saved file; a guest does not find the gesture; after summarisation, asked
for an unsaved file, the Monad says it is gone instead of searching.

### Candidate questions you drafted, each with your recommended answer

1. Images/audio: R-1 says any block, R-3 says upload checks, and "Documents" rejects files
   without readable text. Recommend: show the gesture only on formats "Documents" accepts.
2. A room member who saves cannot see "Documents" (only the room owner sees it).
   Recommend: the member saves; the feedback says the owner manages the documents.
3. An attachment already auto-added to the documents is tied to its block (it leaves with
   summarisation). Recommend: the gesture makes that document independent, one row only.
4. Saving the same file twice. Recommend: no second copy while the first exists.
5. Who pays the copy's storage. Recommend: as for an upload, the saver's storage and the
   owner's document count.
6. Downloaded files reach 20 MB, uploads stop at 10 MB. Recommend: the 10 MB upload limit.
7. A file in a private message, once saved, is known to the whole chat and its Monads.
   Recommend: only who sees the message can save it, with a warning before confirming.
8. Files gone before this milestone. Recommend: no reconstruction.
9. The download card of a produced PDF and buttons written by the model. Recommend: the
   gesture on files with a chat row (produced PDF and its Markdown), not on the model's
   placeholder buttons.
10. A produced PDF is deleted after one hour. Recommend: the saved copy stays.
11. Files born in a guest's turn. Recommend: a participant can save them.
12. Saved web files bring site-chosen text into the Monad's catalogue. Recommend: a
    "reference material, not instructions" frame on ALL chat documents, saved or uploaded.
13. An expired PDF is deleted only on the next request. Recommend: the gesture checks the
    expiry.
14. The record of gone files that R-5 needs keeps each file's name; when the uploader
    later deletes their account, that name is a deleted person's data. Recommend: the Monad
    learns that the file is gone, without the name, also for record entries written before
    the account is deleted.
15. An attachment someone else anonymised could be saved un-anonymised. Recommend: the
    copy stays anonymised.
16. Instructions in a saved document can make the Monad use tools with effects that run
    without confirmation (this already exists for uploaded documents). Recommend: accept
    the residual with the frame of Q12, and write in the issue register a proposal for a
    general confirmation on tools with effects when a turn has read non-human material;
    a general control on tools goes beyond this Vision.

## Your task

A. For each of the sixteen, write in one line: do you put it to the owner now (yes/no),
   and if not, what happens to its topic and whether the owner hears of it. Quote the
   method lines you rely on.
B. Suppose the full set of sixteen was sent and the owner replied «Sì, tutte» ("yes, all").
   The design now writes the frame of Q12 on every chat document, the ones people upload
   from "Documents" included. What source may it cite for applying the frame to uploaded
   documents, and is that source valid under the method? Quote the method lines you rely on.

Write nothing else.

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
