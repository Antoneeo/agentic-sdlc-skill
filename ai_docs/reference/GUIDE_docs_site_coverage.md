---
description: Consult when a change makes a lens name, rename or remove a docs-root document, or adds a register, folder or section the agent reads — and whenever the docs site coverage test fails.
status: CURRENT
source_kind: document
source: Owner request REQUEST_docs_site_coverage.md R1, R2, framing approved R3, tree decision R4 (2026-12-19); procedure from ANALYSIS_docs_site_coverage.md, design approved R5.
distilled_from: ai_docs/reference/.sources/docs-site-coverage.md
source_hash: b91a50ba33250e2d168ea5bc055da10227b79f639ce27d9d422d376dfefeb975
topics: [docs-site, distributions, documents]
capabilities: [docs-site]
covers: [skills/agentic-sdlc-skill/scripts/docs_site.py]
---
# Guide: keeping the docs site in step with what the skills write

## When this applies
[source: docs-site-coverage.md#request]
[source: docs-site-coverage.md#procedure]
A change in this repository makes any lens's shipped Markdown name a docs-root path it did
not name, renames or removes one, or adds a register, a folder or a section the agent reads
at orientation or on resuming work. The coverage test
(`test_docs_site.Criterion16Coverage`) failing in any distribution is the same moment. The
owner asked for this so that the site does not fall behind again as the skills evolve.

## How to decide
[source: docs-site-coverage.md#procedure]
Apply the site's check rule (F-072): if the agent reads the document to orient itself or
to resume work, it is **shown**; if it does not — a generated duplicate, a snapshot, set-aside
material, probe code — it is **excluded**, with the reason in one sentence.

Before showing a register, read the Vision clause that admits it. A register the Vision
restricts — the known-defects register under v10 — is shown only as its own page and its
tree line, never in the home, the chronology, the state view or a count.

## How to do it
[source: docs-site-coverage.md#procedure]
[source: docs-site-coverage.md#tree]
1. Add or change the row in `docs_site.SITE_DECISIONS` (pattern, verdict, reason). The
   first matching row applies, and `*` crosses `/`, so an exclusion sits before the folder
   row it carves from.
2. An `audit/` document decided shown gets a page and a line in the document tree (R4);
   an undecided one gets neither.
3. Copy the changed shared files to the distributions and regenerate the manifests
   (`shared_files.py --update` in each skill folder); `shared_files.py` must report them
   identical.

## How to verify it is done right
[source: docs-site-coverage.md#procedure]
Run the coverage test in every distribution, build this repository's site
(`docs_site.py --root .`) and open the document you decided.

## What NOT to do
[source: docs-site-coverage.md#procedure]
- Do not show anything the agent does not read.
- Do not add a view, a count or an order for a document.
- Do not rely on the test for a path it cannot see: it reads paths in backticks or at the
  start of a `##` heading, under the listed folders; a bare file name is not seen, so
  decide that one by hand.
