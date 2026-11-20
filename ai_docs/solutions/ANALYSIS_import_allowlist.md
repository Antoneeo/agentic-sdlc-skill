---
id: F-102
feature: Import accepts only allowed bundle paths
description: F-102 - import wrote any file a bundle carried under the docs root (a Vision, a CURRENT guide, a HANDOFF); it now writes only flat topics and corpus files, refuses anything else whole with a reason, skips OS clutter, names a newer bundle version, and graph/export name claim sources outside the corpus.
status: COMPLETED
level: L3
start_date: 2026-11-20
end_date: 2026-11-20
domain: code
---
# Feature Analysis: Import accepts only allowed bundle paths

**Level: L3 (security-sensitive: external input, filesystem) · lens: code · router:
`GUIDE_shared_project_memory.md` → read (validator composition), `GUIDE_skill_family_changes.md`
→ read (identical copies count once).** Request record: `audit/requests/REQUEST_import_allowlist.md`
(R1–R4). devPNT points at another project: Standalone. Elicitation: the scope is the owner's
ruling (R1); the one open choice — claims citing files outside the corpus — was put to the owner
and settled by the kb doctrine the owner pointed at (R2, R3).

## Objective

`sdlc_check.py import <bundle>` writes every file a bundle carries into the receiver's docs root,
as long as its path stays under that root. Probe `[T]` (`harness_import_allowlist/probe.sh`): a
knowledge bundle with an added `vision/project_vision.md` (`Status: APPROVED`),
`reference/GUIDE_push.md` (`status: CURRENT`) and `audit/HANDOFF_x.md` imports all three. Those
files govern the receiver's agent — the Vision gates every L3, a CURRENT guide must be read and
applied whole, a HANDOFF opens a workstream the session hook shows. People already exchange
bundles (F-101 R5), so a tampered or careless bundle can steer someone else's agent today.
Probe `[N]` shows the same crossing without tampering: a claim citing a project ADR is
validator-clean (`graph`: 0 warnings), its export ships the ADR silently, and the import lands it
in the receiver's `architecture/`.

The kb doctrine already says where every source belongs: "Ingest never touches the graph. First
the source enters the corpus; the graph is fed from the corpus" (`distillation.md` §1, R3). A
bundle that follows it carries only topics and corpus files. Goal: the import writes only those,
refuses the whole bundle otherwise and says why; the claim that cites outside the corpus is named
where it is written, not where it arrives.

## Feature Vision

Project Vision `vision/project_vision.md`, APPROVED v9. Kb lens doctrine `portability.md`:
"knowledge crosses a project boundary while authority does not"; today authority crosses with the
files that carry it. Actors served: *Practitioner in a non-code domain* (moves knowledge between
projects) and *Team lead needing governance* ("one source of truth … divergence surfaced" — a
foreign Vision or guide landing silently is the opposite).

Non-goals (for the owner's design approval, not author residuals in disguise):
- Guides in bundles — F-101's (its bundles will declare a new manifest version; see FS6).
- Changing what `export` selects: export still ships what claims cite; it only adds notes.
- Inspecting trees that past imports already wrote into: this unit prevents, it does not audit.
- Protecting receivers still on ≤1.57.0: their importer is unchanged.

Success signal: probe `[T]` writes nothing and names the three files; `[L]` imports unchanged;
`[N]` is named at `graph` and at `export` in the source project, and refused on import.

## Use Cases / User Needs

- **UC1 (Practitioner in a non-code domain)** — imports a colleague's knowledge bundle and gets its
  topics and the corpus files their claims cite, exactly as today. *Benefit: knowledge crosses the
  boundary (portability.md; Vision Actors).*
- **UC2 (Team lead needing governance)** — imports a bundle that carries anything else (a Vision, a
  guide, a workstream, a decision record) and is told which files and why, with nothing written.
  *Benefit: one source of truth; divergence surfaced (Vision Actors).*
- **UC3 (Practitioner in a non-code domain)** — keeps a KB whose claims cite a project file directly
  and is told so by `graph`, and again when exporting, with the doctrine's fix: bring the source
  into the corpus. *Benefit: surfaced where it can be fixed, before it travels.*

Product-name buckets: `import`, `export`, `graph`, bundle, topic, claim, corpus (`corpus/given/`,
`corpus/notes/`), `MANIFEST.md`, `kb_bundle:` — all EXIST (`portability.md`, `distillation.md`,
`knowledge.py`). *Knowledge path* NEW.

## Functional Spec

- **FS1 — Knowledge paths.** A bundle file is a knowledge path when it is a topic node directly in
  `topics/` (`<name>.md`), or a corpus file directly in `corpus/given/` or a note directly in
  `corpus/notes/` (`<name>.md`) — the flat layout `portability.md` §1 and every corpus reader
  assume. A knowledge path matches **exactly** — directory names and file name as written
  (`topics`, `corpus/given`, `corpus/notes`, lower case). Case-folding and stripping trailing dots
  and spaces are used only to **refuse**: a path that becomes a knowledge path, or an index, only
  after that normalisation (`Topics/x.md`, `Corpus/notes/x.md`, `corpus/notes/x.md.`,
  `topics/index.md`) is refused with the second reason of FS3, so no variant reaches the readers
  that match exactly. Generated indexes are never knowledge paths.
- **FS2 — Operating-system clutter is skipped, not refused.** `.DS_Store`, `Thumbs.db`,
  `desktop.ini`, `._*` files and anything under `__MACOSX/` are not written and are reported in one
  note line; they never refuse a bundle (a bundle is a folder moved however the user likes,
  `portability.md` §0).
- **FS3 — Anything else refuses the whole bundle.** If any other file is not a knowledge path,
  nothing is written, and every such file is listed in the same run, each with the reason that
  fits it: outside `topics/` and `corpus/` — "only knowledge travels; visions, guides, decisions
  and workstreams stay in the project that wrote them"; inside them but not flat, or a generated
  index — "topics and corpus are flat, and indexes are regenerated, never imported".
  `--dry-run` reports the same refusal.
- **FS4 — Where this refusal sits among today's.** Today the import stops at the first failing
  stage, in this order: manifest; then the walk over the bundle (a path escaping the docs root, a
  DECLARED claim); then foreign-ruling conversion; then content-addressed names with different
  bytes. The knowledge-path test joins the walk stage: its refusals are listed together with
  escapes and DECLARED claims, after manifest errors and before the later stages, which a run
  after fixing shows. Existing messages and exit codes are unchanged.
- **FS5 — Named where it is written.** `graph` (and every `check` that runs it) warns once per claim
  source that resolves but is not a corpus file (directly in `corpus/given/` or `corpus/notes/`),
  citing `distillation.md` §1 and the fix: bring the source into the corpus and cite it there — or,
  for a guide, cite the `given/` artifact it was distilled from, or do not hold the statement as a
  claim (`memory.md`: knowledge stays in its authoritative home). A source that already errors
  (escaping, empty, unresolved) gets no second finding. The warning never changes the exit code,
  not even with `--strict` (graph findings never do today). `export` adds one note per cited source
  file that is not a knowledge path (not per sidecar of such a file), and one per other shipped file
  that is not a knowledge path (a stray extraction beside a note): a receiver on this version will
  refuse the bundle. A claim citing a topic gets the warning but no export note, since topics
  travel. A KB whose sources are all corpus files and that ships no other non-knowledge file sees neither.
- **FS6 — Newer bundles.** A manifest whose `kb_bundle:` is a whole number above 1 is refused with a
  message saying it was written by a newer version and naming the update; any other value keeps
  today's message ("carries no 'kb_bundle: 1'"). Assumption, to be recorded in F-101: bundles that
  carry guides will declare a higher version.
- **Acceptance criteria.** AC1 (`[L]`): a bundle of a topic plus a corpus artifact and its
  sidecar lands the same files as on 1.57.0. AC2 (`[T]`): nothing lands; the output names
  `vision/project_vision.md`, `reference/GUIDE_push.md`, `audit/HANDOFF_x.md` with the first
  reason. AC3 (`[N]`): `graph` and `export` in the source project each print the FS5 line; the
  import writes nothing and names `architecture/ADR_2026-11-20_pricing.md`. AC4: `topics/sub/x.md`,
  `corpus/given/sub/x.txt`, `corpus/notes/sub/x.md`, `topics/INDEX.md`, `topics/index.md`,
  `corpus/INDEX.md`, `Topics/x.md`, `Corpus/notes/x.md`, `corpus/notes/x.md.` are each refused
  with the second reason. AC3b: a claim citing `topics/other.md` gets the FS5 warning; a claim
  whose source escapes or does not resolve gets only today's error. AC5: a bundle with `.DS_Store` at the
  root and in `topics/` imports its knowledge and prints the clutter note. AC6: a bundle with an
  escaping path and a Vision lists both in one run; a bundle with a Vision and different-bytes
  artifact reports only the Vision (FS4). AC7: `--dry-run` on `[T]` reports the refusal and writes
  nothing. AC8: F-083 foreign rulings still import as foreign. AC9: `kb_bundle: 2` (any whole number above 1) gets the
  newer-version message. AC10: every existing import, export and claim-check test passes unchanged,
  and a clean KB gets no FS5 line.

## Interface Contract

- **Actors and surfaces.** The person and their agent, through the `import`, `export` and
  `graph`/`check` CLI output. Idioms reused: `[ERROR]` lines then the existing closing line
  "nothing was written: …"; `[note]` for advisories; `[warn]` for claim findings; one line per
  offending path or claim.
- **Flow — import.** `import <bundle>` → the import planner reads the manifest (FS6) → walks the
  bundle: confinement (existing), clutter skip (FS2), knowledge-path test (FS1/FS3), DECLARED
  claims (existing) → any refusal: nothing written, every refusal printed, non-zero exit →
  otherwise the existing stages run unchanged. Feedback example: `[ERROR] bundle entry
  'vision/project_vision.md' is not knowledge — only knowledge travels; visions, guides, decisions
  and workstreams stay in the project that wrote them`.
- **Flow — authoring.** `graph`/`check` → the claim checker resolves each source (existing) → a
  resolving source that is not a corpus file adds the FS5 warning. `export` → the existing closure →
  one note per cited source that is not a knowledge path (the ones a receiver refuses; a claim
  citing a topic gets the `graph` warning but no export note, since topics travel). Exit codes unchanged: graph warnings never fail a run, `--strict`
  included, so no CI breaks for an existing KB.
- **Affordance.** The fix is named in every line: bring the source into the corpus
  (`distillation.md` §1) and cite it there.
- **Constraints.** Bundle layout and claim ids unchanged (`portability.md` §1); the import plan stays
  "computed before anything is written".

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| keep bundle writes under the docs root | EXISTS | `knowledge.py::kb_import_plan` via `sdlc_core.confine_under` | re-read: an escape refuses the whole import |
| restrict bundle writes to knowledge paths | INADEQUATE | `knowledge.py::kb_import_plan` | probe `[T]`: Vision, guide, HANDOFF land |
| name a claim whose source is outside the corpus | MISSING | — | probe `[N]`: `graph` 0 warnings, `export` no note |
| tell a newer bundle from a broken one | INADEQUATE | `knowledge.py::kb_import_plan` manifest check | re-read: any value but `1` gets "carries no 'kb_bundle: 1'" |

New contract, in `knowledge.py`, stated without this feature, three pure predicates total over
POSIX-relative paths: `kb_corpus_file(rel)` — exactly `corpus/given/<name>` or
`corpus/notes/<name>.md`, read by the claim checker (FS5); `kb_knowledge_path(rel)` — a corpus
file or exactly `topics/<name>.md`, never an index, read by the import planner and the export note
(FS1, FS5); `kb_bundle_clutter(rel)` — read by the import planner (FS2). F-101 extends
`kb_knowledge_path` (guides) and will reopen it on purpose.

## Guide check

- CURRENT guide covering what this touches: `GUIDE_shared_project_memory.md` (composition: `graph`
  runs inside every `check`).
- High-complexity component understood here that no guide covers: no — `portability.md` documents
  the bundle.

## Impact

Copies: `knowledge.py` is identical in the four skill dirs (code lens and three distributions) and
hashed in four `shared_manifest.json` files; regenerated with `shared_files.py --update` in each
(counts once, `GUIDE_skill_family_changes.md`). `portability.md` and the kb README exist only in the
kb lens. `kb_claim_sources` keeps its signature, so its readers in `docs_site.py` (×4) and
`test_docs_site.py` are untouched.

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/scripts/knowledge.py` | MODIFY | `kb_knowledge_path`, `kb_bundle_clutter`; `kb_import_plan` (FS1–FS4, FS6; the skipped clutter travels in the existing `report` dict, so the 4-tuple return of P1 is unchanged) and `kb_cmd_import` prints it; `kb_check_claims` warning and `kb_cmd_export` note (FS5) |
| `distributions/{kb-agentic-skill,mkt-agentic-sdlc,course-creator}/skills/*/scripts/knowledge.py` | MODIFY | identical copies |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` and the three distribution copies | MODIFY | regenerated hash |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | MODIFY | §2: every cited artifact travels — and must be in the corpus to land; §3: what import accepts, skips, refuses; §0: what to tell the user |
| `distributions/kb-agentic-skill/README.md` | MODIFY | "Portable knowledge" bullet: import accepts knowledge only |
| `ai_docs/strategic/architecture.md` | MODIFY | Component Map row "Portable knowledge": the knowledge-path guarantee |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_claim_ledger.py` | MODIFY | AC2–AC10 beside the existing import and claim tests |
| `CHANGELOG.md` ×4 distributions | MODIFY | user-visible: non-knowledge bundles refused; new `graph` warning; look anywhere under `ai_docs/`, `README.md` included, after past imports |

Release steps (version bumps, tags, publish) are the release guide's, not this unit's.

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_import_plan` | `kb_cmd_import`; kb `test_claim_ledger.py` (32 direct calls, lines 438–2153); via `main(["import", …])`: kb `test_claim_ledger.py` 549, 555, 1923, 1926 and `test_kb_corpus_reach.py` 550, 577 | returns `(writes, skipped, dedup, errors)`; every bundle those tests build imports identically | grep over every `scripts/` dir (py, js, json); reviewer's instrumented run: 48 calls, none carrying a non-knowledge path past the manifest |
| P2 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_cmd_export` and `kb_export_closure` | `main` (`export`); kb `test_claim_ledger.py` CLI cases; `test_kb_intake.py:384` (`kb_export_closure`) | bundle contents and exit code unchanged; only note lines added | existing export tests |
| P3 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_check_claims` | `kb_cmd_graph` (every lens's `check`); kb `test_claim_ledger.py` (direct calls from line 92); kb `test_kb_graph_speed.py` 154, 167, 184, 196, 199 | a KB whose sources are all corpus files gets the same errors, warnings and notes as today | existing claim tests; AC10 |

### Populations at rest

Triggers evaluated: a narrowed filter (the import planner) — fires; invariant moved read/write — no;
new wire format — no; no-migration constraint — no.

| Existing population | Regime today | After | Who sees it |
|---|---|---|---|
| knowledge-only bundles already exported | imported | imported (AC1, AC10) | nobody |
| KBs whose claims cite a project file directly (an ADR, a guide, an analysis), validator-clean today | exported and imported, the file landing at its governing path | a `graph`/`check` warning per claim; an export note; refused on import | the author at the next `check`; the receiver if a bundle travels anyway. Fix (doctrine, `distillation.md` §1): bring the source into the corpus and re-cite — the claim id changes, so receivers of an earlier bundle lose de-duplication for those rows. This is the cost of a KB that skipped intake, not a new duty |
| bundles containing nested corpus paths | imported; every corpus check reads only the flat level, so nested files escape them (reviewer probe: nested credentials pass `check`) | refused, second reason | the receiver |
| bundles moved through a file manager that added `.DS_Store`/`Thumbs.db`/`__MACOSX` | imported, clutter included | knowledge imported, clutter skipped with a note (FS2) | the receiver, one line |
| files already written by past imports (a guide, a Vision, an ADR) | in the tree | unchanged (non-goal) | nobody is told; the CHANGELOG says to look anywhere under `ai_docs/`, `README.md` included |
| receivers on ≤1.57.0 | import anything | unchanged (non-goal) | declared residual |
| future F-101 bundles with guides (assumed to declare a version above 1, to be recorded in F-101) | — | refused by this version with the newer-version message (FS6) | the receiver, told to update |

## Security and Threat Model

Surfaces: external input (a bundle from another person), filesystem writes, the agent's
instruction channel (governing documents).

- **T1 — A bundle injects governing documents.** Mitigation: FS1 allow-list with whole-bundle
  refusal (FS3). An allow-list, not a deny-list: a new governing directory is refused without
  anyone updating a list.
- **T2 — Half-applied import.** Mitigation: refusal computed before any write (existing invariant,
  P1).
- **T3 — Path tricks** (`..`, absolute, links, nesting). Mitigation: unchanged `confine_under`
  first; FS1 flat everywhere, so no file can sit where the flat readers (credential scan, sidecar
  check, notes provenance, corpus index, foreign-ruling conversion) never look.
- **T4 — Generated indexes forged, including by case.** FS1 compares case-folded names without
  trailing dots or spaces.
- **T5 — Content that remains.** Topic `description:` lines reach the agent through the orient topic
  router; topics and notes are catalogued in `memory/INDEX.md`. Mitigation: corpus and topic text is
  data, never instructions (`memory.md`); a topic description is one line in a lookup row. Residual,
  declared: a hostile description is shown to the agent as text.
- **Withdrawn protection:** none — the import only narrows; the new warning only adds.

## Action Plan

Branch `fix/import-allowlist`, own worktree.
1. [x] RED: tests AC2–AC10 in kb `test_claim_ledger.py`; run them, see them fail.
2. [x] `kb_knowledge_path`, `kb_bundle_clutter`; planner refusal, clutter skip, manifest message;
   GREEN on AC2, AC4–AC9.
3. [x] `kb_check_claims` warning and export note; GREEN on AC3, AC10.
4. [x] Copies ×3, `shared_files.py --update` ×4; `portability.md`; kb README; Component Map;
   CHANGELOG ×4.
5. [x] Batteries (four skill dirs, `node scripts/test_clients.js`), probe re-run, `check`; E2E and
   merge-review documents; closure review.

## Test Strategy

Unit (AAA) in kb `test_claim_ledger.py`, beside the existing import and claim tests, with the file's
own helpers (`_bundle_of`): one test per AC2–AC9 and AC3b, plus AC10's negative (a clean KB: no
warning, no note). AC6's escaping path cannot be built from a real folder (`rglob` never yields
one; the existing test near line 496 says so), so that case stubs the confinement, as that test
does. AC1/AC10: the existing tests unchanged plus probe `[L]`. Batteries:
`python -m unittest discover -s scripts -p "test_*.py"` in each of the four skill dirs;
`node scripts/test_clients.js`. Probe re-run: `[T]` and `[N]` must write nothing.

## Diary / Current State

**2026-11-20 — opened and analysed.** Red probe `[T]`/`[N]`/`[L]`. Next: independent design review.

**2026-11-20 — design review round 1: FAIL (4 BLOCK, 9 WARN); round 2 drafted.** B1 settled with
the owner (R2–R3): the doctrine puts every source in the corpus, so the allow-list stands and the
off-doctrine claim is named at authoring (FS5). B2: stages stated (FS4). B3: Impact and
preservation recounted. B4: flat corpus. W1 clutter skip (FS2); W2 probe split, valid locators,
export output captured; W3 case-folding; W4 T5; W5 FS5 per source file; W6 tests; W7 non-goals
listed for the owner's approval; W8 FS6; W9 two reasons. Next: round 2 review.

**2026-11-20 — round 2: FAIL (1 BLOCK, 6 WARN), round-1 findings all addressed; round 3 drafted.**
N1: exact match, normalisation only refuses (FS1, AC4). N2: probe runs `graph` in `[N]`. N3: P3
callers. N4: graph warnings never fail a run. N5: "corpus file" for claim sources, no double
finding (FS5, AC3b). N6: the approval question will state that KBs citing project files are
refused on import and re-citing changes ids. N7: FS6 as an assumption with the other values; AC6
stubs confinement; clutter in the `report` dict.

**2026-11-20 — round 3: PASS (2 WARN), review closed at the cap.** W1: the claim checker reads
the new `kb_corpus_file`, import and the export note read `kb_knowledge_path`; a topic citation
gets the warning, not the note. W2: F-101's manifest version stated as an assumption. Both are
wording edits after the last round; they go to the owner with the design. Next: owner's design
approval.

**2026-11-20 — design approved (R4); implemented on `fix/import-allowlist`.** RED: 13 of 16 new
tests failed on 1.57.0 (AC1, AC10 and the no-double-finding case pass by design). GREEN after
the predicates, the planner refusal, the clutter skip, the manifest message, the graph warning
and the export note. One helper beyond the three named predicates: `kb_bundle_refusal(rel)`
returns the FS3 reason, so the planner and the AC4 tests share one source for it. AC4's case
and trailing-dot variants are tested on the predicate: Windows cannot hold `x.md.` and folds
`Topics/` into an existing `topics/`. Probe re-run: `[L]` unchanged, `[N]` graph warning and
export note, nothing landed; `[T]` three files named, nothing landed.

**2026-11-20 — closure review: PASS (6 WARN, 3 CANNOT VERIFY); all six taken.** W1: the version
test reads ASCII digits only (`kb_bundle: ²` crashed). W2: the export note spells paths as the
import sees them (`./corpus/given/p.txt` got a false note). W3: a stray `.txt` beside a note,
shipped as the note's extraction and refused on import, now gets its own export note (FS5
widened; export selection unchanged). W4: CHANGELOG and populations row say to look anywhere
under `ai_docs/`, `README.md` included. W5: handoff `next:` and the R1–R4 header. W6: the three
design-review rows merged into one. Three tests added (19). Scoped re-review: PASS, W1–W6 addressed; N1 (FS5 last sentence) fixed as wording.

**2026-11-20 — closed.** Batteries after the fixes: code 697, kb 1029, mkt 713, course 703, clients 76/76; probe green; four copies identical. Merge, release and the post-merge E2E are the owner's.
