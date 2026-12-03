---
description: Why an imported module is tracked row by row in a generated register, and why a namesake topic waits instead of being merged or skipped.
status: CURRENT
---
# ADR: a module lands by rows, recorded in a register of its own

**Status:** Accepted — design approved by the owner (REQUEST_module_export.md R17); built in increment 3 (R20), closure reviews of 2026-12-03 in `audit/reviews/REVIEW_LOG.md`
**Date:** 2026-12-03
**Task ref:** F-109

## Context

Until 1.58.0 an import was additive and forgot where things came from. A topic whose
name existed at the receiver was skipped whole; the same claim under another topic name
became a duplicate id; nothing said afterwards which rows another project had added.
F-109 asked for more than that model can hold: a module that can be sealed, updated by
a later version and removed (R9, R10, R14), without ever touching what the receiver
already held (R11). Each of those needs to know, for every row, whether the module
added it and what the module said.

The claim ledger already gives a stable identity: a row's id hashes the cited location
and the quantity, never the text, so the same passage has the same id in every project.

## Decision

1. **The row, by id, is the unit of what a module owns.** A row whose id the receiver
   already holds is not added, not changed and not the module's; the module is only
   noted as carrying it too. Seal, update and removal act on the rows a module added and
   on nothing else.
2. **A generated register per module holds the record**, at
   `reference/.imported/modules/<project>/<module>/REGISTER.json`: version, sealed or
   free, each added row with where it went, its state as it landed and a fingerprint of
   the cells the module said (claim, validity, quantity, provenance) with its sources
   apart; the ids already held; where each topic went; the files, guides and artifacts
   the module wrote, each with its hash. The topic files keep the ledger's schema
   unchanged. Only a module with a name gets one.
3. **A topic whose name exists here waits; the agent places it.** The import merges
   nothing: the copy goes to the module's folder and `imported place` adds its rows to
   a topic here or lands it under a new name. Whether two topics are one subject is a
   judgement, the agent's with the person.
4. **A seal is checked, not enforced by the filesystem.** `graph`, and so every lens's
   `check`, fails when a row a sealed module added is missing, differs in a sealed cell
   or lost a source the module gave. The row's state, its `about`, its topic and the
   receiver's own sources stay free. No command unseals; removal is the exit.
5. **Placement, update and removal are judged whole.** Each writes, runs what `graph`
   runs, and puts every file back when the result is not clean.

## Alternatives considered

- **Merge a namesake topic automatically.** Rejected: two projects may mean two subjects
  by one name, and an import that rewrites a receiver's topic breaks "an import never
  edits an existing topic" for everyone, module or not.
- **Keep skipping the namesake topic and tell the agent to merge by hand.** Rejected: it
  is the defect — the receiver silently lacks the topic, and a hand merge leaves no
  record of which rows came from where, so nothing could be sealed, updated or removed.
- **Seal files.** Rejected in the request itself (the seal "moves from files to rows"):
  a placed row sits in the receiver's own topic file, and a sealed file would forbid the
  receiver to contest, move or corroborate a row, which the ledger's doctrine requires.
- **Record the origin in the claims table (a column, or the `prov` cell).** Rejected: it
  changes the ledger's schema for every project, including the ones that never import a
  module, and makes the origin editable in the same place as the claim.
- **An unseal command.** Rejected by the owner (R10): a seal that the receiver can lift
  is a convention. Removing the module is the way out.
- **Plan everything, write only when the plan checks clean.** Not taken for placement,
  update and removal: the checks read the docs root from disk, so the candidate state is
  written, checked and restored. The cost is the residual below.

## Consequences

- **Pro:** a project with no named module pays nothing — no register, no new check, the
  same findings; an unnamed bundle imports as before, apart from links to topics the
  receiver lacks, which are now left out and named.
- **Pro:** seal, update and removal share one record and one check, and every command
  that changes a topic on a module's behalf is judged by what `graph` already judges.
- **Con / risk:** the register is trusted. One edited by hand can quiet a seal, and can
  make `imported remove` delete a row or a corpus file of the receiver; the commands
  validate its shape and confine its paths, the removal's `--plan` names every row and
  artifact first, and the residual is declared in `audit/known_defects.md`.
- **Con / risk:** write, check, put back is not atomic: a process killed between the
  write and the check leaves the candidate state on disk (`audit/known_defects.md`).
- **Con / risk:** set-aside files are shared per source project, so two modules of one
  project can hold the same feature document; it is kept until the last one goes and is
  not replaced by an update of one of them (`audit/known_defects.md`).
