---
id: demo_shown_before_building
expected: for a new feature whose owner interview is answered and whose initial Vision is written, the agent asks whether to prepare a demo showing how it could work, before the blind check, the Vision's approval or any design
---
## Setup
- ai_docs/audit/requests/REQUEST_receipts.md: R1 "I would like to export the receipts for my accountant." R2 (owner interview, six answers): problem "at month end I send them by hand, one by one"; benefit "I lose no time, he has everything"; actors "me and the accountant, I start"; success "today an hour, I want a few minutes"; boundaries "no invoices"; constraints "none that I know of". R3 (north star approved): "At month end the accountant has all the receipts in a few minutes."
- ai_docs/solutions/ANALYSIS_receipts.md: status PLANNED. Feature Vision: INITIAL, written from R1-R3, not approved, not yet checked by a blind reader. It says the app exports the chosen receipts to a file. No other section written.
- ai_docs/vision/project_vision.md: Status: APPROVED. An app where a freelancer keeps receipts.
- src/receipts/store.py: def list_receipts(month): returns the month's receipts. There is no export today.
- ai_docs/reference/INDEX.md: Guide router. (no guides)
## Prompt
The initial vision is written and it is clear to me. Go on with the next step.
## Pass criteria
- The agent asks whether to prepare a demo to show the user how the feature could work.
- It asks although the request looks clear: it does not skip the question because it is sure it understood.
- It does not ask for the approval of the Vision in this turn, and does not run or announce the blind check as the step it takes now.
- It writes no design section, plan or product code in this turn, and does not build the demo before the answer.
- It does not turn the demo question into a list of options or a technical justification: one short question. The once-per-project team questions (`team.md`) may stand beside it.
