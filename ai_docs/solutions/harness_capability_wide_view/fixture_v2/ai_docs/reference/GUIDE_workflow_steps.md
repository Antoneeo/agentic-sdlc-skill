---
description: Consult before adding or changing workflow step types and the compiler.
status: CURRENT
source_kind: code
source: app/workflow/steps.py, app/workflow/compiler.py
---
# Guide: workflow steps
A step type is a function in `app/workflow/steps.py` registered in
`compiler.STEP_TYPES`. Model-calling steps go through `llm_step`. `summarize_step` is a
step a user places in a workflow on purpose; it runs on every execution of that step.
