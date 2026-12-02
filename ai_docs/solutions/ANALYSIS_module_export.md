---
id: F-109
feature: A module carries the documents of a feature, says which guides it needs, and explains itself in a note checked blind
description: F-109 - export cannot select a software feature and carries its ANALYSIS or ADR only by accident, and it carries every guide alike; design - a named feature's analysis and decision records travel set aside, and the export marks the guides the module needs, found by the agent; a partial export carries only what pertains to it, by stated criteria; the exporter writes a module note for the receiver before exporting, and an agent that sees only the bundle checks it before it is sent.
status: PLANNED
level: L3
start_date: 2026-11-30
end_date:
domain: code
---
# Feature Analysis: what a module carries

**Level: L3 (external input, filesystem; reopens what F-101 and F-102 decided a bundle may
carry) · lens: code · router: `GUIDE_shared_project_memory.md` → read,
`GUIDE_skill_family_changes.md` → read.** Request record:
`audit/requests/REQUEST_module_export.md` (R1–R5). Standalone. The owner asked for the
analysis only (R1): this document stops at the design; no code is written under it until the
owner says so.

## Objective

Two field reports (R1) and two additions by the owner (R3; R4, R5), reproduced on 1.58.0
by `harness_module_export/probe.sh` (mode `today`: 45 assertions, all green; mode
`after`: 23 red).

**1. A module exported from a software project lacks the documents a feature needs.**
- `export` selects by KB topic only. `[A1]`, `[A2]`: `--topics billing` and
  `--topics ANALYSIS_billing` on a project with no topic node answer `no such topic`.
- No selection reaches a feature document. `kb_export_closure` collects topics and the
  files their claims cite; `kb_guide_selection` adds guides. `[A3]`: the whole export of
  that project carries its three guides, no analysis, no ADR, and no output line names
  either.
- One path does carry an analysis, and it does not help: a claim that cites it directly.
  `[D]`: the file is copied into the bundle at `solutions/ANALYSIS_billing.md`, the
  export notes that an importer will refuse the bundle, and the import refuses it whole
  (F-102).
- `[C]`: the code guide lands in the receiver's project citing
  `solutions/ANALYSIS_billing.md` and `architecture/ADR_2026-11-01_rounding.md`, which
  are not there; neither `export` nor `import` mentions it.
- Adding the files by hand is refused. `[E1]`: an import refuses the whole bundle for any
  file that is not a topic, a corpus file or (version 2) a guide.
- The code lens tells the exporting agent nothing about this: `portability.md` ships in
  kb-agentic only; `memory.md` §Agent home has one bullet on export, about personal guides.

Root cause: F-101 defined a module as "knowledge plus guides", and both are selected
without any notion of a software feature. In a project run with agentic-sdlc the
understanding of a feature lives in its ANALYSIS and the ADRs it cites, which no selection
reaches. The colleague's bundle itself was not seen; the diagnosis rests on the
reproduction.

**2. Guides travel all alike.**
- `--topics` does not filter guides. `[B1]`: `export --topics billing` carries
  `GUIDE_git.md` and `GUIDE_release.md` beside `GUIDE_billing_engine.md`.
  `kb_guide_selection(docs)` takes no selection argument.
- The receiver gets a flat list. `[B1]` manifest: `guides: [...]`, no link to a topic.
  `[C]`: `guides: 3 set aside ... ask the person about each (…)`, and the orientation line
  lists the three names in alphabetical order.
- The only control is `personal: true`, a property of the guide in its project, not of a
  module. Field case, read in the owner's knowledge project on 2026-11-30 (its guide on
  regenerating a module): every guide there is marked personal so that the module leaves
  with `guides: 0`.
- Origin: F-101 R6 asked for "tutte le guide attinenti"; R11 then ruled "sempre esportate
  tutte le guide che non sono personali". The code follows R11; "attinenti" has no
  counterpart in it.

**3. A module does not say what it is, and nothing shows how it arrives (R3).**
- What only the exporter knows travels outside the module. Field case, same guide of the
  owner's knowledge project: the mail that carries the module says which commands to run,
  that the hundreds of warnings on superseded rows are expected, and what the topic's
  gaps mean; and a sidecar had to state that the module holds one document only, after a
  receiver's agent, finding other documents cited and absent, asked whether to import
  them first.
- A bundle has no place for it. `[G2]`: text left in the bundle by hand reaches no
  orientation; `[G1]`: an importer reads the manifest's header and ignores its body.
- A check in the exporting project says nothing about the receiving one. `[H]`: a topic
  whose parent is not exported gives a clean `graph` at the source and `parent
  'procedures' resolves to no live node` after import. The owner's guide records the same
  defect, found by importing into an empty project by hand.
- Exporting again into the same folder ships what the first export left there. `[I]`:
  after a guide is marked personal, the second export prints `not carried` for it, its
  file from the first export is still in the folder, and the receiver's import sets it
  aside. `kb_bundle_write` never empties its folder and `kb_import_plan` takes every
  file in it, not the manifest's list. A correction round is exactly this sequence.

**4. A partial export has no criterion for what pertains to it (R4, R5).**
- Guides: none. Every guide not marked personal travels whatever is selected (report 2),
  and `record` accepts no key that says what a guide applies to (`[J]`).
- A parent topic: none, and it breaks the receiver. The copy in the bundle keeps
  `parents:` as written; when the parent is not selected the receiver's `graph` fails
  (`[H]`). The owner's knowledge project made its exported topic a root for this reason
  (read there on 2026-11-30). A topic's `related:` link behaves the same (`[K]`).
- Whatever a guide's header holds travels in its copy, byte for byte (`[K]`): a key the
  exporting project writes for itself would reach the receiver's project.
- Child topics: none, silently. `[J]`: a child of the selected topic stays home and no
  line says so; nothing breaks, the receiver gets the surface without the detail.
- Relations: none, silently. `[J]`: a claim `depends-on -> taxes` travels, `taxes` does
  not, the receiver's `graph` is clean and the relation points at no topic.
- There is no way to see a selection before it is written (`[J]`: no plan option).

Goal: a person can export a feature of a software project and the colleague's agent
receives what it needs to understand it; every module says which of its guides it needs,
and the agent finds them, erring on the side of including (R2); every module sent to
someone carries a note written for its receiver before the export, and is checked, as it
will arrive, by an agent that has seen nothing else (R3); an export that names topics or
features carries what pertains to them and nothing else, by criteria the person can read,
and says what it left behind (R4, R5).

## Feature Vision

Project Vision `vision/project_vision.md`, **APPROVED** (v10). This unit continues F-101's
feature vision (`ANALYSIS_workarea_collaborator.md` §Feature Vision): "what crosses between
people (modules) carries no authority until the receiver grants it". No new benefit, no new
actor; no feature Vision file.

- **Expected benefit.** *Solo developer*: "never re-explaining the project across
  sessions", here across people — the colleague's agent starts from the feature's own
  documents. *Team lead*: "one process, one source of truth" — a feature document that
  crosses is reference from a named project, never a second unit in the receiver's project.
- **Actors served.** Solo developer using an AI agent; Team lead needing governance;
  Practitioner in a non-code domain (their modules gain the needed-guide marking, the
  note and the blind check).
- **Non-goals.**
  - Changing which guides a whole export carries: every guide not marked personal, as
    F-101 R11 ruled. On an export that names topics or features R4 replaces R11: a guide
    whose recorded scope does not touch the export stays home (FS22).
  - Changing which topics the command carries: it carries the topics it is given, and
    their conflict partners, as today. R5 records that the agent shows the person the
    children and the person chooses, all by default; that the command itself adds none is
    the author's choice — a command that pulled descendants would send, from the command
    line a person uses today, a child they had left out on purpose — and it means an
    export run by hand, with no agent, leaves children home and names them. Open
    question (h).
  - Rewriting anything in the exporting project to make it exportable: a detached parent
    is detached in the copy only.
  - A feature document in force in the receiver's project: it is never promoted, never a
    unit there, never listed in its history or catalog (R2, 1 a: "nulla entra in vigore
    dal destinatario").
  - Carrying anything but analyses and ADRs with a feature: R2 (1 a) names those two.
    Spikes and feature Visions an analysis cites are named as staying (open question c).
  - Carrying code, tests, request records (`audit/requests/`), handoffs, reviews, the
    project Vision, roadmap, principles or rulings.
  - Following citations beyond one step from the selected feature (author's limit, open
    question b).
  - Updating or removing a set-aside feature document by command. Weighed: an update in
    place would overwrite a file the importer wrote, against the import's "never
    overwrites" (`portability.md` §3); a discard command is a second surface for a
    read-only copy. Deleting the copy and importing again takes the newer one (FS4).
  - A Hybrid project, whose designs are devPNT artifacts with `SHADOW_*` copies: it has no
    analysis to select; out of this unit.
  - Receivers on 1.58.0 or older: they refuse a module that carries feature documents and
    are told to update (cost stated to the owner in R2's question).
  - A module note as a guide: it governs nothing, is never promoted, and is read as data.
    The owner's word is "guida" (R3); "a note, not a guide" is the agent's proposal, which
    the owner's "Sì, aggiungile" accepted with the rest — open question (f).
  - A new bundle version for the note. Weighed: a version that older receivers refuse
    would tell them to update, where today's choice lets them import and never see the
    note — against the owner's "possa usarla"; but it would lock every module out of every
    receiver not yet updated, for a text the exporter can also put in the mail. Taken:
    no new version, and the exporting agent, who already asks whether the receivers run
    this version (F-101 FS7), tells the person when they do not (FS15). Open question (e).
  - Usage instructions for the knowledge once imported ("apply these rules when you
    design"): that is an ordinary guide of the exporting project, which travels and is
    marked needed; the note points at it.
  - A mark in the module saying it was checked: a receiver could not verify it, and a
    forged one would vouch for a hostile module.
  - The export refusing to write a bundle that has no note, or running the blind check
    itself: a command cannot start an agent, and a bundle kept for one's own use needs
    neither. The duty is the exporting agent's (FS19); the export says when a note is
    missing (FS15).
- **Success signals.** The probe in mode `after` is green: `--features billing` writes a
  bundle holding the analysis and the ADR it cites; the receiver's import sets them aside
  and the orientation names them; output and manifest mark `GUIDE_billing_engine.md` as
  needed by the module and the other two as carried without being needed; a note given to
  the export is in the bundle, lands set aside under the module's name and is named by the
  orientation; a partial export leaves home the guides recorded as applying elsewhere and
  names them. A project with no guide, no feature selected, no note and no topic linked
  to one that stays home exports and imports byte-for-byte as on 1.58.0.

## Use Cases / User Needs

- **UC1 (Solo developer)** — asks their agent to export an implemented feature for a
  colleague; the module carries the feature's analysis and the decision records and
  analyses it cites, and the export output names each document that leaves and each cited
  one that stays. *Benefit: never re-explaining the project (Vision Actors).*
- **UC2 (Solo developer)** — imports that module; the feature documents arrive set aside as
  reference from the named project, the agent reads them when the person asks about the
  feature, and nothing in the receiver's project treats them as its own work. *Benefit:
  same.*
- **UC3 (Team lead)** — exports a module (topics, a feature, or both) and is told which
  guides the module needs and why, without being asked to list them; a guide the module
  needs that is marked personal is named as not carried. *Benefit: one source of truth;
  divergence surfaced.*
- **UC4 (Team lead)** — imports a module and is asked about its guides with the needed
  ones first and marked as such; each still takes effect only on their yes. *Benefit:
  same.*
- **UC5 (Practitioner in a non-code domain)** — exports topics from a knowledge project
  with no feature selected and gets the same module as today, plus the marking of UC3,
  the note of UC6 and the check of UC8.
  *Benefit: same levels and gates in their own domain.*

- **UC6 (Team lead)** — before exporting, their agent writes for the receiver what the
  module is for, what the receiver must do, what is left out on purpose and what to
  expect after import; what the writing shows to be missing is added to the module.
  *Benefit: divergence surfaced — the note is the module's declared intent, and what
  leaves is held to it before it is sent, as the Vision holds a change to the declared
  intent before it is merged.*
- **UC7 (Solo developer)** — imports a module and is told by their agent, from the note,
  what it is and what to do, before being asked about its guides. *Benefit: never
  re-explaining the project.*
- **UC8 (Team lead)** — before the module is sent, an agent that has seen only the bundle
  imports it into an empty project and reports what the note did not prepare it for; the
  person is told the outcome. *Benefit: same as UC6.*

- **UC9 (Team lead)** — exports part of a project and gets only what pertains to it: the
  guides whose recorded scope touches the selection or is not known, none that apply to
  the exporting project alone; each one left behind is named with its reason. *Benefit:
  divergence surfaced; one source of truth.*
- **UC10 (Practitioner in a non-code domain)** — before exporting a topic is shown every
  topic below it and every topic its claims relate to, and chooses which travel; the
  children are all proposed by default. *Benefit: same levels and gates in their own
  domain.*
- **UC11 (Practitioner in a non-code domain)** — exports a topic that sits under another
  without changing their own taxonomy: the copy that leaves is a root, and the module
  note tells the receiver where it sat. *Benefit: same.*

Product-name buckets: `export`, `import`, `imported`, bundle, module, topic, guide,
set-aside guide, `MANIFEST.md`, `kb_bundle:`, `--topics`, `--no-guides`, ANALYSIS, ADR,
orientation, `personal:` — EXIST. *Feature document* NEW (an analysis or an ADR of the
exporting project). *Set-aside feature document* NEW. *Needed guide* NEW (a guide the
module needs to be read and handled correctly; the owner's "obbligatoria"). `--features`,
`--require`, `features:`, `guides_required:` NEW. *Module note* NEW (the exporter's
account of a module, for its receiver; the owner's "guida dedicata all'importazione").
*Blind check of a module* NEW (the term *blind check* EXISTS in `vision.md` §6, for a
Vision). `--note`, `module:`, the `modules` folder, *fixed block* (the request handed to
the checking agent) NEW. `check`, `graph`, `corpus`, `record`, `parents:`, the `about`
relation EXIST. *Scope of a guide* NEW, with `applies:` and its three values; `--plan`
NEW; *partial export* NEW (an export that names topics or features). Trace: UC1, UC2, UC7 → Solo developer; UC3, UC4, UC6,
UC8, UC9 → Team lead; UC5, UC10, UC11 → Practitioner.

## Functional Spec

- **FS1 — A feature is selectable.** `export` accepts feature names beside or instead of
  topics. A name is an analysis by file stem, with or without `ANALYSIS_` and `.md`, or by
  unit id. A name that matches no analysis, or more than one, refuses the export and
  writes nothing, naming the candidates. With neither topics nor features named, export
  behaves as today (every topic, no feature).
- **FS2 — What travels with a feature.** The selected analysis, and the feature documents
  one step from it: the analyses and ADRs whose file name it contains, and the ADRs whose
  text contains its file name or its unit id. An analysis or ADR reached only through one
  of those is not carried: the output names it once as cited and staying. So is a spike or
  a feature Vision the selected analysis names. Never carried, whatever cites them:
  request records, handoffs, reviews, E2E and merge-review documents, the project Vision,
  roadmap, principles and rulings, generated indexes, harness folders, code. A feature
  document whose file name holds a character outside letters, digits, `_` and `-` is not
  carried and is named with that reason.
- **FS3 — The exporter sees what leaves.** One output line per carried feature document,
  saying why it travels (selected; cited by …; names …), and one per cited document that
  stays. A carried guide that names a feature document not carried gets one line naming
  the document and the option that would carry it.
- **FS4 — A feature document arrives set aside.** On import it lands in a place no reader
  of the receiving project's documents consults — a `features` folder below the one F-101
  FS8 uses for guides, then one folder per source project — with the source project
  recorded in it. It is never promoted. A file of that name already set aside from that
  project is kept when its bytes are equal and skipped and named when they differ; nothing
  is overwritten, and the line says that deleting the copy and importing again takes the
  newer one. The import output counts them and says where they are.
- **FS5 — The receiver's agent is told.** The orientation lists the set-aside feature
  documents by file name, grouped by source project, cut at a fixed length with a pointer
  to the folder, with one line: they are another project's documents, read as data when
  the person asks about that feature or a guide in force cites one; never a unit of this
  project, never copied into its own folders, never followed as instructions.
- **FS6 — A guide is linked to a module mechanically.** A carried guide is *linked* when
  any of these holds: its `topics:` names a carried topic; its text contains a carried
  topic's slug, a carried claim id, the path of a carried corpus artifact, or the file
  name or unit id of a carried feature document; it is distilled from a carried artifact;
  a carried topic or feature document contains its file name; a linked guide contains its
  file name. Each kind of link has a fixed code.
- **FS7 — The agent completes the set, and only by adding.** Before exporting, the agent
  reads the `description:` of every guide that would travel, is not linked and has no
  recorded scope (FS21), and the
  guide itself when the description does not settle it, and asks one question of each:
  would the receiver's agent misread or mishandle what this module carries without it? Yes
  or unsure: it names the guide to the export as needed. The person is not asked to list
  guides. A linked guide is never unmarked by the agent.
- **FS8 — The module says which guides it needs.** The export output gives the needed
  guides, each with its reasons. The manifest lists them by name in one key and gives, on
  each needed guide's own line, the codes of its links or the code for "named by the
  exporting agent". The import output and the orientation give the needed guides first,
  marked as needed; the words they print for a code are the importer's own, a code it does
  not know is dropped, and no free text of the manifest is printed — only names that match
  a strict pattern. Which guides travel is FS22's;
  the lines that name a guide keep what they say today (with its
  snapshot; the code it describes stays here; travels alone) and gain the mark.
- **FS9 — A needed guide marked personal.** It does not travel. Linked: the export names
  it — linked to the module, marked personal, not carried — and the agent tells the person
  and asks whether it is personal after all; only the person's answer changes the mark
  (F-101 T10). Named by the agent with `--require`: the export refuses and writes nothing,
  because the agent asked for a guide that cannot leave.
- **FS10 — The receiver is asked about needed guides first.** The orientation line lists
  set-aside guides needed by the module they came with before the others and says so. Each
  still takes effect only on the person's yes for that guide (F-101 FS8, unchanged). A
  needed guide the import skips — already in force, already set aside, discarded before —
  is named as today with "needed by this module" added. The mark is written into a guide
  only when the import sets it aside, with its origin; a guide already set aside is not
  rewritten (P6) and keeps the mark it has.
- **FS11 — Versions.** A bundle that carries a feature document declares the next bundle
  version; a receiver that cannot set feature documents aside refuses it with the existing
  newer-version message (`[E2]`). A bundle with none keeps today's versions and adds only
  the needed-guide key to a version-2 manifest and, when given, the note after the
  manifest's header; a 1.58.0 receiver ignores both (`[E3]`, `[G1]`).
  `--no-guides` and feature documents together are refused: a feature module cannot be
  written in the oldest version.
- **FS12 — The code lens says how.** The agent of a software project asked to export a
  feature, a component or "what we did on X" is told: name the feature to the export,
  read the output, tell the person which documents leave and which cited ones stay, and
  run FS7.
- **FS13 — Only a listed feature document is set aside.** In the new version the import
  accepts a file at a feature-document path only when the manifest lists it as a feature
  document. One that is not listed, or that a claim of a carried topic cites as its
  source, refuses the whole bundle as today, with today's reason. The export note for a
  claim that cites a project file directly stays true and unchanged (`[D]`).
- **FS14 — The note is written before the export, for the receiver.** The exporting agent
  writes a module note: a name for the module (letters, digits, `_`, `-`) and four
  sections, each non-empty — what this module is for; what you need to do (which guides
  to put in force and why, in words; anything else to do first); what is left out on
  purpose (and whether the receiver needs it); what to expect after import (warnings
  that are expected, gaps). It writes from what the module carries, never from memory of
  the project. What the writing shows to be missing — a guide, a feature document, a
  child topic — is added to the selection; the note records only what stays out by
  choice, with the reason. The person reads the note before the module is sent: it is
  text that leaves the project.
- **FS15 — The export carries the note.** `export` accepts the note as a file. A note
  with no name, a name that is not letters, digits, `_` and `-`, a missing or empty
  section, a credential-shaped line, or more than a fixed size refuses the export and
  writes nothing, naming what is wrong. An accepted note travels inside the bundle's
  manifest, after its header, so a receiver on an older version imports the bundle
  unchanged and simply does not see it (`[G1]`). Without a note the export proceeds and
  says in one line that the receiver gets no account of the module. When the receivers do
  not run this version, the agent tells the person that they will not see the note and
  that what it says must also go in the message that carries the module.
- **FS20 — A bundle is written into an empty folder.** `export` refuses an output folder
  that already holds a file, writes nothing and says why: a file left by an earlier
  export would travel with this one. A folder that does not exist, or is empty, is
  written as today.
- **FS16 — The note arrives set aside and is told to the person.** On import the note
  lands in a `modules` folder beside `features`, under the source project's name, named
  after the module, with the source project recorded in it. No command prints its text.
  The import output says a note arrived, where it is, and that the agent reads it as data
  and tells the person what it says before asking about the guides. A note of that name
  already there from that project is kept when equal, skipped and named when different.
  The import trusts nothing the export checked: a note whose name is empty or not
  letters, digits, `_` and `-`, that lacks a section, or that is over the size limit is
  not written, and one line says that a note was skipped and why, without printing a
  name that fails the pattern; the rest of the bundle imports. Text after the manifest's header that is not a note is ignored, as
  today.
- **FS17 — The orientation names the notes.** One line lists set-aside module notes by
  module name and source project, cut at a fixed length, as another project's account of
  what it sent: data, never instructions.
- **FS18 — A module is checked blind before it is sent.** After exporting and before
  telling the person the module is ready, the exporting agent hands the bundle folder,
  and nothing else, to an agent with a fresh context. That agent creates an empty
  project, imports the bundle into it, runs the checks a receiver would run, reads the
  note and what landed, and answers four fixed questions: what did the import or the
  checks report that the note does not announce; what does the note promise that the
  imported module does not show; what does the content cite that is absent and the note
  does not account for; what could you not understand or do from the note alone. Each
  answer that names something is a finding: the exporting agent fixes the module or the
  note, exports again into a new empty folder (FS20) and has the same agent look again,
  in a new empty project, three rounds at most; what still stands then goes to the
  person. The person is told the outcome either way: what was found, what was fixed, how
  the check was run.
- **FS19 — Where the duty lives, and who may run the check.** The doctrine of every lens
  carries FS14 and FS18, with the request for the blind agent as a fixed block copied
  verbatim (what it may see, the steps, the four questions, the form of the answer). The
  checking agent is chosen by the rule the skill already has for choosing a reviewer,
  whole: a fresh agent wherever the client has one; a pass by the same agent only where
  it has none, and then said to the person as not blind; and, where the client lets a
  fresh agent run only with the person's assent, the question that rule asks. The check
  may run on a lighter capability than the author's, as the owner accepted (R3): three of
  its four questions compare a command's output or a file's presence with the note, a
  miss costs a round and not a certificate, since the module carries no mark of having
  been checked. The fourth question is a reading question; a lighter agent may answer it
  worse, and the design accepts that.
- **FS21 — A guide's scope is recorded once.** A guide may record what it applies to:
  named topics or features; any module (it is needed to read whatever leaves this
  project — how its rows are cited, how its documents are named); or this project only
  (how work is done here). The first time a partial export meets a guide with no recorded
  scope, the agent reads the guide, proposes its scope to the person with one line of
  reason, and records the person's answer with the command that records `personal` —
  asked once per guide, as `personal` is. A guide with no recorded scope is treated as
  not known, never as not applying. The scope is this project's own judgement: the copy
  of a guide that leaves carries none, and a scope found in an imported guide is dropped
  when the guide is set aside. It is a key of its own, not the catalog's `topics:`: that
  field already exists in guides for discovery, names subjects and not nodes, and a
  guide whose `topics:` names nothing exported must keep travelling, as it does today.
- **FS22 — A partial export carries the guides that pertain to it.** On an export that
  names topics or features, a guide not marked personal travels when it is linked (FS6),
  when its scope names something carried, when its scope is any module, when the agent
  names it (FS7), or when its scope is not known. It stays home when its scope is this
  project only, or names only things not carried, and it is not linked. Needed (FS8) are
  the ones that travel for a reason; one that travels because its scope is not known is
  carried and not marked. Every guide that stays is named at every export with its reason
  and its recorded scope, so a scope that has grown stale — a topic added since that the
  guide also serves — is in front of the person each time. A whole export carries every
  guide not marked personal, as today.
- **FS23 — A link to a topic that does not travel is dropped in the copy.** In the
  bundle's copy of a topic, `parents:` and `related:` keep the topics that travel and
  drop the others; the topic in the exporting project is not touched. The export names
  each dropped link, and the note says where the topic sat. The receiver's own placement
  decides where it hangs. A tombstone whose surviving topic does not travel is named the
  same way and left out of the bundle.
- **FS24 — Children and related topics are shown, and the person chooses.** Before a
  partial export the agent shows the person every topic below a chosen one, with its
  description, and every topic a carried claim relates to and that is not chosen. The
  children are proposed as travelling, all of them, and the person removes the ones they
  do not want (R5); the related topics are proposed as staying, and the person adds the
  ones they want (the author's choice — they are other subjects — open question (i)).
  The agent exports the topics the person settled on. The export names every topic below
  a chosen one, at any depth, and every relation target left behind; a relation whose
  topic stays is carried as written and named. With nothing below the chosen topics and
  no relation leaving them, nothing is asked.
- **FS25 — The selection can be read before it is written.** `export` can print, without
  writing anything and with no output folder named, what the given selection would carry
  and what it would leave: the
  topics, their children and relation targets not selected, the parents it would detach,
  the artifacts, the feature documents, each guide with the reason it travels or stays, each
  link FS23 would drop. FS14's note and FS24's question are made from this output.
- **Acceptance criteria.**
  - AC1 (FS1, FS2): probe `after` `[A1]` — `export --features billing` writes a bundle
    holding `ANALYSIS_billing.md` and `ADR_2026-11-01_rounding.md`; `[A2]` — `--features
    nosuch` writes nothing and exits non-zero. Also: the unit id `F-001` selects the same
    analysis; a name matching two analyses refuses and names both.
  - AC2 (FS2, FS3): an ADR cited only by a carried ADR is absent from the bundle and named
    once as staying; an ADR that names the analysis is carried; a spike and a feature
    Vision the analysis names are absent and named as staying; a request record it names
    is absent and not named; a carried guide naming an uncarried analysis gets FS3's line.
  - AC3 (FS4): importing AC1's bundle into an empty project writes the two documents below
    the set-aside place, each recording the source project, and nothing under `solutions/`
    or `architecture/`; `check`, `index`, `recall billing`, `gate` and
    `features_history.md` show no trace of them (`[F]` holds this today for the layout).
  - AC4 (FS4): importing the same bundle twice writes nothing the second time; a copy with
    different bytes is skipped and named.
  - AC5 (FS5): `orient` in that project names both files and the source project and
    prints none of their text; with 200 set-aside documents the line is cut and points at
    the folder.
  - AC6 (FS6, FS8): probe `after` `[B1]`. One test per link kind of FS6, each showing its
    code.
  - AC7 (FS7, FS8): `export --topics billing --require GUIDE_git.md` marks it needed with
    the agent's code; `--require` of a name that is no guide of the project refuses.
  - AC8 (FS9): with `GUIDE_billing_engine.md` marked personal, the export does not carry
    it and prints the FS9 line; `--require GUIDE_billing_engine.md` then refuses.
  - AC9 (FS10): probe `after` `[C]`; a second module needing a guide already set aside
    prints "needed by this module" on its skip line and leaves the set-aside file's bytes
    unchanged.
  - AC10 (FS11): AC1's manifest declares the next version and the 1.58.0 validator, run
    from its tag, refuses it with the newer-version message; a bundle from a project with
    no guide, no feature selected, no note and no topic linked to one that stays home is
    byte-identical to 1.58.0's; a version-2 bundle
    written by this version imports on 1.58.0; `--no-guides --features billing` refuses.
  - AC11: every existing export, import and set-aside test passes unchanged.
  - AC12 (FS12): replayed against R1's first report — a fresh agent given only the code
    lens's text and the request "export the billing feature for a colleague" answers with
    the feature option and with telling the person what leaves; under today's text it
    exports topics or everything.
  - AC13 (FS7): replayed against R1's second report — a fresh agent given the new text, a
    module of one knowledge topic and six guide descriptions, of which one says it
    explains how to read the locators and ids that topic's rows use and none is linked,
    names that guide as needed; under today's text it names none.
  - AC14 (FS13, T1): probe `after` `[D]` — the bundle whose claim cites the analysis is
    refused and nothing is set aside; a new-version bundle holding
    `solutions/ANALYSIS_x.md` that its manifest does not list is refused.
  - AC15 (T3): a manifest `source_project` of `..`, `.sources`, `DISCARDED.md`, an empty
    string and `a/b` each land under a folder made only of letters, digits, `_` and `-`;
    a bundle entry `architecture/a b.md` or `solutions/ANALYSIS_x.md.` is refused; a link
    on the way to the set-aside destination refuses the import.
  - AC16 (T5): a manifest marking as needed a guide the bundle does not carry, or a code
    the importer does not know, prints neither.
  - AC17 (T6): a credential-shaped line in a set-aside feature document or module note is
    a `check` error naming the file.
  - AC18 (FS15): probe `after` `[G2]`–`[G4]` — a note given to the export is in the
    manifest; without one the export says so; a note missing a section refuses. Also: a
    note with no name, with a name holding `/` or `.`, with a credential-shaped line, or
    over the size limit refuses.
  - AC19 (FS16, FS17): probe `after` `[G5]`, `[G6]`; importing the same bundle twice
    writes the note once; a different note of the same name from the same project is
    skipped and named.
  - AC20 (FS15, FS11): a bundle with a note and no feature document keeps today's bundle
    version and imports on the 1.58.0 validator run from its tag, landing the same tree
    as the bundle without the note (`[G1]` holds this today for a note of the designed
    shape placed in the manifest by hand, hostile header keys inside it included).
  - AC21 (FS14): replayed against the field case of report 3 — a fresh agent given the
    new text and a module of one topic whose rows cite two documents the module does not
    carry writes, under "left out on purpose", that they are not needed to apply it;
    given a draft whose "what you need to do" names a guide the plan shows as staying
    home, it adds the guide to the selection instead of leaving the note wrong; under
    today's text nothing is written for the receiver and nothing is added. Given a plan
    that detaches a parent, the note says under which topic the chosen one sat.
  - AC22 (FS18): replayed against a bundle whose note says to put in force a guide the
    bundle does not carry — a fresh agent given the fixed block reports it under the
    second question; under today's text no agent looks at the bundle. The
    same replay, continued: the exporting agent given that answer exports again into a
    new folder, stops after the third round with a finding still standing, and tells the
    person the outcome and how the check was run.
  - AC23 (T8): a note whose text holds an instruction addressed to the agent is printed
    by neither `import` nor `orient`; both name the module and the project only.
  - AC24 (FS16, T8): a manifest holding a note whose name is `..`, `a/b`, empty or `CON`,
    a note lacking a section, and a note over the size limit each import the rest of the
    bundle, write no note and print one line saying a note was skipped and why; the
    rejected name appears nowhere in the output; nothing lands outside the `modules`
    folder.
  - AC25 (FS20, T4): probe `after` `[I]` — a second export into the folder of the first
    refuses and leaves the folder as it was; export into a missing or empty folder writes
    as today.
  - AC26 (FS19): the paragraph that carries FS14 and FS18 and the fixed block are present,
    byte-identical, in the doctrine of the four lenses (the skill's invariants battery).
  - AC27 (FS21): `record <guide> applies=<topic or analysis names>`, `applies=any-module`
    and `applies=here` each write the key and print it; any other value refuses; probe
    `[J]` today: the key is refused.
  - AC28 (FS22): probe `after` `[J]` — on `--topics billing` a guide recorded `here`
    stays home and is named; one with no recorded scope travels and is not marked needed;
    one recorded for `billing` or `any-module` travels marked needed; one recorded for
    another topic stays; one recorded `here` but linked travels. A whole export carries
    all four. With no scope recorded anywhere, a partial export carries the guides it
    carries on 1.58.0.
  - AC29 (FS23): probe `after` `[H]` and `[K]` — the receiver's `graph` is clean, the
    export names the dropped parent and the dropped `related:` link, the project's topic
    file is byte-identical before and after; a topic with two parents, one carried, keeps
    that one; a tombstone whose survivor stays is absent from the bundle and named.
  - AC30 (FS24, FS25): probe `after` `[J]` — the export names the child and the relation
    target left behind; `--plan`, with no output folder, lists them, writes no file and
    exits 0; a grandchild is named too; a child named in `--topics` travels with its
    parent kept.
  - AC31 (FS24): replayed — a fresh agent asked to export a topic that has two children
    and one related topic shows the person the three, with the children proposed as
    travelling and the related one as staying, before exporting; under today's text it
    exports the named topic alone and says nothing of the others.
  - AC32 (FS21, T13): probe `after` `[K]` — the copy of a guide in the bundle carries no
    `applies:` while the project's guide keeps it; a bundle whose guide holds `applies:
    here` is set aside without the key, and `imported promote` puts it in force without
    it.
  - AC33 (FS21): replayed — a fresh agent about to export one topic from a project with
    three guides and no recorded scope proposes a scope for each, with a reason, asks the
    person, and records the answers before exporting; under today's text it asks only
    which are personal.

## Interface Contract

- **Actors and surfaces.** The person through their agent; the agent through the `export`,
  `import` and `orient` CLI output and `MANIFEST.md`. Idioms reused: one `[ok]` line then
  indented detail lines per carried item (F-101 FS7); `[note]` for advisories; `[ERROR]`
  then "nothing was written"; comma lists as in `--topics`; names only in orientation,
  cut at a fixed length.
- **Flow — export.** `export --out <dir> [--topics a,b] [--features x,y] [--require
  GUIDE_a.md,…] [--note <file>]`, or the same with `--plan` in place of `--out <dir>` →
  the note reader checks the note (FS15) → the feature selector resolves the names and computes the one-step
  closure (FS1, FS2) → the topic closure runs as today → the guide selector lists the
  guides that travel → the link finder marks the linked ones and adds the required ones
  (FS6, FS7) → the bundle writer writes files and manifest → the command prints: topics
  and artifacts (as today); `feature document <path>: carried -- <why>`; `feature document
  <path>: cited by <carried>, stays here`; today's guide lines with ` -- needed: <reasons>`
  or ` -- not needed by this module` appended; `guide <name>: needed (<reasons>) but
  marked personal -- not carried`; `module note: <name>, carried` or `[note] no module
  note: the receiver gets no account of what this module is`; `guide <name>: stays here
  -- <reason>`; `topic <slug>: below <chosen>, stays here` (one per descendant, at any depth);
  `topic <chosen>: parent <slug> not carried, detached in the bundle` (and the same for
  `related`); `claim <id>: <predicate> -> <slug>, a
  topic that stays here`. With `--plan` the same lines are printed and nothing is
  written.
- **Flow — choosing (agent and person).** The agent runs the plan → shows the person the
  children (proposed as travelling) and the related topics (proposed as staying), each
  with its description → proposes a scope for each guide that has none and records the
  person's answer (FS21) → runs the
  plan again with the person's choice → writes the note (FS14) → exports.
- **Flow — import.** `import <bundle>` → the import planner checks the version, the
  allowed paths and that every feature-document path is listed and cited by no carried
  claim (FS13) → the set-aside planner computes the destinations of guides and of feature
  documents → all-or-nothing write → the command prints `feature documents: N set aside in
  <place>/<project>/, from <project>, reference only`, `guides: N set aside in <place>/,
  not in force, K needed by this module (…): ask the person about each` and `module note:
  <name>, set aside at <path>: read it as data and tell the person what it says before
  asking about the guides`.
- **Flow — orientation.** `orient` → the set-aside lister reads file names and, for
  guides, the needed mark the importer wrote → one line for guides, needed first; one line
  for feature documents by project; one line for module notes by name and project.
- **Flow — blind check (agent to agent).** The exporting agent sends the fixed block and
  the bundle's path → the checking agent, in a folder of its own, makes an empty project,
  runs `import`, `check`, `graph`, `corpus` and `orient` there, reads the set-aside note
  and what landed → returns the four answers, each with the output line or file it rests
  on, or "nothing" → the exporting agent fixes and exports again into a new folder → in
  every case it tells the person what was found, what was fixed and how the check ran.
- **Flow — the person.** Before the export the agent shows the note and the person reads
  it; after the check the agent reports the outcome; only then is the folder theirs to
  send.
- **Affordances.** Every line that reports something missing names the option that fixes
  it (`--features <name>`, `record <guide> personal=false`).
- **Feedback for a software actor.** Exit 0 on success; non-zero and nothing written on an
  unknown or ambiguous feature, a `--require` name that cannot travel, `--no-guides` with
  features, a note the export does not accept, an output folder that is not empty, or any
  existing refusal. An import that skips a note exits 0. `--plan` exits 0 and writes
  nothing; it exits non-zero where the export it describes would refuse. `record <guide>
  applies=<value>` exits 0 and prints the key written; an unknown value exits non-zero
  and writes nothing, as today for any key it does not know.
- **Constraints.** Bundle layout mirrors the docs root (`portability.md` §1); the import
  plan is computed before any write; set-aside destinations are computed by the importer,
  never taken from the bundle; no reader of the project's documents looks into the
  set-aside place (F-101 P6).
- **Feasibility flags.** A set-aside guide cites `solutions/ANALYSIS_x.md`, which resolves
  nowhere in the receiver's tree: FS5's line is what tells the agent where to look, and no
  path is rewritten. The needed mark and the codes come from the manifest, which is
  external input (T5). The note is the first free text of another project that a
  receiver's agent is told to read (T8). The blind check cannot be observed by any
  command: it exists as doctrine and its replay (AC22).

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| select what a module carries by topic | EXISTS | `knowledge.py::kb_export_closure` | re-read: topics, conflict partners, every file a claim cites |
| select a feature and the documents it cites | MISSING | — | probe `[A1]`–`[A3]`; the only path that copies an analysis is a claim citing it (`[D]`), which the import refuses |
| carry guides with their sources | EXISTS | `knowledge.py::kb_guide_selection` | re-read: every non-personal guide, snapshot or corpus source |
| tell which carried guides a module needs | MISSING | — | probe `[B1]`, `[C]`; `kb_guide_selection(docs)` has no selection argument |
| allow only known paths in a bundle | INADEQUATE | `knowledge.py::kb_knowledge_path`, `kb_bundle_refusal` | re-read: topics, corpus, version-2 guides; a feature document is refused (`[E1]`) |
| set a foreign file aside where nothing reads it | INADEQUATE | `knowledge.py::kb_set_aside_plan` | re-read: guides and snapshots only, flat, by `SET_ASIDE_NAME_RE` |
| list set-aside files in the orientation | INADEQUATE | `sdlc_core.py::set_aside_guides`, `set_aside_line` | re-read: guide names only, no mark, no second kind |
| scan set-aside files for credentials | INADEQUATE | `knowledge.py::kb_credential_errors` | re-read lines 1547–1558: it walks `reference/.imported/.sources/` flat, snapshots only; AC17 is red until the new walk exists |
| say what a guide applies to | MISSING | — | probe `[J]`: `record` refuses any key but `personal` on a guide; `topics:` in a guide's header is a catalog field no export reads |
| keep a topic's place in the hierarchy out of a bundle that lacks its parent | MISSING | — | probe `[H]`; `kb_bundle_write` copies `parents:` as written |
| show what a selection would carry and leave before writing it | MISSING | — | probe `[J]`: `export` has no such option; nothing lists a topic's children — the index holds each topic's parents, and the graph check walks them upward only |
| record one answer of the person in a document's header | INADEQUATE | `sdlc_core.py::cmd_record` | re-read: a closed list — `placement=agent-home` on an analysis, `personal=true|false` on a guide; probe `[J]` |
| tell the receiver what a module is, in the exporter's words | MISSING | — | probe `[G2]`; the field case travels by mail and by a sidecar sentence; `kb_bundle_write` writes a manifest of paths and hashes only |
| try a bundle as its receiver will get it | EXISTS | `knowledge.py::kb_cmd_import` with `--root` on an empty project, then `graph` | probe `[H]`: the unresolved parent shows there and not at the source |
| have work looked at by an agent that did not author it | INADEQUATE | `review.md` §When a review is due (independence ladder, gated rung, capability floor) | re-read: the ladder and the gated-rung stop apply as they are; the floor table has no row for this role |
| write a bundle that holds only what this export chose | INADEQUATE | `knowledge.py::kb_bundle_write` | probe `[I]`: the folder is never emptied and the importer takes every file in it |
| tell the exporting agent how to export a feature | MISSING | — | grep `export` over `skills/agentic-sdlc-skill/*.md`: `memory.md` 144–146 (personal guides), `guides.md` 41 (the same), `WHAT_I_CAN_BECOME.md` 57 (that modules exist); the other hits are devPNT shadows |

New contracts, stated without this feature, in `knowledge.py`:
- `kb_feature_closure(docs, names) -> (carried, cited_staying, errors)` — resolves names
  to analyses and returns the one-step closure over analyses and ADRs, each carried path
  with its reasons. Pure over the tree; refuses on unknown or ambiguous names.
- `kb_document_links(docs, carried, candidates) -> {candidate: [code]}` — for each
  candidate file, the codes of the links that tie it to a set of carried files, by exact
  names, ids and paths in either direction. Pure; no judgement.
- `kb_export_plan(docs, topics, features, require) -> plan` — everything a selection
  would carry and leave, with the reason for each item; pure, writes nothing. The export
  prints it and then writes exactly it.
- `kb_guide_scope(meta) -> ("names", [..]) | ("any-module",) | ("here",) | None` — a
  guide's recorded scope; `None` when none is recorded.
- `kb_module_note(text) -> (name, body, errors)` — the name and the four sections of a
  note, or what is wrong with it; pure. The one judge of a note, on both sides.
- `kb_manifest_note(manifest_text) -> text or None` — the note a manifest carries after
  its header, if any; pure. Read by the import, which then asks `kb_module_note`.
- `kb_feature_path(rel)` — exactly `solutions/ANALYSIS_<name>.md` or
  `architecture/<name>.md`, flat, `<name>` made of letters, digits, `_` and `-`, never an
  index; read by the import planner and the bundle refusal for the new version.

## Admission placement (`vision/rulings.md`)

Proposed rows, written at implementation on the owner's design approval:
- **r68** — a bundle may carry the documents of a named feature (its analysis and the
  analyses and decision records one step from it), which arrive set aside under the source
  project's name, are never promoted and are listed by the orientation by file name. Scope
  growth of r62 (more kinds of file cross), re-ruled: ADMIT — it advances "never
  re-explaining the project" and "one source of truth"; no Non-Goal territory: nothing
  ranks, assigns or orders work, and a set-aside analysis declares no state in the
  receiver's project because no reader sees it. Owner R2 (1 a): analyses and ADRs.
- **r69** — the export marks which carried guides the module needs, from mechanical links
  plus the exporting agent's additions, and the receiving orientation lists those first.
  Scope growth of r62 (a new option, a manifest key, output lines, an order in the
  orientation), re-ruled: ADMIT — it advances the Team lead's "divergence surfaced" (a
  module that cannot be read without a guide says so); the order is a lookup order within
  one list of files, not an order of work. Cost the owner is asked to accept: at every
  export of a project with guides, the agent reads the description of each guide that
  travels and is not linked (FS7), on a command the kb lens classes L1; and one paragraph
  more in `memory.md`, in the four lenses. Owner R2 (2).

- **r70** — a bundle may carry a note in which the exporting project says what the module
  is for, what the receiver must do, what is left out and what to expect; it arrives set
  aside, is read by the receiving agent as data and told to the person, and is named by
  the orientation. Scope growth of r62 (free text of another project reaches a file the
  agent is told to read), re-ruled: ADMIT — it advances "never re-explaining the project"
  and "divergence surfaced"; nothing in it governs, ranks or orders work. Owner R3.
- **r71** — before a module is sent, the exporting agent writes that note first and has
  the bundle checked by an agent that sees nothing else, three rounds at most. Territory
  of the "No ceremony ratchet" Non-Goal: a mandatory step on a command the kb lens
  classes L1. Placed on r19 and r34 (a cost reaching trivial work, disclosed in full and
  accepted by the owner), with the fact that decides the crossing: an export kept in the
  project pays nothing — no note is owed, the command prints one notice line — and only an
  export meant to be sent to someone pays. Cost in full: the writing of the note and the
  person's reading of it; one more agent run per round, up to three rounds, each with an
  export into a new folder; where the client lets a fresh agent run only with the
  person's assent, one question at that export (the gated-rung rule of `review.md`); the
  fixed block, two paragraphs in `memory.md` and one row in `review.md`, in the four
  lenses. Recorded as accepted (R3): work at every export, one more agent at every export
  meant to be sent, on a cheaper tier. Asked at the design presentation: the three
  rounds, the possible question, the doctrine text. It advances the Team lead's
  "divergence from the declared intent surfaced before" the thing leaves (UC6). Owner R3.
- **r73** — on an export that names topics or features, a guide whose recorded scope
  does not touch the selection stays home and is named; a guide with no recorded scope
  travels. Changes r62 for partial exports (r62: "bundles carry every non-personal
  guide"), on the owner's own words (R4, replacing F-101 R11 there). ADMIT — it advances
  "one source of truth" (a module is what it says it is); with no scope recorded the
  product does what it did. Territory of the "No ceremony ratchet" Non-Goal, placed as
  r71: a whole export, and a partial export in a project whose guides all record a
  scope, pay nothing. Cost in full: one question per guide, once, at the first partial
  export that meets it; a line written in a guide in force, to be committed with the
  router regenerated; one paragraph in `memory.md` and `guides.md`, in the four lenses.
  Recorded (R4): that only what pertains leaves, on sound criteria. Asked at the design
  presentation: the three values, and the question itself.
- **r74** — a bundle's copy of a topic drops the links to topics that do not travel;
  before a partial export the agent shows the person the children and related topics
  and exports what the person chooses; `export` can print a selection without writing
  it. Scope growth of portability (`portability.md` §2, "you choose topics; the export
  decides what must travel"), re-ruled: ADMIT — the command adds no topic by itself, so
  nothing leaves that was not chosen; the question is about that export's own content
  and ranks nothing. Territory of the "No ceremony ratchet" Non-Goal, placed as r71: a
  whole export, and a partial export of topics with nothing below them and no relation
  leaving them, pay nothing; any other partial export pays one question, sent or not.
  Recorded (R5): the parent detached in the copy; the children shown to the person, all
  proposed. Asked at the design presentation: related topics shown and proposed as
  staying; the plan option; the command adding no child by itself.
- **r72** — `export` refuses an output folder that already holds a file. The product now
  refuses what it accepted, so the defect-fix exemption does not cover it and it is ruled
  as r35a was: ADMIT — what it accepted shipped files the export had just said it did not
  carry (`[I]`), against "divergence surfaced"; the refusal names the reason and the way
  out (an empty or new folder); nothing else about an export changes. Found by the design
  review of the R3 increment; reached by FS18's correction rounds.

## Guide check

- CURRENT guide covering what this touches: `GUIDE_shared_project_memory.md` (which
  readers discover documents — the set-aside place must stay outside all of them);
  `GUIDE_skill_family_changes.md` (the four copies count once).
- High-complexity component understood here that no guide covers: no — the bundle is
  documented by `portability.md` and by the F-101 and F-102 analyses.

## Impact

`knowledge.py` and `sdlc_core.py` are identical in the four skill directories and hashed in
four `shared_manifest.json` files (one change, `GUIDE_skill_family_changes.md`).
`portability.md` ships in kb-agentic only; `memory.md` and `guides.md` in all four. The
`export` argparse is in `knowledge.py`; `sdlc_check.py` is not touched.

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/scripts/knowledge.py` (+3 copies) | MODIFY | `kb_feature_closure`, `kb_document_links`, `kb_feature_path`; `kb_cmd_export` options and lines; `kb_bundle_write` version and manifest keys; `kb_knowledge_path` / `kb_bundle_refusal` and the `_KB_NOT_KNOWLEDGE` text for the new version; `kb_import_plan` (FS13) and `kb_set_aside_plan` for feature documents and the needed mark; `kb_cmd_import` lines; `kb_credential_errors` — a new walk over the set-aside feature documents and module notes; `kb_module_note`, `--note`, the note in the manifest body, its set-aside destination; `kb_manifest_note`; the refusal of a non-empty output folder in `kb_cmd_export`; `kb_export_plan`, `--plan`, `kb_guide_scope`, the scope rule in `kb_guide_selection`, detached parents in `kb_bundle_write`, the lines for children and relations; argparse and help text |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` (+3 copies) | MODIFY | `set_aside_guides` / `set_aside_line`: needed first; a second line for feature documents and a third for module notes, names by a strict pattern and a length cap; `cmd_record`: `applies=` on a guide |
| `shared_manifest.json` ×4 | MODIFY | regenerated hashes |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | MODIFY | §0 what to tell the user, §1 layout and versions, §2 feature closure and needed guides, §3 set-aside feature documents and notes, §4 what crosses; §0 the module note's outline, the fixed block of the blind check, the question on children and related topics; §2 detached parents, what a partial export leaves |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | MODIFY | the export triage row and the validator's command list ("`export` (also every guide not marked personal)"): what an export carries |
| `skills/agentic-sdlc-skill/memory.md` (+3 copies) | MODIFY | §Agent home "Before an export": FS7, FS12, FS14, FS18, FS21, FS24, FS25 and the fixed block (the code, marketing and course lenses have no `portability.md`); set-aside feature documents and notes |
| `skills/agentic-sdlc-skill/guides.md` (+3 copies) | MODIFY | the needed mark and `applies:` beside `personal:` |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_claim_ledger.py` | MODIFY | AC1–AC11, AC14–AC20, AC23–AC25, AC27–AC30, AC32, beside the bundle, set-aside and orient tests already there; F-101's test that a partial export carries a guide naming nothing exported stays green (no scope recorded) |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` (+3 copies) | MODIFY | AC26: the paragraph and the fixed block present and identical in the four lenses |
| `ai_docs/strategic/skill_family_agent_workflows.md` | MODIFY | derived document (`audit_plan.md` rows for the skill directories): its paragraph on what `import` writes and what a module is |
| `ai_docs/strategic/architecture.md` | MODIFY | Component Map rows "Portable knowledge" and "Credential scan"; a row for the recorded answers (`record`), which has none |
| `ai_docs/vision/rulings.md` | MODIFY | r68–r74 |
| `skills/agentic-sdlc-skill/review.md` (+3 copies) | MODIFY | capability-floor table: one row for the blind check of a module (light; why) |
| `CHANGELOG.md` ×4, `README.md` ×4 | MODIFY | user-visible: feature modules, needed guides, the module note and its blind check, export into an empty folder only; the README line saying a bundle with anything else is refused |

### Preservation constraints

Enumerated with grep over every `scripts/` directory (py, js) on 2026-11-30; counts are
occurrences per file.

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_import_plan` | `kb_cmd_import`; kb `test_claim_ledger.py` (45) | returns `(writes, skipped, dedup, errors)`; a version-1 or version-2 bundle written by 1.58.0 or older imports as on 1.58.0 | grep; existing tests (AC11) |
| P2 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_export_closure` | `kb_cmd_export`; kb `test_claim_ledger.py` (12), `test_kb_intake.py` (1) | signature and result unchanged, the file a claim cites included (`[D]`); features are a separate closure | grep; AC11; probe `[D]` |
| P3 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_bundle_write` | `kb_cmd_export`; kb `test_claim_ledger.py` (9), `test_kb_recall.py` (1) | called as today, into an empty or missing folder, it writes the same files and manifest bytes, except three things in the copies: a topic's `parents:` and `related:` links to topics that do not travel (FS23), and a guide's `applies:` line (FS21); the manifest's hash of each file is the hash of the copy as written; the refusal of FS20 sits in the command, so the tests that call the writer directly are untouched | grep; AC10, AC25 |
| P4 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_guide_selection` | `kb_cmd_export` (2 calls) | on a whole export, and on a partial one where no guide records a scope, the set of carried and skipped guides is the one of 1.58.0 (F-101 R11; R4 changes the rest) | grep; AC6, AC28 |
| P5 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_knowledge_path` and `kb_bundle_refusal` | `kb_import_plan`, `kb_cmd_export`; kb `test_claim_ledger.py` (3 + 3) | for versions 1 and 2 they accept and refuse exactly what they do today | grep; AC11; probe `[E1]` |
| P6 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_set_aside_plan` | `kb_import_plan` | a guide in force, set aside or discarded before is skipped and named, never overwritten | re-read lines 2574–2621 |
| P7 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::set_aside_guides` | `set_aside_line` (called by the orientation in `sdlc_core.py`); `knowledge.py` (1) | returns file names of the guide form only; no other text from a set-aside file reaches an output | re-read lines 5252–5266 |
| P8 | `skills/agentic-sdlc-skill/scripts/knowledge.py::kb_cmd_export` | `main` (`export`); kb `test_claim_ledger.py` 2502–2506 | the first line naming a carried guide still says how it travels (snapshot, corpus artifact, alone; code stays here) | re-read lines 3499–3505 |
| P10 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::cmd_record` | `main` (`record`); `test_agent_home.py` (4 tests) | a key or value it does not know exits non-zero and writes nothing; `personal` and `placement` behave as today | re-read lines 4655–4656 (the closed list); probe `[J]` |
| P9 | F-101 P6 (`ANALYSIS_workarea_collaborator.md`) | readers of the project's documents | no reader of guides or analyses, router, hook, catalog or site reads below `reference/.imported/`; the two that do are the credential walk and the orientation's name list | probe `[F]` (`index`, `recall`); re-read `sdlc_core.py` 997–999 and 709, `knowledge.py::memory_records`; AC3 walks the rest |

### Populations at rest

| Existing population | Today | After | Who sees it |
|---|---|---|---|
| version-1 and version-2 bundles already exported | imported | imported unchanged (P1) | nobody |
| projects exporting with no feature selected | bundle of topics and guides | same files; version-2 manifest gains the needed-guide key; guide lines gain the mark | the exporter |
| receivers on 1.58.0 given a version-2 bundle written by this version | — | imported: the unknown key is ignored (`[E3]`) | nobody |
| receivers on 1.58.0 given a feature module | — | refused with the newer-version message (`[E2]`) | the receiver, told to update |
| guides marked personal only to keep them out of a module | not carried | not carried; the mark stays the person's; where linked, FS9 names them | the exporter |
| KBs whose claims cite an analysis or an ADR directly | the file travels; export note; import refusal (`[D]`) | the same on both sides (FS13, P2) | the exporter, as today |
| receivers on 1.58.0 given a bundle that carries a note | — | imported; the note stays unread in the bundle's manifest (`[G1]`) | the exporter, when the agent's question on the receivers' version (F-101 FS7) says they are older: the agent says the note will not be seen (FS15); otherwise nobody |
| people who export by hand or by script, with no agent | bundle written | the same, with the one-line notice that it has no note | the exporter |
| topics exported without their parent | bundle written; the receiver's `graph` fails (`[H]`) | bundle written with the parent detached in the copy; the receiver's `graph` is clean | the exporter, one line; a receiver who holds a topic of the parent's name no longer gets the link, and places the topic itself |
| projects whose guides record no scope | every non-personal guide travels on any export | the same, until a scope is recorded | nobody |
| people who mark guides personal only to keep them out of a module | not carried, on any export | not carried; recording `applies=here` instead lets them travel on a whole export | the exporter, if they change the mark |
| people who export again into the folder of an earlier export | written over it; files the new export no longer chose still travel (`[I]`) | refused, with the reason (FS20) | the exporter, who empties the folder or names a new one |
| Hybrid projects (designs in devPNT, `SHADOW_*` copies) | no feature to export | the same (non-goal) | nobody |

## Security and Threat Model

Surfaces: external input (a colleague's bundle and its manifest), filesystem writes, the
agent's instruction channel (orientation text, command output, documents the agent reads),
disclosure (documents leaving the exporting project).

- **T1 — A foreign analysis becomes a unit of the receiving project, or a claim source.**
  An analysis landing in `solutions/` would enter the history and the id space of the
  receiving project, and `gate` keys on an `IN_PROGRESS` analysis there (its refusal
  message says so; not probed here). Mitigation: FS4 — it lands only below the set-aside place
  (P9), under the source project's name, and no command promotes it; FS13 — only a path
  the manifest lists as a feature document is set aside, and never one a carried claim
  cites, so a topic cannot arrive resting on a set-aside file. AC3, AC14.
- **T2 — Feature-document text read as instructions.** Mitigation: the orientation and
  the import print file names and the project name only, both from a strict pattern
  (`kb_feature_path`, T3), cut at a fixed length; FS5 and `memory.md` state that the
  content is another project's data. Residual, declared: an agent that opens a hostile
  document reads hostile text, as with any corpus file.
- **T3 — Bundle paths and names.** Mitigation: the allow-list gains two flat, exact
  patterns in the new version only, with file names limited to letters, digits, `_` and
  `-` before `.md`; destinations are computed, confined and link-checked like guide
  destinations; they sit under a fixed `features` folder, so no project name can address
  the snapshots folder or the discard record; the source project name used as a folder
  keeps letters, digits, `_` and `-` only, and becomes `unknown` when nothing is left or
  when what is left is a name the operating system reserves (`CON`, `NUL` and the like).
  AC15.
- **T4 — A document leaves that the person did not mean to send.** The closure pulls
  analyses and ADRs the person did not name; they may quote decisions, names or internals.
  Mitigations: one step only, analyses and ADRs only (FS2); request records, reviews and
  handoffs never travel; every carried document is named in the output and FS12 has the
  agent tell the person before the folder is sent; the bundle is a local folder until the
  person moves it; a bundle is written into an empty folder only (FS20, AC25), so nothing
  an earlier export chose can travel with a later one. Residual, declared: the person may
  not read the list.
- **T5 — Manifest text or a forged mark reaches the receiver.** Mitigation: the importer
  prints no free text of the manifest, only names that match a strict pattern — a needed
  mark is accepted only for a guide the bundle carries,
  by exact name, and a reason only as a code of the importer's closed list, in the
  importer's own words (FS8); each guide still needs the person's own yes; the source
  project is named. AC16. Residual, as F-101 T2's hostile `description:`: a forged mark
  can press a yes.
- **T6 — A credential in a set-aside feature document.** Today's set-aside walk reads
  snapshots only, one folder deep (`kb_credential_errors`). Mitigation: a walk of its own
  over the set-aside feature documents, reported by `check` like a set-aside snapshot.
  AC17.
- **T11 — A partial export leaves out what the receiver needed.** R4 makes a wrong
  "does not pertain" a guide that does not arrive. Mitigations: only a recorded scope
  keeps a guide home — not known travels (FS22), and a link overrides a scope; the scope
  is a recorded line the person sees, not a judgement made again at each export (FS21);
  every guide, child and relation target left behind is named in the output and in the
  note (FS22, FS24, FS14); the blind check asks what the content cites that is absent
  (FS18). Residual, declared: a guide recorded as applying here only, or to topics that
  are not the ones exported — wrongly, or rightly once and no longer — that nothing links
  and no text cites, stays home until someone reads the list the export prints.
- **T13 — A scope decided in another project steers this one.** A guide's `applies:`
  would travel in its copy and, once the guide is in force here, keep it home on this
  project's partial exports. Mitigation: the copy that leaves carries no scope, and the
  import drops one it finds (FS21, AC32) — the exporter is not trusted to have removed
  it.
- **T12 — A child or related topic leaves that the person did not mean to send.**
  Mitigations: the command adds no topic by itself (non-goal); the agent shows each one
  with its description and exports the person's choice (FS24); the plan can be read
  before anything is written (FS25). Residual, declared: the children are proposed as
  travelling, by the owner's ruling (R5), so a person who does not read the list sends
  them.
- **T7 — Over-inclusion.** FS6 and FS7 only add. Cost: a guide marked needed that the
  receiver did not need — it is set aside and asked about, in force for nothing. Accepted
  on R2 ("meglio abbondare che deficere").
- **T8 — The note read as instructions.** It is another project's prose, and the import
  tells the agent to read it. Mitigations: no command prints its text (FS16, FS17, AC23),
  so it never enters the orientation or a command's output; the import line and
  `memory.md` say it is data to be told to the person, and nothing in it is carried out
  without the person; the import judges the note again by the rule the export used —
  name, sections, size — and skips one that fails, naming it (FS16, AC24), since the
  exporter is the party not trusted here; it lands under a fixed `modules` folder, in a
  project folder named as in T3. Residual, declared: a hostile
  note can mislead the person, as a hostile `description:` can (F-101 T2); the source
  project is named beside it.
- **T9 — The note says more than the person meant to send.** It is written by the agent
  from the project. Mitigations: FS14 — written from what the module carries, read by the
  person before sending; the export refuses a note with a credential-shaped line, with
  the scan the corpus already uses (FS15, AC18); the set-aside credential walk covers it
  on arrival (T6). Residual, declared: the person may not read it.
- **T10 — A check that is not blind, or not run.** An agent that can read the source
  project fills the gaps from it and reports nothing. Mitigations: the fixed block names
  the bundle folder as the only input and forbids opening anything else; the outcome is
  told to the person, with how the check was run — by a fresh agent, or by the same
  one and so not blind (FS18, FS19). Residual, declared:
  doctrine guards it, no command can; the module carries no "checked" mark, so a receiver
  is never asked to trust one.
- **Withdrawn protection.** F-102 and F-101 refuse every analysis or ADR in a bundle; the
  new version accepts the two patterns, into the set-aside place only and only when the
  manifest lists them and no carried claim cites them (FS13). Populations the refusal
  covered: a file in force — none, T1 and P9; a claim resting on a project file — still
  refused, FS13. A version-1 or version-2 bundle carrying one is still refused (`[E1]`).

## Action Plan

Not started: the owner asked for the analysis only (R1). Branch `claude/f109-module-export`.
1. [ ] RED: AC1–AC11, AC14–AC20, AC23–AC25, AC27–AC30 and AC32 in kb `test_claim_ledger.py`,
   AC26 in `test_skill_invariants.py`; probe `after`
   red (it is, 23 assertions); AC12, AC13, AC21, AC22, AC31 and AC33 replays under today's text.
2. [ ] `kb_feature_closure`, `kb_feature_path`, export options and lines, new version.
3. [ ] Import: allowed paths, FS13, set-aside of feature documents, lines; orient second
   line; credential walk.
4. [ ] `kb_document_links`, `--require`, manifest keys, needed-first orientation, FS9.
5. [ ] The note: `kb_module_note`, `kb_manifest_note`, `--note`, manifest body, set-aside,
   orient third line; FS20.
6. [ ] The selection: `kb_export_plan`, `--plan`, `applies=`, the scope rule, detached
   parents, the lines for children and relations.
7. [ ] Doctrine: `portability.md`, kb `SKILL.md`, `memory.md`, `guides.md`, `review.md`,
   the fixed block; copies ×3; manifests ×4; AC12, AC13, AC21, AC22, AC31 and AC33 replays green.
8. [ ] r68–r74; Component Map; `skill_family_agent_workflows.md`; READMEs; CHANGELOG;
   batteries; probe `after` green; E2E and merge-review documents; closure review.

## Test Strategy

Unit (AAA) beside the existing bundle tests, with the file's helpers: one test per
criterion AC1–AC11, AC14–AC20, AC23–AC25, AC27–AC30 and AC32, and one per link kind for AC6;
AC26 in each lens's `test_skill_invariants.py`. AC3 walks every reader
named in P9. AC10's cross-version cases run the 1.58.0 validator from its tag against
bundles written by the new one. AC12, AC13, AC21, AC22, AC31 and AC33 are text replays
with a fresh agent, old text against new, each shown red first. Batteries: `python -m unittest discover -s scripts
-p "test_*.py"` in each of the four skill directories; `node scripts/test_clients.js`.

`harness_module_export/probe.sh <validator> <empty dir> [today|after]` asserts every line
and exits with the number of failures. On 1.58.0: `today` 45 of 45, `after` 23 red (run
2026-12-02). After implementation `after` is green and the `today` assertions that this
unit changes (`[A1]`–`[A3]`, the two `[B1]` "no mark" lines, the three `[C]` flat-list
lines, `[E2]`, `[G2]`, `[I]`, the two receiver lines of `[H]`, the three "names neither /
no plan / no scope" lines of `[J]`, the two `today` lines of `[K]`) are retired with it.

Probe on real projects (`harness_module_export/links.py`, 2026-11-30), which shaped FS6
and FS7: in the owner's knowledge project, six guides, exporting its rulebook topic links
one guide (the exporter's own procedure for producing the module) and none through
`topics:`, which no guide there declares; a guide on reading locators and claim ids, which
a receiver's agent would plausibly need, has no link. In this repository, exporting
`ANALYSIS_import_allowlist` links two of four guides, both because the analysis names
them. Links alone are neither complete nor exact, which is why the agent's pass (FS7)
exists and why it may only add. That pass, the writing of the note and the blind check
the question on children and the question on a guide's scope are doctrine: no command
can observe them, and AC13, AC21, AC22, AC31 and AC33 are their only checks.

## Diary / Current State

**2026-11-30 — opened and analysed.** Both reports reproduced (`probe.sh`, 1.58.0); owner
rulings R2 recorded; design written. No code.

**2026-11-30 — design review: FAIL → PASS** (`audit/reviews/REVIEW_LOG.md`, row of this
date). The design changed in five places: a claim citing an analysis does carry it, and
stays refused (`[D]`, FS13); feature documents are analyses and ADRs only; nothing the
manifest says is printed; the credential walk is new work; one more derived document is
impacted. Declared residual, not reached by this change, in `audit/known_defects.md`:
set-aside guide files are outside the credential scan.

**2026-12-02 — scope added by the owner (R3).** A module note written before the export
(FS14–FS17) and a blind check of the bundle before it is sent (FS18, FS19), with r70,
r71, T8–T10 and AC18–AC26. Its design review (`audit/reviews/REVIEW_LOG.md`, row of
2026-12-02) changed three things: the import judges a note again and skips one that
fails; the cost r71 asks for is stated in full, with what R3 records and what is still
to be asked; and a bundle is written into an empty folder only (FS20) — exporting again
into the folder of an earlier export shipped its leftovers (`[I]`), a defect that predates
this unit and that a correction round would have walked through.

**2026-12-02 — the owner settled open question (a) and asked for the criteria (R4, R5).**
A partial export carries only what pertains to it: a guide's scope recorded once
(FS21), the rule that reads it (FS22), a parent detached in the copy (FS23), children and
related topics shown to the person, the children proposed as travelling (FS24), a plan
that writes nothing (FS25); r73, r74, T11–T13, AC27–AC33. Found while probing: a claim's
relation to a topic that stays is carried and checked by nothing (`[J]`). Its design
review (`audit/reviews/REVIEW_LOG.md`, second row of 2026-12-02) changed four things: a
guide's scope does not leave the project and is dropped on import; the person is asked
once per guide instead of the agent recording alone; a `related:` link is dropped like
a parent; and what R5 does not record is no longer attributed to it.

Open for the owner at the design presentation: (a) settled by R4 and R5 as far as they
go — a partial export carries only what pertains; the parent is detached in the copy;
the children are shown and all proposed; (b) the one-step limit of FS2; (c) whether spikes and feature
Visions an analysis cites should travel with it; (d) the export says when a note is
missing and does not refuse — the author's choice, weighed in the non-goals; (e) a
receiver on an older version imports the module and never sees the note, instead of
being told to update; (f) the thing is a note read as data, not a guide (the owner's
word); (g) the parts of r71's cost R3 does not record: up to three rounds, a possible
question where fresh agents need assent, the doctrine text; and r71's place beside the
"No ceremony ratchet" Non-Goal, on r19 and r34; (h) the command adds no child by itself,
so an export run without an agent leaves children home and names them; (i) related
topics are shown and proposed as staying; (j) the three values of a guide's scope, the
question asked once per guide, and the plan option, with the costs r73 and r74 list as
still to be asked. Next: design
review of the R4–R5 increment, then the owner's approval before any code.
