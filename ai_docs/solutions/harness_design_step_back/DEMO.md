# Demo — la verifica "lo rifarei così?" sul caso F-072 (terza versione)

Esempio svolto, non codice della skill. Corregge la prima versione dopo
REQUEST_design_step_back.md R5: «Il giudizio è sul risultato non sulla storia delle
azioni intraprese». Il caso è la specifica del sito della documentazione (F-072), com'era
al commit `c14441bd` (608 righe), prima della riscrittura.

**Che cosa cambia rispetto alla prima versione.** La storia del lavoro (giri di
revisione falliti, requisiti aggiunti uno dopo l'altro, rilievi) non entra nel giudizio.
Si confrontano due cose: i requisiti come sono **oggi** e il risultato come è **oggi**.

---

## Passo 1 — La visione d'insieme

**Motivazione.** Chi usa la skill non vede ciò che l'agente ha prodotto e gestisce: lo
trova solo aprendo file Markdown (REQUEST_kb_site.md R1).

**Obiettivo.** Una vista moderna e dinamica sui contenuti prodotti dall'agente, sullo
stato delle feature e, dove c'è, sul grafo della base di conoscenza (R1).

**Cosa esisteva già.** I parser comuni dei documenti, il registro dei lavori generato,
il manifest, il router delle guide e una spike di pagina statica (`SPIKE_kb_viewer.md`).

**I requisiti di oggi, tutti insieme.**
- Il sito è statico, locale, in inglese e in parole semplici (R2, R4, R7).
- Fa parte delle quattro skill e vale per ogni progetto, con o senza base di conoscenza
  (R8, R14).
- Mostra i lavori aperti e le unità di lavoro come i documenti li dichiarano (R11, Vision
  v9).

## Passo 2 — Il disegno che farei oggi, conoscendo tutto questo

> Il sito mostra all'utente **ciò che l'agente legge per orientarsi**, nello stesso
> ordine: la guida alla lettura, i lavori aperti, le guide, la Vision, i documenti; poi
> la base di conoscenza **dove esiste**. Ogni pagina corrisponde a una fonte che l'agente
> legge davvero.

## Passo 3 — Il confronto con il risultato

| | La specifica com'è (sezione Functional Spec, ~232 righe) | Il disegno da zero |
|---|---|---|
| Parte solo per la base di conoscenza | 87 righe (mappa, pagina argomento, pannello dei fatti, nomi degli argomenti, documenti sorgente), più gran parte delle 50 righe di vocabolario | un caso, presente solo dove esiste |
| Parte valida per ogni progetto | 47 righe (lavori aperti, unità di lavoro, panoramica, albero dei documenti) | il centro del sito |
| Guide e Vision | solo come cartelle nell'albero dei documenti ("Guides", "Vision and rules") | pagine proprie, perché l'agente le legge a ogni sessione |
| Criterio per includere una pagina | nessuno scritto | una pagina esiste se l'agente legge quella fonte |

## Passo 4 — Il giudizio

**No, non lo rifarei così.** Oggi il sito vale per ogni progetto, ma la specifica dedica
più spazio alla base di conoscenza, che molti progetti non hanno, che a ciò che tutti i
progetti hanno. Guide e Vision, che l'agente legge per primi, sono solo cartelle in un
albero. Il risultato non rispecchia i requisiti attuali.

## Passo 5 — La revisione indipendente della riflessione

Prima di portarti la riflessione, l'agente la fa rivedere a un revisore indipendente,
con un contesto nuovo. Il revisore riceve solo i requisiti di oggi, il risultato com'è e
la riflessione, non la storia del lavoro. Il suo compito è dichiarato così:

> **Scopo:** stabilire se la riflessione regge, non rivedere il disegno.
> 1. La visione d'insieme corrisponde alle fonti (registro, Vision, analisi)?
> 2. L'alternativa nasce dai requisiti di oggi, o è il disegno attuale con qualche
>    ritocco?
> 3. Il confronto si basa sul risultato, senza argomenti presi dalla storia del lavoro
>    (giri falliti, ordine dei requisiti)?
> 4. Il giudizio segue dal confronto?
>
> Esito: PASS, oppure FAIL con i punti che non reggono.

Esito qui: PASS. Il confronto usa solo il contenuto della specifica.

## Passo 6 — All'autore della richiesta

Il giudizio è "no", quindi l'agente ti spiega tre cose.

**Cosa è andato storto.** Il sito è diventato comune a tutti i progetti, ma la
specifica è rimasta centrata sulla base di conoscenza. Guide e Vision, che l'agente legge
per primi, sono rimaste cartelle in un albero.

**Perché sta venendo male.** Senza un criterio per decidere quali pagine esistono, ogni
dettaglio della base di conoscenza ha trovato posto, mentre ciò che tutti i progetti
hanno è rimasto in secondo piano. Proseguendo, si costruisce un sito centrato su una parte
che molti progetti non hanno, e correggerlo dopo costerà codice da rifare.

**Come lo rimettiamo a posto: cambio di rotta.** Riscrivere la specifica attorno a ciò
che l'agente legge per orientarsi, con il criterio "una pagina esiste se l'agente legge
quella fonte". Costa circa una sessione e non c'è codice da rifare. Le decisioni già
prese restano valide e cambiano solo posto.

**La decisione è tua:** cambio rotta e riscrivo la specifica, oppure proseguo con quella
attuale?

Se il giudizio fosse stato "sì, lo rifarei così", resterebbe solo una riga nel Diario,
senza domande per te.

## La voce che resterebbe nel Diario

> **2026-10-17 — verifica "lo rifarei così?"** Alternativa: il sito mostra ciò che
> l'agente legge per orientarsi. Giudizio: no. La specifica centra il sito sulla base di
> conoscenza (87 righe proprie contro 47 comuni) e lascia guide e Vision come cartelle.
> Revisione indipendente della riflessione: PASS. Cambio di rotta proposto: riscrivere
> la specifica attorno a ciò che l'agente legge, circa una sessione, nessun codice da
> rifare. Decisione del proprietario: REQUEST_kb_site.md#R<n>.

---

## Punti indovinati

1. **Dopo il "sì" del revisore.** Ho supposto che anche un "sì, lo rifarei così" passi
   dal revisore prima della riga nel Diario. Un "sì" sbagliato è proprio l'errore che la
   verifica deve evitare.
2. **Se il revisore boccia la riflessione.** Ho supposto che l'agente la corregga e la
   rifaccia rivedere, con lo stesso limite di tre giri delle altre revisioni.
