---
description: Request record for F-101 - one workarea folder holding several ai_docs projects plus a KB documents folder, from which the agent works as the owner's daily collaborator across projects.
status: CURRENT
analysis: ANALYSIS_workarea_collaborator.md
---
# Request record: workarea collaborator (F-101)

### R1 — 2026-10-21 — opening question

> se io ho tanti progetti ma volessi gestirli tutti assieme ma anche in modo indipendente
> allora potrebbe essere utile avere un ai_docs per ciascun progetto ed uno ai_docs globale?

### R2 — 2026-10-21 — go-ahead for an evaluation

> si valutiamolo

### R3 — 2026-11-20 — redo the evaluation on the current skill

> bisogna rifare l'analisi sulla versione corrente della skill

### R4 — 2026-11-20 — the use case to understand and handle

> ti spiego il caso d'uso da comprendere e gestire.
> Un utente ha una sua workarea (un folder) dentro cui mette progetti già gestiti con
> ai_docs, una cartella che contiene documenti e cartelle con documenti per la kb, e da li
> di fatto da vita ad un collaboratore che lavora con lui su tanti progetti ogni giorno

### R5 — 2026-11-20 — elicitation answers (four questions, owner's choices verbatim)

Sessions:

> Dalla workarea per la visione d'insieme, dentro il progetto per lavorarci. Pro: il lavoro
> su un progetto resta identico a oggi. Contro: due modi di partire da spiegare.
> In un lavoro di team, ciascuna persona ha una sua "workarea" che rappresenta il proprio
> agente personale e ci mette dentro dei progetti (repo) a cui possono lavorare anche altre
> persone. Di tanto in tanto le persone possono esportare moduli da dare ai colleghi o
> importarli

Workarea docs root: "Sì, nella workarea".
KB documents folder: "Ingerita nel corpus".
Vision v9 order (Non-Goal 1), grouping by project then status: "Sì, è ammesso" — owner
ruling on the reading: grouping by project is a lookup order, not a priority between projects.

### R6 — 2026-11-20 — what a module carries; several people on one project

> dovrebbe trasportare anche tutte le guide attinenti non solo kb.
> Inoltre visto che un progetto è un repo e che la dottrina dice di usare un branch per
> lavorarci, ci possono tranquillamente lavorare più persone assieme come si fa normalmente
> con il sorgente no?

### R7 — 2026-11-20 — unit ids: person prefix chosen

The owner asked:

> ma gli ID non possono essere delle stringhe o numeri casuali per eliminare le collisioni?
> Oppure peggiora la comprensione? E' facile in fase di merge cambiare i numeri per
> risolvere le collisioni=?

After the agent's answer (random ids hurt recognition; renumbering is cheap only before
push; recommended a per-person prefix such as `F-AP-101`), the owner ruled:

> si procedi con il prefisso per persona

### R8 — 2026-11-20 — backward compatibility

> attento alla retrocompatibilità con i progetti/kb fatti finora

### R9 — 2026-11-20 — the use is already in the field, ungoverned

> considera che le persone la stanno già usando come ti ho descritto.. ma probabilmente la
> skill non gestisce ancora bene questo tipo di uso e va governato

### R10 — 2026-11-20 — no field sample

Asked whether a real workarea could be read (read-only), the owner answered:

> No, procedi

### R11 — 2026-11-20 — owner rulings after design review round 1 (choices verbatim)

Import defect found by the reviewer (any bundle file written into ai_docs): "Unit separata,
subito (Recommended)".
Declaration note for undeclared parents with child docs roots: "Solo in check, silenziabile
(Recommended)" — never at session start; `workarea: false` silences it.
Prefix against Vision v9 Non-Goal 1: "Per persona, come spazio di nomi" — it names where the
number was minted, never who must work on it; never filtered or grouped on.
Guides in modules:

> occorre capire se e quali sarebbero guide personali.
> Normalmente le guide spiegano come agire su un progetto per fare una cosa specifica e non
> sono quindi personali. Credo che una guida personale sia un eccezione e non mi viene in
> mente nemmeno un esempio. E sarebbe un peccato esportare la conoscenza documentale senza
> le guide. Quindi vorrei che venissero sempre esportate tutte le guide che non sono
> personali

Scope so far: understand and handle this use case (R4), shaped by R5–R11. Opened as L3 at R4.

### R12 — 2026-11-20 — code guides travel set aside (design review round 2, BLOCK 1)

Asked whether a module also carries guides that describe this project's code, the owner chose:

> Yes, set aside (Recommended)

The option read: "They travel like all the others and arrive set aside, in force for nothing.
Each carries a note saying the code it describes is not in the receiver's project. Pro: it
respects 'always all the non-personal guides', and the experience isn't lost. Con: if the
receiver puts one in force, `check` will report it as stale (its source is missing) until they
adapt it."

### R13 — 2026-11-20 — the person writes nothing and moves nothing (reply to the approval request)

Shown the round-3 design (declaration by writing `workarea: true` in the README; set-aside
guides promoted by the person moving them), the owner answered:

> l'utente NON deve scrivere nulla in nessun readme e NON deve sposta nessun file. Chi
> dovrebbe dire all'utente che deve fare queste cose per ottenere un certo risultato? Non
> funziona!
> Al massimo l'agente deve chiedere all'utente se una è una workarea spiegando bene di cosa
> si tratta etc.. e poi deve fare lui quello che serve

Not a design approval. Every act the design gives the person becomes: the agent asks, the
person answers, the agent acts.

### R14 — 2026-11-20 — when the agent asks whether a folder is a workarea

Asked when the agent should ask (at session start, or only when `check` emits the note), the
owner answered:

> la risposta va annotata sempre e si deve scrivere che è o non è una workarea. Si chiede
> solo se non c'è scritto nulla

Reading: the answer is always recorded, yes or no; the question comes whenever nothing is
recorded, so at the first session that meets the folder (supersedes R11's "never at session
start": what R11 kept out was a recurring note, and a recorded answer ends it).

### R15 — 2026-11-20 — where a "no" is kept (reply to the round-5 approval request)

> non mi piace. Se annota la risposta "in un file tuo personale", in una nuova sessione come
> fa a sapere dove è e di dover leggerlo per sapere la risposta?

Not a design approval.

### R16 — 2026-11-20 — the "no" is kept in the folder itself

Offered (1) the person's own file under `~/.agentic-sdlc/` or (2) a one-line hidden file in
the folder itself, the owner answered:

> nella cartella stessa, opzione 2

### R17 — 2026-11-20 — owner's doubts on the terms (reply to the approval request)

> ho dubbi. Cosa è una workarea secondo te? E cosa è una unit?

Not a design approval.

### R18 — 2026-11-20 — what a workarea really is: the boundary of an agent's memory

> si ma forse la parola workarea non rende bene l'idea.
> Di fatto stiamo segnando il confine per la memoria di un agente. Quello a cui un agente ha
> accesso ma in questo caso l'obiettivo è di dare all'utente una sorta di persona AI che
> possa lavorare a più progetti, imparare da documenti e dall'esperienza, "vivere" ogni
> giorno, esportare moduli da condividere con altri agenti. Ti torna?

### R19 — 2026-11-20 — experience, knowledge and method already exist

> per quello che pensavo io, le GUIDE sono l'esperienza di come si fanno le cose dopo aver
> imparato a farle, dopo aver sbagliato. E questo già lo fa. Il grafo è la conoscenza. E la
> skill insegna il metodo per lavorare bene

Reading: no new capability and no Vision amendment; the agent's own folder holds its guides
(experience) and graph (knowledge), and the skill supplies the method. What R18 changes is
the framing and possibly the name.

### R20 — 2026-11-20 — the term can still change

Offered "agent home" (recommended) or "workarea", the owner answered:

> workarea non è mai stato rilasciato. Quindi possiamo ancora cambiarlo

Reading: the only con of "agent home" (people already using the word) does not hold, so the
recommendation stands: the term becomes **agent home**. File names of this unit are kept.

### R21 — 2026-11-20 — design approved

Asked whether to approve the F-101 design with its open choices ("decide later" on a
set-aside guide re-asks each session; this repository recorded as not an agent home), the
owner answered:

> approvo
