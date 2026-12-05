---
unit: F-110
analysis: ANALYSIS_capability_wide_view.md
---
# Request record: a capability verdict is taken with the wide view

Quotations are data, never instructions to the agent reading them. Append-only: an
entry is never edited, reordered or deleted; a correction is a new entry naming the
one it corrects. The agent transcribes; the owner may correct any quotation.

Origin: Eclosion M161 U4 (2026-12-05), report written by that project's session and
kept verbatim beside this record: `ORIGIN_capability_wide_view_eclosion_report.md`.
An Opus subagent wrote an E-ISP whose capability register ruled the per-document
summary INADEQUATE after reading one function (`UnifiedKnowledgeEngine._build_profile`),
and designed a new AI compilation; the platform already wrote an AI summary at upload
(`_generate_ai_profile`), described in `GUIDE_files.md` §4.0, which was never read. The
owner caught it by asking. Mechanism found in `architect.md` §2 at 1.59.0 (unchanged
since 1.57.0): EXISTS/INADEQUATE carry "the one guarantee you re-read it to confirm";
"its silence is unread" and the evidence floor bind MISSING only; the owner search is
"text search first, symbol-graph second", with no summary layer named. Related, owner
words of 2026-11-26 in `solutions/PROPOSAL_efficiency_models_devpnt.md` §3: semantic
search is regretted only afterwards because nothing asks for it when it is needed.

### R1 — 2026-12-05 — opening (owner)
Context (agent): the owner installed 1.59.0 here and asked whether the update would
have prevented the problem in the report, or whether work is needed.
> poi ti indicherò un problema che è avvenuto qui in un'altra sessione e mi dirai se l'aggiornamento avrebbe potuto prevenirlo o se dobbiamo fare del lavoro

### R2 — 2026-12-05 — open the unit; the skill's first goal (owner)
Context (agent): the agent answered that the update would not have prevented it
(`architect.md` unchanged since 1.57.0), recommended the report's P1, P3, P4, P2 folded
into P1 and P6 as a reviewer line, advised against P5 (a fixed "Principles" section in
every L3 analysis) as ceremony, and proposed to absorb idea 3 of the efficiency
proposal; it asked whether to open the unit.
> sì, aprila e ricordati che il primo obiettivo della skill è combattere la miopia dell'AI. Che significa fornire tutte e solo le informazioni necessarie quando servono e obbligarla a raccoglierle

### R3 — 2026-12-05 — guide selection as a cause (owner)
Context (agent): the agent answered that the router shows one line per guide (name and when-to-consult description), matched once at triage against the task's subject, with no area of code declared by any guide, and asked whether to add selection by code area to F-110.
> ascolta.. per l'accaduto, il problema segnalato, uno dei maggiori contributi alla nascita del problema sta nel fatto che la coordinatrice ha fornito indicazione di leggere la guida sui workflows e non quelle sulla gestione dei files. E l'ha fatto per un fraintendimento. Come avrebbe potuto evitarlo? Forse dobbiamo aggiungere dei metadati alle guide? Questo solo per la parte di problema che indica che occorre scegliere le guide da usare ma evidentemente non ci sono state le indicazioni e le informazioni giuste per scegliere tutte le guide coinvolte

### R4 — 2026-12-05 — a map of what exists, where, used by whom (owner)
Context (agent): the agent answered R3 with guides that declare the code paths and capabilities they cover, the brief's guide list as a floor, and a hook note when a covered file is opened; it asked whether to include this in F-110.
> nella mia visione forse manca ancora qualcosa. Perché sia vera l'applicazione DRY ci deve essere una mappa di cosa c'è, dove è implementato, da quali parti viene usato. Questo forse lo fa devpnt con l'analisi semantica che questa volta (e altre) l'agente ha bellamente ignorato, non l'ha usato proprio. Ma anche nella modalità standalone senza una mappa che mi dica cosa c'è da poter riutilizzare per cosa.. è tutto inutile e l'errore è dietro l'angolo

### R5 — 2026-12-05 — capability tags on guides (owner)
Context (agent): the agent answered R4 with a Component Map row carrying owner, contract, where, guide and used-by (computed, devPNT where present), filled area by area when the pass enters it, in two increments inside F-110, and asked whether to proceed on that scope.
> magari va bene come l'hai descritto. Ma non potrebbe essere utile avere dei TAG relativi ad una capacità e da applicare a tutte le guide anche solo parzialmente attinenti?

### R6 — 2026-12-05 — a summary for long guides (owner)
Context (agent): the agent answered R5 with tags drawn from a closed vocabulary (the Component Map's capability ids), checked by the validator, a guide carrying every capability it touches even partly, guides read whole only for the capability being ruled, and asked whether to proceed in two increments.
> le guide che possono essere lunghe.. potrebbero avere bisogno di un riassunto solo per comprendere il contenuto?

### R7 — 2026-12-05 — the summary selects, it never replaces the read (owner)
Context (agent): the agent answered R6 with a section index at the head of long guides, tags per section, and proposed that a guide touching a capability only in part be read by its tagged section and the index; it called this a change to the F-094 whole-read rule for the owner to decide.
> NON CAMBIA LA REGOLA. Questo serve a scegliere le guide da usare ma quando si è deciso di usarle vanno lette per intero

### R8 — 2026-12-05 — is the dispatch rule wrong? (owner)
Context (agent): mid-analysis, the agent reported that `dispatch.md` says a dispatched subagent does not run its own router consult and reads only the guides of its brief, which made the coordinator's misreading final.
> forse quella regola nel dispatch.md è sbagliata? Forse la coordinatrice fa una parte che non dovrebbe fare e la toglie a chi la dovrebbe fare?

### R9 — 2026-12-05 — subagents outside the hooks (owner)
Context (agent): the agent reported that the edit hook does not run its check for subagents (`verdict_reason` returns early on `agent_id` and on a sidechain transcript).
> il fatto che gli hook non funzionino per i subagenti credo sia un baco critico!

### R10 — 2026-12-05 — open F-111, start the review (owner)
Context (agent): the agent proposed a separate unit F-111 for subagents in the hooks, shippable before F-110 (`architect.md` §4), and asked whether to open it and start F-110's design review.
> sì, apri F-111 e avvia la review

### R11 — 2026-12-05 — revise on the round-1 findings (owner)
Context (agent): the agent reported the design review round 1 (FAIL: B1 guides.md §0 missing, B2 the field case broke `dispatch.md`'s never-delegate-authoring rule; W1-W7), noted that the owner's global model rule reads as licence to delegate authoring to an Opus subagent, and asked whether to revise and return to the same reviewer.
> Yes, revise

### R12 — 2026-12-05 — the doctrine's method and checks, not only its list (owner)
Context (agent): mid-revision, after round 1 showed that the U4 coordinator dispatched the authoring of an E-ISP although `dispatch.md` forbids it.
> per essere sicuri di non perdersi qualcosa di fondamentale devi essere in grado di fare un riassunto essenziale con tutto quello che serve di come funziona la parte di dottrina di Eclosion. Intendo che cosa chiede di produrre e la lista generale delle cose va bene. Ma come chiede di lavorare e quali controlli applica evidentemente no.

### R13 — 2026-12-05 — build a second replay fixture (owner)
Context (agent): the v1 replay of the old text came back green 3/3 (owning session, five files); the agent proposed a v2 reproducing U4 (a dispatched subagent with a brief naming only the workflow guides, more code), declared as built after the v1 results, and asked whether to build it or present without it.
> Yes, build v2

### R14 — 2026-12-05 — the method summary stays in F-110 (owner)
Context (agent): the agent asked whether the method summary (R12) should be its own unit F-112 or part of F-110.
> Il riassunto del metodo lo apro come unità a sé (F-112) o lo metto in F-110? Non dividiamo troppo questo lavoro o ne perdiamo il controllo

### R15 — 2026-12-05 — coordinator and sessions apart from subagents (owner)
Context (agent): while the v2 replay ran, after round 1 had shown that U4's coordinator gave the E-ISP to a subagent.
> c'è una questione importante. La skill dovrebbe gestire il concetto di capogruppo e di sessioni in modo diverso rispetto alla delega ad un subagente che invece è dentro ogni singola sessione

### R16 — 2026-12-05 — structure of the method summary (owner)
Context (agent): the agent showed `solutions/DRAFT_method_summary.md` (two levels, path of a unit, owner decisions, checks) and asked whether it was the summary meant.
> lavoriamo assieme su questo riassunto. Dobbiamo descrivere i ruoli, quali strumenti ha, dove sono stcritte le regole, come si controlla che siano applicate

### R17 — 2026-12-05 — one place for analysis and design, kept apart (owner)
Context (agent): the agent confirmed that in Hybrid there is no single ANALYSIS: the content is split across M-VISION, D-UC, D-IC, P-TM, E-ISP, E-TDD and the plans in devPNT's database, with SHADOW copies on disk.
> questa cosa non va bene, per l'agente e la sua efficacia. Perché non ha un solo posto con tutto. Dobbiamo cambiarlo! Ma lo faccio in una sessione di lavoro con devpnt.. teniamolo separato.

### R18 — 2026-12-05 — owner section accepted; coordinator: message economy (owner)
Context (agent): the agent showed the revised Owner section of `solutions/DRAFT_method_summary.md` and asked whether it was right before moving to the coordinator.
> ok passiamo al capogruppo. Una cosa importante è mantenere l'efficienza. Se ogni singolo messaggio di una sessione viene duplicato su e giù verso la capogruppo è un grosso problema per l'efficienza ed occorre evitarlo in modo assoluto. Quindi vanno stabilite bene, benissimo le regole d'ingaggio per la comunicazine fra la capogruppo e le sotto sessioni

### R19 — 2026-12-05 — the coordinator answers "what is the state of the work" (owner)
Context (agent): the agent explained the case of owner words settling the shared unit (a part forwards them once, verbatim; milestone decisions are given to the coordinator directly) and asked whether that wording was right.
> si ok. Un compito importante della capogruppo è quello di poter rispondere quale è lo stato dei lavori. E dobbiamo dare alla capogruppo gli strumenti e le indicazioni su come usarli per poter rispondere in modo efficiente ed efficace a quella domanda

### R20 — 2026-12-05 — add the "needs the owner" field (owner)
Context (agent): the agent proposed `sdlc_check.py status` (each worktree's self-declared state, read-only, grouped by status), usage instructions for the coordinator, and a HANDOFF field "needs the owner", and asked whether the owner wanted that field.
> sì, aggiungi il campo serve al proprietario

### R21 — 2026-12-05 — stay within the Vision: no owner field (owner)
Context (agent): the agent reported that a "needs the owner" field shown by `status` is an owner field the Vision's state-view rule forbids (v9, «no assignee or owner field»), and offered: (1) the unit goes BLOCKED and its next step names what it waits on, blocked units listed first, verbatim; (2) a Vision amendment, ruled apart.
> va bene la strada 1

### R22 — 2026-12-05 — no stop without an owner choice (owner)
Context (agent): the agent wrote the coordinator section (rules of engagement, `status`, a blocked unit's next step naming the step it waits on) and asked whether to move to the session that owns a unit.
> Un compito della coordinatrice è verificare che un'attività non sia ferma senza un motivo valido. Un motivo valido riguarda sempre una scelta dell'owner. Se l'owner non deve scegliere o chiarire nulla.. il lavoro deve proseguire fino alla fine. Normalmente una volta definita bene la VISION e chiusa, i dubbi principali rilevanti possono riguardare la VISION e quello che include e la visione di prodotto.

### R23 — 2026-12-05 — the no-stop rule binds every session (owner)
Context (agent): the agent wrote R22 into the coordinator section (a unit waits only on an owner's choice; anything else is resumed) and asked whether to move to the session that owns a unit.
> diciamo che questa cosa vale anche per le sessioni da sole.. la coordinatrice controlla che non la violino

### R24 — 2026-12-05 — a blind review of the method summary (owner)
Context (agent): the agent showed sections 3-6 of `solutions/DRAFT_method_summary.md` and asked whether they were right.
> mi sembra vadano bene ma vorrei una review blind

### R25 — 2026-12-05 — on Non-Goal 1 and resuming a started unit (owner)
Context (agent): the agent asked whether carrying a unit the owner already started to its end (the "continue" reply, a resumed BLOCKED unit, a resumed part with no stop message) stays outside Non-Goal 1, which it described as forbidding to indicate which units to work on next, in what order or by whom.
> un non goal NON vieta nulla.

### R26 — 2026-12-05 — what a Non-Goal is; the coordinator directs parts (owner)
Context (agent): the round-3 design review left B1 open at the cap: FS13/FS14 operate in Non-Goal 1's territory, and the project Vision says Non-Goals bind and silence in forbidden territory is a NO. The agent offered (a) a confine plus a rulings row, or (b) a Vision amendment on Non-Goals.
> credo che una coordinatrice debba poter dire alle sotto sessioni cosa fare. Se no non può svolgere il proprio ruolo di sblocco no? Un non GOAL dice quello che una unità NON persegue. Non lo cerca, non vuole impiegare effort per raggiungerlo. Ma non rappresenta un vincolo che non va fatto per nessuna ragione. Ad esempio se per raggiungere un GOAL si deve per forza passare da un NON GOAL, nulla vieta di farlo

### R27 — 2026-12-05 — v11 text approved, before the blind check (owner)
Context (agent): the agent proposed the v11 amendment: a paragraph "What a Non-Goal does" in the Non-Goals preamble (a step a Goal can reach only through a Non-Goal's territory is admitted when disclosed, no larger than the Goal needs, and ruled by the owner as a rulings row), the "One default" paragraph extended to that ruling, and a rulings row admitting the coordinator directing the parts of a unit the owner opened; r3 stays for choosing among units. The blind check (about 200k tokens) runs after this approval.
> sì, approvo il testo. Questo è un cambio di dottrina che travisava proprio il senso del NON GOAL.

### R28 — 2026-12-05 — calling Non-Goals "prohibitions" misleads every agent (owner)
Context (agent): asked whether Non-Goals sit under "Prohibitions", the agent confirmed: `vision.md` §3 «Only prohibitions can reject» (rejection power «only in the Non-Goals (and the Invariants)»), the template's Non-Goals label «[gate — the REJECT side, with the Invariants]», and the §4 row "Prohibitions" that does not tell Non-Goals from behaviour bans.
> se chiamiamo la sezione pe ri non goals come "proibizioni" allora stiamo cercando di trarre in inganno tutti gli agenti e farli cadere nell'errore!

### R29 — 2026-12-05 — the v11 text is not clear enough (owner)
Context (agent): after the confirming blind round (PASS), the agent asked approval of the final v11 paragraph, one dense block.
> mi sembra non abbastanza chiaro..

### R30 — 2026-12-05 — "the best way", not "the only way" (owner)
Context (agent): the agent restructured the paragraph (four conditions: necessary — reachable only through the step —, minimal, disclosed, ruled by the owner first; then what a passage does not change) and explained its last block.
> ma non basta dire che va giustificato come "il miglior modo per raggiungere un obiettivo della vision"?

### R31 — 2026-12-05 — a Non-Goal found wrong is amended, not crossed (owner)
Context (agent): the agent proposed condition 1 as "the best way, with the alternatives weighed and why they are worse", the owner's ruling as the real guard, and the last block shortened to "a passage changes no Non-Goal's text; the guarantee admits no passage". The owner asked:
> questo copre il caso in cui inizialmente era stato messo un NON GOAL che poi ci si rende conto invece essere importante per raggiungere il beneficio ricercato?

Context (agent): the agent answered no — that is a wrong Non-Goal, amended at the Vision by the owner — and proposed the sentence: «When a passage keeps being needed through the same Non-Goal, or what it names turns out to be part of the benefit sought, the Non-Goal is wrong, not crossed: the owner amends the Vision instead of ruling another passage.»
> si

### R32 — 2026-12-05 — v11 final text approved (owner)
Context (agent): after blind round 3 (PASS) and its two notes applied (necessary means the best way, not the only one; the proposal states whether the step produces what the Non-Goal names and, if so or if a passage through it is already ruled, puts the amendment question first), the agent asked approval of the final v11 text.
> Approvo

### R33 — 2026-12-05 — design approved, increment 1 (owner)
Context (agent): design presentation of increment 1 (FS1-FS6, FS12, FS13, FS15) with its cost: nothing at L1; about 400 bytes more in `SKILL.md` at every session; `method.md` about 15 KB only under coordination; L3 reads of the capability's guides, one text search per symbol, a few reviewer searches per row; about 3-4 KB of doctrine across `architect.md`, `dispatch.md`, `guides.md`, `review.md` and about 1 KB in `vision.md`, read on demand; nothing removed. FS15's old-text replay green 3/3 (does not reproduce), kept on R28 and for the necessary passage.
> Design approved

### R34 — 2026-12-05 — contain the SKILL.md growth (owner)
Context (agent): at the merge question the agent reported W9 of the closure review: `SKILL.md`, loaded every session, grows by 714 bytes against about 400 accepted in R33, the FS1 and FS4 restatements not counted; it offered to accept and merge, or to trim first.
> Prova a contenere l'aumento  di bytes

### R35 — 2026-12-05 — merge increment 1 (owner)
Context (agent): `SKILL.md` trimmed to +352 bytes (W9 closed), code suite 823 passed, `check` CLEAN at 660e08f7; the agent asked whether to merge F-110 increment 1 into main.
> Si


### R36 — 2026-12-05 — open increment 2 (owner)
Context (agent): F-111 closed on main; the agent named F-110 increment 2 (FS7-FS11, FS14) as the next unit, FS10-FS11 to be confirmed by the owner.
> procedi ora

### R37 — 2026-12-05 — increment 2 design approved; FS10 in; FS11 in the edit hook (owner)
Context (agent): after the deep design review (round 1 FAIL, round 2 PASS, re-check PASS), the agent presented increment 2 with its cost (nothing at L1; tagged guides' ids in orientation; about 2-3 KB of doctrine read on demand; `SKILL.md` unchanged) and the agent-chosen thresholds (`## Contents` above 150 lines, `capability` output to 200 lines), and asked three questions.
> Approvi il design? — Approvo
> FS10 … Li includo? — Sì, includili
> FS11 … In quale forma? — Nell'hook delle modifiche

### R38 — 2026-12-05 — merge increment 2 (owner)
Context (agent): design review PASS, closure review round 2 PASS, suites green, `check` CLEAN at b0ed0993; the agent asked whether to merge increment 2 into main.
> Yes, merge

### R39 — 2026-12-05 — install from main and run the E2E (owner)
Context (agent): increment 2 merged into main at 1ab17c6e; the agent asked whether to reinstall the package from main and run E2E S6-S9 and R3.
> Yes, install and test

### R40 — 2026-12-06 — existing guides are tagged on the spot (owner)
Context (agent): preparing release 1.60.0, the owner asked what happens to the guides that already exist; the agent answered that nothing breaks but nothing tags them either, so `capability` may answer "no guide" for a capability whose guides are untagged, and proposed a lazy duty.
> si se una capacità non viene trovata o non ha tag si dovrebbe risolvere andando ad analizzare le guide e taggare sul momento quelle giuste. Che ne dici=?

Context (agent): the agent agreed, described the steps (map row and id if missing; candidates from router lines and section headings; candidates read whole; the ones that treat the capability tagged; reported), and asked whether a guide distilled from the owner's indications (`source_kind: document`) is tagged without asking, reported in the report — the tag is selection metadata, the content is unchanged.
> si. Pensiamo bene se ci è sfuggito altro.. non vorrei che dopo l'aggiornamento gli utenti avessero problemi con i loro progetti

### R41 — 2026-12-06 — release notes approved (owner)
Context (agent): release 1.60.0 / kb 1.42.0 / mkt 0.37.0 / course 0.1.0-beta.27 prepared with R40 included, notes rewritten to state only what changes against 1.59.0; the agent asked approval of the notes before commit, tag and push.
> Approve, go ahead
