---
feature: F-101
analysis: ANALYSIS_workarea_collaborator.md
base: main
---
# Merge review: the agent home

## Purpose

A person's agent home — the folder holding their projects and documents — becomes the
boundary of their own agent's memory: one session there sees every project, a session
inside a project also sees the person's guides, units stay in the project their work
touches, modules carry guides set aside until accepted, and unit ids can carry the
person's initials. The person never edits or moves a file: the agent asks, records and
acts (ANALYSIS Objective; owner R13, R18–R20).

## What to review

REVIEW_MAP_TABLE

## Already verified

- Design review: rounds 1–3 FAIL → FAIL → PASS; after the owner's correction R13/R14,
  rounds 4–5 FAIL → PASS (provisional) → PASS (REVIEW_LOG rows of 2026-11-20, deep, Fable).
  Covered the ANALYSIS and request record.
- Owner decisions: design approved R21 «approvo»; rulings R11–R20 in
  `audit/requests/REQUEST_workarea_collaborator.md`.
- Closure code review: FAIL (1 BLOCK, 5 WARN) → PASS on the scoped re-review, with hand
  checks on fixture copies and real Windows junctions (REVIEW_LOG row of 2026-11-20, code,
  deep, Opus). Covered the code, tests and doctrine of `a33811fd..539508f0`.
- Batteries at `48595182` (re-checked after `539508f0`): code 745, kb 1098, mkt 761,
  course 751 OK; `node scripts/test_clients.js` 76/76; `shared_files.py` 35 identical;
  `check` CLEAN at the closure commit.
- Probes: `harness_workarea_collaborator/probe.sh` [A] [Q] [B] [G] green, [H] "none";
  `probe_export_ids.sh` [D] lists the guide, [E] `F-AP-101` matched.
- Not covered by a review: the E2E script and this brief (written after the review).

## Your judgement

- Deviations from the approved design, each recorded in the ANALYSIS Diary and accepted by
  the closure review: an unprefixed id re-minted under a prefix starts the person's
  sequence at 001; the `unit_prefix` error fires only in a declared agent home; folders
  starting with "." are never projects; `kb_time_cycle` skips every dot-folder, so
  `reference/.sources/` snapshots leave the time cycle too; FS4 counts a workstream id as
  taken; FS7 allows guides-only modules.
- Accepted residuals: "decide later" on a set-aside guide re-asks each session (your
  approval R21); colleagues on older versions do not recognise `F-AP-101` (CHANGELOG says
  to update first); receivers on 1.57.0 refuse version-2 modules (`--no-guides`); the
  person's answers are guarded by doctrine, not code (T10).
- CANNOT VERIFY: link/junction refusals tested on Windows junctions only, not POSIX
  symlinks; `init.js` is not run by the Python battery (the AC1 "after init" case writes
  the README by hand).
- Decisions still owed: merge into main, release and version — yours.

## Merge notes

Fast-forward onto `main` (`d0311dd7`) if nothing landed since; otherwise regenerate the
generated files with `sdlc_check.py index`, never resolve them by hand, and re-run `mark`
after a squash merge. The branch `refs/heads/feat/author-attribution` (F-103) touches the
same doctrine and CHANGELOG files: whichever merges second needs a CHANGELOG and README
merge by hand and a fresh `index`. Hand `E2E_TEST_workarea_collaborator.md` to whoever
tests after install.
