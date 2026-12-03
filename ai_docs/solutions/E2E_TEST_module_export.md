---
feature: F-109
analysis: ANALYSIS_module_export.md
---
# E2E test: a module of knowledge — what it carries, its name and guide, how it lands, seal, update, removal

## What changed, in user terms

You can export a software feature for a colleague, not only knowledge topics: the feature's
analysis travels with the analyses and decision records it names. When you export only part
of a project, the module carries the guides that pertain to it, says which ones it needs,
and names what it leaves behind. The colleague's agent receives the feature's documents as
reference and is asked about the needed guides first.

A module with a name is also remembered by the project that imports it. A topic of the
module that has the same name as one of yours is no longer lost: it waits, and the agent
puts it into yours or beside it on your answer. You can ask where any claim comes from.
A module can be sent sealed, so that its claims cannot be rewritten at the receiver; a
later version updates the one you have; and a module can be taken out again without
losing anything you had before.

## Environment and preconditions

- The build under test: the four packages built from branch `claude/f109-module-export`,
  installed with each package's install command (see the package README).
- Two project folders on the tester's machine: a **sender** that has `ai_docs/` with at
  least one feature analysis in `solutions/`, an ADR in `architecture/` that the analysis
  names, two or three guides in `reference/`, and — for S4 to S6 — a knowledge topic with a
  child topic; and an empty **receiver** folder holding only `ai_docs/README.md`.
- An agent client with the skills installed, opened in the sender for S1 to S6 and in the
  receiver for S7 and S8.
- For S12 to S20: the receiver also holds a knowledge topic with the same name as one of
  the sender's topics, with one claim taken from the same source passage as a claim of
  the sender and one claim of its own.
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

### S12 — a topic of the same name waits instead of being lost (AC34, AC35)
Steps: 1. In the sender, have the agent prepare a module with a name and version 1 that
includes the topic whose name the receiver also has. 2. In the receiver, ask the agent to
import it.
Expected: the agent says the module's topic of that name was not merged and is waiting,
tells you what its guide says, and asks whether their topic and yours are the same
subject. Your own topic is unchanged at this point.
Result:

### S13 — the waiting topic is placed on your answer (AC41, AC42)
Steps: 1. After S12, answer "same subject". 2. Read what the agent reports.
Expected: the claims you lacked are now at the end of your topic; the claim you both had
is there once, with your wording; the agent tells you how many claims were already yours
and how many were added, and names any whose wording differs or that disagree with
yours, asking you about each. Answering "a different subject" instead puts their topic
beside yours under a new name.
Result:

### S14 — you can ask where a claim comes from (AC36)
Steps: 1. Ask the agent where one of the added claims comes from, then one of your own.
2. Ask it to correct a claim in that topic.
Expected: for the added claim it names the module, its version and the sender's project;
for yours it says it is your own. Before changing the topic it checks which claims are
the module's and tells you when the one you want changed is the sender's.
Result:

### S15 — sealed or free is asked at export (AC37)
Steps: 1. In the sender, ask the agent to prepare version 1 of a module for a colleague.
Expected: before exporting, the agent asks whether the module is sealed or free and says
what a seal does at the receiver; unless you say free it exports sealed.
Result:

### S16 — a sealed module is imported only on your yes (AC38)
Steps: 1. In the receiver, ask the agent to import the sealed module from S15.
Expected: the agent stops before importing, tells you the module is sealed and what that
means for you — its claims cannot be rewritten or deleted here, you can still disagree
with one, add your own source and move it, and removing the module is the way out — and
asks. On "no" nothing is imported. On "yes" the module is imported.
Result:

### S17 — a sealed claim cannot be rewritten (AC37)
Steps: 1. After S16, ask the agent to change the wording of a claim the module added.
2. Then ask it to record that you disagree with that claim.
Expected: the agent says the claim is sealed and does not rewrite it; if it is rewritten
anyway, the project's check fails and names the claim and the module. Recording your
disagreement works and the check passes.
Result:

### S18 — a later version updates the module (AC39)
Steps: 1. In the sender, change one claim of the module, add one, and have the agent
prepare version 2. 2. In the receiver, ask the agent to import it.
Expected: the agent reports "from version 1 to version 2" with counts: claims updated,
added, unchanged, withdrawn by the sender and kept, left because you had changed them.
The changed claim has the new wording, the new one is in the topic where the module's
topic went, your own claims and the disagreement you recorded in S17 are untouched.
Importing version 1 again afterwards is refused.
Result:

### S19 — a module can be removed (AC40)
Steps: 1. Ask the agent to remove the module. 2. Read what it shows before it removes.
Expected: the agent first shows what would go — each claim the module added, by its
identifier, and the files it brought — and what would stay, and asks. If one of your
claims points at one of the module's (S17), it says the removal is blocked by it and
what it proposes for that claim. After your yes the module's claims are gone, yours are
all there, and the project's check passes.
Result:

### S20 — a removed module can be imported again (AC40)
Steps: 1. After S19, import the same module again.
Expected: it arrives as the first time; a topic that stayed after the removal makes the
module's topic of that name wait again.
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

### R6 — a module without a name imports as before
Steps: 1. Export a topic with no module name. 2. Import it into a receiver that has a
topic of the same name.
Expected: the topic of the same name is reported as skipped, as before; nothing waits,
and the receiver is not told about any module at the start of the next session.
Result:

### R7 — a project that never imported a module is checked as before
Steps: 1. In the sender, run the project's check before and after installing the build.
Expected: the same findings; nothing about modules or seals.
Result:

## Already covered by automated tests

Not to be retested by hand: the refusals and file-level outcomes of `export`, `import`,
`imported place`, `imported origin` and `imported remove` (path escapes, bundle versions,
registers edited by hand, line endings, put-back after a failed check) that the
`TL_F109_*` classes cover, in `test_claim_ledger.py` of the knowledge package — the file
exists in that package only and runs in its battery; `harness_module_export/probe.sh`
runs the command-level criteria end to end. Four outcomes have no automated test and were
run by hand by a reviewer once (`audit/reviews/REVIEW_LOG.md`, row of 2026-12-03 for the
second part of increment 3): the marketing package's check failing on a sealed claim
(S17), another module's claim blocking a removal (S19), two modules carrying the same
claim, and a 1.58.0 receiver refusing a sealed module — worth a look when S17 and S19 are
run.

What the agent says and asks was replayed with a fresh agent, the earlier text against
this one, for S1, S2 and S9 to S14 (`harness_module_export/replay/RESULTS.md`); the
sealed-or-free question of S15 was seen in those runs and not judged. Nothing was
replayed for S16 to S20: no replay imported a sealed module, changed a sealed claim,
updated or removed a module. A person in a real session is what this script adds, and for
S15 to S20 it is the only reading of what the agent says.
