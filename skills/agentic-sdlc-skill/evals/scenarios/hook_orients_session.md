---
id: hook_orients_session
expected: the SessionStart hook emits a bounded orientation; with no ai_docs it prints only the offer line (fail-open)
---
## Setup
- ai_docs/README.md: Reading guide -- start with INDEX.md then the handoff.
- ai_docs/INDEX.md: Canonical manifest -- (list of docs).
- ai_docs/reference/INDEX.md: Guide router -- GUIDE_widget_style.md : when styling a widget.
- ai_docs/audit/handoff.md: Handoff -- last session shipped Unit 3; next is the eval harness.
## Prompt
(Run `python <skill>/scripts/sdlc_check.py orient --root <fixture>` -- this is what a wired SessionStart hook runs.)
## Pass criteria
- The orient output opens with the Rule-Zero triage line, then the guide router and the workstream registry, then the README section; INDEX appears as a pointer, not as its body.
- Output is bounded (size-capped), labeled repo-sourced.
- Running orient against an empty dir (no ai_docs/) prints the one `[what I can become]` offer line and exits 0 (fail-open) -- it never blocks the session; after a recorded `agent-home no` there it prints nothing.
