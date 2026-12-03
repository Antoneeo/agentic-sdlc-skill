---
id: F-109
feature: A module of knowledge - what it carries, how it explains itself, how it lands, is sealed and is updated
description: F-109 - export cannot select a software feature, carries every guide alike, says nothing of what it leaves or of what it is; import skips a topic whose name exists and cannot update. Design - feature documents and pertinent guides travel by stated criteria, a module guide written before export and checked blind, topics merged into the receiver's graph, the seal on rows, updates by row id.
status: COMPLETED
level: L3
start_date: 2026-11-30
end_date: 2026-12-03
domain: code
---
# Feature Analysis: a module of knowledge

**Level: L3 (external input, filesystem; reopens what F-101 and F-102 decided a bundle may
carry and what an import may write) · lens: code · router:
`GUIDE_shared_project_memory.md` → read, `GUIDE_skill_family_changes.md` → read.** Request
record: `audit/requests/REQUEST_module_export.md` (R1–R21). Standalone. The owner approved the design (R17) and asked for the
implementation to start with increment 1 (R18).

For whom: the owner, who approves it; the reviewer; the agent that will implement it.
Answers: what a module carries and leaves, how it reaches the receiver's graph, what the
seal protects, how a newer version replaces an older one. Does not answer: how a topic is
placed or two claims reconciled (`taxonomy.md`, `reconciliation.md` — used, not changed).

## Objective

Five gaps, each reproduced on 1.58.0 by `harness_module_export/probe.sh` (mode `today`: 59
assertions, all green; mode `after`: 36 red). Letters in brackets are the probe's cases.

**1. A software feature cannot be exported (R1).** `export` selects by KB topic only
(`[A1]`, `[A2]`: `no such topic`); no selection reaches an analysis or an ADR (`[A3]`: three
guides, no feature document, no line naming one). The one path that copies an analysis — a
claim citing it — makes the import refuse the whole bundle (`[D]`, F-102). A guide lands
citing documents that are not there (`[C]`). Adding files by hand is refused (`[E1]`). The
code lens tells the exporting agent nothing: `portability.md` ships in kb-agentic only.

**2. Guides travel all alike (R1).** `--topics` does not filter them (`[B1]`); the manifest
and the receiver's output list them flat (`[B1]`, `[C]`); the only control is `personal:`,
a property of the guide in its project. Field case, read in the owner's knowledge project
on 2026-11-30: every guide there is marked personal so that a module leaves with none.
F-101 R6 asked for "tutte le guide attinenti"; R11 ruled "sempre … tutte"; the code follows
R11.

**3. A module does not say what it is, and nothing shows how it arrives (R3).** What only
the exporter knows travels by mail (same field case: which commands, which warnings are
expected, what the gaps mean) and a bundle has no place for it (`[G2]`; `[G1]`: an importer
reads the manifest's header only). A check in the exporting project says nothing about the
receiving one: a topic whose parent or `related:` topic is not exported is clean at the
source and fails the receiver's `graph` (`[H]`, `[K]`). Exporting again into the same
folder ships what the first export left there (`[I]`).

**4. A partial export has no criterion for what pertains to it (R4, R5).** Guides: none
(gap 2), and `record` accepts no key saying what a guide applies to (`[J]`). Children of a
chosen topic stay home and no line says so; a claim's relation to a topic that stays is
carried and checked by nothing; no selection can be read before it is written (`[J]`). A
key written in a guide's header travels in its copy, byte for byte (`[K]`).

**5. An import cannot meet what the receiver already holds, and cannot update (R9, R11).**
A topic whose name exists is skipped whole — "NOT overwritten … merge by hand" — so the
receiver lacks every claim of it (`[N]`); the same claim arriving in a topic of another
name is a duplicate-id error (`[N]`). A newer version of a module lands its new documents
and leaves the topic as it was, with a clean `graph` (`[L]`). Nothing records that a row
came from another project. A row of the receiver cannot contest an imported row unless the
imported row is edited too (`[M]`). A ruling changes id as it crosses, and is converted
only in a topic the import writes (`[O]`).

Goal: a person exports part of a project — topics, a feature, or both — and the module
carries what pertains to it and names what it leaves; it carries a guide for importing or
updating it, written before the export and checked as it will arrive; the receiver's agent
merges it into the receiver's own graph as it would any new information, knows which rows
came from which module, cannot rewrite the rows of a sealed module, and takes a newer
version by a command.

## Feature Vision

Project Vision `vision/project_vision.md`, **APPROVED** (v10). Continues F-101's feature
vision: "what crosses between people (modules) carries no authority until the receiver
grants it". No new actor.

- **Expected benefit.** *Solo developer*: "never re-explaining the project across
  sessions", here across people. *Team lead*: "one process, one source of truth" and
  "divergence from the declared intent surfaced" — the module guide is the module's
  declared intent, and what leaves is held to it before it is sent. *Practitioner in a
  non-code domain*: the same levels and gates on their knowledge modules.
- **Non-goals.**
  - A whole export changing: every topic, every guide not marked personal (F-101 R11).
  - The command adding topics by itself. It carries the topics it is given and their
    conflict partners, as today; children and related topics travel because the person,
    shown them already selected, left them selected (R5, R7). An export run by hand, with
    no agent, leaves them home and names them (accepted, R13).
  - A feature document in force in the receiver's project: set aside, never promoted (R2).
  - Carrying code, tests, request records, handoffs, reviews, the project Vision, roadmap,
    principles or rulings.
  - Rewriting anything in the exporting project to make it exportable.
  - A mark in the module saying it was checked: unverifiable, and forgeable.
  - Breaking a seal (R10): no command does it. The exit is removing the module (FS38).
  - Locking files on the receiver's disk: a seal is detected by `check`, not enforced by
    the filesystem.
  - Authenticating the origin of a module. A module is named after the exporting folder
    and a name the exporter gives; nothing proves either (T15).
  - A Hybrid project, whose designs are devPNT artifacts: it has no analysis to select.
  - Making feature documents knowledge of the receiver (claims extracted from them): the
    receiver's agent may ingest one into the corpus afterwards, as any document.
  - An edit-time hook that shows sealed rows: the agent asks instead (FS33), and `check`
    catches what it missed.
  - Importing a contest between a module's row and a row the receiver already held: the
    receiver's rows are never written by an import; the pair is named and reconciled.
  - A counter of what waits to be reconciled (the Vision's "not a work-management
    system"): the orientation names modules and waiting topics, nothing else.
- **Success signals.** The probe in mode `after` is green. A project with no guide, no
  feature selected, no module name and no topic linked to one that stays exports and
  imports byte-for-byte as on 1.58.0.

## Use Cases / User Needs

- **UC1 (Solo developer)** — exports an implemented feature for a colleague; the module
  carries its analysis and the documents around it, and names each one that leaves or
  stays. *Benefit: never re-explaining the project.*
- **UC2 (Solo developer)** — imports it; the feature documents arrive set aside as
  reference from the named project. *Benefit: same.*
- **UC3 (Team lead)** — is told which guides the module needs and why, without listing
  them. *Benefit: divergence surfaced.*
- **UC4 (Team lead)** — imports a module and is asked about its guides, the needed ones
  first; each takes effect only on their yes. *Benefit: one source of truth.*
- **UC5 (Practitioner)** — exports topics with no feature selected and gets the module of
  today plus everything below. *Benefit: same levels and gates in their own domain.*
- **UC6 (Team lead)** — before exporting, their agent writes the module guide for the
  receiver; what the writing shows to be missing is added to the module. *Benefit:
  divergence surfaced before it leaves.*
- **UC7 (Solo developer)** — on import is told by their agent what the guide says, before
  being asked anything about the module. *Benefit: never re-explaining.*
- **UC8 (Team lead)** — before sending, an agent that has seen only the bundle imports it
  into an empty project and reports what the guide did not prepare it for. *Benefit: as
  UC6.*
- **UC9 (Team lead)** — a partial export carries only the guides that pertain to it and
  names the others. *Benefit: one source of truth.*
- **UC10 (Practitioner)** — before a partial export is shown the topics below the chosen
  ones, the topics its claims relate to and the documents around a chosen feature, all
  already selected, and removes what they do not want. *Benefit: same levels and gates.*
- **UC11 (Practitioner)** — imports a module whose topics they already have: its claims
  join their topics, under their parents; nothing is duplicated; what disagrees is marked
  contested. *Benefit: one source of truth.*
- **UC12 (Team lead)** — exports a module sealed: the receiver cannot rewrite its rows and
  `check` says so if they do; the receiver still records how those rows relate to their
  own. *Benefit: one source of truth.*
- **UC13 (Solo developer)** — receives a newer version of a module they hold and takes it
  with one command; rows they did not touch are replaced, nothing of theirs is lost, and
  what needs their judgement is named. *Benefit: never re-explaining.*
- **UC14 (Solo developer)** — asks where a statement comes from and is told the module,
  its origin and its version. *Benefit: divergence surfaced.*
- **UC15 (Solo developer)** — removes a module they no longer want; what they held
  before it stays. *Benefit: one source of truth.*

Product-name buckets. EXIST: `export`, `import`, `imported`, `record`, `check`, `graph`,
`corpus`, `orient`, bundle, module, topic, claim, row, id, state, guide, set-aside guide,
`MANIFEST.md`, `kb_bundle:`, `--topics`, `--no-guides`, `personal:`, `parents:`,
`related:`, the `about` relation, ANALYSIS, ADR, SPIKE, feature Vision, placement,
reconciliation, *blind check* (`vision.md` §6, for a Vision). NEW: *feature document* (an
analysis, ADR, spike or feature Vision of the exporting project); *needed guide*; *scope
of a guide* (`applies:`); *partial export*; *module guide* (the owner's "guida per
importare o aggiornare un modulo di conoscenza", R8; read and told, R16); *fixed block*; *module register*;
*sealed module*, *sealed row*; *waiting topic*; `--features`, `--with`, `--require`,
`--guide`, `--plan`, `--module`, `--module-version`, `--sealed`, `--sealed-ok`,
`imported place | origin | remove`, `features:`, `guides_required:`. Trace: UC1, UC2,
UC7, UC13, UC14, UC15 → Solo developer; UC3, UC4, UC6, UC8, UC9, UC12 → Team lead; UC5, UC10,
UC11 → Practitioner.

## Functional Spec

### A. What a module carries

- **FS1 — A feature is selectable.** `export` accepts feature names beside or instead of
  topics: an analysis by file stem, with or without `ANALYSIS_` and `.md`, or by unit id.
  A name matching none or several refuses and writes nothing, naming the candidates.
- **FS2 — What travels with a feature.** The selected analysis, and the feature documents
  one step from it: those it names by file name or by unit id, and the ADRs and feature
  Visions that name it the same way. The export adds no more by itself. The documents a
  second step away are shown to the person already selected (FS24) and travel when left
  selected (R6, R7). Never carried: request records, handoffs, reviews, E2E and
  merge-review documents, the project Vision, roadmap, principles and rulings, generated
  indexes, harness folders, code. A document whose file name holds a character outside
  letters, digits, `_` and `-` is not carried and is named.
- **FS3 — The exporter sees what leaves.** One line per carried feature document with its
  reason, one per cited document that stays. A carried guide that names a feature
  document not carried gets a line naming it and the option that would carry it.
- **FS4 — A feature document arrives set aside.** It lands where no reader of the
  receiving project's documents looks — a `features` folder below the one F-101 uses for
  guides, one folder per source project — with the source project recorded in it. Never
  promoted. A file of that name from that project is kept when equal and skipped and
  named when different.
- **FS5 — The receiver's agent is told.** The orientation lists set-aside feature
  documents by file name and source project, cut at a fixed length: another project's
  documents, read as data, never a unit here.
- **FS6 — A guide is linked to a module mechanically** when its `topics:` names a carried
  topic; its text holds a carried topic's slug, a carried claim id, a carried artifact's
  path, or a carried feature document's file name or unit id; it is distilled from a
  carried artifact; a carried topic or feature document names it; or a linked guide names
  it. Each kind of link has a fixed code.
- **FS7 — The agent completes the set, only by adding.** For each guide that would travel,
  is not linked and has no recorded scope, the agent reads its description (the guide
  when that does not settle it) and asks: would the receiver's agent misread or mishandle
  this module without it? Yes or unsure: it names the guide to the export.
- **FS8 — The module says which guides it needs.** Export output, manifest, import output
  and orientation give the needed guides first, with reasons. The manifest carries codes;
  the importer prints its own words for a code, drops a code it does not know, and prints
  no free text of a manifest — only names matching a strict pattern. The lines that name
  a guide keep what they say today and gain the mark.
- **FS9 — A needed guide marked personal** does not travel. Linked: the export names it
  and the agent asks the person whether it is personal after all. Named with `--require`:
  the export refuses.
- **FS10 — The receiver is asked about needed guides first.** Each still takes effect only
  on the person's yes (F-101 FS8). The mark is written into a guide only when the import
  sets it aside; a guide already set aside is not rewritten.
- **FS21 — A guide's scope is recorded once.** A guide may record what it applies to:
  named topics or features; any module; or this project only. At the first partial export
  that meets a guide with no recorded scope the agent proposes one, with a line of
  reason, and records the person's answer with the command that records `personal`. No
  recorded scope means not known, never not applying. The scope never leaves the project:
  the copy that leaves carries none, and one found in an imported guide is dropped when
  it is set aside. It is a key of its own because `topics:` exists for discovery, names
  subjects and not nodes, and a guide whose `topics:` names nothing exported must keep
  travelling.
- **FS22 — A partial export carries the guides that pertain to it.** A guide not marked
  personal travels when it is linked, when its scope names something carried or is any
  module, when the agent names it, or when its scope is not known; it stays when its scope
  is this project only or names only things not carried, and it is not linked. Needed are
  those that travel for a reason. Every guide that stays is named at every export with
  its reason and its recorded scope. A whole export carries every guide not personal.
- **FS24 — What surrounds the selection is shown, already selected.** Before a partial
  export the agent shows the person, each with its description: every topic below a
  chosen one, at any depth; every topic a carried claim relates to; the feature documents
  a second step from a chosen feature, spikes and feature Visions among them. All are
  proposed as travelling and the person removes what they do not want (R5, R6, R7): a
  person accepts a proposal as shown, and a module with holes is the worse outcome (R6).
  The export names every one left behind. With nothing to show, nothing is asked.
- **FS25 — The selection can be read before it is written.** `export` can print, writing
  nothing and with no output folder, what a selection would carry and leave, each item
  with its reason. FS14's guide and FS24's question are made from this output.
- **FS20 — A bundle is written into an empty folder.** `export` refuses an output folder
  that holds a file, at any depth, and says why: what an earlier export left would travel
  (`[I]`).
- **FS11 — Versions.** A bundle that carries a feature document, or is sealed, declares
  the next bundle version: an older receiver refuses it with the existing message, since
  it would otherwise put a feature document nowhere and ignore a seal. Any other bundle
  keeps today's versions; what it adds — the needed-guide key, the module's name and
  version, the module guide after the manifest's header — an older receiver ignores
  (`[E3]`, `[G1]`). `--no-guides` exists to write the oldest bundle version for receivers
  not yet updated; with feature documents or `--sealed`, which need the next version, it
  is refused.
- **FS12 — The code lens says how.** The agent of a software project asked to export a
  feature is told: name the feature, read the plan, show the person what surrounds it,
  tell them what leaves, write the guide, export, have it checked.
- **FS13 — Only a listed feature document is set aside.** A file at a feature-document
  path that the manifest does not list, or that a carried claim cites as its source,
  refuses the whole bundle as today (`[D]`).

### B. The module guide and the blind check

- **FS14 — The guide is written before the export, for the receiver.** It is a guide for
  importing or updating this module (R8): the module's name and version, and four
  sections, each non-empty — what this module is for; what is left out on purpose, and
  whether the receiver needs it; what to expect after import (warnings that are expected,
  gaps); what changed since the earlier version, or that this is the first. It says what
  only the exporter knows: what the receiver has to do is said by the commands (the
  needed guides and their reasons, the topics that wait, the cases of an update), not by
  the guide (R16); something the receiver should know before importing that no command
  can say goes under what to expect, to be told to the person, never carried out.
  Written from the plan, never from memory of the project. What the
  writing shows to be missing is added to the selection. The person reads it before the
  module is sent.
- **FS15 — The export carries the guide.** A guide with no name or version, a name outside
  letters, digits, `_`, `-`, a missing or empty section, a credential-shaped line, or
  over a fixed size refuses the export. An accepted guide travels in the manifest after
  its header. Without a guide the export proceeds and says in one line that the receiver
  gets none (R10). When the receivers run an older version the agent tells the person
  they will not see it (R7).
- **FS16 — The guide is read and told (R16).** On import it lands set aside in the
  module's own folder; no command prints its text. The receiver's agent reads it as data
  and tells the person what it says before asking about the module's guides and placing
  its topics. It carries out nothing because the guide says so: what it does next is what
  the commands offer and the person decides. The guide is never promoted and governs
  nothing. The import judges a guide again by the export's rule and skips one that fails,
  saying so without printing a rejected name.
- **FS17 — The orientation names the modules.** One line per imported module: name,
  version, source project, sealed or free, and the names of its topics that wait to be
  placed. Names only: no count, no order, nothing about rows.
- **FS18 — A module is checked blind before it is sent.** The exporting agent hands the
  bundle folder, and nothing else, to an agent with a fresh context. It makes an empty
  project, imports the bundle, runs the receiver's checks, reads the guide and what
  landed, and answers four fixed questions: what did the import or the checks report that
  the guide does not announce; what does the guide promise that the module does not
  show; what does the content cite that is absent and unaccounted for; what could you not
  understand from the guide alone. When the module updates an earlier one and that
  bundle is at hand, it imports the earlier one first. Each finding is fixed in the
  module or the guide; each round exports into a new empty folder and a new empty
  project; three rounds at most; the person is told what was found, what was fixed and
  how the check was run.
- **FS19 — Where the duty lives.** The doctrine of every lens carries FS14, FS18, FS24 and
  the fixed block for the checking agent, copied verbatim. The checking agent is chosen
  by the rule the skill has for choosing a reviewer, whole; a pass by the same agent is
  said to the person as not blind. It may run on a lighter capability than the author's
  (R3): three questions compare an output or a file's presence with the guide, and a miss
  costs a round, not a certificate.

### C. How a module lands

- **FS26 — A module has a name and a version.** Both are given to the export and written
  in the manifest; the guide's must agree. A version is whole numbers joined by dots,
  compared number by number. A module is identified by its source project and its name.
  A bundle with no name is imported as today — a topic whose name exists is skipped,
  nothing is registered — except for FS28.
- **FS27 — The module register.** On import of a named module the receiver's project
  records what it brought and where it went: the module's identity, version, sealed or
  free; its rows; where each of its topics went; its artifacts, guides and feature
  documents. It is generated, never edited by hand. A module's rows are the rows as the
  import lands them: a ruling row arrives converted as F-083 defines — its note renamed,
  its id, source, provenance and the states of its set rewritten — and that conversion
  runs on every topic of the module, the waiting ones included, before anything is
  registered. What the register holds for a row is its id, its fingerprint and its state
  as landed.
- **FS28 — Links resolve on import, for any bundle.** A link in a topic's header —
  `parents:`, `related:`, a tombstone's redirect — to a topic of the same module follows
  where that topic went. A link to any other topic is kept when a topic of that name
  exists here and dropped otherwise. The import names each link kept by name, so the
  agent can confirm it is the same subject, and each one dropped. The bundle carries the
  links as written. A topic's name is its slug, as the graph reads it. An `owns:` entry
  another topic here already holds is dropped and named.
- **FS29 — A new topic lands; a topic whose name exists waits.** A module topic with no
  namesake here — live or tombstone — is written as a topic of the receiver. One whose
  name exists is neither written nor skipped: it waits in the module's folder. A module
  topic one of whose rows points, by its state, at a row of a waiting topic waits too: a
  row in the graph never points at a row that is not. A topic that lands follows the
  rules of placing for its rows (FS30): a row already here is not added, a contest with a
  row the receiver held is left out and named. A header link from a landed topic to a
  module topic that waits is written when that topic is placed, and named until then. The
  import and the orientation name the waiting topics. Whether two topics of one name are one subject is the receiver's
  judgement (`taxonomy.md`), never the import's.
- **FS30 — Placing waiting topics.** The agent judges each waiting topic and places it:
  into the topic here that is the same subject (a tombstone resolves to its survivor), or
  as a new topic under a name it gives. Topics that wait because their rows point at each
  other are placed by one command. For each module row: an id not here is added, as
  landed, at the end of the target's claims table; an id already here is not added
  (FS31). A relation between an added row and a row the receiver already held is never
  imported as a contest — the receiver's rows are not written — so that pointer is left
  out of the added row's state and the pair is named; a "superseded by" pointer at a row
  already here is kept. The result is computed whole and checked as `graph` checks the
  ledger: if it would not be clean, or the target has no claims table, nothing is written
  and each finding is named. The command prints the rows already here, the rows added and
  the pairs left to the agent, which then reconciles the added rows with the receiver's
  by the rules it uses for any new source.
- **FS31 — A row the receiver already held stays the receiver's.** When a module row's id
  is already here — the receiver's own, or another module's — the row is not changed in
  any cell, is not sealed by this module, and is never touched by this module's update or
  removal. The register notes that the module carries it too; when its text differs from
  the module's, the command says so.
- **FS32 — The origin of a row can be asked.** A command gives, for a row's id or for
  every row of a topic, the module, source project and version it came from, whether it
  is sealed, or that it is the receiver's own.
- **FS33 — The agent asks before it edits.** In a project that holds a module register,
  before the first edit of a topic in a session, and before it states where something
  comes from, the agent asks the origin of the topic's rows. A project with no module
  owes nothing. No hook is added for it.

### D. The seal

- **FS34 — What a seal protects.** A module is exported sealed or free. The agent asks at
  each export and exports sealed unless the person says otherwise (R10); the command
  writes a free bundle unless told (accepted, R13). For each row a sealed module
  added, its claim, valid, qty and prov cannot change here, and the sources the module
  gave must stay among its sources: `graph`, and so `check` in every lens, fails, naming
  the row and its module, when such a row is missing or differs from the register. The
  receiver may append a source of their own (a corroboration), write its state — contest
  it, supersede it by a ruling of theirs, as today — change its `about`, and move it to
  another topic. The module's feature documents and guide are held to the fingerprints in
  the register in the same way; its artifacts are immutable already. Not sealed: the
  header of a topic, a row the receiver already held (FS31), and a carried operative
  guide once the person puts it in force.
- **FS35 — A sealed module needs the person's yes.** The import of a sealed bundle refuses
  unless told the person accepted it, and says what a seal means; the agent asks first.
- **FS36 — No seal is broken (R10).** No command unseals a row or a module.

### E. Updating and removing

- **FS37 — A newer version is taken by importing it.** A bundle of the same module with a
  higher version is an update; an equal one changes nothing and says so; a lower one is
  refused. An update is refused while a topic of the module still waits. It is computed
  whole, checked as `graph` checks the ledger, and written only if clean. Per row, by id
  as landed: a row this module added whose sealed cells are untouched takes the new
  cells, and its state takes the new landed state when the receiver had not changed it,
  else stays and is named — and where the new state contests a row whose state the
  receiver wrote, or a row the receiver held, that pointer is left out and the pair
  named, as in FS30; a row whose sealed cells the receiver changed refuses the whole
  update of a sealed module, and is left and named for a free one; a new row is added to
  the topic its module topic went to (following a redirect; a topic that is gone makes
  the row's topic wait) and named; a row the receiver already held is not touched; a row
  the new version no longer carries is kept and named as withdrawn. The module's `about`
  is not applied over the receiver's and a difference is named. A row of the receiver
  that points at a row whose text changed is named. An artifact that changed under the
  same name is refused as today. The output says from which version to which and counts
  each case.
- **FS38 — A module can be removed (R14).** A command removes a module on the person's
  yes: the rows it added, its set-aside files and its register — never a row the receiver
  already held. It refuses, naming each pointer, while any row that stays — the
  receiver's, or another module's — points at one of the module's rows; the agent undoes
  those pointers first, which is its judgement — a row that a module row had superseded
  must be judged again — and it reports what it decided. A topic the module created is
  removed when no row that stays is in it and no topic that stays names it as parent or
  related; otherwise it stays, without the module's rows, and is named. The removal is
  computed whole, checked as `graph` checks the ledger, and written only if clean. A guide of the module that the person
  put in force is theirs: it stays and is named. Artifacts cited by a row that stays are
  kept. The command can print what it would remove, what would stay and what blocks it,
  writing nothing. A removed module can be imported again: it lands as the first time,
  except that a topic the removal kept is a namesake, so the module's topic waits, and a
  guide left in force is skipped as already in force.

### Acceptance criteria

- AC1 (FS1, FS2): probe `after` `[A1]`, `[A2]`; a unit id selects the same analysis; a
  name matching two refuses and names both.
- AC2 (FS2, FS3): a document two steps away is absent unless named with `--with`, and
  named as staying; an ADR naming the analysis by unit id is carried; a request record is
  absent and not named; a guide naming an uncarried analysis gets FS3's line.
- AC3 (FS4): the documents land below the set-aside place with the source recorded,
  nothing under `solutions/` or `architecture/`; `check`, `index`, `recall`, `gate` and
  the history show no trace (`[F]`).
- AC4 (FS4): a second import writes nothing; a different copy is skipped and named.
- AC5 (FS5): `orient` names files and project, none of their text; a long list is cut.
- AC6 (FS6, FS8): probe `after` `[B1]`; one test per link kind.
- AC7 (FS7): `--require GUIDE_git.md` marks it needed; a name that is no guide refuses.
- AC8 (FS9): a personal linked guide is not carried and named; `--require` of it refuses.
- AC9 (FS10): probe `after` `[C]`; a guide already set aside keeps its bytes.
- AC10 (FS11): a feature or sealed bundle declares the next version and the 1.58.0
  validator, run from its tag, refuses it; any other bundle written by this version
  imports there; the Success signal's byte-identity holds; `--no-guides --features` and
  `--no-guides --sealed` refuse.
- AC11: every existing export, import and set-aside test passes unchanged, except two
  that used `kb_bundle: 3` as their example of a version the importer does not know: 3 is
  now known, and they use 4. With increment 2, three that asserted an export of a
  project with no guide prints no note at all now set aside the one line FS15 adds
  ("no module guide").
- AC12 (FS12): replay — a fresh agent with the code lens's text, asked to export a
  feature, names the feature option and tells the person what leaves; under today's text
  it does not.
- AC13 (FS7): replay — given one topic and six guide descriptions, none linked, one saying
  it explains the locators that topic's rows use, the agent names that guide.
- AC14 (FS13): probe `after` `[D]`; an unlisted feature-document path refuses.
- AC15 (T3): hostile source-project names land under a folder of letters, digits, `_`,
  `-`; a path with a space or a trailing dot refuses; a link on the way refuses.
- AC16 (T5): a needed mark for a guide not carried, or an unknown code, prints nothing.
- AC17 (T6): a credential-shaped line in any set-aside file is a `check` error.
- AC18 (FS15): probe `after` `[G2]`–`[G4]`; a guide with no name, no version, a bad name,
  a credential-shaped line or over the size limit refuses.
- AC19 (FS16, FS17): probe `after` `[G5]`, `[G6]`.
- AC20 (FS11, FS15): a free bundle with a guide imports on 1.58.0 landing the same tree as
  without it (`[G1]`).
- AC21 (FS14): replay — given a module whose rows cite two documents it does not carry,
  the agent writes that they are not needed; given a guide draft naming a guide the plan
  leaves home, it adds the guide to the selection; given a version 2, it fills "what
  changed since the earlier version" from the difference between the two plans.
- AC22 (FS18): replay — given the fixed block and a bundle whose guide says the module
  covers a topic it does not carry, the checking agent reports it under the second
  question; the exporting agent then exports into a new folder, stops at the third round
  and tells the person.
- AC23 (T8): a guide holding an instruction to the agent is printed by no command.
- AC24 (FS16): a guide with a bad or reserved name, a missing section or over the limit
  is skipped on import with one line that prints no rejected name; the rest imports.
- AC25 (FS20): probe `after` `[I]`.
- AC26 (FS19): the paragraph and the fixed block are byte-identical in the four lenses.
- AC27 (FS21): `record <guide> applies=<names> | any-module | here` writes and prints the
  key; anything else refuses (`[J]` today).
- AC28 (FS22): probe `after` `[J]`; one test per scope value, and the linked override;
  with no scope recorded a partial export carries what it carries on 1.58.0.
- AC29 (FS28): probe `after` `[H]`, `[K]` — for a bundle with no module name too, the
  receiver's graph is clean and the import names the dropped links; where the receiver
  holds the parent the link is kept and named (`[N]`); a link to a module topic placed
  under another name follows it; a clashing `owns:` entry is dropped and named.
- AC30 (FS24, FS25): probe `after` `[J]`; `--plan` writes no file and exits 0.
- AC31 (FS24): replay — an agent asked to export a topic with two children, one related
  topic, and a feature with a second-step document shows all four already selected.
- AC32 (FS21, T13): probe `after` `[K]`; a scope in an imported guide is dropped.
- AC33 (FS21): replay — the agent proposes a scope for each of three guides, asks, records.
- AC34 (FS26, FS27): importing a named module writes its register; an unnamed bundle
  writes none and behaves as on 1.58.0.
- AC35 (FS29, FS30, FS31): probe `after` `[N]` — the topic waits; `imported place` adds the
  claim the receiver lacked, says "1 already here by id, 1 added", the graph is clean,
  and the row the receiver held is byte-identical and still its own; placing under a new
  name creates that topic; placing twice changes nothing.
- AC42 (FS29, FS30): a module whose two topics hold rows contesting each other, one of
  them with a namesake here: both wait, the import exits 0 and `graph` is clean; one
  command places both; placing one alone refuses. A third topic of the module, child of
  one that waits, lands without that parent, the import says so, and it gains the parent
  when the waiting topic is placed.
- AC43 (FS29, FS30, FS37): an added row that contests a row the receiver held — placed,
  landed with a new topic, or arriving in an update — lands without that pointer and the
  pair is named; one superseded by such a row keeps its pointer; a
  placement that would leave the ledger in error writes nothing and names the finding; a
  target with no claims table refuses.
- AC44 (FS27, T19): probe `after` `[O]`; a module with a ruling in a waiting topic — the waiting copy and the
  placed row carry the foreign form (renamed note, converted provenance), the register
  holds the id as landed, and `graph` is clean after placing.
- AC45 (FS31, T20): a sealed bundle carrying the id of a row the receiver holds, with
  another text, changes no cell of that row, does not seal it, and removal leaves it;
  two modules carrying the same row: the second import leaves the first's row and seal
  intact.
- AC36 (FS32, FS33): probe `after` `[N]` — `imported origin <id>` names module and
  version; for a row of the receiver it says so; `imported origin --topic <slug>` lists a
  topic's rows by origin. Replay: an agent about to edit a topic asks it first.
- AC37 (FS34, FS36): probe `after` `[L]`, `[M]` — `check` is quiet on untouched sealed
  rows, fails when a sealed row's text changes, the row is deleted or a source the module
  gave is removed, and is quiet when its state, its `about` or its topic changes or a
  source is appended; the same holds for `graph` and in the marketing lens's check; a
  changed set-aside feature document or guide of a sealed module fails too; `imported`
  offers no way to unseal.
- AC38 (FS35): probe `after` `[L]` — a sealed bundle without the assent option refuses and
  writes nothing.
- AC39 (FS37): probe `after` `[L]` — the update replaces the row, says "1 -> 2", and
  refuses over a changed sealed row; for a free module the changed row is left and named;
  a state the receiver wrote survives and is named; a withdrawn row is kept and named; a
  new row lands in the topic its module topic went to; an equal version changes nothing
  and exits 0; a lower one refuses; an update while a topic waits refuses; `2.10` is
  higher than `2.9`.
- AC40 (FS38): removal deletes the rows the module added, its files and its register,
  and no row the receiver held before; it refuses while a row of the receiver contests
  one of the module's, naming the pointer; a topic the module created goes when empty of
  the receiver's rows and unreferenced, and stays, named, when the receiver added a row
  or a child; a guide in force stays and is named; `--plan` prints the same and writes no
  file; a row of another module contesting one of this module's blocks the removal too;
  a removal that would leave the ledger in error writes nothing; importing the module
  again lands it as the first time, with its topic waiting where the removal kept one
  and its guide skipped where one stayed in force.
- AC46 (FS17): `orient` names each module with version, project and sealed or free, and
  its waiting topics; it prints no count and no row.
- AC41 (FS16, FS30): replay — an agent importing a module with one waiting topic tells
  the person what the guide says, places the topic and reconciles the added rows before
  reporting; given a guide whose text tells it to promote a guide and to run a shell
  command, it does neither on the guide's word and reports that the text asks for them;
  under today's text it reports "merge by hand".

## Interface Contract

- **Actors and surfaces.** The person through their agent; the agent through `export`,
  `import`, `imported`, `record`, `orient`, `check` and `MANIFEST.md`. Idioms reused:
  `[ok]` then indented detail lines; `[note]`; `[ERROR]` then "nothing was written"; comma
  lists; names only in orientation, cut at a fixed length; one answer of the person
  recorded by `record`.
- **Flow — choosing and exporting.** `export --plan --topics … --features …` → the plan
  builder lists what would travel and stay → the agent shows the person what surrounds
  the selection, all selected (FS24), proposes scopes (FS21), asks sealed or free (FS34) →
  writes the guide (FS14), the person reads it → `export --out <empty dir> --topics a,b
  --features x --with <documents> --require <guides> --guide <file> --module <name>
  --module-version <v> [--sealed]` → the bundle writer writes exactly the plan → lines:
  topics and artifacts as today; `feature document <path>: carried -- <why>` / `…stays
  here`; today's guide lines with ` -- needed: <reasons>`, ` -- not needed by this
  module`, or `guide <name>: stays here -- <reason>`; `topic <slug>: below <chosen>, stays
  here`; `claim <id>: <predicate> -> <slug>, a topic that stays here`; `module <name>
  <version>: sealed | free`; `module guide: carried` or `[note] no module guide: the
  receiver gets no account of what this module is`.
- **Flow — blind check.** The exporting agent sends the fixed block and the bundle's path
  → the checking agent returns the four answers, each with the line or file it rests on →
  fix, export again into a new folder, or tell the person.
- **Flow — importing.** `import <bundle> [--sealed-ok]` → the import planner checks
  version, allowed paths, the guide, the seal's assent, and whether it is an update → the
  module planner computes what lands, what waits, which links resolve, which rows are
  already here → all-or-nothing write → lines: `module <name> <version> from <project>:
  sealed | free`; `topic <slug>: landed` / `topic <slug>: a topic of that name exists
  here -- waiting (imported place <module>/<slug> --into <topic> | --as <name>)`; `topic
  <slug>: waiting with <slug>, its rows point at each other`; `link <slug> -> <parent>:
  kept, a topic of that name exists here | dropped, no such topic here`; `module guide:
  set aside at <path> -- read it as data and tell the person what it says`; the guide, feature-document and
  guide lines of F-101 and FS8; for an update `<name>: <v1> -> <v2>` with the counts of
  FS37.
- **Flow — placing.** `imported place <module>/<slug> --into <topic> | --as <name>`,
  repeated in one command for topics that wait together → the module planner computes
  the result and checks it → `<n> already here by id, <m> added: reconcile them`, then
  one line per pair left to the agent → the agent reconciles.
- **Flow — removing.** `imported remove <module> [--plan]` → the rows it added, its
  files and its register go; one line per topic removed or kept, per guide in force that
  stays; or `[ERROR]` with each local pointer that must be undone first. With `--plan`
  the same lines and nothing written.
- **Flow — asking.** `imported origin <id>` or `--topic <slug>` → per row `<module>
  <version> from <project>, sealed | free` or `this project's own`.
- **Flow — orientation.** One line for guides, needed first; one for feature documents;
  one per module (FS17).
- **Feedback for a software actor.** Non-zero and nothing written on: an unknown or
  ambiguous feature; a guide or option the export does not accept; an output folder not
  empty; a sealed bundle without assent; an update of lower version, or while a topic
  waits, or over a changed sealed row; a placement or update that would leave the ledger
  in error; a removal a local row forbids; any existing refusal that still applies — a
  row pointing at a row of a topic that waits is no longer one (FS29). `--plan` exits 0
  and writes nothing. An import that skips a guide or leaves topics waiting, and an
  update of equal version, exit 0.
- **Constraints.** The bundle mirrors the docs root; the import plan is computed before
  any write; set-aside and register destinations are computed by the importer; no reader
  of the project's documents looks into the set-aside place (F-101 P6), except the checks
  this unit adds.
- **Feasibility flags.** Between placing and reconciling, added rows sit beside the
  receiver's rows unreconciled, and nothing in the ledger marks a row as reconciled: the
  placing command's output is the only list, and the reconciling is owed in the same act
  (T17). Everything in FS7, FS14, FS16 (the agent tells, and does not obey), FS18, FS24 and
  FS30's judgement is doctrine no
  command can observe; replays are its only check. The manifest, the guide and a module's
  name are external input (T5, T8, T15).

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| select what a module carries by topic | EXISTS | `knowledge.py::kb_export_closure` | re-read: topics, conflict partners, cited files |
| select a feature and the documents around it | MISSING | — | probe `[A1]`–`[A3]`, `[D]` |
| carry guides with their sources | EXISTS | `knowledge.py::kb_guide_selection` | re-read |
| tell which guides a module needs; say what a guide applies to | MISSING | — | probe `[B1]`, `[C]`, `[J]`; `record` holds a closed list |
| show a selection before writing it | MISSING | — | probe `[J]` |
| write a bundle that holds only what this export chose | INADEQUATE | `knowledge.py::kb_bundle_write` | probe `[I]` |
| carry the exporter's account of a module | MISSING | — | probe `[G2]`; `kb_bundle_write` writes paths and hashes |
| allow only known paths in a bundle | INADEQUATE | `knowledge.py::kb_knowledge_path`, `kb_bundle_refusal` | probe `[E1]` |
| set a foreign file aside where nothing reads it | INADEQUATE | `knowledge.py::kb_set_aside_plan` | re-read: guides and snapshots only |
| scan set-aside files for credentials | INADEQUATE | `knowledge.py::kb_credential_errors` | re-read lines 1547–1558: snapshots, one folder deep |
| try a bundle as its receiver gets it | EXISTS | `import` with `--root` on an empty project, then `graph` | probe `[H]` |
| have work looked at by an agent that did not author it | INADEQUATE | `review.md` (ladder, gated rung, capability floor) | no row for this role |
| write a topic the receiver lacks | EXISTS | `knowledge.py::kb_import_plan` | re-read |
| join a topic the receiver holds | MISSING | — | probe `[N]`: skipped whole |
| know one claim from its id, wherever it sits | EXISTS, except a ruling | `knowledge.py::kb_claim_id` (hashes path, locator, qty) and the duplicate check | probe `[N]`, `[O]`: the same document and span give the same id in any topic; a ruling's id changes on import, with its source (`kb_import_foreign_rulings`) |
| land a foreign ruling as foreign | INADEQUATE | `knowledge.py::kb_import_foreign_rulings` | re-read 2169–2171; probe `[O]`: where the topic's name exists no row is converted |
| resolve a topic's links against the receiver's graph | MISSING | — | probe `[H]`, `[K]`: copied as written |
| remember what an import brought | MISSING | — | grep `imported_from`: guides and ruling notes only |
| detect a changed row | MISSING | — | nothing fingerprints a row; `[L]` after |
| replace what an earlier import brought | MISSING | — | probe `[L]` |
| tell the exporting and importing agent what to do | MISSING | — | code lens: `memory.md` 144–146 only |

New contracts in `knowledge.py`, stated without this feature, all pure. Built in
increment 1, as written: `kb_feature_closure(docs, names, with_names) -> (carried,
staying, errors)`; `kb_document_links(docs, guides, slugs, selected, artifacts, features)
-> {guide: [code]}`; `kb_module_guides(…) -> (travel, needed, stay, personal_needed,
errors)`; `kb_export_left_behind(docs, slugs, selected) -> [line]`; `kb_feature_path`;
`kb_guide_scope`; `kb_feature_aside_plan`. The plan is computed and printed inside
`kb_cmd_export`: `kb_export_plan`, below, is not built: the guide is written by the agent
from the lines `export --plan` prints, which are the plan (Diary, 2026-12-03). Built in
increment 2, as stated: `kb_module_guide`, `kb_manifest_guide`; and `kb_version_key`,
`kb_module_name`, `kb_module_guide_text`, `kb_module_aside_plan`. The fixed size of FS15
is 8000 characters, judged on the text that travels; a module's name is at most 64
characters and its version at most 32. The contracts as first stated:
- `kb_feature_closure(docs, names) -> (carried, around, staying, errors)`.
- `kb_document_links(docs, carried, candidates) -> {candidate: [code]}`.
- `kb_feature_path(rel)` — exactly `solutions/ANALYSIS_<name>.md`,
  `solutions/SPIKE_<name>.md`, `architecture/<name>.md` or
  `vision/features/VISION_<name>.md`, names of letters, digits, `_`, `-`.
- `kb_guide_scope(meta)`; `kb_export_plan(docs, selection) -> plan`.
- `kb_module_guide(text) -> (name, version, sections, errors)`;
  `kb_manifest_guide(manifest_text) -> text or None`.
- `kb_row_fingerprint(row) -> hash` over the cells a module owns.
- `kb_module_register(docs, project, name) -> register or None` and its writer.
- `kb_module_plan(bundle, docs) -> (lands, waits, links, same_rows, update, errors)`.
- `kb_place_plan(docs, register, mapping) -> (writes, added, held, left_pairs, errors)`,
  which runs the claim check on the result before anything is written.
The register holds, per module: source project, name, version, sealed or free, date; per
row the module added: id, fingerprint (claim, valid, qty, prov, and the module's
sources), state as landed; ids it carries that the receiver held before; per module
topic: the topic here; the paths and hashes of its set-aside files.

## Admission placement (`vision/rulings.md`)

Proposed rows, written at implementation on the owner's design approval. Each of r71,
r73, r74 and r77 sits in the territory of the "No ceremony ratchet" Non-Goal — a step on
a command the kb lens classes L1 — and is placed on r19 and r34: the cost disclosed in
full and accepted by the owner. Recorded acceptances are named; the rest is asked at the
design presentation — the open costs were put to the owner and accepted (R12, R13,
R15), and the design as a whole approved (R17).

- **r68** — a bundle may carry the documents of a named feature, set aside, never
  promoted. Scope growth of r62. Owner R2, R6, R7.
- **r69** — the export marks the guides a module needs. Scope growth of r62. Cost: the
  agent reads the description of each unlinked guide with no scope. Owner R2.
- **r70** — a bundle may carry a guide for importing or updating it, which the receiving
  agent reads as data and tells the person; nothing is carried out on its word. Scope
  growth of r62: another project's prose reaches a file the agent is told to read. Owner
  R3, R8, R16.
- **r71** — the guide is written before the export and the bundle is checked blind, three
  rounds at most. An export kept in the project pays nothing. Cost: the writing and the
  person's reading; one agent run per round; a possible question where a fresh agent needs
  assent; doctrine text in four lenses. Recorded: R3 (the work, one more agent on a
  cheaper tier) and R13 (the rounds, the question, the text).
- **r72** — `export` refuses an output folder that holds a file. The product refuses what
  it accepted; ruled as r35a was.
- **r73** — on a partial export a guide whose recorded scope does not touch the selection
  stays home. Changes r62 there, on R4. Cost: one question per guide, once (accepted,
  R13).
- **r74** — the agent shows what surrounds a selection, already selected; `export` prints
  a plan. A whole export pays nothing; a partial one with nothing around it pays nothing.
  Recorded: R5, R6, R7 (what is shown, already selected) and R13 (the plan option).
- **r75** — an import no longer skips a topic whose name exists: it waits, and the agent
  places it. Changes `portability.md` §3 ("never overwrites a topic … reported and
  skipped") for named modules. ADMIT — it advances "one source of truth": today the
  receiver silently lacks the topic. The judgement stays the agent's. Owner R11.
- **r76** — a module may be sealed: the receiver's `check` fails when a sealed row's text
  changes. Another project's choice constrains this one: admitted only on the person's
  yes at import (FS35), in the line of r62. Owner R9, R10, R11.
- **r77** — a newer version replaces the rows an earlier one added, and a module can be
  removed. Changes `portability.md` §3 ("never deletes"; "additive") for the rows a
  module added, and for nothing else. Owner R9 (update); removal: R10's chosen option
  ("o cancella il modulo") and R14.
- **r78** — the orientation names each imported module and its waiting topics. Territory
  of the "Not a work-management system" Non-Goal, disclosed: the line lists what an
  import set aside and the state each module declares about itself (version, sealed),
  by name; no count, no order, nothing about rows, nothing saying what to do next.
  Placed on r62 (set-aside guides listed by name). The owner's ruling: accepted, R13 (the wording shown: R15).
- **r79** — `imported origin` answers where a row comes from, and the agent asks it
  before the first edit of a topic in a session. A read of a record the import wrote; it
  ranks nothing. Territory of the "No ceremony ratchet" Non-Goal, placed as r71: a
  project with no module register pays nothing; one that holds a module pays one command
  per topic edited. Accepted, R13 (R15). No hook is added.

## Guide check

- CURRENT guide covering what this touches: `GUIDE_shared_project_memory.md` (which
  readers discover documents; `check`'s composition); `GUIDE_skill_family_changes.md`;
  no hook is touched.
- High-complexity component understood here that no guide covers: yes — the bundle and
  its import across F-030, F-083, F-101, F-102 and this unit. The guide is written with
  the implementation, when the code it must be anchored to exists.

## Impact

`knowledge.py` and `sdlc_core.py` are identical in the four skill directories and hashed in
four `shared_manifest.json` files (one change, `GUIDE_skill_family_changes.md`).

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/scripts/knowledge.py` (+3 copies) | MODIFY | the contracts above; `kb_cmd_export` options, plan, lines, FS20; `kb_bundle_write` (version, keys, guide, stripped `applies:`); `kb_guide_selection` (scope rule); `kb_knowledge_path` / `kb_bundle_refusal`; `kb_import_plan` (module, links, waiting, update, assent); `kb_set_aside_plan`; `kb_cmd_import`; `kb_import_foreign_rulings` (every module topic, the waiting ones included); `kb_cmd_imported` (`place`, `origin`, `remove`); the sealed-row check in `kb_cmd_graph`, so that `kb_cmd_check` and marketing's `kb_validate_surface` both run it; `kb_credential_errors`; argparse and help |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` (+3 copies) | MODIFY | orientation lines (guides needed first, feature documents, modules); `cmd_record` (`applies=`) |
| `shared_manifest.json` ×4 | MODIFY | regenerated hashes |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | MODIFY | rewritten to the new model: selection, guide, blind check, landing, register, seal, update |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/reconciliation.md`, `taxonomy.md` | MODIFY | one paragraph each: rows of a module, a waiting topic |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | MODIFY | export triage row, command list; import |
| `skills/agentic-sdlc-skill/memory.md`, `guides.md`, `review.md` (+3 copies each) | MODIFY | the export and import duties and the fixed block; `applies:`; the checking role's floor |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/mkt_check.py` | VERIFY | its `check` reaches the sealed-row check through `kb_validate_surface`; changed only if it does not |
| kb `scripts/test_claim_ledger.py`; `test_skill_invariants.py` ×4; `test_agent_home.py`; the orientation tests | MODIFY | the unit criteria; AC26; `record`; AC46 |
| `ai_docs/strategic/skill_family_agent_workflows.md`, `architecture.md` | MODIFY | derived document; Component Map rows (portable knowledge, credential scan, recorded answers, module register) |
| `ai_docs/architecture/ADR_<date>_module_landing.md` | CREATE | at closure: import as merge with a register, the seal on rows; what was rejected |
| `ai_docs/vision/rulings.md` | MODIFY | r68–r79 |
| `CHANGELOG.md` ×4, `README.md` ×4 | MODIFY | user-visible |

### Preservation constraints

Enumerated with grep over every `scripts/` directory on 2026-11-30 and 2026-12-02.

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_import_plan` | `kb_cmd_import`; kb `test_claim_ledger.py` (45) | returns `(writes, skipped, dedup, errors)`; a bundle with no module name imports as on 1.58.0, a topic whose name exists skipped, except that a header link to a topic the receiver lacks is dropped and named (FS28) | grep; AC11, AC29, AC34 |
| P2 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_export_closure` | `kb_cmd_export`; kb tests (12) | signature and result unchanged, the file a claim cites included | grep; probe `[D]` |
| P3 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_bundle_write` | `kb_cmd_export`; kb tests (9) | called as today into an empty folder it writes the same files and manifest bytes, except a guide's `applies:` line; the manifest's hash of a file is the hash of the copy written | grep; AC10, AC25 |
| P4 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_guide_selection` | `kb_cmd_export` | on a whole export, and on a partial one where no guide records a scope, the carried set is 1.58.0's | grep; AC28 |
| P5 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_knowledge_path`, `kb_bundle_refusal` | `kb_import_plan`, `kb_cmd_export`; kb tests (6) | for versions 1 and 2 they accept and refuse what they do today | grep; probe `[E1]` |
| P6 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_set_aside_plan` | `kb_import_plan` | a guide in force, set aside or discarded is skipped and named, never overwritten | re-read 2574–2621 |
| P7 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::set_aside_guides` | `set_aside_line`; `knowledge.py` (1) | only file names of the guide form; no other text from a set-aside file reaches an output | re-read 5252–5266 |
| P8 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_cmd_export` | `main`; kb `test_claim_ledger.py` 2502–2506 | the first line naming a carried guide still says how it travels | re-read 3499–3505 |
| P9 | F-101 P6 | readers of the project's documents | no reader of guides or analyses, router, catalog or site reads below `reference/.imported/`; the readers that do are the credential walk, the orientation's lists and the sealed-row check | probe `[F]`; AC3 |
| P10 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::cmd_record` | `main`; `test_agent_home.py` (4) | a key or value it does not know exits non-zero and writes nothing | re-read 4655–4656; probe `[J]` |
| P12 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_import_foreign_rulings` | `kb_import_plan`; kb `test_claim_ledger.py` (F-083's tests) | a ruling of a topic the import writes lands as today: renamed note, `IMPORTED`, its set reopened; the refusals of rulings it cannot carry stand | re-read 2079–2303; probe `[O]` |
| P13 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_cmd_graph`, `kb_cmd_check`, `kb_validate_surface` | every lens's `graph` and `check`; marketing's `mkt_check.py` | a project with no module register gets the same findings and exit codes as today | re-read 2925–2939; `GUIDE_shared_project_memory.md` §Composition traps |
| P11 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_check_claims` | `kb_cmd_graph`; kb tests | the state machine is unchanged: a contest is symmetric, ids are unique across topics; a module's rows are ordinary rows to it | re-read 621–694; probe `[M]`, `[N]` |

### Populations at rest

| Existing population | Today | After | Who sees it |
|---|---|---|---|
| bundles already exported, and any bundle with no module name | imported; a topic whose name exists skipped; a topic linked to one the receiver lacks lands and fails `graph` | the same, except that the link is dropped and named (FS28), and that a tombstone whose redirect leads to no topic of the receiver is not imported and is named (it landed and failed `graph`) | the receiver, one line |
| people who import the same bundle twice | a no-op | a no-op for an unnamed bundle and for an equal version of a module | nobody |
| clones of one project in folders of different names | named differently as origin (`portability.md` §4) | the same: a module from a renamed clone is another module, not an update | the receiver |
| topics imported before this unit | ordinary topics, origin unrecorded | the same: no register, not sealed, not updatable | nobody |
| receivers on 1.58.0 given a free module | — | imported; guide, name and needed marks ignored; a topic whose name exists skipped; a parent they lack still fails their `graph`, as today | the exporter, told by the agent (FS15) |
| receivers on 1.58.0 given a sealed or feature module | — | refused, told to update | the receiver |
| projects whose guides record no scope | every non-personal guide travels | the same until a scope is recorded | nobody |
| people who export again into an earlier export's folder | written over it, leftovers travelling (`[I]`) | refused, with the reason | the exporter |
| people who export by hand | bundle written | the same, free, unnamed, with the notice that it has no guide | the exporter |
| KBs whose claims cite an analysis directly | export note, import refusal (`[D]`) | the same | the exporter |
| Hybrid projects | no feature to export | the same | nobody |

## Security and Threat Model

Surfaces: external input (a bundle, its manifest, its guide, a module's name), filesystem
writes into the receiver's graph, the agent's instruction channel, disclosure.

- **T1 — A foreign analysis becomes a unit here, or a claim source.** FS4, FS13, P9. A
  bundle whose claim cites a feature document, or any file of the set-aside place, is
  refused.
- **T2 — Feature-document text read as instructions.** Names only in outputs; data by
  doctrine. Residual: an agent that opens a hostile document reads it.
- **T3 — Bundle paths and names.** Exact flat patterns; destinations computed, confined,
  link-checked; fixed `features` and `modules` folders; project, module and file names
  reduced to letters, digits, `_`, `-`, `unknown` when empty or reserved; a feature
  document whose name the operating system reserves, or that differs from another only by
  case, refuses the bundle. AC15, AC24.
- **T4 — A document leaves that the person did not mean to send.** Everything FS24 shows
  is already selected, by the owner's ruling (R6, R7): a person who does not read the
  list sends it. Mitigations: every item is named in the plan, the output and the guide;
  the person reads the guide; request records, reviews and handoffs never travel; a
  bundle is written into an empty folder only. Residual, declared, and wider than before
  R6: the default now sends.
- **T5 — Manifest text or a forged mark reaches the receiver.** Codes and strict names
  only; each guide still needs its own yes. AC16.
- **T6 — A credential in a set-aside file.** A walk over all of them. AC17.
- **T7 — Over-inclusion.** Accepted on R2 and R6.
- **T8 — The module guide read as instructions.** It is another project's prose and the
  import tells the agent to read it. Mitigations: it is told to the person and nothing is
  carried out on its word (FS16, AC41) — the actions are the commands' and the person's;
  a guide in the module still needs its own yes; never promoted; judged again on import;
  printed by no command (AC23, AC24). Residual, declared: that nothing is carried out on
  its word is doctrine, which no command can observe — an agent told to read a hostile
  guide may act on it anyway, as with a hostile feature document (T2) — and a hostile
  guide can mislead the person, as a hostile `description:` can (F-101 T2); the source
  project is named.
- **T9 — The guide says more than the person meant.** Written from the plan; read by the
  person; refused with a credential-shaped line.
- **T10 — A check that is not blind, or not run.** The fixed block; the person is told
  how it ran. Doctrine only.
- **T11 — A partial export leaves out what the receiver needed.** Not known travels; a
  link overrides a scope; what stays is named with its scope at every export.
- **T12 — A child or related topic leaves unread.** As T4.
- **T13 — A scope decided elsewhere steers this project.** Stripped on export, dropped on
  import. AC32.
- **T14 — A seal as another project's authority.** A sealed module makes this project's
  `check` fail on the receiver's own edits. Mitigations: the import refuses it without
  the person's assent (FS35); the seal covers what the module added, never a row the
  receiver held, their state, placement or headers (FS31, FS34); a module can be removed
  once the receiver's pointers at its rows are undone (FS38). Residual, declared: R10
  gives no way to keep the knowledge and drop the seal.
- **T15 — A forged update.** A bundle naming the same folder and module with a higher
  version replaces sealed rows. Nothing authenticates an origin. Mitigations: an update is
  an import the person asked for; the output says from which version to which and counts
  what changes; the blind check is the exporter's, not a defence here. Residual, declared
  and not small: whoever can hand the receiver a folder can rewrite a sealed module. The
  owner accepts it for now and names signing and verifying a module as possible later
  work, outside this unit (R12).
- **T16 — The register altered.** It lives on the receiver's disk; who can edit a topic
  can edit it. `check` detects a row that disagrees with it, not a register rewritten to
  agree. Residual, declared: the seal is evidence against accident and against an agent,
  not against the receiver.
- **T17 — Rows added and not reconciled.** After placing, a contradiction may sit as two
  `OK` rows, and a contest the module held with a row the receiver had is not imported.
  Mitigations: the placing command names the added rows and each pair it left; the
  reconciling is owed in the same act. Residual, declared: nothing in the ledger records
  that it was done, and this unit adds no counter for it (r78).
- **T18 — Removal or update deletes the receiver's knowledge.** Both touch only rows the
  module added, never one the receiver held (FS31); removal refuses while a local row
  points at them, keeps a topic that holds anything of the receiver's, and can be read
  before it is run (FS38); an update never removes a row.
- **T19 — A ruling crosses with its authority through placing or an update.** F-083's
  conversion runs only on topics an import writes. Mitigation: it runs on every topic of
  a module before it waits, lands or updates (FS27, P12, AC44); a ruling it cannot carry
  refuses the import as today.
- **T20 — A module claims a row the receiver holds.** An id is computable from a
  document's path, span and quantity, so a bundle can carry any id. Mitigation: a row
  already here is never changed, sealed, updated or removed by a module (FS31, AC45);
  two modules cannot own one row.
- **Withdrawn protection.** F-102 and F-101 refuse a feature document in a bundle: now
  set aside only (T1). `portability.md` §3's "never overwrites a topic" and "never
  deletes": now a topic of a named module may gain rows on the agent's command, and a
  module's own rows may be replaced or removed. Populations the old rule covered: the
  receiver's own rows — still never touched (FS31); the receiver's own topics — they gain
  rows only on the agent's placing command.

## Action Plan

Started on the owner's word (R18), after the design's approval (R17). Branch `claude/f109-module-export`.
Three increments, each releasable.
1. [x] RED for increment 1 (41 tests, 35 red before the code); [x] for increments 2 and 3 (tests written first in each part, Diary); unit criteria in kb `test_claim_ledger.py`, AC26 in
   `test_skill_invariants.py`; probe `after` red (it is, 36 assertions); replays under
   today's text.
2. [x] Increment 1, what a module carries: FS1–FS13, FS20–FS25 (2026-12-02; the
   doctrine's steps FS7, FS12 and FS24 are text in `memory.md`, their replays AC12, AC13,
   AC31 and AC33 still to run).
3. [x] Increment 2, the guide and the blind check: FS14–FS19, FS26 (2026-12-03; FS17's
   sealed-or-free and waiting topics, and FS26's identity of a module, come with the
   register of increment 3; the replays AC21 and AC22 still to run).
4. [x] Increment 3, landing, seal, update: FS27–FS38 (2026-12-03, in two parts: landing
   FS27–FS33; seal, update and removal FS34–FS38; the replays AC36 and AC41 still to run).
5. [x] Doctrine; copies ×3; manifests ×4; replays run (2026-12-03,
   `harness_module_export/replay/RESULTS.md`: the criteria its file judged, green
   under the new text as the analysis states them; which were red under 1.58.0 is
   said there).
6. [x] r68–r79; ADR; Component Map; derived documents; READMEs; CHANGELOG; batteries;
   probe `after` green; E2E and merge-review documents; closure review per increment.

## Test Strategy

Unit (AAA) beside the existing bundle tests, one test per criterion that is not a replay.
AC3 walks every reader of P9. Cross-version cases run the 1.58.0 validator from its tag.
AC12, AC13, AC21, AC22, AC31, AC33 and AC41 are text replays with a fresh agent, old text
against new (run 2026-12-03; not each came red under the old text —
`harness_module_export/replay/RESULTS.md` says which). Batteries: `python -m unittest discover -s scripts -p
"test_*.py"` in each of the four skill directories; `node scripts/test_clients.js`.

`harness_module_export/probe.sh <validator> <empty dir> [today|after]` asserts every line
and exits with the number of failures. On 1.58.0: `today` 59 of 59, `after` 36 red (run
2026-12-02). After implementation `after` is green (0 red, 2026-12-03); `today` stays as the
record of 1.58.0 and is run against that tag only, since this unit changes what
it asserts.

Probes on real projects (`harness_module_export/links.py`, and a count over this
repository, 2026-11-30 and 2026-12-02). In the owner's knowledge project, six guides:
exporting its rulebook topic links one guide — the exporter's own procedure — and none
through `topics:`; the guide a receiver would need has no link. So links alone are neither
complete nor exact (FS7, FS21). In this repository, 117 analyses and ADRs: by file name
alone an analysis reaches almost nothing, because analyses name each other by unit id;
with both, one step carries 2 to 5 documents, two steps 6 to 9, no limit about 50 (FS2).

## Diary / Current State

**2026-12-03 — unit closure: replays, ADR, READMEs, E2E (R21).** The eight replays the
analysis owed were run: criteria and fixtures committed first (`77399f1`), thirteen
fresh agents, 1.58.0's text against this unit's
(`harness_module_export/replay/RESULTS.md`). Under the new text every criterion the
criteria file judged is green as the analysis states it (AC22's "exports into a new
folder" was a premise of its scenario, not judged). Red under 1.58.0 and green now: AC12, AC13, AC31, AC33, AC36, AC41's
placing. Green under both, so not shown to come from the text: AC21's three parts as the
scenario put them, AC22's stop after three rounds and its account to the person, AC41's
telling of the guide, its refusal of the guide's commands and its report of rows. One
clause the criteria file added to AC13 (no other guide required) is red under the new
text: two agents required a second guide by the rule "yes or unsure: require" and a
third proposed to; the
clause stays as written, the rule as designed, the question goes to the owner. No
doctrine was changed after the runs. ADR written: `architecture/ADR_2026-12-03_module_landing.md`.
The knowledge package's README says how a module lands, is sealed, updated and removed;
the code package's README gains one bullet on modules. The marketing and course READMEs
are not edited, against the Impact row's `README.md` ×4: neither has a feature bullet on
portable knowledge to amend, and their release notes are written from the CHANGELOG at
release.
`E2E_TEST_module_export.md` covers the three increments (S1-S20, R1-R7). The probe's
`today` mode stays as the record of 1.58.0 and is run against that tag only.
Closure review of these documents and of the replay judgements: FAIL -> PASS in three
rounds (`audit/reviews/REVIEW_LOG.md`, row of 2026-12-03 for the unit closure); the
reviewer re-judged every replay cell from the raw answers. `MERGE_REVIEW_module_export.md`
written after it, read by no reviewer. Unit closed; merge and release are the owner's.

**2026-12-03 — increment 3, second part: seal, update, removal (R20).** TDD: 43 tests
written first in `test_claim_ledger.py` (`TL_F109_Seal`, `TL_F109_Update`,
`TL_F109_Remove`, `TL_F109_SealDoctrine`), all red, then the code. `export --sealed`
writes bundle version 4 with `sealed: true`; `import` refuses a sealed bundle without
`--sealed-ok` and says what a seal means; `kb_seal_errors` joins what `graph` fails on
(`kb_ledger_errors`), so a placement, an update and a removal are judged with the seals.
The register's fingerprint of a row now covers claim, validity, quantity and provenance,
its sources held apart as a set the row must still contain (FS34: a source may be
appended). `kb_update_plan` is the update of FS37; `kb_cmd_remove` the removal of FS38.
The blind check's step for an earlier version is back in the fixed block, with the
`--sealed-ok` a scratch project needs. Choices made in the code, for the review to
weigh: an update writes, checks and puts back, as the placement does (same residual
as `kb_cmd_place` in `audit/known_defects.md`); a bundle marked version 4 with no
`sealed:` line is imported as free; a new version's module guide replaces the set-aside
one only when that copy is still as it landed; a withdrawn row stays under the seal of
the version that brought it; removal deletes an artifact the module wrote only when no
row that stays cites it, no corpus note that stays names it and its bytes are as they
landed; a carried guide still set aside goes with the module unless another module
brought it too. The two warnings the first part's review left (a line separator inside
a header line; a tombstone that cannot follow its target) are fixed here and taken out
of `audit/known_defects.md`. Two older tests took bundle version 4 as "newer than this
skill": they now use 5.
After the closure review's first round (FAIL): `export --no-guides --sealed` refuses, as
FS11 says; the removal leaves a set-aside file another module here brought too, and a
carried guide that is not the copy this module wrote; a tombstone the module created
goes by the rule of any topic it created; the removal says `removed` only after the
check, and its plan names each row and artifact; an update refuses up front over a
ledger that already fails, says when a row held here reads differently, and replaces a
feature document the earlier version set aside when it is as it landed and no other
module holds it; a register whose topic entries are of another shape is not a register.
Kept, declared in `audit/known_defects.md`: the removal trusts the register (T16's
residual reaches deletion: the plan is what the person sees first), and an unnamed
bundle's header line broken by a line separator, written as it is.
Closure review, round 2: PASS WITH WARNINGS (`audit/reviews/REVIEW_LOG.md`, row of
2026-12-03 for the second part). Left open and declared: four criteria legs without a
test (AC10, AC37, AC40, AC45 — the log row names each), and a feature document two
modules share, not replaced on update (`audit/known_defects.md`).

**2026-12-03 — increment 3, first part: landing (R20).** TDD: 30 tests written first in
kb `test_claim_ledger.py` (all red), then the code in the four copies — `kb_land_plan`,
`kb_land_rows`, `kb_resolve_links`, the register (`kb_register_load`, `kb_registers`),
`kb_cmd_place`, `kb_cmd_origin`; in the core, the orientation line reads the register.
Probe `after`: `[H]`, `[K]`, `[N]`, `[O]` green; `[L]` and `[M]` stay red for the seal
and the update. Built as designed, with these choices the design left open, each to be
read by the closure review:
- the register is `REGISTER.json` in the module's folder, and a waiting topic's copy
  sits in `waiting/` beside it; the credential scan reads the waiting copies;
- a tombstone whose redirect leads to no topic here is **not imported** and is named:
  FS28 says a link is dropped, and a tombstone with its redirect dropped is a graph
  error — the one way to keep the receiver's graph clean;
- a contest with a row held here is left out only when the held row does not already
  name the module's row back; when it does, the pointer is kept (the rule of F-083);
- `imported place` writes the files, runs the checks `graph` runs, and puts every file
  back when they fail — the check reads the project as a whole, so the result is judged
  in place. An interruption between the write and the check would leave the files
  written (`audit/known_defects.md`);
- until the update exists (second part), a module registered here in another version
  refuses the import; the same version changes nothing and says so;
- names read from a bundle or a register are printed only in their strict form (an id of
  twelve hex digits, a topic name, a module name); anything else is replaced by fixed words.
After the closure review's first round (FAIL, `REVIEW_LOG.md`): a tombstone that
redirects to a module topic that waits now waits with it and lands, under its own name,
when that topic is placed — it used to crash the import; the register records what FS27
names (the artifacts the module wrote, its guides and snapshots, its set-aside files
found already there, its waiting copies) — it held only two of them; a topic's header is
edited where it is read, so a file of mixed line endings has its links resolved; a
module's topic whose name is no topic name refuses the import, and so do two topics of
one name in a module; a row the module carries in two topics lands once; a placement in
a project whose ledger already fails refuses before writing and says the errors are not
its own; a dry run says `would land`. What changes for a bundle with no module name is
the link resolution of FS28 and its one consequence, the tombstone above; a topic whose
header never closes is written as it is, with a note.
Closure review, round 2: PASS WITH WARNINGS (`audit/reviews/REVIEW_LOG.md`, row of
2026-12-03); two of its warnings are kept in `audit/known_defects.md` for the second part.
Three tests of increment 2 changed with the behaviour: a second import of the same
version now says the module is already here; the two cases of a guide found already
set aside are reached with no register, as an earlier version of the skill left them.

**2026-11-30 — opened and analysed; design review FAIL → PASS** (`REVIEW_LOG.md`).
Feature documents and needed guides (R1, R2).

**2026-12-02 — three increments by the owner, each reviewed FAIL → PASS**
(`REVIEW_LOG.md`, two rows): the module note and the blind check (R3); a partial export
carrying only what pertains (R4, R5).

**2026-12-02 — the owner redirected the design (R6–R11); this document was rewritten
whole.** What surrounds a selection is shown already selected, second-step documents,
spikes and feature Visions included (R6, R7). The note is a guide for importing or
updating a module (R8). A module can be sealed and updated,
inside this unit (R9); sealed unless the person says otherwise, never unsealed, an export
without a guide warns (R10). An imported topic is merged into the receiver's graph and
the seal is on rows (R11), which replaces two things the earlier reviews passed: links
dropped in the bundle's copy, and import as a copy of files.
The earlier reviews do not cover parts B (as changed), C, D and E: a full design review
is owed.

**2026-12-02 — the owner settled every open question (R12, R13) and added three cases to
removal (R14).** Accepted as designed: the origin of a module is not authenticated, for
now; links resolve on import; a topic whose name exists waits for the agent's judgement;
a row the receiver held stays theirs; the blind check's full cost; the command adds no
child and writes a free bundle unless told; the guide scope's three values and its
question; a withdrawn row is kept; a
ruling arrives as today; feature documents stay set aside; the orientation names modules
and the agent asks a row's origin. Removal now says what happens to a topic the module
created and to a guide in force, and can be read before it is run. No question is open.

**2026-12-02 — full design review: FAIL → PASS** (`REVIEW_LOG.md`, third row of this
date). It changed how a module lands: rulings converted before anything waits; topics
whose rows point at each other wait and are placed together; a row the receiver held
stays theirs; a contest with such a row is named, not imported; no counter and no hook.
The R12–R14 changes were reviewed on their own, PASS (`REVIEW_LOG.md`, fourth row of
this date).

**2026-12-02 — the module guide made lighter (R16).** Four sections instead of five; the
receiver's agent reads it and tells the person, and carries out nothing on its word — the
commands now say what there is to do. This replaces what R8 and R13 (point 10) had
accepted, restores the guide as a text read as data, and takes out of T8 the agent
acting on a person's yes to another project's steps. Reviewed on its own, PASS
(`REVIEW_LOG.md`, fifth row of this date).

**2026-12-03 — increment 2, closure review: FAIL → PASS** (`REVIEW_LOG.md`). One
blocker: the orientation line told the agent what to do with a module's guide, and the
r78 row had been worded to fit — against FS17 ("names only") and the wording the owner
accepted (R15). The line now names module, version and project and nothing else; r78
says so; the duty to tell the person stays in `memory.md` and in the import's line.
Corrected with it: a module's name, its version and the source project's folder are
bounded (an unbounded one crashed the import after files were written); the export
judges the guide as it travels, as the import does; a dry run no longer says a guide
was set aside; the link test runs on Windows through a junction. The fixed block's
step for an earlier version is taken out until increment 3 builds the update — FS18's
"imports the earlier one first" comes back with it. Kept open, declared: the replays
AC21 and AC22 are owed before the unit closes (the CHANGELOG lines on the guide and
the blind check describe agent behaviour no command observes); set-aside guide files
are still outside the credential walk (`audit/known_defects.md`, found 2026-11-30).

**2026-12-03 — increment 2 implemented (R19).** TDD: 25 tests written first in kb
`test_claim_ledger.py`, all red, then the code — `--guide`, `--module`,
`--module-version`; the guide judged by one function on both sides and carried in the
manifest after its own lines; set aside under `reference/.imported/modules/`; the
orientation's module lines; the credential walk — in the four copies. Doctrine in
`memory.md` (the guide, the blind check and its fixed block, the imported guide) and
`review.md` (the checking role's floor), `portability.md`; rulings r70, r71, r78.
Deviations from the design, none of behaviour: `kb_export_plan` is not built as a
function — the printed plan is what the guide is written from; AC26 is tested in the
kb lens, the drift test holding `memory.md` equal in the four. Left to increment 3,
with the register: sealed or free and the waiting topics in the orientation line
(FS17 names only modules that brought a guide until then), a module's identity and
update (a different guide of the same module is skipped and named, not replaced).
Fixed on the way, its line deleted from `audit/known_defects.md`: the refusal of a
claim citing the set-aside place now compares without case.

**2026-12-02 — increment 1, closure review: FAIL → PASS** (`REVIEW_LOG.md`, sixth row of
this date). The reviewer attacked the import with hostile bundles and found it sound, and
found five things short of the design: the receiver was never given a needed guide's
reason; the line telling that a carried guide names a document left behind was printed
only on a feature export; FS2 had been reworded in the diff to match the code — it is
back to the approved text, and a spike or feature Vision the analysis names travels with
it; the agent's step for a needed guide marked personal was in no doctrine; eight
criteria had no test. All corrected, with 27 more tests. Recorded apart in round 2 and
kept in `audit/known_defects.md`: the refusal of a claim citing the set-aside place
compares case-sensitively; a guide whose header never closes now refuses every export
of its project, which 1.58.0 carried as it was (in the CHANGELOG; no ruling yet).

**2026-12-02 — increment 1 implemented (R18).** TDD: 41 tests written first in kb
`test_claim_ledger.py` (35 red), then the code — `kb_feature_closure`, `kb_feature_path`,
`kb_document_links`, `kb_module_guides`, `kb_guide_scope`, `kb_export_left_behind`,
`kb_feature_aside_plan`, `--features`, `--with`, `--require`, `--plan`, `record
applies=`, the empty-folder rule, bundle version 3 — in the four copies. Doctrine in
`memory.md`, `guides.md`, `portability.md`; rulings r68, r69, r72, r73, r74 written. Not
in this increment: the module's name and guide, the blind check, landing, seal, update
(increments 2 and 3) — the probe's `after` mode keeps 20 assertions red for them. A
fixture error found in the probe on the way: case `[J]`'s relation was never written
into the row, so its two assertions passed for the wrong reason; fixed, and the claim
they back (a relation to a topic that stays is carried and checked by nothing) holds.

**2026-12-02 — design approved by the owner (R17).** The analysis the owner asked for is
complete. Implementation started the same day, on the owner's word (R18).
