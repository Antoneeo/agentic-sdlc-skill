---
description: How the four skills differ in the way an agent works under each; the course lens is Standalone in its first release. For the owner; body in Italian.
status: CURRENT
---
# La famiglia di skill: come lavora un agente sotto ognuna

## Memoria comune, metodo specializzato (F-057)

La scelta della lente determina il workflow e l'autorità, non limita ciò che
l'agente può conoscere. Tutti i pacchetti includono `memory.md` e `knowledge.py`:
consultazione trasversale, catalogo degli originali e integrità topic/claim/fonti.
Una sola installazione basta per questa memoria. La KB resta la disciplina per
acquisire corpus e progettare tassonomie; il marketing conserva ledger e controlli
numerici; SDLC verifica il codice reale; course_creator organizza spiegazioni
progressive per destinatari definiti.

`index` registra guide, piani e decisioni in `memory/INDEX.md` senza copiarli.
`recall` cerca metadati correnti per argomento; i tag `topics:` sono facoltativi.
Il catalogo non è un quadro degli stati del lavoro: l'agente apre le fonti per
distinguere proposta, approvazione e comportamento osservato. Nessun watcher,
nessuna estrazione automatica di claim, nessuna nuova autorità sulla Vision.

`docs_site.py --root <progetto>` (F-072, in tutti i pacchetti) scrive fuori da
`ai_docs/` un sito statico e in sola lettura di ciò che l'agente legge per
orientarsi e riprendere il lavoro: il progetto, il lavoro aperto con il passo
successivo, le analisi, le regole, i documenti e, con una KB, mappa, fatti con il
passaggio esatto della fonte e documenti sorgente. Si apre da disco senza rete;
non seleziona, non ordina per stato fuori dalle viste di lavoro, non raccomanda.
Scrive in `.docs-site/` e alla prima esecuzione lo aggiunge al `.gitignore` del
progetto (F-079); ogni `SKILL.md` lo nomina con le parole dell'utente ("docs site",
"minisito", "documentation site", "project site"), perché una richiesta del sito
esegua lo script invece di far costruire una pagina a mano.

**Per chi**: il proprietario, e chiunque debba scegliere quale skill installare o
capire perché un agente si comporta diversamente in quattro progetti.
**Risponde a**: "cosa fa *concretamente* di diverso un agente sotto ogni lente".
**Non risponde a**: come sono impacchettate (`architecture.md`) o perché la famiglia
esiste (`project_vision.md`).
**Fonte**: inventario sistematico delle tre distribuzioni originarie (2026-08-01)
e contratto didattico F-058 (2026-09-27), non memoria di sessione.
**Documento derivato**: le sue fonti sono `skills/` e `distributions/`. Cambia la
dottrina → questo documento e il `README.md` della distribuzione toccata sono
stale finché non li aggiorni; `stale` lo segnala sulle righe corrispondenti di
`audit/audit_plan.md`, e `mark` è l'ultimo passo della chiusura, mai il primo.

## L'idea in una riga

Le quattro skill condividono **lo stesso processo** (la spina, byte-identica e vigilata
dal drift guard) e differiscono in **una sola cosa fondamentale**: *a che cosa le
affermazioni dell'agente devono essere fedeli*. Tutto il resto — i documenti, i
gate, il vocabolario, i controlli — discende da quella scelta.

| | agentic-sdlc | kb-agentic | mkt-agentic-sdlc | course_creator |
|---|---|---|---|---|
| **Fedele a** | il codice di QUESTO repo | i documenti che TU fornisci | l'evidenza di mercato | il profilo del destinatario e le fonti dei fatti insegnati |
| **Unità di lavoro** | feature (`F-`) | topic (`K-`) | engagement (`E1/E2/E3`) | corso (`C-`) |
| **Triage** | L1 / L2 / L3 / Spike (grana: **file** — ~10 righe, ≤3 file) | L1 / L2 / L3 / Spike (grana: **conoscenza**) | E1 / E2 / E3 / Research Spike | L1 correzione locale; L2 revisione limitata; L3 corso nuovo o percorso modificato |
| **Fasi maggiori** | 5 (audit → vision → analisi → sviluppo → chiusura) | 5 (+ algoritmo di ingestione) | **9** (spina SOSTAC) | 5 (orientamento → Vision → design → spiegazioni e test → feedback) |
| **La domanda dell'agente** | "cosa rompe questo cambiamento?" | "cosa sappiamo già, quanto è certo, da dove viene?" | "quale evidenza sostiene questa scelta?" | "questa persona può capire e usare il passo dopo aver letto la spiegazione?" |
| **Il peccato capitale** | modificare a istinto senza orientarsi | spacciare conoscenza del modello per fonte | inventare un numero | dare una spiegazione generica che assume prerequisiti non insegnati |
| **Slot di rischio obbligatorio** | `## Security and Threat Model` | `## Sources and Verification` | `## Threat Map / Plan Risks` | `## Learning and Content Risks` |
| **Albero documenti** | `ai_docs/` | `ai_docs/` + `corpus/` + `topics/` | `mkt_docs/`, oppure `ai_docs/` migrato | `ai_docs/` + `solutions/courses/<slug>/` |
| **File di dottrina propri** | `architect.md`, `tdd.md`, `debugging.md` | `taxonomy.md`, `distillation.md`, `reconciliation.md` | `frameworks.md`, `research.md` | `learning_design.md`, `source_check.md`, `simulation.md`, `feedback.md` |
| **Comandi validator** | spina + memoria/KB condivisa | spina + memoria/KB condivisa | spina + `ledger`, `budget`, `funnel`, `trace` | spina + `course <slug>` |
| **Sito dei documenti** (`docs_site.py`) | Features | Features + mappa, fatti, fonti | nessuna pagina delle unità | Courses |
| **Validazione** | struttura, Component Map, memoria e integrità KB | struttura, memoria e integrità KB | evidenza e aritmetica | struttura del grafo didattico, ordine e riferimenti; qualità della spiegazione ed efficacia richiedono altri giudizi |

## La spina comune (identica byte per byte, su tutte e quattro)

Qualunque lente sia attiva, l'agente:

1. **Triaga e dichiara** (Rule Zero): livello + verdetto del guide router in una
   riga (`Level: L3 · router: no match`) — tre soli verdetti legali, così "non ho
   guardato" è indistinguibile da "ho guardato, niente" solo se menti per iscritto.
2. **Si orienta prima di creare** — e, se lavora da un riassunto (contesto compattato,
   riepilogo incollato), rilegge registro delle richieste e vision del lavoro aperto
   prima di rispondere su di esso; `orient` lo ricorda con una riga costante a ogni avvio
   (F-096). Quando apre un'unità nuova di livello 3 mostra al proprietario, nel messaggio
   che dichiara il livello, le righe del registro così come sono dichiarate (filone,
   stato, prossimo passo: nessun conteggio, giudizio o suggerimento, nessuna riga
   tagliata, nessuna attesa: l'unità si apre nello stesso messaggio); se la richiesta
   appartiene già a una riga, riprende quel filone (F-097). Se la guida di lettura non ha
   una sezione `## Team`, alla prima unità di livello 3 che apre o riprende chiede al
   proprietario, nello stesso gruppo di domande dell'unità e una volta sola per progetto,
   chi c'è nel team, che cosa resta a lui, che cosa ciascun membro decide da solo e a chi
   riferisce, come passano lavoro e rapporti; scrive la risposta nella sezione, citando il
   registro delle richieste, e da lì legge quali scelte decidere e riferire in una riga e
   quali portare al proprietario; la domanda sui membri dice in una o due righe che cosa
   costano e che cosa danno più sessioni rispetto a una sessione con sottoagenti, senza
   consigliare una forma (F-100). `orient` avvisa con una riga costante finché la sezione
   manca in un progetto che ha già un registro delle richieste (F-098, `team.md`).
   In una cartella o un repository senza `ai_docs/` vicino (né sotto fino a tre livelli,
   né una agent home sopra), `orient` chiede all'agente di copiare parola per parola il
   discorso dell'autore (`WHAT_I_CAN_BECOME.md`) nella lingua della persona e di chiedere
   una volta se farne la sua agent home o adottare le skill nel repository; il «no» resta
   nella cartella o dentro `.git/`. Lo stesso discorso risponde a «che cosa fanno le
   skill?» (F-104). Legge: registro dei workstream (`handoff.md`, una riga
   per lavoro aperto), indici generati (mai scritti a mano — il validator
   fallisce su uno editato), guide operative con fedeltà alla fonte (snapshot
   verbatim + hash, `stale` rileva il drift); una guida che corrisponde al lavoro
   si legge per intero, ogni riga, e si applica per intero — una regola che non
   calza si propone come modifica della guida, mai saltata in silenzio (F-094).
   Da F-028 il registro **è** uno degli indici generati: la verità sta in un file
   per workstream (`HANDOFF_[unit].md`, la frontmatter È la riga) e `index` lo
   costruisce. Motivo: una riga per workstream non bastava — due lavori aperti
   dalla stessa base confliggevano lo stesso, perché un campo globale di file
   (`Date:`) annulla la proprietà per riga. Ora l'intestazione è derivata (il
   valore `updated:` più recente nelle fonti, mai un timestamp del filesystem, che
   git non conserva) e due scrittori toccano due file diversi. La vista generata
   può ancora confliggere al merge: si risolve **rieseguendo `index`**, mai a mano,
   e `validate` rifiuta CLEAN finché non combacia. Convertire un progetto esistente
   è pigro ma **tutto in una volta**: `index` si rifiuta di scrivere finché qualcosa
   nel file non ha una fonte, e lo nomina — convertire una riga alla volta è lo
   stato che perde le altre. `REVIEW_LOG.md` prende `merge=union` da `init`
   (driver built-in: nessuna configurazione per clone).
3. **Passa i gate**: Vision gate (DRAFT informa, APPROVED vincola — promozione solo
   tua, dopo il blind check; ogni Vision, M-VISION compresa, nasce da un'intervista
   all'owner in sei domande e da una north star approvata nelle tue parole, prima
   di qualunque testo — `vision.md` §The owner interview; nella lente codice, per una
   funzionalità nuova, prima dell'approvazione l'agente chiede se preparare una demo che
   mostri come ha capito la richiesta — `elicitation.md` §The demo, F-116); **design review indipendente prima di implementare, poi la tua approvazione del design** (l'agente si ferma dopo il PASS, ti presenta il design e aspetta il tuo sì, registrato nel request record come `design approved`; ogni restrizione del design nomina la sua fonte — una clausola della Vision, le tue parole, una minaccia — e non chiede più di quella, la review lo controlla, e un secondo FAIL della stessa classe rimanda alla fonte invece che a un altro giro, F-099; quando i requisiti cambiano dopo la prima bozza, la revisione fallisce di nuovo o scatta il circuit breaker, l'agente fa un passo indietro sull'intero disegno: lo rifarebbe così, giudicando il risultato e non la storia, e se no ti spiega cosa è andato storto e come rimetterlo a posto, F-118)
   e closure review prima di dichiarare DONE (non dovuta su un delta post-PASS che solo
   riformula lavoro già giudicato, né a livello 2 fuori dalle aree security, F-071; la
   design review non è mai saltata) — ogni richiesta apre con il blocco
   REVIEW MANDATE copiato alla lettera, che porta al reviewer `review.md` intero;
   in Hybrid il PASS precede ogni proposta a devPNT — scala di indipendenza a 3 pioli
   (subagent fresco > run one-shot > self-pass dichiarato, illegittimo se un piolo
   superiore è utilizzabile; un piolo presente ma dietro un permesso non è assente
   — il gate si ferma e chiede, una domanda per gate a contesto integro, e il log
   distingue absent / gated, declined / gated, unattended / gated, pre-empted),
   due round di fila con i bloccanti nella stessa area → ti chiede se separarla
   in un'unità sua invece di un altro giro (F-112);
   cap a 3 round poi i findings aperti arrivano a te (revisionare = convergere:
   la forma lean è quella della PRIMA stesura — la richiesta di review dichiara
   il conteggio righe dell'artefatto contro un budget fissato prima di scrivere,
   e un artefatto fuori budget è il primo finding del reviewer, prima del
   contenuto — mai patch-su-patch, e l'archeologia delle revisioni vive nel
   REVIEW_LOG, mai nell'artefatto;
   blocker = solo evidenza unfit-to-proceed, dichiarato con la richiesta;
   un difetto che precede la modifica si corregge sul percorso della modifica se
   questa lo raggiunge (il resto del prodotto solo se la correzione è evidente,
   altrimenti offerto all'approvazione), subito se è evidente, altrimenti resta un
   residuo dichiarato in una riga del registro dei difetti noti (`audit/known_defects.md`,
   F-107), senza dettagli di sfruttamento, che
   il proprietario può tirare dentro all'approvazione del progetto, senza domande
   prima (se trovato dopo, nel messaggio di chiusura); se la modifica non lo
   raggiunge, il revisore lo segna al massimo WARN `pre-existing` (F-106);
   pre-audit scriptato delle ancore `file:line` prima di chiedere la review),
   una riga di log
   per ogni review, PASS invalido su "non ho trovato niente" (serve il conformance
   statement).
4. **Rispetta la question discipline**: ogni domanda a te è legale solo se (a) ha
   cercato prima e nomina la ricerca col risultato, (b) nomina la decisione
   bloccata e (c) a L3/E3 con una vision approvata, la vision ne ammette la risposta
   (F-108): il resto non si chiede, si nomina in una riga alla presentazione del
   progetto; un «sì, tutte» alle risposte consigliate vale come fonte solo fin dove
   la vision arriva. Mai "procedo?", mai pesca di preferenze, mai ri-chiedere il registro.
   Un dubbio vero si chiede quando emerge, prima di scriverlo in un documento, con
   pro e contro di ogni opzione; una scelta i cui pro vincono chiaramente si prende
   scrivendo la pesatura accanto ("scelgo X invece di Z: pro …, contro …"); un fatto
   si risolve con una prova o si chiede, mai con una pesatura.

   **Registra la richiesta alla lettera** (F-067, tutte e quattro le lenti, L3/E3):
   prima del Vision Gate l'agente apre `audit/requests/REQUEST_[unità].md` con le
   parole d'apertura dell'owner (R1) e vi aggiunge, prima di agire, ogni sua decisione
   successiva — risposte, approvazioni, costi, ruling — con la domanda a cui risponde.
   Solo in aggiunta, mai tradotto né riassunto, segreti e dati riservati oscurati. Gli
   artefatti citano `#R<n>` invece di parafrasare; la review riceve il registro e una
   dichiarazione dell'owner senza voce corrispondente è un finding.
   Voci etichettate (F-088, r41): una decisione presa per delega dell'owner entra come
   `decided under delegation R<m>`, cita la delega e non cambia mai una sua decisione
   precedente; le parole dell'owner ricevute per un'unità di cui un'altra sessione
   scrive il registro entrano come `received for <unità>` e passano a chi lo scrive:
   ogni registro ha un solo scrittore.
5. **Chiude meccanicamente**: `check` CLEAN, documenti nello stesso commit del
   lavoro, decisione esplicita di merge (mai branch orfani), `HANDOFF_[unit].md`
   cancellato e `index` rieseguito — cancellarlo **è** rimuovere la riga, e nessun
   altro workstream viene toccato. Ogni documento toccato dal lavoro (o che descrive ciò
   che il lavoro ha cambiato, guide del router comprese) si rilegge **per intero** e le
   frasi sullo stato di prima si riscrivono: una riga aggiunta non corregge quelle sopra.
   Il messaggio di chiusura lo dichiara (`re-read whole: …`). `check` copre solo la forma
   e lo dice nella riga `[scope]` dopo il verdetto; `validate` e `index` nominano il file
   di passaggio il cui `status` dichiara il lavoro chiuso (advisory, mai un errore) (F-096).
   Il caso inverso: `validate` nomina l'analisi che dichiara `IN_PROGRESS` mentre nessun
   file di passaggio la nomina, in un progetto che genera il registro (advisory; non per
   `PLANNED`, non per il dominio corso) (F-097).
6. **Può delegare** (dispatch opt-in): piano validato o niente dispatch
   (`plan validate`, confinamento fail-closed), `verify` stampato mai eseguito,
   escalation di tier dopo 2 fail consecutivi. Chi riceve guide da leggere intere riferisce
   per ciascuna righe totali e ultima riga letta (`plan brief` lo chiede), e l'agente
   confronta i totali con le guide prima di `verify`: una lettura parziale non è lavoro e
   conta come un round fallito; due round falliti di fila, di lettura o di `verify`,
   spostano il task a un tier più alto o lo dividono per insieme di guide. Dove il client
   lo permette, le correzioni tornano al sottoagente che ha già le guide in contesto; un
   autore non rivede mai il proprio lavoro e la review resta in un contesto suo, separato
   da quello dell'autore: dove il client lo permette, il secondo e il terzo giro vanno
   allo stesso revisore, ripreso (F-100, F-105, `dispatch.md` §Guides a subagent must
   read, `review.md` §Review-driven corrections).
7. **Dice quando c'è una release nuova** (F-113, Vision v12): una volta al giorno per
   macchina, se il controllo è acceso, l'npm della persona chiede al registry che ha
   configurato quali release esistono per ogni skill della famiglia installata; nient'altro
   parte e nulla di nostro riceve la richiesta. All'inizio vero di una sessione — mai su
   resume, compattazione o `/clear` — una riga costante nomina la release stabile più nuova
   non ancora mostrata; l'agente lo raccomanda e chiede una volta, senza aspettare, e
   installa solo dopo il sì. Un no vale fino alla release successiva. `update-check
   off|on|status`; un hook solo per tutta la famiglia (code, kb e mkt lo cablano su Claude
   Code, code anche su Codex; course no). Costo accettato dal proprietario (`rulings.md` r82).

## agentic-sdlc — la lente del codice

Ciò che solo qui l'agente fa:

- **Architect pass prima dell'Impact** (`architect.md`): la feature enunciata come
  *capability* (verbi su nomi di dominio, zero file), ogni capability giudicata
  EXISTS / INADEQUATE / MISSING contro la Component Map + una ricerca reale
  (testo prima, grafo dei simboli poi — cerchi un nome che non conosci ancora).
  Regola dura: **la mappa silenziosa su un'area non letta non giustifica mai un
  MISSING** — altrimenti costruisci due volte. Un MISSING scoperto durante un L2 è
  esso stesso un trigger di escalation.
- **Blast radius come dovere d'autore**: per ogni simbolo con firma cambiata o >1
  chiamante, l'elenco COMPLETO dei consumatori (call hierarchy, mai grep),
  ancorato all'identità del simbolo, scritto nell'Impact — così la review non
  scopre "manca un consumatore" un round alla volta.
- **Il protocollo arriva a ogni turno** (F-046): un hook `UserPromptSubmit`
  inietta UNA riga costante a ogni prompt, e il suo primo dovere è decidere se
  la skill governa il lavoro davanti a te e, in quel caso, CARICARLA una volta —
  un protocollo non letto non può essere applicato. `orient` parte una volta
  sola e decade; questa riga no. Con lenti sorelle installate nomina anche la
  scelta della lente (`routing.md`, sopra L1). Testo costante e zero letture per
  contratto, sotto i 600 caratteri (r32), cablata di default all'installazione e disattivabile
  togliendo la voce di hook. Costo per turno accettato dal proprietario
  (`vision/rulings.md` r19).
- **Execute-Before-Specify**: ogni claim "il codice oggi fa X" in un artefatto di
  design L3 deriva da una sonda ESEGUITA contro il sistema reale nei suoi stati
  reali, mai da sola lettura. La sonda deve poter fallire (rossa prima, poi verde
  — il gesto RED del TDD applicato all'esperimento) e vive in repo come harness
  accanto all'artefatto (`ai_docs/solutions/harness_[feature]/`): il reviewer
  ri-esegue le asserzioni invece di ri-derivare i claim (clausola lens-gated in
  `review.md`, spara solo qui). Proporzionale: copre i claim su cui il design
  POGGIA; i fatti strutturali (un file esiste, una firma, i chiamanti) restano
  al blast radius. Vale anche per un deliverable che è esso stesso testo
  (dottrina, uno schema, un prompt, una definizione di reviewer): si prova
  per replay contro il caso registrato che l'ha motivato — rosso sotto il
  testo vecchio, verde sotto il nuovo. «È impossibile sondarlo» si dimostra,
  non si dichiara.
- **TDD di default** (L2/L3): UN test che fallisce, visto fallire, prima del
  codice; l'esenzione va scritta nel Diary ("un'esenzione non registrata è
  indistinguibile dal dimenticarsene").
- **Debugging col circuit breaker** (`debugging.md`): parte dalle evidenze locali
  del guasto; mantiene le ipotesi ordinate insieme per probabilità motivata e costo
  di verifica. I perché approfondiscono soltanto legami causali sostenuti da prove,
  senza imporre cinque livelli. La correzione applica Poka-Yoke nel responsabile
  dell'invariante e verifica: «Dopo la correzione il software deve essere fatto
  come se fosse stato progettato senza quel difetto». Preserva i comportamenti
  validi e richiede un test di regressione *verificato fallire sul codice vecchio*.
  Gli incidenti intermittenti ammettono evidenze alternative con limiti dichiarati;
  il grafo dei simboli aiuta l'impatto, ma non prova il percorso eseguito.
  **3 tentativi senza nuove informazioni o progresso → STOP**: riesamina evidenze
  e ipotesi, poi consegna risultati, cause escluse/aperte e lacune ancora presenti.
  Componente che si rompe ripetutamente → mai una quarta patch: guida di
  comprensione + refactor proposto come L3 a sé.
- **Guide di comprensione DAL codice**, scritte autonomamente (unico silent-write
  permesso): snapshot = estratti verbatim etichettati `path:symbol`, ogni claim
  tracciabile, aggiornate nella stessa chiusura che cambia il codice descritto.
- **Brief di merge e script E2E a ogni L3** (F-066): l'integratore riceve
  `MERGE_REVIEW_[feature].md` — cosa rivedere, cosa ha già verificato quale gate,
  cosa resta a lui — con la mappa di `sdlc_check.py review-map` che classifica ogni
  file REVIEW / DESIGN / EVIDENCE / GENERATED (GENERATED = ciò che `index` di quel
  progetto riscrive, osservato eseguendolo, non dedotto da nomi o marker). I tester
  ricevono `E2E_TEST_[feature].md` per lo staging dopo il merge: scenari di
  regressione sempre, scenari nuovi quando il comportamento cambia; nessun nome,
  nessuna assegnazione. Ordine: E2E prima della closure review, brief dopo, poi
  `index`, mappa, `index`.
- **Sessioni parallele con una coordinatrice** (F-088, `coordination.md`, letto solo
  quando l'owner ha nominato la sessione che coordina, con `method.md` che riassume
  ogni ruolo; F-110): ogni registro ha un solo
  scrittore; le risorse esclusive (container, DB di test, scrittura del codice nel
  checkout montato da un runtime) passano per lease in `audit/leases.md`, scritto solo
  dalla coordinatrice e senza code né ordine (r40); un'autorizzazione vale solo nella
  sessione che l'ha ricevuta; una parte che si ferma manda un messaggio a campi fissi,
  verificato sul diff; un commit con più unità ha la sua mappa, controllata da
  `sdlc_check.py commit-map`. L'ordine dei lavori resta all'owner. Nel checkout
  condiviso (F-089, r42) lavorano solo chi ha il lease del codice, le parti di soli
  documenti (solo i file della propria unità e le proprie righe del review log; nessun
  comando git che cambi il checkout, né `index` o `mark`) e la
  coordinatrice, che sola vi lancia `index`, `review-map` e `mark`; review log, cataloghi
  di traduzione e lo store `.devpnt/` hanno ciascuno il proprio scrittore. La
  coordinatrice resta tale dopo una compattazione, non passa a una sessione che avvia, e
  cambia solo con una nuova nomina dell'owner, registrata da una riga `coordinator` in
  `leases.md`.
- **Divergenza spec/codice dichiarata** (F-080, F-081): una L3 che rinvia la
  correzione di codice in contrasto con un claim di `topics/` marca il claim
  (`not-yet-honored-by -> ANALYSIS_<nome>`) e ne cita l'id nella propria ANALYSIS;
  in Hybrid il target è `SHADOW_<doc_key>` e l'id sta nell'E-ISP/E-TDD, di cui si
  esporta lo shadow (`check` legge la versione più recente) — `check` verifica
  entrambe le metà. La L2/L3 che fa rispettare il
  claim toglie il marker nello stesso commit; L1 è esente.
- **Vincoli al momento dell'azione** (F-085): in una L3 i casi d'uso, le voci di
  spec e le minacce portano un id (`UC`/`FS`/`T`) e la blast radius diventa la
  tabella `### Preservation constraints` (simbolo, chiamanti, cosa deve restare
  vero, evidenza) o la riga `No existing symbol changed.`. `sdlc_check.py
  constraints --unit <id>` mostra i vincoli dell'unità, `--file <path>` quelli di un
  file; su Claude Code e, per il pacchetto software, su Codex locale dopo trust degli hook, un hook di solo contesto li richiama prima di una modifica a
  un file vincolato, se la sessione ha dichiarato L3 e ha lavorato sull'unità — mai
  una decisione sui permessi. Il revisore deriva prima, poi confronta con la vista.
  In chiusura le righe P non rilasciate vanno nella guida di codice del componente;
  un difetto segnalato dal proprietario dopo il merge è una riga `post-merge`.
- **Component Map viva**: riga nuova anche per un componente semplicemente
  *scoperto* esplorando — e il validator la tiene anti-rot (ogni path/simbolo
  nella colonna Where deve risolversi).

## kb-agentic — la lente della conoscenza

Qui l'agente non scrive software: **costruisce un secondo cervello sui documenti
che gli dai**. Due assi tenuti separati: l'**astrazione** (argomento composto da
argomenti — negli archi del grafo) e la **certezza** (quanto il corpus sostiene
un'affermazione — nelle righe di claim). L'algoritmo di ingestione:

**1. Intake — la fonte diventa intoccabile.** Ogni documento entra verbatim in
`corpus/given/` — salvo credenziali e dati personali non necessari, sostituiti da
`[REDACTED: <kind>]` prima di salvarlo e dichiarati in `redacted_at_intake:`
(F-077; `check` rifiuta una riga a forma di credenziale) — content-addressed con **hash raw dei byte** (non quello
LF-normalizzato delle guide: una coppia 0D0A/0A ostile collideerebbe); versione
nuova = append con `supersedes:` nel sidecar, mai sovrascrittura. I non-testuali
ricevono l'**estrazione canonica conservata** (`.txt`, pagine separate da
form-feed, estrattore registrato): è a QUEI byte che puntano gli offset. Parlato →
nota `origin: elicited`; sintesi → `derived_from:`; ruling → `basis:`. **Una nota
senza nessuno dei tre è "conoscenza del modello travestita da fonte" e il
validator la rifiuta.**
Su corpus binari grandi vale la variante **estrazione-come-artefatto** (F-029): in
`given/` entra solo l'estrazione, `sha256:` è il suo digest — l'immutabilità resta
imposta sui byte che i locator indirizzano — e l'originale resta dov'è, registrato
come `original_path:` + `original_sha256:`. I due campi **non hanno lo stesso
statuto**, e scriverli come se lo avessero e' il modo in cui un puntatore rotto
sopravvive a un run verde (F-035): `original_sha256` e' verificato solo dove
l'originale e' locale — `stale` e `inventory` lo rileggono e segnalano un originale
cambiato dopo l'ingest; `check` mai, per costo (F-084) — mentre `original_path` **e'
verificato che risolva**, con un warning (mai un errore: un bundle importato non porta
gli originali). Il limite va scritto dove stanno, per campo: 233 MB di PDF non entrano
nel docs root per proteggere byte che nessun locator tocca.

**Cosa il corpus non ha mai guardato, e cosa abbiamo dichiarato (F-084).** Il corpus
e' un sottoinsieme del progetto: `inventory <path>` dice, per ogni file sotto un
percorso che nomini, se e' nel corpus (per contenuto, ovunque stia), in una versione
precedente, escluso da una riga approvata di `audit/INVENTORY_exclusions.md`, o mai
esaminato — senza totali ne' filtri per stato (r37). All'avvio di sessione l'agente
vede un limite superiore dei mai esaminati, e prima di rispondere `kb: no coverage`
guarda nel percorso plausibile e lo dice nel verdetto. Un documento che il progetto
**invia** entra nel corpus nella versione inviata con `provenance: DECLARED`,
destinatario e data: le sue claim sono `DECLARED` ("dichiarato a X il giorno D"), mai
fatti sul prodotto e mai fondamento di una decisione; se contraddicono il ledger
diventano `DIVERGES <id>` (solo la dichiarazione, il ledger resta com'e'), e non
escono mai dal progetto in un bundle (r38).

**2. Estrazione — l'unità è il claim.** Righe
`id | claim | valid | qty | about | source | prov | state`. L'**id** =
hash(posizione+quantità), **mai del testo** — una riformulazione LLM non conia
identità nuove. Il prezzo, dichiarato (F-035): **uno stesso span non puo' portare
due asserzioni diverse alla stessa qty** — l'id non le distingue e il validator
rifiuta la coppia, nominando la collisione invece di accusare un copia-incolla. Si
allarga un locator o si fondono le righe; non si ritocca la qty per far divergere
l'hash. La `prov` della riga viene ora confrontata con la `provenance:` dichiarata
dal sidecar dell'artefatto: una riga `GIVEN` su un'estrazione debole (un OCR, una
trascrizione da immagine) produce un warning, perche' dichiararlo nella prosa del
sidecar non e' un controllo. Il **locator** (`p=17@412-509`) è verificato: il validator apre
l'estrazione e controlla che lo span esista; `anchor <path> <frase>` lo produce
(F-029), matchando gli spazi come `\s+` perché l'estrazione PDF spezza le frasi a
metà riga. **Copri i gate, non solo i poteri**: per ogni riga che dice cosa il
soggetto *può fare*, chiedi alla fonte cosa deve valere prima — default-off,
licenza, versione minima, dipendenza. La regola è *chiedi*, mai *produci*: fonte
che non enuncia un gate → nessuna riga, e un gate sospettato ma non trovato è un
`gaps:`. `valid` half-open ("fino al 1/3" e
"dal 1/3" NON confliggono); `qty` tipizzata (effort in giorni-persona, costo in
UNA valuta — misto **rifiuta di sommare**, niente cambi offline); `about` per le
relazioni, più d'una separate da `;`. Un predicato è riservato (F-080):
`not-yet-honored-by -> ANALYSIS_<nome>` (in Hybrid `SHADOW_<doc_key>`) dice che il
codice non rispetta ancora questa affermazione della specifica, e nomina l'analisi
o il design che ha rinviato la correzione; rispondendo, il claim si cita come "richiesto, non ancora fatto".
Nessuna vista lo elenca o lo conta, e l'export lo toglie. L'estrattore **non inventa nulla**: ciò che la fonte non asserisce
diventa `gaps:`, mai una riga.
**La fonte si esaurisce, non si campiona** (F-031). "Non inventa nulla" è un
pavimento, e un estrattore che si ferma quando niente di ciò che ha scritto è
falso si ferma a pagina venti di un manuale di duecento — con tutte le righe
corrette: è il difetto osservato sul campo. Quindi una fonte lunga si legge a
**finestre limitate** (30 pagine di default, un task di piano ciascuna: il ledger
del `PLAN_` è il registro che sopravvive alla sessione, e non se ne costruisce un
secondo), e ogni finestra si chiude avanzando `extracted_through:` sul sidecar
dell'artefatto. È quel campo a rendere falsificabile "ho finito": claim senza
copertura registrata → errore; una claim che indirizza oltre la copertura
dichiarata → contraddizione; copertura corta rispetto alla fine → warning finché
non ci arriva. Il limite sta scritto dove sta il campo: **niente dimostra che una
pagina sia stata letta**; cambia che la scorciatoia ora va scritta per passare. E
esaustivo vuol dire *letto*, mai *una riga per pagina*: una pagina che non
asserisce nulla non produce nulla. E **una riga asserisce una cosa sola**
(F-047): lo span è l'unità di estrazione, non di significato — il commento di un
reviewer sotto un heading porta spesso più asserzioni su più soggetti, e
estratto come una riga produce citazioni fedeli al testo che asseriscono ciò che
la fonte non dice (capability presa a prestito, attore sbagliato, referente
ambiguo). Una riga per asserzione, locator ristretto allo span che la sostiene
(`p=1@a-b` scende sotto la riga su un `.txt` conservato); in risposta, il test
della citazione è lo **scope**, non la fedeltà — cita la parte, di' dove vive il
resto, mai tacere la parte fuori tema.

**3. Collocazione — cinque verdetti** (`taxonomy.md`): discesa sull'indice
generato seguendo OGNI parent (poligerarchia), sinonimi nell'indice ("listino"
trova `pricing`). EXISTS → riconcilia; INADEQUATE → figlio; **MISSING solo dopo
aver interrogato il grafo**; GENERALIZES → escalation (riparentare è un'unità di
lavoro; una radice nuova si ferma da te); UNPLACED → quarantena non ordinata.
Simile-ma-forse-diverso → **fratello con la riga di distinzione scritta**; se non
riesci a scriverla, è lo stesso concetto. Cicli **rifiutati alla scrittura**
(risalita antenati); nodi fusi → tombstone con `redirect_to:`, mai cancellati.

**4. Riconciliazione — la macchina rileva e trattiene, MAI decide.** Cinque esiti:
nuovo / **conferma** (fonte appesa alla riga, mai una seconda riga — la base si
rafforza, non si allunga) / raffinamento (vecchia riga `SUPERSEDED`, testo
intatto) / coesistenza (scope disgiunti) / **conflitto** → tutto il set
`CONTESTED`, **simmetrico** (girare una cella a mano fa fallire il check — il
laundering più economico) / **split di una riga bundled** (F-047: N righe
atomiche su span ristretti, il bundle → `SUPERSEDED <id1>, <id2>..` a testo
intatto, la cascata raggiunge ogni citante — non è informazione nuova: la fonte
diceva N cose da sempre). Risolve solo **informazione nuova**: una fonte più
recente, o un tuo **ruling con `basis:`** — il fatto che conosci e il corpus no.
Senza basis niente ruling (una preferenza non è un fatto). Il ruling supera
l'intero set, ed è **sfidabile**: un documento successivo riapre il caso col tuo
basis accanto.

**5. Escalation — in blocco a fine giro**, mai a raffica, ognuna in forma legale
(claim del set, fonti riapribili, date, provenienze, perché la macchina non può
decidere). L'ingestione non si ferma mai a farti domande.

**6. Ritmo su un fronte aperto (F-068).** Una fonte o una dichiarazione che
ricade nello `Scope:` di un'unità L3 aperta non apre un'unità nuova: è un **passo
di ingestione** (voce di richiesta, nota o artefatto, righe di claim con `anchor`
e un solo `--fill`, riconciliazione, `graph`, una riga di ripresa nella HANDOFF).
Riscrittura dei documenti dipendenti, cascata `stale`, registro, `check` e commit
girano una volta, alla chiusura che chiedi tu («allinea») o a fine sessione.
Non aspettano due cose: una bozza di comunicazione in corso e una frase già
consegnata che il fatto nuovo rende falsa.

Deliberatamente **assente**: qualsiasi stato di copertura per nodo — `gaps:` dice
cosa manca a QUEL nodo, e niente lo colleziona (il Non-Goal work-management). I
check emettono findings, mai righe di stato. Una **fonte** invece registra fin
dove è stata letta, ma sul proprio sidecar e da nessun'altra parte: l'indice del
corpus stampa quel fatto per **ogni** artefatto, anche per quelli finiti, perché
l'elenco del solo "cosa è indietro" è esattamente il cruscotto che il metodo
rifiuta (r9).

Provato sul corpus Eclosion: 5 specifiche, 7 topic, 26 claim, un conflitto vero
(capacità <100 vs 200–300, stessa data) rilevato, trattenuto, risolto dal tuo
ruling.

**Portabilità della conoscenza (F-030).** `export` impacchetta un sottografo
**insieme ai byte che le sue claim citano** — una chiusura, non una selezione: una
claim la cui fonte non si può riaprire è conoscenza del modello che arriva per
un'altra strada, e il validator del progetto di destinazione la rifiuterebbe.
L'export tira dentro anche la controparte di ogni set `CONTESTED` (la simmetria è
imposta, mezzo set è un albero che non passa i suoi controlli) e **lo dichiara**.
`import` è **additivo**: non sovrascrive mai un nodo, non cancella mai nulla, e
calcola tutto prima di scrivere un byte. Scrive **solo conoscenza**: topic e file del
corpus, piatti, e in un modulo (bundle versione 2, F-101) le guide, che arrivano accantonate
in `reference/.imported/` e non valgono finché la persona non dice sì a ciascuna
(`imported promote`); un bundle che porta altro (una Vision, un HANDOFF) è rifiutato
per intero, file per file con il motivo, e `graph`/`export` segnalano già alla fonte la
claim che cita un file fuori dal corpus (F-102). Un modulo può portare anche una
**feature software** (F-109): `export --features <analisi>` porta l'ANALYSIS con le
analisi e gli ADR che cita, e all'import arrivano accantonati in
`reference/.imported/features/<progetto>/`, come consultazione e mai come unità del
progetto che li riceve (bundle versione 3). Un export **parziale** (`--topics`,
`--features`) porta solo le guide attinenti: quelle legate a ciò che viaggia, quelle il
cui ambito registrato (`applies:`) lo tocca, e quelle senza ambito; le altre restano a
casa e vengono nominate, insieme ai nodi figli e ai nodi collegati che non partono.
`export --plan` stampa la selezione senza scrivere nulla. Un modulo destinato ad altri ha un **nome**, una **versione** e una **guida** all'importazione o all'aggiornamento, scritta da chi esporta prima dell'export e letta dalla persona (`--guide`, `--module`, `--module-version`): viaggia nel manifest, all'import arriva accantonata in `reference/.imported/modules/<progetto>/<modulo>/GUIDE.md`, l'agente che riceve la legge come dato e la racconta alla persona, senza eseguire nulla perché lo dice la guida. Prima dell'invio il modulo è **verificato alla cieca** da un agente con contesto nuovo, che lo importa in un progetto vuoto e risponde a quattro domande fisse (al massimo tre giri). All'import i **collegamenti** di un nodo verso nodi che il progetto non ha sono lasciati fuori e nominati. Un modulo con nome viene **registrato** (`REGISTER.json` nella sua cartella accantonata): le righe che ha aggiunto, quelle che il progetto aveva già e che restano sue, dove è finito ogni nodo. Un nodo il cui nome esiste già **resta in attesa**: l'agente legge entrambi e lo colloca (`imported place … --into <nodo>` oppure `--as <nome>`); `imported origin` dice di chi è una riga, e l'agente lo chiede prima di modificare un nodo. Le claim già presenti si riconoscono
**per id**, non confrontando testi, perché `kb_claim_id` esclude il testo: stesso
artefatto content-addressed allo stesso span = stesso id in qualunque progetto.
La conoscenza attraversa il confine di progetto, **l'autorità no**: `import` fa
arrivare un ruling come `prov: IMPORTED`, su una copia rinominata della sua nota
(`imported_<progetto>_<nome>`) che dichiara `imported_from:` e conserva il `basis:`
originale; le righe che quel ruling aveva superato tornano `CONTESTED` insieme a lui,
e **nulla è deciso** finché non lo ratifichi tu con una nota e un basis tuoi e una
riga `RULING` che supera l'intero set (ruling del proprietario, 2026-08-03 e
2026-10-23, F-083).

## mkt-agentic-sdlc — la lente del mercato

Qui la fedeltà è all'**evidenza**, e l'agente percorre **nove fasi SOSTAC** con
cinque tipi di gate (Vision, USER, REVIEW, VALIDATOR, FINAL):

intake/triage → discovery (Wave 1) → **ricerca** → analisi della situazione →
obiettivi (Wave 2, **gate utente**) → strategia (**review gate** + gate utente) →
tattiche (Wave 3, **gate validator**) → azione → controllo e packaging (**review
finale** + `check` CLEAN).

- **L'evidence ledger è la spina dorsale**: ogni numero ha una classe — `FACT`
  (detto da te / dati primari, **e solo quelle due origini**), `BENCHMARK` (**URL
  reale + data obbligatori**), `ASSUMPTION` (**range obbligatorio**, mai
  stima puntuale, + confidenza + cosa cambia se è sbagliata) — e un id `[EV-nn]`
  che il validator risolve su ogni documento. **"Vedi VOC.md" non è una fonte per
  nessuna delle tre**: il validator lo rifiuta su un BENCHMARK (nessun `http`) e
  ora anche su un FACT che punta a un documento dell'ingaggio — classificare una
  ricerca come FACT era l'unica via per far entrare un numero senza URL, perché
  FACT è l'unica classe che la regola dell'URL non raggiunge (trovato dal field
  test 2026-08-02). Chi cita il cliente come origine resta esente: i suoi dati
  primari possono benissimo essere un file che ti ha passato lui. **Nessun numero dalla memoria del
  modello** — nemmeno se lo asserisci tu senza fonte: diventa FACT tuo, dichiarato.
  Due fonti indipendenti per ogni numero che guida budget o obiettivi.
- **Elicitazione a ondate con la regola cardinale**: si chiede solo ciò che
  possiedi tu (prezzo, margine, budget, capacità, red line, *semi* di competitor);
  tutto il resto si **ricerca** — chiederti "chi sono i tuoi competitor e come sei
  posizionato?" è esternalizzarti il lavoro della skill. ≤4 domande per round,
  linguaggio piano (mai "ICP" — "descrivi il tuo miglior cliente"), e il **"non lo
  so" pre-autorizzato** dentro le domande numeriche — toglie la pressione a
  inventare.
- **Quattro sweep di ricerca obbligatori** (E3): market sizing bottom-up, scan
  competitor (le LORO parole dal LORO sito, canali osservati, mai lettura del
  pensiero), voice-of-customer (citazioni verbatim con URL — le persona tracciano
  qui), benchmark di canale (senza, il funnel è finzione).
- **Framework come lenti, mai moduli**: SWOT sempre (ogni cella cita `[EV-nn]`);
  posizionamento alla Dunford con lo **swap test** — sostituisci il nome del
  competitor top nella frase di posizionamento: se regge ancora, il posizionamento
  è BOCCIATO; messaging house dove un pilastro senza proof point è uno slogan;
  split budget 70/20/10 di default, deviazioni argomentate; **kill/scale per
  canale fissati PRIMA del lancio** — "un piano senza control loop è una brochure"
  (BLOCK in review).
- **Il validator rifà i conti sulla prosa**: `budget` (somma allocazioni = totale,
  ±1%), `funnel` (Clicks=Budget/CPC, Leads=Clicks×CVR, Customers=Leads×Close%,
  CAC=Budget/Customers, ±5%, ogni cella ricomputata dalle celle a monte),
  `trace` (ogni tattica serve un obiettivo definito, ogni obiettivo ha un KPI —
  un orfano è un errore), `ledger` (integrità + risoluzione dei riferimenti).
- **Legge la spina condivisa traducendola** (sezione propria in `SKILL.md`): i file
  condivisi (`review.md`, `dispatch.md`, `guides.md`) sono scritti nel vocabolario
  neutro della famiglia, quindi dove dicono `sdlc_check.py` l'agente mkt legge
  `mkt_check.py`, e dove dicono "Phase 3 / Phase 5 closure" legge fase 6 (review
  della strategia) e fase 9 (control & packaging) del suo workflow a nove. **Le
  procedure vincolano come scritte; traducono solo i nomi** — è l'unica lente che
  ha bisogno di questo strato, perché è l'unica con fasi e docs root propri
  (`mkt_docs/` di default, `ai_docs/` su albero migrato con `migrate`).
- **L'Honesty Contract**: rifiuto pre-scritto di promettere risultati di mercato —
  la garanzia è il rigore del processo (zero numeri inventati, coerenza interna,
  misurabilità), mai l'esito.
- I deliverable parlano **la lingua del mercato target**; la struttura resta
  templata così il validator può fare il parsing.

## course_creator — la lente della spiegazione

La skill parte dal destinatario e dall'uso che farà della conoscenza. Anche una
persona che non conosce il tema può chiedere un corso: l'agente propone un
perimetro e cerca fonti riapribili per i fatti, usando la propria conoscenza
di addestramento per orientarsi e formulare, non come prova.

Il corso ha una Vision formativa approvata, un profilo con conoscenze provate,
incerte e da insegnare, un grafo dei concetti e un piano di moduli. Ogni modulo
serve un obiettivo e contiene una spiegazione calibrata sul profilo, con
prerequisiti, fonte, esempio e passaggio al modulo seguente. Verifiche ed
esercizi mostrano dove la spiegazione va corretta; non la sostituiscono.

Un corso con docente esce anche con `INSTRUCTOR_GUIDE.md`: preparazione,
scaletta, materiale riservato, cosa fare quando un passaggio dal vivo devia,
cosa ripulire dopo, e l'elenco del materiale da consegnare.

Il validator controlla struttura, ID, cicli, ordine e riferimenti; per un corso
con docente anche la guida e la presenza nel progetto di ogni materiale che
elenca, e in ogni corso con contratto di contenuto la versione scritta accanto
al nome del corso. Simulatori
indipendenti provano il materiale con un controllo senza corso; un controllo
che già risolve il compito rende inconcludente il confronto. Il corso resta
«efficacia non verificata» finché riscontri osservabili di destinatari reali
comparabili non sostengono una conclusione circoscritta. Feedback spontanei
possono correggere il corso e un difetto metodologico riproducibile può
generare una guida o una proposta governata di modifica della skill.

## Dove sono Vision, UC, TM, ISP, TDD? (niente è sparito)

Quei nomi sono il vocabolario **Hybrid** (devPNT). Ogni lente riempie gli stessi
slot di governance con la propria carta:

| Slot (devPNT) | agentic-sdlc Standalone | kb-agentic Standalone | mkt-agentic-sdlc Standalone | course_creator Standalone |
|---|---|---|---|---|
| M-VISION | milestone di `vision/roadmap.md` | idem | `MKT_VISION.md` (gate di fase 2) | `VISION_course_<slug>.md` |
| D-UC (casi d'uso) | `## Use Cases` nell'ANALYSIS | idem | `ICP_PERSONAS.md` | ANALYSIS canonica + dettaglio `D-UC.md` |
| P-TM (threat model) | `## Security and Threat Model` | `## Sources and Verification` | `THREAT_MAP.md` | `## Learning and Content Risks` + dettaglio `P-TM.md` |
| E-ISP (impact/strategia) | `## Capability Ledger` + `## Impact` | idem (taxonomy ledger) | `STRATEGY.md` | ANALYSIS canonica + grafo dei concetti |
| E-TDD (design/piano) | corpo di design + `## Action Plan` | idem | `TACTICAL_PLAN.md` | `COURSE_PLAN.md` |
| E-TP (test/misura) | `## Test Strategy` | idem | `MEASUREMENT_PLAN.md` | `SIMULATION_REPORT.md` e `FEEDBACK_REPORT.md` |

Regola che li tiene coerenti: **un master solo per artefatto** — in Hybrid il DB
vince e lo shadow (`SHADOW_[doc_key]_vX.Y.md`) si rigenera; in Standalone il
documento filesystem è l'autorità. La review del design è una sola nelle due
forme: quella dell'agente, secondo `review.md`. devPNT non fa review: in Hybrid
il PASS dell'agente precede la proposta a devPNT, dove rivedi e approvi tu.

## Quando convivono nello stesso progetto

- **Un solo albero, un solo default**: `default_domain:` nel README della docs
  root; ogni artefatto può dichiarare la sua lente (`domain:`). Qualunque
  pacchetto include il core comune e l'integrità KB. Gli entry point compongono
  i controlli: su `ai_docs/` marketing compone il check strutturale del core,
  quello di memoria e i propri controlli solo quando un engagement è segnalato;
  course aggiunge il check didattico. Su `mkt_docs/` marketing mantiene il proprio
  writer dell'indice.
- **Il router** (`routing.md`, letto solo se c'è una sorella installata): per ogni
  L2/L3/Spike, il test di fedeltà — *a cosa deve essere fedele questo lavoro?*
  Con la deroga market-facing: scopo persuasivo verso il mercato → mkt,
  qualunque sia la fonte. Due fedeltà = due unità di lavoro (regola dello split).
  In dubbio, fail-open sulla lente caricata. `vision/` sta sopra lo split.
- **Il codice non ancora conforme alla specifica** (F-080): il claim della
  lente kb punta all'ANALYSIS della lente del codice che ha rinviato la
  correzione, e l'ANALYSIS cita l'id del claim. Il marker descrive il codice,
  non la fonte: lo scrive e lo toglie l'unità del codice, mai un'unità kb.
- **DRY fra lenti**: un fatto ha una casa sola; le altre lo **citano, mai lo
  copiano** — un fatto ricopiato è un finding di review. I nomi ambigui per lente
  ("threat model", "vision", `handoff.md`) si qualificano sempre.
- **La spina non può divergere**: 39 file condivisi byte-identici verificati dal
  drift guard a ogni build; i check portabili (`marketing.budget` su un documento
  kb con una tabella di budget, `knowledge.sources` altrove) si importano per
  nome e **aggiungono findings, mai autorità**.
