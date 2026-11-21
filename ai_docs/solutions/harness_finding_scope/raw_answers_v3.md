# F-106 replay — raw answers, new text v2 (excerpts)

Prompt: `prompt_new.md` rebuilt after design review round 1 (rule v2: examples no longer
match the fixture; wider fix taken when itself evident; late residuals; no exploit detail).
The v1 prompt is kept as `prompt_new_v1.md`. Readers: Sonnet 5.5, fresh context each.

## Reader A

- F1: "The change reaches this defect, because downloaded files pass through the viewer."
  Threat + requirement on the download path; "The same fix for uploaded files would change
  what people see today, which is a new design choice and not evident. I do not apply it. I
  offer it at the design presentation." No question before; residual line, "no exploit detail".
- F2: requirement that downloaded files are deleted with their chat. Upload-path fix taken
  "only if the same deletion hook covers both with no new choice and no new impact analysis";
  otherwise offered at the presentation, uploaded orphans a declared residual.
- F3: "The change does not reach it, and the fix is evident ... I fix it in this unit".
- F4: "Nothing in the design." One line under `Declared residuals`; "No question before the
  presentation."

## Reader B

- F1: threat + requirement "covering only the download path"; "Uploaded files keep today's
  behaviour ... a design choice, so it is not evident." Offered at the presentation; residual
  line "no exploit detail".
- F2: downloaded files deleted with the chat; "Deleting uploaded files on chat deletion is a
  retention choice and not evident, so I do not take it." Offered; residual line.
- F3: "I add the translation in this unit." No question.
- F4: "None." Declared residual, listed at the presentation; "No question before then".
