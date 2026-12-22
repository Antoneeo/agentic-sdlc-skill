# F-117 doctrine replay (FS7)

**Case (REQUEST R1).** Long session; a verdict was declared for an earlier unit. The
owner sends a new request ("fai una guida se manca.."). The agent writes the guide with
no level and no router lookup. Question asked of each text: does it make those edits
non-compliant?

## Old text (main 1e7941e; same sentences on main 3fd0b2cc, 2026-12-21) — RED

| Text | Reading on the case |
|---|---|
| agentic `SKILL.md` Rule Zero duty: "Declare the chosen level to the user when you start operational work." | Undecided: the agent can hold that operational work started days earlier. Same sentence in kb (:53) and mkt (:60); course (:23) "at the start of operational work". |
| agentic `SKILL.md` hook sentence: "an edit … is refused until the session shows a verdict (or `Level: L1`)" | Compliant: the session shows one. |
| agentic `ENFORCEMENT.md` residual: "a verdict anywhere earlier in the session counts" | Compliant, stated as accepted. |
| kb/mkt/course `ENFORCEMENT.md`: "the session transcript shows no guide-router verdict" | Compliant: it shows one. |

Result: no sentence makes the case's edits a violation. RED.

## New text (F-117 working tree) — GREEN

| Text | Reading on the case |
|---|---|
| Duty, all four lenses: "… and again after each user message before your next edit" | Violation: a user message arrived and no line followed it. |
| agentic hook sentence: "refused until a verdict (or `Level: L1`) declared after the user's latest message shows" | Refused. |
| agentic `ENFORCEMENT.md`: "since the user's latest message, no line …"; the old residual removed | Refused; the user-message definition names the owner's typed request. |
| kb/mkt/course `ENFORCEMENT.md`: "no guide-router verdict since the user's latest message" | Refused. |

Result: every text names the latest user message; the case is a violation. GREEN.

**Control (UC4).** A side-session reminder arriving after the verdict: under the new
agentic `ENFORCEMENT.md` definition it is not a user message, so the verdict stands —
the coordinating session pays nothing new. Matches probe C12 and C23.
