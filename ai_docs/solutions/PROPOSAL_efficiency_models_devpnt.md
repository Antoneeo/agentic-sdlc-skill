---
description: Necessità e idee già emerse (2026-11-26) per rendere molto più efficiente l'uso della skill family - modelli per fase senza Fable, meno costo di review, devPNT ridotto alla sola ricerca semantica. Non è ancora un'unità: nessuna Vision, analisi o decisione.
status: DRAFT
---
# Proposta: efficienza — modelli, review, devPNT

**Stato:** idee raccolte, nessuna decisione presa. Quando diventerà un lavoro sarà un'unità L3 su due repository: la skill e devPNT.

## La necessità

Le parole del proprietario (2026-11-26): «dobbiamo efficientare di più moilto di più!»

Oggi il costo nasce da tre fonti, misurate in questo repository:

| Fonte | Misura |
|---|---|
| Review | 170–245 mila token per giro (`REVIEW_LOG.md`, novembre 2026). F-108: circa 870 mila token di review per circa 1 KB di doctrine. |
| Contesto fisso devPNT | `~/.claude/CLAUDE.md`: 87,7 KB, circa 22 mila token, caricati in ogni sessione di ogni progetto, anche dove devPNT è spento. |
| Modello più costoso | Fable fa la review profonda di analisi e threat model e riprende il lavoro bocciato più di una volta (regola globale «Model choice per task», 2026-11-15). |

## Idee già emerse

### 1. Modelli per fase (proposta del proprietario)
Parole del proprietario: «Eliminiamo l'uso di Fable del tutto, usiamo Opus per analisi ma usiamo Haiku per recuperare le informazioni e fare ricerche e riassunti se servono. Poi per l'impolementazione usiamo Sonnet ma solo per la fase finale.»

- **Fable eliminato.** La review profonda passa a Opus in un contesto nuovo: resta indipendente perché non è l'autore. Fable ha trovato blocchi reali (F-108: 3 BLOCK su 18 rilievi reali), quindi per qualche unità va confrontato nel `REVIEW_LOG` quanti rilievi reali trova Opus.
- **Haiku per recuperare e cercare.** Dove sta una cosa, chi la usa, log, risultati dei test. Un suo riassunto di doctrine o di una guida, su cui poi si decide il design, perde i dettagli che contano. Opus legge da sé le fonti su cui ragiona: in una sessione, due bozze delegate erano plausibili ma sbagliate.
- **Sonnet solo nell'implementazione finale.** Funziona quando l'analisi dice cosa cambiare file per file. Non funziona se deve leggere guide lunghe: la regola del 2026-11-16 dice che le legge solo in parte. La prova di lettura di F-100 rende visibile la lettura parziale, ma non la evita.

### 2. Meno costo di review
La leva più grande è il numero di giri e la quantità di materiale riletto, non il modello. Ad esempio: una sola review alla chiusura per le modifiche solo di doctrine, invece di design più chiusura. Il riuso dello stesso revisore (F-105) ha già dimezzato il costo dei giri dal secondo in poi.

### 3. devPNT ridotto alla ricerca semantica (proposta del proprietario)
Parole del proprietario: «Io ridurrei devpnt all'uso della ricerca semantica. Che andrebbe usata e ogni volta che la si usa a posteriori ci si accorge che sarebbe stata utile.. eliminerei solo il deposito della documentazione nel db e le relative proposte.»

- **Cosa resta:** gli strumenti di ricerca: `find_symbol_usages`, `get_call_sites`, `get_symbol_definitions`, `search_summaries`, `analyze_semantic_impact`, le letture mirate.
- **Cosa si elimina:** documenti governati nel DB, proposte e loro risoluzione, piani Master/Action, Knowledge Layer, i gate legati agli artefatti S2A2. Il processo resta quello della skill in modalità Standalone, con i documenti in `ai_docs/`.
- **Perché la ricerca si rimpiange solo dopo:** in Standalone la skill non nomina mai gli strumenti semantici. Il passo che elenca chi usa un simbolo (Impact e blast radius in `architect.md` e `templates.md`) lascia scegliere l'agente, che va su grep. La regola d'uso sta solo nel `CLAUDE.md` di devPNT, dentro 87 KB di governance.
- **Correzione nella skill:** nel passo di enumerazione dei consumatori, usare prima lo strumento semantico quando c'è, poi una ricerca testuale come controllo, dichiarando la differenza. L'indice copre solo i file che ha indicizzato: misura del 2026-09-05, 6 consumatori trovati contro 14 con grep, gli 8 mancanti tutti in un file di test non indicizzato.
- **Correzione in devPNT:** il blocco globale scende a pochi KB, solo strumenti di ricerca e quando usarli. Il blocco è generato dai sorgenti di devPNT: va modificato lì e ridistribuito, mai a mano nel `CLAUDE.md`.

## Da verificare prima di iniziare
- Gli strumenti di ricerca funzionano senza la chiamata obbligatoria `devpnt_mcp_get_bootstrap`?
- Quali progetti tengono M-VISION, piani o documenti solo nel DB di devPNT (chatPNT di sicuro)? Vanno esportati in `ai_docs/` prima di spegnere il deposito.
- Dove va scritta la nuova regola sui modelli: la regola globale «Model choice per task», `dispatch.md`/`review.md` della skill e `team.md` del progetto.
- La sezione Hybrid della skill (`hybrid.md`) si riduce, e va deciso a cosa.

## Ordine suggerito
1. devPNT fuori dal contesto globale, tranne la ricerca.
2. La regola della ricerca semantica nel passo di enumerazione della skill.
3. Fable sostituito da Opus.
4. Meno giri di review.

## Aggiunta 2026-12-05 — un solo posto per analisi e design

In modalità devPNT il lavoro di un'unità è diviso tra M-VISION, D-UC, D-IC, P-TM, E-ISP, E-TDD e i piani nel database, con copie SHADOW su disco: l'agente non ha un solo posto con tutto, come invece l'ANALYSIS in Standalone. Parole del proprietario (F-110, `REQUEST_capability_wide_view.md` R17): «questa cosa non va bene, per l'agente e la sua efficacia. Perché non ha un solo posto con tutto. Dobbiamo cambiarlo! Ma lo faccio in una sessione di lavoro con devpnt.. teniamolo separato.» Si lega al punto 3 (devPNT ridotto alla ricerca semantica): senza deposito dei documenti nel DB, l'ANALYSIS unica vale in entrambe le modalità.
