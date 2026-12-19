# Source: the owner's request that the docs site check be a guide (F-114)

Verbatim excerpts. The owner's words and the agent's recorded context are copied from
ai_docs/audit/requests/REQUEST_docs_site_coverage.md; the procedure is copied from
ai_docs/solutions/ANALYSIS_docs_site_coverage.md, whose framing the owner approved (R3)
and whose design was approved under delegation (R5).

<!-- section: request -->
### R1 — 2026-12-19 — opening request
> ad un certo punto abbiamo aggiunto anche una lista dei bachi. Ma non credo che li mostriamo nella creazione del minisito. Poi se non erro abbiamo tracciato meglio i requisiti ma anche quelli non li mettiamo nel minisito?

> vorrei che tu ripercorressi tutte le modifiche fatte da quando abbiamo introdotto il minisito per verificare cosa è rimasto fuori che converrebbe mettere dentro

### R2 — 2026-12-19 — the procedure belongs in a guide
> credo che la procedura di verifica e aggiornamento del minisito dovrebbe far parte di una guida in modo che non sfugga ancora con l'evolversi delle skills

<!-- section: framing -->
### R3 — 2026-12-19 — go-ahead on the agent's framing
Context (agent): proposed a guide consulted when a feature adds a document, register,
field or section the project keeps, plus a battery test that goes red when a document
the skills write has neither a page on the site nor a declared exclusion with its
reason; one L3 unit together with adding what is missing, after the inventory.
> ok, procedi così

<!-- section: tree -->
### R4 — 2026-12-19 — audit documents in the site's tree (changes F-072 R23)
Context (agent): design review round 1 FAIL; F-072 R23 «Pagina, non albero» leaves the
known-defects register reachable only by search, since v10 keeps it out of the home and the
chronology. Asked: "Metto i documenti di audit/ anche nell'albero del sito?" — A: audit
documents also in the tree (reverses R23, the tree is no longer only the shared memory
catalog; `recall` unchanged); B: tree unchanged, register by search only.
> Sì, opzione A

<!-- section: procedure -->
From ANALYSIS_docs_site_coverage.md §Guide check:

**The guide's content.** *When:* consult it when a change makes any lens's shipped
Markdown name a docs-root path it did not name, renames or removes one, or adds a
register, a folder or a section the agent reads at orientation or on resuming work;
the coverage test failing is the same moment. *Decide:* apply F-072's check rule — the
agent reads it to orient or resume: shown; it does not (generated duplicate, snapshot,
set-aside material, probe code): excluded, with the reason in one sentence. *Before
showing a register:* read the Vision clause that admits it; a register the Vision
restricts (the defects register under v10) is shown only as its own page and tree line,
never in the home, the chronology, the state view or a count. *Then:* add or change the
row in `docs_site.SITE_DECISIONS`, run the coverage test in every distribution
(`shared_files.py` copies), build this repository's site and open the document.
*Never:* show anything the agent does not read; add a view, count or order for it.

<!-- section: decisions -->
From ANALYSIS_docs_site_coverage.md §Functional Spec:

- **FS1 — One decision per document kind.** The site holds one ordered list of decisions;
  each names a docs-relative path pattern, a verdict (shown or excluded) and its reason
  in one sentence. The first matching decision applies; in a pattern, `*` matches any
  run of characters, `/` included. A path no decision matches is undecided.
- **FS2 — Audit documents shown are pages and tree lines.** Every `.md` file directly
  under `audit/`, `audit/requests/` or `audit/reviews/` whose decision is "shown" has a
  page and a line in the document tree, under its folder, in the tree's lookup order
  (folders sorted, documents sorted by path). An undecided or excluded one has neither.
  A file reached through a link or junction, or resolving outside the docs root, has
  neither, as for the catalog.
- **FS5 — Coverage test.** In each lens's battery: every `.md` docs-root path that the
  lens's own shipped Markdown files (the top level of its skill folder, where its
  `SKILL.md`, templates and support files sit) name in backticks or at the start of a `##` heading —
  placeholders `[x]`, `<x>` and `*` instantiated — is created in a fixture project and
  the site is built. A path written only as a bare file name, or under a folder not in
  that list, is not seen: the guide names this limit.
  The test fails, naming the paths and `GUIDE_docs_site_coverage.md`, when a named path is
  undecided; when a path decided "shown" has no page (a sidecar counts when its source has
  a source page); when a path decided "excluded" has a page; or when a reason does not
  read as a sentence (it starts with a capital letter and ends with a period, at least
  four words).
