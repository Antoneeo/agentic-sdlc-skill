---
feature: F-102
analysis: ANALYSIS_import_allowlist.md
---
# E2E test: import accepts only knowledge

## What changed, in user terms

`import` used to write every file a bundle carried, as long as it stayed under `ai_docs/`:
a colleague's bundle could bring a Vision, a guide or a workstream into your project. Now it
writes only topics and corpus files. Anything else refuses the whole bundle, and every such
file is named with its reason. Files that a file manager adds in transit (`.DS_Store`,
`Thumbs.db`, `__MACOSX/`) are skipped with one note. On the sending side, `check`/`graph`
warns on a claim whose source is not a corpus file, and `export` notes each such file.

## Environment and preconditions

- kb-agentic installed from the merged branch (`npm i -g`, then the install command).
- Two scratch projects, A and B, each with `ai_docs/README.md`. The ready-made fixture is
  `ai_docs/solutions/harness_import_allowlist/probe.sh` (run it with the installed
  `sdlc_check.py` and an empty folder); the scenarios below are the same steps by hand.

## New-behavior scenarios

### S1 — a knowledge bundle lands as before
Steps: in A, a topic `pricing` whose claim cites `corpus/given/prezzi.txt` (with sidecar);
`sdlc_check.py export --out ../b --topics pricing`; in B, `sdlc_check.py import ../b`.
Expected: B gains `topics/pricing.md`, `corpus/given/prezzi.txt` and its `.meta.md`.
Result:

### S2 — a tampered bundle is refused whole
Steps: add `vision/project_vision.md`, `reference/GUIDE_push.md`, `audit/HANDOFF_x.md` to
`../b`; in a fresh B, `sdlc_check.py import ../b`, then the same with `--dry-run`.
Expected: three `[ERROR] bundle entry '…' is not knowledge` lines, then "nothing was
written"; exit code 1; B unchanged, also after the dry run.
Result:

### S3 — a claim citing a project file is named where it is written
Steps: in A, add `architecture/ADR_2026-11-20_pricing.md` and a claim citing it at `#L3-3`;
run `sdlc_check.py check`, then `export`.
Expected: `check` prints one warning naming the ADR and `distillation.md` §1 and stays
CLEAN in exit code; `export` prints a `[note]` naming the ADR; importing that bundle in B is
refused naming the ADR.
Result:

### S4 — clutter is skipped
Steps: copy the S1 bundle through Finder or Explorer so it gains `.DS_Store` or
`Thumbs.db` (or create them); import in a fresh B.
Expected: the knowledge lands; one `[note] … operating-system file(s) skipped` line.
Result:

### S5 — a newer bundle asks for an update
Steps: change `kb_bundle: 1` to `kb_bundle: 2` in the bundle's `MANIFEST.md`; import.
Expected: an error saying it was written by a newer version and to update the skill.
Result:

## Regression scenarios

### R1 — foreign rulings still arrive IMPORTED
Steps: export a topic holding a RULING row; import in B; `check`.
Expected: the ruling arrives as `prov: IMPORTED` on `corpus/notes/imported_<project>_…`;
`check` CLEAN.
Result:

### R2 — a clean KB sees no new line
Steps: in a KB whose claims cite only corpus files, run `check` and `export`.
Expected: no `distillation.md` warning, no `[note]`.
Result:
