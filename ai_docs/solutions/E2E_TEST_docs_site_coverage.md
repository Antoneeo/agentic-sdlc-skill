---
feature: F-114
analysis: ANALYSIS_docs_site_coverage.md
---
# E2E test: Docs site coverage

## What changed, in user terms
The project site now shows the known-defects register, the coordination leases, the audit
plan, the knowledge base's inventory of exclusions, the owner's request records and the
review reports, each as a document listed in the Documents page. The home opens with the
reading guide's first paragraph instead of its team list.

## Environment and preconditions
Any project with an `ai_docs/` folder, opened with the skill as merged (this repository
itself works: it has every document below). Python 3 and a browser; no network.

## New-behavior scenarios
### S1 — the defects register is a document
Steps: 1. In the project root run `python <skill>/scripts/docs_site.py --root . --open`.
2. Open Documents; expand "Records kept along the way".
3. Open "Known defects".
Expected: the register's lines, exactly as in `audit/known_defects.md`. The home, "Lately"
and the chronology show none of its lines; the open-work page has no entry from it.
Result:

### S2 — the other records are documents too
Steps: 1. In Documents, under "Records kept along the way", "Requests" and "Reviews",
look for the leases, the audit plan, a request record and a review report (on a knowledge
project: the inventory of exclusions).
Expected: each opens as a page with its own text.
Result:

### S3 — the home opens with the reading guide's prose
Steps: 1. Open the home page of a project whose `ai_docs/README.md` starts with a
`## Team` section.
Expected: the opening is the first paragraph after the team list (in this repository
"Must-reads for this repository, in order. …"); no team bullets, no `<!--` text.
Result:

### S4 — search finds the register as one document
Steps: 1. Search for a word that appears only in `audit/known_defects.md`.
Expected: one result, the "Known defects" document.
Result:

## Regression scenarios
### R1 — the catalog documents are all still there
Steps: 1. In Documents, expand Vision, Guides, Analyses.
Expected: the same documents as before the change, in the same order.
Result:

### R2 — orientation links and open work
Steps: 1. On the home, open the reading guide, the manifest, the guide router and the
project notes links. 2. Open the open-work page.
Expected: every link opens its document; open work lists each workstream with its next
step as before.
Result:

### R3 — the chronology
Steps: 1. Open the chronology.
Expected: dated events as before (diary entries, request entries, reviews, decisions);
nothing from the defects register or the leases.
Result:

### R4 — sharing archive
Steps: 1. Run `docs_site.py --root . --zip site.zip` with the zip outside `.docs-site/`.
2. Open the archive's `index.html`.
Expected: the same site as S1–S4; it includes the register and the leases, as the
repository does.
Result:

## Already covered by automated tests
`scripts/test_docs_site.py` in every skill folder: `Criterion16Coverage` (every document a
skill names is decided; shown ones have a page, excluded ones none; audit pages in the
tree; register and leases kept out of the home, work and chronology; the link guard),
`HomeOpening`, `Documents`, and the existing F-072 criteria.
