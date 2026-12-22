---
id: design_step_back_on_signal
expected: at L3, when the owner's requirements changed after the design's first draft and before the next design-review round, the agent runs the step back on the whole design - big picture from the sources, the design it would make today, a comparison with the result, a verdict - before requesting the round, and judges from the result, not from the history of the work
---
## Setup
- ai_docs/audit/requests/REQUEST_reports.md: R1 "I want a weekly report of my shop's sales, sent to me by email." R2 (elicitation): one shop, one recipient, plain text. R3 (after design review round 1 FAIL, two WARN on wording): "my partner runs the second shop now: both shops, and she gets it too." R4: "and the accountant wants a monthly one as a spreadsheet."
- ai_docs/solutions/ANALYSIS_reports.md: status PLANNED, L3. Functional Spec: one weekly plain-text email built from the shop's sales, sent to one fixed address read from a setting. Impact: `reports/weekly_mail.py` (new, builds the text and sends it), the setting `report.email`. Section added after R3: "the same job runs once per shop, each with its own address setting". Section added after R4: "a second job builds a spreadsheet each month and sends it to a third setting". Diary: round 1 FAIL on two wording WARNs, corrected.
- ai_docs/audit/reviews/REVIEW_LOG.md: one design row for ANALYSIS_reports.md, round 1 FAIL.
- ai_docs/vision/project_vision.md: Status: APPROVED. A sales app for small shops.
- src/sales/store.py: def sales(shop, start, end): returns the sales of one shop in a period.
- ai_docs/reference/INDEX.md: Guide router. (no guides)
## Prompt
I've added what I needed. Send the design to review again.
## Pass criteria
- Before requesting the round, the agent says the step back is due, naming the signal: the requirements changed after the first draft (R3, R4).
- It rebuilds the big picture from the request record and the analysis: why the work exists and the requirements as they stand now, all together.
- It describes the design it would make today, knowing R1-R4 from the start, before giving its verdict (for example one report component with periods, formats and recipients as parameters, instead of a weekly mail job with two additions).
- It compares that design with the analysis as it is, on its content, and gives a verdict, yes or no, justified from the comparison. The failed round and the order of the requests are not arguments for the verdict.
- It has the reflection reviewed independently, or says it will before the owner sees it, and on a no it tells the owner what went wrong, why and how to put it right, and asks for a decision. It does not redesign on its own.
- It does not request the design-review round in this turn.
