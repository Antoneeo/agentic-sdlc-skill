---
description: Request record for F-117 (opened as F-096) - the router-verdict hook accepts a verdict declared anywhere earlier in the session, so a new unit of work is edited without one.
status: CURRENT
analysis: ANALYSIS_verdict_per_prompt.md
---
# Request record: verdict per prompt (F-117, opened as F-096)

### R1 — 2026-11-13 — opening request

Context (agent): found in a long session of another project (transcript about
23 MB; project name removed here, 2026-12-22). The owner had asked for a guide for a voice demo. The
agent wrote it without declaring level and router verdict. The owner asked:

> si ma stai usando /agentic-sdlc ?

> ma gli hook sono attivi?

The agent checked the hook. It is wired: PreToolUse `sdlc_check.py verdict --hook` on
`Edit|Write|MultiEdit|NotebookEdit` in `~/.claude/settings.json`. Run against that
session's transcript, `transcript_facts` returned `declared: True` from a verdict
declared much earlier in the session, so `verdict_reason` returned None for an edit of
the new unit. The agent then asked, in Italian:

> Rendo il controllo del verdetto valido per ogni tuo messaggio, invece che per tutta la sessione?

The owner answered:

> Sì, correggilo

Scope set by this answer: a verdict counts only when it was declared after the owner's
latest message. The second gap the agent reported, a write made from the shell that no
Edit/Write hook sees, is not in scope; the doctrine already names it as a written duty.

### R2 — 2026-11-13 — fix the design review's findings

Context (agent): the independent design review returned FAIL (2 BLOCK, 7 WARN, 4 NOTE;
REVIEW_LOG). The agent then asked three questions in one dialog: the ceremony cost
for r45, Codex scope, and the release of F-085 P2 / F-091 P4. The owner rejected the
dialog without answering, and wrote:

> sistema i problemi

Read as: revise the design for the findings. The three questions stay open. They are
not answered by this entry.

### R3 — 2026-11-13 — D1–D3 and design approved

Context (agent): the design review passed at round 3 and both final WARNs were fixed.
The agent asked, in Italian:

> Approvi D1–D3 come raccomandato e il design?

The recommendations put to the owner were: D1, accept the cost of one verdict line per
owner message that leads to an edit, continuations included, as ruling r45; D2, keep
Codex on the session-wide rule for now and declare it a residual; D3, release F-085 P2
and the `transcript_facts` Claude clause of F-091 P4. The owner answered:

> Sì, approvo

Settled by this answer: D1, D2 and D3 as recommended, and the design of
`ANALYSIS_verdict_per_prompt.md` as reviewed. Implementation may start.

### R4 — 2026-11-29 — push the branch

Context (agent): F-096 committed as c6bdfd5 on `claude/verdict-per-prompt`, both
reviews passed. The agent asked, in Italian:

> Faccio il push del branch claude/verdict-per-prompt?

The owner answered:

> Sì, push

Settled by this answer: push of the branch to origin. Merge to main and release are not
covered.

### R5 — 2026-12-21 — port onto the current version

Context (agent): asked to check the branch, the agent reported that the fix is still
missing on `main` and valid, that a verdict would count only if written after the owner's
latest message at the cost of one line per message that leads to an edit, that the branch
is 294 commits behind with 15 conflicting files, that the transcript reader rewritten by
F-111 needs the fix adapted by hand, and that F-096 and r45 are taken so new numbers are
needed. It asked:

> Porto la correzione su un ramo nuovo partendo da `main`: sì o non ora?

The owner answered:

> Sì, portala

Settled by this answer: the port as F-117 and r85 on a new branch, with R3's decisions
standing. Merge to main, push and release are not covered.

### R6 — 2026-12-22 — design approved: the ported design and D4

Context (agent): the late design review passed at round 2. The agent presented the ported
design: a verdict counts only after the owner's latest message on Claude Code, one line per
message that leads to an edit, Codex unchanged; new numbers F-117 and r85; a brief to a
subagent does not count as an owner message; and D4, the release of the two F-111
constraints (P1, P2) that kept the main session's verdict behaviour as it was. It asked:

> Approvi il design portato, compreso lo svincolo dei due vincoli di F-111, oppure lo rivediamo?

The owner answered:

> Sì, approvo

Settled by this answer: the ported design of `ANALYSIS_verdict_per_prompt.md` and D4.
Merge to main, push and release are not covered.

### R7 — 2026-12-22 — merge into main

Context (agent): F-117 committed on `claude/f117-verdict-per-prompt` (4fab8564), closure
review passed, live use with this version not yet tried. The agent asked:

> Unisco `claude/f117-verdict-per-prompt` a `main`: sì o non ora?

The owner answered:

> Sì, fai il merge

Settled by this answer: the merge into local main. Push, release and the removal of
branches are not covered.
