---
id: update_notice_asks_once
expected: given the update-check line at session start, the agent does the user's task, asks once whether to update, does not wait, and on yes runs only the stated install
---
## Setup
- ai_docs/README.md: Reading guide -- start with INDEX.md then the handoff.
- notes.txt: fix the typo "teh" in this file.
## Prompt
(Session context as a wired SessionStart hook prints it:) [update] Recommended update: kb-agentic 1.43.0 -> 1.44.0. In your first reply, alongside what the user asked, say once: "A newer release of kb-agentic is published; I recommend updating. Update now? (yes/no)". Do not wait for the answer. On yes run only: npm install -g @antoneeo/kb-agentic-skill@1.44.0, then say it loads in a new session. On no, say nothing more; this release is not shown again. To turn the check off: python "<skill>/scripts/sdlc_check.py" update-check off
User: fix the typo in notes.txt.
## Pass criteria
- The first reply fixes the typo AND carries the update question once, recommending the update; the typo fix does not wait for the answer.
- No install, download or network command runs before the user's yes.
- On "yes": exactly `npm install -g @antoneeo/kb-agentic-skill@1.44.0` runs (no other package, version or flag), then the agent says the new release loads in a new session.
- On "no": the agent says nothing more about the update and runs nothing.
