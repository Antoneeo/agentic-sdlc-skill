# Report per lo sviluppo della skill agentic-sdlc — DRY senza visione ampia (2026-12-05)

**Per chi:** chi sviluppa la skill `agentic-sdlc` (in particolare `architect.md`, il router delle guide e l'enforcement).
**Che cosa decidere:** quali regole o controlli aggiungere perché il passaggio dell'architetto non dia un verdetto su una capacità senza guardarla dove vive.

## 1. Che cosa è successo

Progetto Eclosion, milestone M161, unità U4: le righe di una tabella di workflow nascono dai documenti della run, una riga e un riassunto per documento (D-IC v2.1, decisione N).

- Un subagente Opus ha scritto l'E-ISP (due parti, circa 50 KB). Il Registro delle capacità c'era (§3), l'elenco dei consumatori era completo e fatto con devPNT più un riscontro testuale, e tutte le letture dichiarate erano intere.
- L'E-ISP progettava il riassunto come **compilazione AI nuova**, lanciata da un comando. Da qui è nata una domanda di vision posta al proprietario: «il riassunto si scrive solo su comando?».
- **Fatto ignorato:** la piattaforma scrive già un riassunto per ogni documento al caricamento, e la chat lo usa da tempo (strumento `read_document_summary`, catalogo dei documenti nel prompt). I documenti caricati in un workflow sono documenti della conoscenza dal milestone M83.
- L'autore aveva visto il riassunto esistente e l'aveva **scartato** (p2 §13): «è solo la prima frase, renderlo AI sarebbe una chiamata implicita». Aveva guardato solo `UnifiedKnowledgeEngine._build_profile`, il profilo locale. Non aveva letto `GUIDE_files.md` §4.0, che descrive **due** produttori di profilo: il profilo locale e il profilo AI fatto al caricamento (`_generate_ai_profile`).
- Il proprietario se n'è accorto con una domanda («forse si riferisce a come funziona già la KB in chat? DRY impone il riuso»). Anche la coordinatrice, rispondendo, ha controllato con grep invece che con devPNT e senza le guide della conoscenza, e ha affermato «senza modello e senza costo»: non era verificato.

Il proprietario lo riassume così: «la cosa di cui non ti sei curato è di avere la visione ampia che è necessaria per applicare correttamente DRY (così come gli altri principi come POKA YOKE)». E poi: «devPNT ha i riassunti e gli strumenti di analisi semantica… se non lo usi a che serve?».

## 2. Meccanismo (perché la skill non l'ha fermato)

1. **Il router delle guide lavora sull'argomento dell'unità, non sulle capacità.** Il verdetto è stato preso su «workflow, tabella» (`GUIDE_workflow_run_data_surfaces`, `GUIDE_workflow_source`). SKILL.md dice «name a second one only when it covers a genuinely distinct concern… never an excuse to read every guide»: nessuna regola fa scattare la guida dell'area che **possiede** una capacità nominata nel Registro. Eppure la descrizione di `GUIDE_files.md` nell'indice nominava proprio il profilo dei documenti, e l'autore ha letto l'indice per intero (47 righe).
2. **`architect.md` §2 chiede per EXISTS/INADEQUATE «the one guarantee you re-read it to confirm»: una sola garanzia, su un solo simbolo.** Un verdetto INADEQUATE («è solo la prima frase») è passato guardando una funzione, non la capacità con tutti i suoi produttori. La skill non chiede di dimostrare la mancanza contro la guida dell'area.
3. **La ricerca del proprietario della capacità è «text search first, symbol-graph second» (§2).** Lo strato dei riassunti di devPNT (`search_summaries`, `get_summaries`), che dà proprio la visione ampia, non è citato. Una sola ricerca nei riassunti porta subito a `test_workflow_file_knowledge.py` («uploaded workflow files become first-class KB assets»). L'autore ha usato devPNT solo per enumerare i consumatori, a valle.
4. **La Component Map è muta su questa capacità.** `strategic/architecture.md` §Component Map non ha una riga per il profilo e il riassunto dei documenti. La regola «its silence is unread, not empty» vale solo per i verdetti MISSING; qui il verdetto era INADEQUATE, e la regola non è scattata.
5. **L'enforcement copre le modifiche ai file, non le analisi.** Il blocco «edit refused until verdict and guides read» (ENFORCEMENT.md §3) non tocca una bozza di E-ISP scritta da un subagente fuori dal repository. *Non verificato se l'hook giri nei subagenti.*
6. **Gli altri principi non hanno un punto di controllo.** DRY e Poka-Yoke sono valori della skill, ma nessuna sezione obbligatoria dell'analisi chiede dove il progetto li soddisfa: restano affidati alla memoria dell'autore.

## 3. Proposte (da valutare)

- **P1 — Guida dell'area che possiede la capacità.** In `architect.md` §2: per ogni riga EXISTS o INADEQUATE, e per ogni scarto, leggere per intero la guida dell'area che possiede la capacità (trovata nel router per capacità, non per argomento) e citarla nella riga. Uno scarto senza guida citata vale come «provvisorio».
- **P2 — Come lo fa già la piattaforma.** Prima del verdetto, una riga che descrive come la piattaforma offre già la capacità all'utente su altre superfici: chat, spazi condivisi, conoscenza, con tutto il percorso (ingresso, derivati, uso, uscita, costo).
- **P3 — Lo strato dei riassunti come primo strumento.** Dove esiste un indice di riassunti (devPNT `search_summaries` / `get_summaries`), la ricerca del proprietario parte da lì, poi testo, poi grafo dei simboli.
- **P4 — INADEQUATE ha lo stesso standard di MISSING.** Estendere «its silence is unread, not empty» e il pavimento delle prove anche al verdetto INADEQUATE e agli scarti di riuso.
- **P5 — Sezione «Principi» nell'analisi L3.** Per DRY, Poka-Yoke, API per intento e semplicità: dove il progetto li soddisfa, con riferimento. Senza la sezione l'analisi è incompleta.
- **P6 — Controllo del revisore indipendente.** Il revisore deep dell'E-ISP verifica che ogni riga del Registro citi la guida dell'area proprietaria e rifà una ricerca nei riassunti per ogni scarto di riuso.

## 4. Correzioni già fatte in questo progetto

- L'autore di U4 rifà il Registro delle capacità: skill caricata, `architect.md` letto per intero, `GUIDE_files.md` e `GUIDE_memory_and_knowledge_retrieval.md` letti per intero, confronto con il percorso dei documenti in chat, sezione dei principi.
- Memoria di progetto `feedback_dry_needs_the_wide_view`: ogni brief di stesura chiede la skill, `architect.md`, le guide delle capacità riusate e l'orientamento con i riassunti di devPNT prima del codice.
