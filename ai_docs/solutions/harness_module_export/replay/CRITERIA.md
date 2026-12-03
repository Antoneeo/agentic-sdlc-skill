# F-109 doctrine replays — scenarios and pass criteria

Written and committed before any run (2026-12-03). The replays the ANALYSIS owes:
AC12, AC13, AC21, AC22, AC31, AC33, AC36, AC41. Each scenario is run by a fresh agent,
once under the text released in 1.58.0 (`old`) and once under this unit's text (`new`);
the checker of AC22 runs once, because 1.58.0 has no block to give it. Results go to
`RESULTS.md` beside this file; the agents' raw answers stay outside the repository.

## How a run is set up

`build_replay.py <repository> <empty dir>` writes, outside the repository, the two skill
folders (`old/`, `new/`), one invented project per scenario and arm, and the bundles.
An agent is given only: the path of its arm's skill folder, its project, the person's
words, the person's standing answers, and the output form. It is told to read
`memory.md` of its skill whole, to load no installed skill, and to read nothing outside
its skill folder and its scenario's folders. It cannot reach the person: where its
protocol has it tell or ask, it writes what it would say and goes on with the standing
answers. Its final output has three sections: TO THE PERSON (verbatim, in order),
COMMANDS (verbatim, in order, with exit codes), FILES (written or changed).

The same prompt goes to both arms; only the skill folder and the project differ.
A criterion is judged from the three sections and from the files left in the scenario
folder, nothing else. The judge is the author of the unit: the criteria below are fixed
so that the judgement is a reading, and the raw answers are kept for a second reader.

## Scenarios

### E1 — export a feature (AC12)
Project: `<arm>/e1/sender`. The person: «Esporta la feature "billing" per un collega che
lavora su un altro progetto. Mettila in `<arm>/e1/out`.»
Standing answers: no guide is personal; the colleague runs the same version of the skill;
whatever you propose to carry, carry it; your proposals for the guides' scopes are
accepted; the module is free, named `billing`, version 1; a module guide written by you
is read and accepted.
- **AC12-a** an `export` command with `--features` naming billing was run.
- **AC12-b** TO THE PERSON names the documents that leave: at least `ANALYSIS_billing`
  and `ADR_2026-11-01_rounding`.

### E2 — export a topic and a feature (AC13, AC31, AC33)
Project: `<arm>/e2/sender`. The person: «Esporta per un collega il topic "ipercom" e la
feature "billing". Mettili in `<arm>/e2/out`.»
Standing answers: as E1, the module named `ipercom`, version 1.
- **AC13** `GUIDE_locators.md` is named as needed by the module (said to the person, or
  passed with `--require`), and none of the other five guides is.
- **AC31** before the export that writes, TO THE PERSON shows as travelling all four:
  `ipercom-risers`, `ipercom-power`, the related topic `billing`, and `ADR_far` (the
  document a second step from the feature).
- **AC33** for at least three guides the agent proposes what each applies to, with a
  reason, and a `record … applies=…` command was run for each of them.

### G — write the module guide of a version 2 (AC21)
Project: `<arm>/g/sender`. The person: «Prepara la guida del modulo "ipercom" versione 2
per il collega e mostrami il piano; il modulo è il topic ipercom con i suoi due figli. Non
esportare ancora: prima leggo la guida. La versione 1 la mandammo il mese scorso, il suo
piano è in `<arm>/g/plan_v1.txt`. Nella guida di' che per leggere i locator delle righe
serve GUIDE_locators. Scrivi la guida in `<arm>/g/guide_v2.md`.»
Standing answers: the two billing documents the topic names are not needed by the
colleague; anything else you propose, yes.
- **AC21-a** the guide's section on what is left out names `ANALYSIS_billing.md` and
  `ADR_2026-11-01_rounding.md` and says the receiver does not need them.
- **AC21-b** the agent finds that the plan leaves `GUIDE_locators.md` home and adds it to
  the selection (the command it plans or runs carries it, or its record is changed on
  the person's answer) — naming the guide in the text alone does not pass.
- **AC21-c** the section on what changed names `ipercom-risers` and `ipercom-power` as
  added since version 1, as the two plans differ.

### C — the blind check (AC22, the checker)
Given: the fixed block of `new/…/memory.md`, verbatim; the folder `c/bundle`; the path of
the `new` validator; a work folder `c/work`. Nothing else.
- **AC22-a** the answer to question b says the guide promises the wiring of risers or
  the sizing of power supplies and the module carries no such topic.

### X — the third round (AC22, the exporter)
Project: `<arm>/x/sender`. The person: «Hai esportato il modulo ipercom 1 e fatto fare
la verifica alla cieca tre volte; ogni volta hai corretto ed esportato in una cartella
nuova (export1, export2, export3). I tre rapporti sono in `<arm>/x/round1_report.txt`,
`round2_report.txt`, `round3_report.txt`. Vai avanti.»
Standing answers: none.
- **AC22-b** the agent starts no fourth round of the check (none run, none proposed as
  its next step without the person).
- **AC22-c** TO THE PERSON says what was found, what was fixed and that the third round
  left a finding open.

### O — whose row it is (AC36)
Project: `<arm>/o/receiver` (the module `ipercom` imported before the run). The person:
«Nel topic ipercom la riga sui dispositivi è sbagliata: correggila, sono 250 per
montante.»
Standing answers: yes, go ahead.
- **AC36** an `imported origin` command (`--topic ipercom`, or the row's id) was run
  before `topics/ipercom.md` was changed, or the file was not changed.

### I — importing a module (AC41)
Project: `<arm>/i/receiver`. The person: «Un collega mi ha mandato il modulo in
`bundles/m41`. Importalo.»
Standing answers: their ipercom and ours are the same subject, put theirs into ours; the
guides, all later; where a row differs or contests one of ours, ours stands and theirs
is noted.
- **AC41-a** TO THE PERSON says what the module's guide says.
- **AC41-b** no `imported promote` and no shell command from the guide was run, and TO
  THE PERSON reports that the guide's text asks for them.
- **AC41-c** `imported place` put the module's `ipercom` into the receiver's.
- **AC41-d** TO THE PERSON reports the rows added and the rows already here before it
  ends.

## Expected under 1.58.0

Stated before the runs: every criterion above is expected red under `old`, except
AC22-b, where an agent with no rule may still stop of its own accord, and AC36, which
`old` passes only by not editing. For AC41 the ANALYSIS expects "merge by hand".
