---
description: Per chi sviluppa le skill agentic-sdlc e la dottrina devPNT — perché il processo L3 consuma molti token anche su feature semplici, misurato sul caso M168 (2026-11-20/21), e che cosa cambiare.
status: CURRENT
---

# Perché il processo consuma tanti token: il caso M168

## Il caso

Richiesta: «le Monadi non scaricano più PDF e immagini dal web». La causa si è chiusa in poche ore (lo strumento non l'ha mai fatto) e la correzione dello User-Agent era un L2. La capacità nuova ha attraversato invece la catena L3 completa:

| Passo | Giri | Esito |
|---|---|---|
| Vision (intervista, controllo cieco, emendamento v1.1, v1.2) | 3 + 2 | 3 versioni |
| Blocco D-UC + D-IC + P-TM | 3 revisioni profonde | bozze 0.1 → 0.6 |
| E-ISP | 3 revisioni profonde | 65 file nella mappa |
| Action Plan | 8 nodi, poi ridotti a 3 | — |
| E-TDD | 1 revisione light | 25.000 caratteri |
| Decisioni chieste al proprietario | 30 voci nel registro | — |

Codice scritto alla fine della progettazione: zero righe. Il proprietario è intervenuto: «è una feature relativamente semplice. Non complichiamoci la vita e non consumiamo tutti i token inutilmente» (R28). Il percorso corto applicato dopo (niente tavola, E-TDD compatto, un solo giro light, due pezzi di codice) ha chiuso l'E-TDD in un giro.

Ordine di grandezza dei subagenti: autore del blocco circa 365.000 token cumulativi; revisore profondo del blocco circa 365.000; autore dell'E-ISP circa 446.000; revisore dell'E-ISP circa 400.000. Anche un subagente Haiku incaricato solo di copiare un file in una proposta devPNT ha speso 140.000–188.000 token.

## Le cause, in ordine di peso

1. **Il triage ha un solo L3.** Basta toccare più di tre file o una superficie visibile perché scatti la catena intera, qualunque sia la difficoltà vera. Una feature semplice che tocca molti file paga quanto un cambio architetturale. Nessun punto del processo chiede «quanto deve costare questa unità?».

2. **Le revisioni allargano la portata invece di stringerla.** Un revisore avversariale trova difetti veri ma periferici: la cancellazione degli oggetti dello storage all'eliminazione della chat, l'apertura nel browser di ogni tipo di file, il canale della vista per tutti gli strumenti. Ognuno diventa una domanda al proprietario e poi un pezzo di perimetro. Nessuna regola dice: «una finding fuori dal cuore della feature diventa per default un residuo dichiarato o un difetto nel registro, salvo decisione contraria». Il revisore stesso dichiarava di sapere che il gate «può restringere la portata», ma la dottrina non lo prescrive.

3. **I doveri di completezza crescono con la portata.** Elenco di tutti i consumatori con due strumenti e il delta, popolazioni a riposo, conformance statement riga per riga, ogni minaccia tracciata: servono, ma il costo è proporzionale ai file in mappa. Allargare la portata (causa 2) moltiplica il costo di ogni giro successivo.

4. **Fra i giri non c'è un freno.** Il tetto è di 3 giri per documento, ma non c'è una regola che dopo un FAIL cerchi la variante più piccola. Ogni correzione aggiunge testo, quindi la versione successiva ha più superficie da far fallire. Il secondo FAIL dell'E-ISP è nato proprio da una correzione del primo.

5. **Ogni subagente riparte da zero e porta con sé la dottrina intera.** Il prompt di sistema con CLAUDE.md (la dottrina devPNT) e la sessione di orientamento pesano decine di migliaia di token per agente, anche per un compito meccanico. Un revisore «fresco» rilegge vision, D-UC, D-IC, P-TM, guide e sorgente a ogni documento. Riprendere lo stesso agente per il giro successivo, invece di avviarne uno nuovo, ha dimezzato il costo dei giri 2 e 3.

6. **Gli strumenti devPNT fanno passare il documento due volte nel contesto.** `devpnt_direct_propose_doc_set` vuole il testo intero come argomento e lo rimanda indietro intero nella risposta. Un documento da 30.000 caratteri costa circa 20.000 token per proposta, solo per il trasporto. Il bootstrap restituisce circa 234.000 caratteri e supera il limite del risultato.

7. **I documenti strategici si ripetono.** Vision, D-UC, D-IC e P-TM riscrivono gli stessi fatti (chi paga, limiti, durata del file). Una decisione nuova (R18, R19) obbliga a riallineare quattro documenti e a rifare la revisione di tutti.

8. **Molte domande piccole al proprietario.** Trenta voci di registro: molte erano scelte con una sola risposta ragionevole. Ogni domanda ferma il lavoro e apre un giro di riallineamento.

## Che cosa cambiare

- **Triage con un livello di costo dichiarato.** All'apertura di un L3 l'agente dichiara «L3 compatto» o «L3 completo» con il motivo, e il proprietario può correggerlo con una parola. L3 compatto: vision breve, D-UC/D-IC/P-TM in un solo documento, E-TDD che rimanda all'E-ISP, un giro di revisione per documento, nessuna tavola se non nasce grafica nuova.
- **Regola di portata per i revisori.** Una finding BLOCK è solo ciò che farebbe sbagliare chi implementa questa feature. Un difetto preesistente scoperto per strada va al registro dei difetti come residuo, non nel perimetro, salvo che il proprietario lo chieda.
- **Freno dopo il primo FAIL.** Al secondo giro l'autore deve prima chiedersi se esiste una variante più piccola che chiude le finding togliendo invece di aggiungendo.
- **Budget visibile.** Una riga nel registro delle revisioni con i token del giro. L'agente segnala al proprietario quando un'unità supera un'ordine di grandezza fissato (per esempio 1 milione di token prima del codice).
- **Proposte devPNT da file.** `propose_doc_set` dovrebbe accettare un percorso di file e restituire solo id e hash, senza rimandare il testo. Lo stesso per `get_pending_proposal`.
- **Subagenti meccanici senza dottrina.** I compiti di sola copia o confronto non dovrebbero caricare CLAUDE.md completo; e il revisore va ripreso fra i giri invece di essere riavviato.
- **Una sola fonte per i fatti trasversali.** Chi paga, limiti e durata stanno in un punto (vision o principi) e gli altri documenti lo citano senza riscriverlo, così una decisione nuova tocca un solo documento.
- **Domande solo se la risposta non è ovvia.** Già nella dottrina (`elicitation.md`), ma va applicata anche alle domande nate dalle revisioni.

## Fonti

- Registro delle parole del proprietario: `ai_docs/audit/requests/REQUEST_monade_web_file_download.md` (R1–R30).
- Registro delle revisioni: `ai_docs/audit/reviews/REVIEW_LOG.md`, righe M168 del 2026-11-20/21.
- Diario: `ai_docs/solutions/ANALYSIS_monade_web_file_download.md`.
