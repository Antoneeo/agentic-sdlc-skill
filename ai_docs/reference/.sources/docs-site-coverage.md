# Source: the owner's request that the docs site check be a guide (F-114)

Verbatim from ai_docs/audit/requests/REQUEST_docs_site_coverage.md.

<!-- section: request -->
R1 (2026-12-19), the opening request:
> ad un certo punto abbiamo aggiunto anche una lista dei bachi. Ma non credo che li mostriamo nella creazione del minisito. Poi se non erro abbiamo tracciato meglio i requisiti ma anche quelli non li mettiamo nel minisito?

> vorrei che tu ripercorressi tutte le modifiche fatte da quando abbiamo introdotto il minisito per verificare cosa è rimasto fuori che converrebbe mettere dentro

R2 (2026-12-19):
> credo che la procedura di verifica e aggiornamento del minisito dovrebbe far parte di una guida in modo che non sfugga ancora con l'evolversi delle skills

<!-- section: framing -->
R3 (2026-12-19). The agent proposed a guide consulted when a feature adds a document,
register, field or section the project keeps, plus a battery test that goes red when a
document the skills write has neither a page on the site nor a declared exclusion with
its reason. The owner replied:
> ok, procedi così

<!-- section: tree -->
R4 (2026-12-19). Asked "Metto i documenti di audit/ anche nell'albero del sito?" (A: audit
documents also in the tree; B: tree unchanged, the defects register by search only):
> Sì, opzione A

<!-- section: procedure -->
The procedure this guide carries is the one the owner's framing (R3) approved, as written
in `ai_docs/solutions/ANALYSIS_docs_site_coverage.md` §Guide check, "The guide's
content", design approved R5 under the delegation of REQUEST_vision_anchored.md#R3:

When: consult it when a change makes any lens's shipped Markdown name a docs-root path it
did not name, renames or removes one, or adds a register, a folder or a section the agent
reads at orientation or on resuming work; the coverage test failing is the same moment.
Decide: apply F-072's check rule — the agent reads it to orient or resume: shown; it does
not (generated duplicate, snapshot, set-aside material, probe code): excluded, with the
reason in one sentence. Before showing a register: read the Vision clause that admits it;
a register the Vision restricts (the defects register under v10) is shown only as its own
page and tree line, never in the home, the chronology, the state view or a count. Then:
add or change the row in `docs_site.SITE_DECISIONS`, run the coverage test in every
distribution (`shared_files.py` copies), build this repository's site and open the
document. Never: show anything the agent does not read; add a view, count or order for it.
The test sees paths in backticks or at the start of a `##` heading, under the listed
folders; a bare file name is not seen.
