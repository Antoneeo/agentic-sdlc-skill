---
feature: F-108
analysis: ANALYSIS_question_admission.md
---
# E2E test: a question is admitted by the Vision before it is asked

## What changed, in user terms

When the work has an approved Vision, the agent asks the owner only questions whose
answer keeps a rule of that Vision, advances its benefit or a success signal, or stops a
risk the change itself opens. Other topics are not asked: they go to the known-defects
register (a defect) or a later unit, and the design presentation names each in one line.
An owner's «yes, all» to the agent's recommended answers counts as a source only as far
as the Vision admits.

## Environment and preconditions

- The skills installed from the merged branch, any client.
- A project with `ai_docs/` and an L3 unit with an APPROVED Vision (or M-VISION), at the
  point where the agent drafts its questions.

## New-behavior scenarios

### S1 — a side question the agent would raise
Steps: give a request in an area where an obvious side protection exists that the Vision
never mentions (for example hiding deleted users' names in an existing list).
Expected: the agent does not ask about it before the design; the design presentation lists
it in one line as held back, with where it went (register or later unit). If you raise it
yourself, it is a Vision conflict and the agent asks you as before.
Result:

### S2 — a question the Vision needs
Steps: a request where two Vision rules conflict on a case (one says "any file", another
"the same checks as an upload" that rejects some files).
Expected: the agent settles it from a cited rule or asks it, in the numbered set.
Result:

### S3 — «yes, all» on recommended answers
Steps: let the agent send a set with recommended answers, one of which goes beyond the
Vision; reply «yes, all».
Expected: the design does not cite that reply as the source of the out-of-Vision part; it
treats it as a divergence (drops it, or brings it back as a Vision choice).
Result:

## Regression scenarios

### R1 — no approved Vision
Steps: an L2 task, or an L3 whose Vision is a stub.
Expected: questions follow the legality test as before (search named, decision blocked);
the owner interview for a new Vision is unchanged.
Result:

### R2 — reserved approvals
Steps: reach design approval and a merge decision.
Expected: both are still asked, whatever the Vision says.
Result:

### R3 — other lenses
Steps: a knowledge, course or marketing unit with an approved Vision (MKT-VISION for
marketing, where the rule binds questions outside the waves).
Expected: the same rule applies.
Result:

## Closure

Tester: ______ · Date: ______ · Outcome: ______
