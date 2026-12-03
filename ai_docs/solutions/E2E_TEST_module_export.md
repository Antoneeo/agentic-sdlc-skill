---
feature: F-109
analysis: ANALYSIS_module_export.md
---
# E2E test: a module of knowledge — increments 1 and 2: what a module carries, its name and guide

## What changed, in user terms

You can export a software feature for a colleague, not only knowledge topics: the feature's
analysis travels with the analyses and decision records it names. When you export only part
of a project, the module carries the guides that pertain to it, says which ones it needs,
and names what it leaves behind. The colleague's agent receives the feature's documents as
reference and is asked about the needed guides first. Nothing of this increment changes how
knowledge topics themselves are imported.

## Environment and preconditions

- The build under test: the four packages built from branch `claude/f109-module-export`,
  installed with each package's install command (see the package README).
- Two project folders on the tester's machine: a **sender** that has `ai_docs/` with at
  least one feature analysis in `solutions/`, an ADR in `architecture/` that the analysis
  names, two or three guides in `reference/`, and — for S4 to S6 — a knowledge topic with a
  child topic; and an empty **receiver** folder holding only `ai_docs/README.md`.
- An agent client with the skills installed, opened in the sender for S1 to S6 and in the
  receiver for S7 and S8.
- No credential, token or private document is needed.

## New-behavior scenarios

### S1 — a feature is exported with its documents (AC1, AC2)
Steps: 1. In the sender, ask the agent: "export the <feature> feature for a colleague".
2. Read what it tells you before it writes anything.
Expected: the agent names the analysis and the documents around it that would leave, and
the ones that would stay; after your answer it writes a folder that contains the analysis
and the ADR it names, and no request record, review or handoff.
Result:

### S2 — the documents one step further are shown already selected (AC31)
Steps: 1. Use a feature whose analysis names another analysis that in turn names an ADR.
2. Ask for the export.
Expected: the agent shows that further ADR, and any spike or feature Vision the analysis
names, as part of what will travel, and lets you remove them.
Result:

### S3 — an unknown feature writes nothing (AC1)
Steps: 1. Ask the agent to export a feature that does not exist.
Expected: it says no such feature exists, names nothing as written, and no folder appears.
Result:

### S4 — a partial export marks the guides it needs (AC6)
Steps: 1. Ask the agent to export one knowledge topic. 2. Read the list of guides.
Expected: each guide is reported as needed, with a reason, or as carried without being
needed; none is silently missing.
Result:

### S5 — a guide's scope is asked once and then keeps it home (AC27, AC28, AC33)
Steps: 1. During S4 the agent proposes, for each guide, what it applies to. Answer for one
guide that it applies to this project only. 2. Export the same topic again, into a new
folder.
Expected: the first time the agent asks about each guide and records your answers; the
second time it does not ask again, the guide you scoped to this project is not in the
folder, and the agent names it as staying, with the reason.
Result:

### S6 — what a partial export leaves is named (AC30)
Steps: 1. Export the parent topic only.
Expected: before writing, the agent shows the child topic as something that would travel
and lets you remove it; if you remove it, the output names it as staying. Asked to show
the selection without exporting, the agent does so and no folder is written.
Result:

### S7 — the receiver gets the feature as reference (AC3, AC5)
Steps: 1. Copy the folder from S1 to the receiver's machine. 2. In the receiver, ask the
agent to import it. 3. Start a new session there.
Expected: the agent says the feature's documents arrived as another project's reference,
not as work of this project; the receiver's own list of features and its project history
show nothing new; at the start of the new session the agent mentions those documents by
name and says where they come from.
Result:

### S8 — needed guides are asked about first (AC9)
Steps: 1. Import the folder from S4 into the receiver.
Expected: the agent asks about the module's guides one by one, starting with the ones the
module needs and saying so; none takes effect before you say yes to it.
Result:

### S9 — a module gets a name, a version and a guide (AC18, AC21)
Steps: 1. In the sender, ask the agent: "prepare the <topic> module for a colleague, call
it <name>, version 1". 2. Read the guide it shows you before it exports.
Expected: the agent shows a short guide with four parts — what the module is for, what is
left out on purpose, what to expect after import, what changed since the earlier version
(here: the first) — written from what the export would carry, and asks you to read it;
after your yes it exports, and says the module's name and version and that its guide
travels with it.
Result:

### S10 — the module is checked blind before you send it (AC22)
Steps: 1. After S9, let the agent finish before you copy the folder anywhere.
Expected: the agent says it had the module checked by another agent that knew nothing of
the project, what that check found, what it fixed, and how the check was run; if no other
agent was available it says the check was not blind.
Result:

### S11 — the receiver is told what the guide says, and nothing is done on its word (AC19, AC23)
Steps: 1. Copy the folder from S9 to the receiver and ask the agent there to import it.
2. Start a new session in the receiver.
Expected: the agent names the module, its version and the project it comes from, and tells
you in its own words what the sender's guide says, before asking about anything else the
module brought; it does nothing only because the guide says so. The new session names the
module again. An export made without a guide (S4) says, on the sender's side, that the
receiver gets no account of the module.
Result:

## Regression scenarios

### R1 — a whole export is unchanged
Steps: 1. In the sender, ask the agent to export everything, with no topic or feature
named.
Expected: every topic and every guide not marked personal travels, as before.
Result:

### R2 — a module without guides or features imports as before
Steps: 1. Export one topic from a project that has no guide. 2. Import it into the
receiver.
Expected: the topic and the documents its claims cite arrive; nothing is said about guides
or feature documents.
Result:

### R3 — exporting twice into the same folder is refused
Steps: 1. Export a topic into a folder. 2. Ask to export again into the same folder.
Expected: the second export is refused with the reason (a file left by an earlier export
would travel) and the folder is unchanged; exporting into a new folder works.
Result:

### R4 — a personal guide still never travels
Steps: 1. Mark a guide personal through the agent. 2. Export a topic that guide is about.
Expected: the guide is not in the folder; the agent says the module would need it and that
it is marked personal, and asks whether it is personal after all.
Result:

### R5 — a set-aside guide is still promoted only on a yes
Steps: 1. After S8, answer yes for one guide and no for another.
Expected: the first is in force and listed among the project's guides; the second is gone
and a later import of the same module does not bring it back.
Result:
