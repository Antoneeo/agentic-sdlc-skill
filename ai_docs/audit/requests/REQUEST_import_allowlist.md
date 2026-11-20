---
description: Request record for F-102 - kb import writes any file a bundle carries into the docs root; restrict it to what an export legitimately produces.
status: CURRENT
analysis: ANALYSIS_import_allowlist.md
---
# Request record: import allow-list (F-102)

### R1 — 2026-11-20 — opening ruling (from F-101's design review)

The F-101 design reviewer found, and the author verified (`knowledge.py::kb_import_plan`:
`bundle.rglob("*")` with `confine_under(docs, rel)` as the only path test), that `import`
writes any file of a bundle under the receiver's docs root — a CURRENT guide, an APPROVED
Vision, a README the session hook injects, a HANDOFF. Asked how to treat it, the owner chose
(REQUEST_workarea_collaborator.md#R11):

> Unit separata, subito (Recommended)

The option the owner chose read: "Correzione piccola (import accetta solo topics/, corpus/
e le guide previste) rilasciabile prima di F-101. Pro: le persone si scambiano già bundle
(R5), il rischio è attivo oggi."

Scope: the import accepts only what an export legitimately produces; everything else is
refused. Guides in bundles stay F-101's.

### R2 — 2026-11-20 — owner's reply to the non-corpus-source question (design review B1)

Asked how to treat bundles whose claims cite files outside the corpus (an ADR, a guide, an
ANALYSIS), the owner answered:

> non capisco.. il corpus e le guide non sono la stessa cosa, il primo è per le informazioni
> generali, le seconde sono per l'esperienza di come si fanno le cose

The question was unclear; it is re-asked with an example.

### R3 — 2026-11-20 — the corpus holds the source

After the example (a claim citing a project ADR), the owner asked:

> nel corpus c'è comunque la trascrizione della fonte originale no?

The kb doctrine agrees (`distillation.md` §1: "Ingest never touches the graph. First the
source enters the corpus; the graph is fed from the corpus"). A claim citing a project file
directly is outside that doctrine, though the validator does not catch it today. Design
consequence taken by the author: the allow-list stands; a new authoring-time warning names
such claims.

### R4 — 2026-11-20 — design approved

Asked "Approvi il progetto di F-102 con queste conseguenze?" after the consequences were stated
(KBs whose claims cite project files are refused on import and re-citing changes their claim
ids; past imports not inspected; receivers on ≤1.57.0 unprotected; export selection unchanged),
the owner answered:

> Approvo
