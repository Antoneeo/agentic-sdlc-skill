# Changelog - Agentic SDLC Skill

Tutte le modifiche significative a questa skill saranno documentate in questo file.


## [1.63.0] - 2026-12-22

### What's new

**When a design drifts, the agent stops and tells you.** On significant work, when your requirements change after the first draft, a design review fails again, or fixes stop making progress, the agent asks itself whether it would still build the design the way it is being built, judging the result against what you want today and not the history of the work. An independent reviewer checks that reflection. If the answer is no, you hear what went wrong, why it is coming out badly and how to put it right, and you choose; if yes, the work goes on and you are asked nothing (F-118).

**Every new request gets its own guide check.** On Claude Code, in a project with guides, the agent must name the guide that governs the work after each of your messages before it edits. A check declared earlier in the session no longer lets edits on new work through (F-117).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.63.0.

Nothing changes in your projects: existing documents stay valid.

### Added

- **A step back on the whole design.** `review.md` §When a review is due: on its signals (a requirement changed after the first draft, a further design-review FAIL, the circuit breaker) the agent rebuilds the big picture from the sources, describes the design it would make today, compares it with the result and judges; a review of type `step back` checks the reflection; on a no the owner decides. REVIEW_LOG tier `step back`.

### Changed

- **The guide-router verdict counts only after the user's latest message** (Claude Code hook). A verdict or a `Level: L1` declared before it no longer satisfies the check.

## [1.62.0] - 2026-12-20

### What's new

**You can try a new feature before it is built.** For a new feature, after its questions and a first Vision, the agent asks whether to prepare a demo of how it could work. The demo shows you how the agent understood the request and names what it guessed. If it misunderstood, or you see it and change your mind, the Vision is corrected before anything is built. You can always say no (F-116).

**You hear about new releases, and updating takes one yes.** Once a day your own npm asks the registry it is configured to use whether a newer stable release of an installed skill of this family exists; nothing else is sent, and we receive nothing. At the start of a new session the agent names the release, recommends it, asks once and installs only on your yes. A no stands until a newer release comes out. You can turn the check off (F-113).

**The docs site shows more of what the agent works from.** Known defects have a tab of their own, beside the project's other main pages. The audit plan, the request records, the review reports and the knowledge base's list of excluded files now open on the site and are in its document tree, and the home opens with your project's own introduction (F-114, F-115).

**The package page says plainly what is your responsibility.** The skill guides an AI agent without guaranteeing the result: you are responsible for what you approve, merge, publish or run. The license is unchanged.

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.62.0.

**If you use Codex on your own machine:** Codex runs the new update check only after you trust it. Start a new local session, open `/hooks` and approve "SDLC: check once a day for a newer skill release". Until then Codex does not check for updates; everything else works as before. To check it worked, `/hooks` shows it as trusted.

**If you do not want the daily check:** run `python ~/.claude/skills/agentic-sdlc/scripts/sdlc_check.py update-check off`. One switch covers every skill of this family on the machine, and `on` restores it. To check it worked, run the same command with `status`: it says `off`.

Nothing changes in your projects: existing documents stay valid.

### Added

- **A demo before the Vision is approved.** For a new feature, `elicitation.md` §The demo: the agent asks, shows what it understood and names its guesses, asks what came out and corrects the Vision. A good demo approves neither the Vision nor the design.
- **`update-check` (`off`, `on`, `status`).** The install wires it at session start, one entry for the whole family; removing the entry is a standing opt-out.
- **Docs site: a Known defects tab, and every document the skills name is shown or excluded with a reason.**

### Changed

- **The package page says plainly what is your responsibility.** The README states that the skill guides an AI agent without guaranteeing the result, that you are responsible for what you approve, merge, publish or run, and that the software comes without warranty, as the license already says. It no longer says that nobody has to read the agent's output line by line. The license is unchanged.

## [1.61.0] - 2026-12-06

### What's new

**A screen or command is designed for every case before the work starts.** When a design touches something a person or a program uses, the agent now reads from the code the conditions that decide what each one sees or can do (role, context, screen width, flags) for the parts the change touches, and writes what each combination gets; alike cases are grouped, impossible ones struck. Every kind of data shown is one the system already holds or is declared new. The design review reports a case left without an answer, so it no longer turns up after the design was approved (F-112).

**What a design gains later is ruled before it is absorbed.** A capability added after the design's capability list was written, in review or during the work, gets its own row and is ruled again; if it should be its own piece of work, you are asked first (F-112).

**Review rounds that keep failing in one place stop sooner, and fixes land in the right place.** When two review rounds in a row fail in the same part of a design, you are asked whether to split that part off instead of running another round. A fix answering a review finding that changes behaviour other parts rely on now comes with the list of what relies on it, and the re-review checks it (F-112).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.61.0.

Nothing changes in your projects: existing documents stay valid, and the new duties apply to designs and reviews from now on.

### Added

- **The Interface Contract states every case.** It carries the variant set: the conditions the code uses on the elements the change adds, alters or moves, and what the actor gets in each combination, alike cells grouped and impossible ones struck; every kind of datum it shows is EXISTS or NEW by the use-case grounding buckets. The design review reports a cell with no stated behaviour and a kind of datum in no bucket.
- **A capability added after the Capability Ledger is ruled again.** `architect.md` §4 runs for it before it is absorbed; a split is a scope change owed to the owner, and the review reports a late capability with no row.
- **Dependants before a review-driven fix, and a split question when rounds keep failing in one area.** `review.md`: a correction that changes behaviour others rely on lists them for the re-reviewer; two consecutive rounds failing in one area lead to a question to the owner about separating it, after the re-anchor check.

## [1.60.0] - 2026-12-06

### What's new

**The search for what already exists looks wider before anything is built.** When it rules on a capability, the agent now reads whole every guide that treats it, follows every place that produces and uses it, and records why it rejects a reuse; the reviewer checks that evidence. Before, one function read was enough to call a capability missing or inadequate. New: give each row of the Component Map an id, and `sdlc_check.py capability <id>` shows in one command what owns a capability, where its code is named and which guides treat it. The guides you already have are tagged the first time the agent needs them (F-110).

**Subagents are now checked on their guides too.** Until now only your session's edits were checked against the guides it named. On Claude Code a subagent's edit is now refused until it has read whole every guide its session named to it, in its brief or in a later message. And before an edit at L2 or L3 of a file a guide covers, the agent is told it has not read that guide yet: a note, never a block (F-110, F-111).

**You can ask where the work stands, and it no longer stops without you.** `sdlc_check.py status` shows what every unit of work declares about itself in every worktree and branch, blocked ones first, without counting or ranking anything. A session now waits only for a choice that is yours and otherwise carries the work to the end; under a coordinating session, only a few kinds of message travel between sessions, and the new `method.md` sums up what each role does and how it is checked (F-110).

**A Vision's Non-Goals are no longer called prohibitions.** A Non-Goal says what you do not pursue; a behaviour that must never happen goes among the Invariants. A step through a Non-Goal's territory that is the best way to a Goal is a passage you rule on; a Non-Goal that keeps needing passages is amended instead (F-110).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.60.0.

**If you work on one project with other people:** once a guide gets its first `capabilities:` tag (the agent adds them as it works) and the guide router is regenerated, `validate` on an older version of the package reports the router "not aligned". Update everyone to this version; `validate` without that error shows it worked.

**Nothing else to do for the guides you already have:** they keep working as before, and the agent tags them as it needs them. **To tag ahead (optional):** add an `Id` column to the Component Map in `ai_docs/strategic/architecture.md`, one short id per row; then add `capabilities: [id, ...]` and `covers: [path, ...]` to the guides that treat them, as inline lists, and run `sdlc_check.py index`. To check it worked, `sdlc_check.py capability` lists your ids and the guide router shows a Capabilities column. Projects that do nothing keep working as before.

### Added

- **A capability the project already has is found before a second copy is built.** The architect pass reads whole every guide that treats a capability it rules, follows the capability's path with every producer, and records a rejected reuse as a ledger row; the consumer enumeration is cross-checked with a text search.
- **Work no longer stops waiting for you unless you have a choice to make.** Every session waits only on a choice that is yours and otherwise carries the work to the end; under a coordinating session, only a few kinds of message travel between it and the other sessions, and `method.md` sums up what each role does and how it is checked.
- **A Vision's Non-Goals say what you do not pursue, not what is forbidden.** `vision.md` and the templates stop calling them prohibitions; a behaviour that must never happen goes in the Invariants. A step through a Non-Goal's territory that is the best way to a Goal is a necessary passage the owner rules; a Non-Goal that keeps needing passages is amended instead.
- **The design stays with the session that owns the work.** A subagent executes tasks of an approved design and never writes the analysis or the design; when its task reaches a capability whose guide its brief missed, it reads that guide whole and says so.
- **Reviews check the evidence behind a reuse verdict.** A capability ruled existing or inadequate without the guides that treat it, or its path with every producer, is a finding.
- **A subagent's edits are checked against the guides its session named to it.** On Claude Code, a subagent's edit is refused until it has read whole every guide its brief, or a later message from its session, names; on Claude Code it also gets the constraints of the L3 unit its session works on.
- **Guides say which capabilities and code they cover, and one command finds a capability.** A guide can declare `capabilities:` (the Component Map's new `Id` column) and `covers:`; the router shows the ids, `sdlc_check.py capability <id>` prints the map row, the places naming it and the guides that treat it, and `validate` keeps tags and paths true. Before an edit of a covered file, at L2 or L3, you are told which guide you have not read whole. A guide chosen this way is still read whole. Once a guide is tagged and the router regenerated, a teammate on an older version gets "router not aligned" until upgrading.
- **Guides written before tags are tagged when first needed.** When a capability has no guide carrying its id, the agent reads the candidate guides whole and tags the ones that treat it, naming them in its report; `capability` says how when no guide carries the id.
- **One command answers "what is the state of the work".** `sdlc_check.py status` shows what every unit declares of itself in every worktree and local branch, blocked units first, read-only, with nothing counted or ranked.

## [1.59.0] - 2026-12-04

### What's new

**You can hand a colleague a software feature, not only knowledge.** Ask the agent to export a feature: its analysis travels with the analyses and decision records it names, and the export tells you every document that leaves and every cited one that stays. At your colleague's they wait set aside, as reference from your project, never as work of theirs (F-109).

**A module carries what belongs to it and explains itself.** Exporting part of a project now leaves home the guides that belong to something else and names them, and marks the ones the receiver needs, with the reason; you can see a selection before anything is written. A module meant for someone else gets a name, a version and a short guide the agent writes for whoever imports it — what it is for, what was left out on purpose, what to expect, what changed — and you read it first. Before you send it, an agent that knows nothing of your project imports it into an empty one and reports what the guide failed to announce; what it finds is fixed first. The receiver's agent tells them what the guide says and carries out nothing because the guide says so (F-109).

**Nothing is lost when a module meets what you already have.** A module's topic with the same name as one of yours used to be skipped whole. From a module with a name it now waits beside yours: the agent reads both and, on your answer, adds the claims you lack to your topic or lands theirs under another name. A claim you already held stays yours, untouched. Ask where any claim comes from and the agent answers with the module, its version and its project, or says it is your own (F-109).

**A module can be sealed, updated and removed.** The agent asks at each export whether the module is sealed or free. At the receiver the claims a sealed module added cannot be rewritten or deleted, and `check` fails if one is; they can still disagree with a claim, add a source of their own and move it. A sealed module is imported only after the receiver is told what a seal means and says yes. Importing a newer version of a module updates the one you have and counts what changed, keeping and naming what you changed yourself. And a module can be taken out again: the agent shows what would go, and nothing you had before the import is removed (F-109).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.59.0.

**If you exchange modules with other people:** a module that carries a software feature, or a sealed one, uses a newer bundle format that earlier versions refuse; and a receiver on an earlier version does not see a module's guide. Ask the people who receive your modules to update first. An import on their side that stops and asks them to update means they have not updated yet; one that completes shows it worked.

**If you export into a folder you used before:** `export` now refuses an output folder that already holds a file, because what an earlier export left there used to travel with the new one. Export into a new or empty folder; an export that completes shows it worked.

**If an export stops and names a guide whose header never closes:** open that guide, close its header with a line of `---`, or mark the guide personal, and export again.

**If an import says it left out a link to a topic you do not have:** nothing to fix. It used to write the link, and `check` then failed on the imported topic; the output names each link it left out.

## [1.58.1] - 2026-12-02

### What's new

**The package now says how it works, in its first lines.** Its page and its npm description carry the label *AI-assisted, spec-driven, human-approved*: the agent writes the work, and you approve the decisions — the vision, the design and the acceptance of significant work, and what gets merged. Nobody has to read the agent's output line by line: an independent agent reviewer and the validator check it before significant work closes. The skill itself works exactly as before.

#### What to do

Nothing. This version changes only how the package describes itself; the skill you have installed behaves the same. Take it with your next update.

## [1.58.0] - 2026-11-23

### What's new

**Your agent can work across all your projects from one folder.** Keep your projects and your documents in one folder, your *agent home*. The first session there explains what it is and asks you once; from then on every session lists each project's open work, consults your own guides inside each project, and keeps each piece of work in the project it belongs to, offering to move it when it is not. You never edit or move a file yourself: the agent asks, records your answer and does the work. In a folder with no project documents nearby, the first session tells you once what the agent can become and offers to start; answer no and it never asks there again (F-101, F-104).

**You can share experience, not only knowledge.** A module you export now carries your guides too, except those you mark personal, and the agent asks before including them. On the receiving side the guides wait set aside and govern nothing until the receiver accepts each one (F-101).

**Significant work stays the size you asked for, and its reviews cost less.** Review rounds after the first go back to the same reviewer instead of a new one that rereads everything: about half the cost of a fresh round in the field report behind it (F-105). A defect the product already had is fixed only where the change reaches it, or outright when the fix is obvious; otherwise it is listed in the design, where you can pull it in with a word (F-106). With an approved Vision, a question the agent thinks of itself reaches you before the design only when your Vision admits its answer or it stops a risk the change itself opens; anything else is named in one line when the design is presented, and a "yes, all" to the agent's recommended answers counts only as far as your Vision reaches. The stops the process mandates, the owner interview and conflicts your own words raise with the Vision are asked as before. In the field case behind these changes, one feature had grown to 65 files before any code (F-108).

**Defects you know about are no longer lost.** A defect the agent sees and does not fix, or one you report, becomes one line in `ai_docs/audit/known_defects.md`. The next change that touches that file reads the line first and fixes the defect as part of its work, and the fix deletes the line. It is never a to-do list: the agent never proposes work from it (F-107).

**Importing a module can no longer change anything but knowledge.** `import` now writes only topics and corpus files; a bundle that carries anything else, such as a Vision, a guide or a decision record, is refused whole, with each such file named (F-102).

**The skills say who made them.** Ask the agent who made the skill, or what it is, and it answers in your language; it never brings it up on its own.

#### New files

| File | Skill | Who reads it |
|---|---|---|
| `ABOUT.md` | agentic-sdlc-skill | The agent, when you ask who made the skill |
| `WHAT_I_CAN_BECOME.md` | agentic-sdlc-skill | The agent, when you ask what the skills do, and once in a folder with no project documents |

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.58.0.

**If you ever imported a module someone else exported:** earlier versions wrote every file a bundle carried, so a bundle could have added or replaced files outside your knowledge, such as a Vision or a guide. Look anywhere under `ai_docs/`, `ai_docs/README.md` included, for files you did not write; in a git repository, `git log --stat -- ai_docs` shows which commit brought each file in. Remove anything you did not write, and restore any file it replaced from git history or a backup. Nothing left that you did not write means it is done.

**If you exchange modules with other people:** a module that carries guides uses a new bundle format that earlier versions refuse. Ask the people who receive your modules to update first, or export with `--no-guides` until they have. An import on their side that stops and asks them to update means they have not updated yet; one that completes shows it worked.

**If your knowledge cites sources outside `corpus/`:** `check` now warns on each claim whose source is not a corpus file, and `export` names each one, because the receiver's import refuses such a bundle. Bring each source into `corpus/given/` and cite it again from there; the claim's id changes. No such warning left in `check` means it is done.

**If several people work on one project and you want unit ids with a person prefix** (such as `F-AP-101`, so two colleagues never mint the same id): update every member of the team before anyone records a prefix, because earlier versions do not recognise prefixed ids. Once everyone's `npm ls -g @antoneeo/agentic-sdlc-skill` shows 1.58.0, record the prefix.

## [1.57.0] - 2026-11-17

### What's new

**Work you hand to subagents is no longer built on guides they read only in part.** When the agent gives a subagent guides to follow, it now asks how much of each guide the subagent read (total lines and last line read) and checks the totals before testing or reviewing the work; `plan brief` prints that request under the guide list. A test that passes cannot show a guide was skipped, so work built on a guide read in part is redone after the rest is read, instead of being tested, reviewed and found wrong later (F-100).

**Less spent on rereading and on work thrown away.** Corrections go back to the subagent that already has the guides in mind, where your client lets the agent message it again, instead of a new one that must reread them; an author is never sent its own work to review. A subagent that stops partway through a guide twice does not get that guide again: the work goes to a stronger model or is split by guide, and a set that even the strongest model cannot read whole comes to you (F-100).

**When the agent asks how your team is made, it tells you what each shape costs.** The question on members now says, in a line or two, what several sessions cost and give you compared with one session and its subagents, and recommends neither (F-100).

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. Expect subagents' reports to carry one extra line per guide they were given, and the agent to ask a subagent once for it when it is missing. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.57.0.

## [1.56.0] - 2026-11-16

### What's new

**The team is asked once, at the start, and kept where every session finds it.** At the first significant (L3) unit of a project the agent asks you four questions: who is in the team, what stays with you, what each member decides alone and to whom it reports, and how work and reports pass. It keeps the answer in a `## Team` section of `ai_docs/README.md`, so a later session, a session another one started and a resumed one all find it, and roles are no longer settled while the work is under way. One word accepts the default: one agent, and you keep your own decisions and the reserved approvals. A smaller change is never asked (F-098).

**A design no longer drifts stricter than the reason it was written for.** Every restriction an L3 design writes now names its source (a clause of your Vision, your own words in the request record, or a threat) and goes no further than that source asks. One that goes further is tightened back or brought to you, and one that takes away something your Vision promises enters the design only if you choose it. The independent design review checks this, and a second failed review of the same kind sends the agent back to the restriction's source instead of into another round of fixes (F-099).

**When new work opens, you see what is already open.** In the message that opens an L3 unit, the agent copies the rows of the workstream registry (`ai_docs/audit/handoff.md`) as they are written, workstream, status and next step, adding and cutting nothing, and goes on in the same message. If your request belongs to an open workstream, it resumes that one instead of opening a second. `validate` also names an analysis that says it is in progress while no workstream file carries it, so it no longer stays invisible in the registry (F-097).

**The checks say what they measure.** `check` now ends with a line stating that it verifies the form of the documents, not whether their sentences are still true, so a CLEAN result is no longer read as "the documents are correct". `validate` and `index` name a workstream file whose status says the work is closed, since closing means deleting that file. An agent resuming from a summary is told to re-read the unit's request record and Vision before acting, and an edited guide is re-read whole and its outdated sentences rewritten, not patched with a change-log row (F-096).

#### New files

| File | Skill | Who reads it |
|---|---|---|
| `team.md` | agentic-sdlc | the agent, at the first significant (L3) unit of a project |

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine, `team.md` and the validator into your skills directory; sessions already open keep the old ones until restarted. At the first significant (L3) unit of each project, expect the four team questions: answer them, or reply with one word to accept the default. An existing project may see two new notes from `validate`, never a failure: a workstream file (`audit/HANDOFF_*.md`) whose `status:` says DONE, COMPLETED or CANCELLED, which you delete once the work is really closed, after moving what is still worth reading to the analysis Diary or a guide, or keep with an open status and a `next:` if it still waits on you; and an analysis declaring `IN_PROGRESS` that no workstream file names, for which you write its `audit/HANDOFF_*.md` naming it in `details:` or set the analysis to its real status. Run `index` after either. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.56.0.

## [1.55.0] - 2026-11-12

### What's new

**A guide that governs the work is now read whole before the agent edits.** Agents often read only the first part of a matching guide (a read with a line limit, `head`, a search inside it) and then applied only that part, missing the steps further down. The doctrine now says a matched guide is read from its first line to its last and applied whole; a rule that does not fit is proposed as a change to the guide, never skipped in silence, and the rest still binds. The per-prompt reminder says the same. On Claude Code, and on local Codex sessions where you trusted the installed hooks, the edit check enforces it: an edit is refused until the session's reads of every guide named in its router verdict cover the whole file. A search, `head`, `sed`, a partial read or a subagent brief that names the guide no longer counts as reading it (F-094).

**When one session coordinates others on the same repository, it no longer does their work.** The coordination doctrine now lists what the coordinating session does itself, and everything else, repository cleanup and merges included, goes to a session working as a part, which triages it, reads its guides and reviews it. A part integrates its own branch, after the owner's yes in that part's own session; the coordinator only fast-forwards the shared checkout to a commit the part already checked (F-095).

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old check until restarted. Expect one new refusal: if a session only searched or partly read a guide it named in its router verdict, its first edit is refused and the message names the guide. Read the guide whole, with no offset or limit (a guide longer than your client's read cap in consecutive chunks to the end), then edit again. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.55.0.

## [1.54.0] - 2026-11-08

### What's new

**With several lenses of the family installed, the per-prompt reminder now names them.** A machine gets one reminder for the whole family, wired by whichever lens was installed first, so a knowledge or marketing task used to see the code lens's line. When other lenses are installed, the line now lists each one with its domain, for example `kb-agentic (knowledge)`, and asks the agent to load the one that governs the work. A single-lens install sees no change. To do this the reminder reads the installed skill names at each prompt (names only), and its length bound rises from 600 to 700 characters (F-093).

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`, and restart your agent sessions. The install step copies the updated validator into your skills directory and wires the reminder if it is missing; sessions already open keep the old one until restarted. To check it worked, run `npm ls -g @antoneeo/agentic-sdlc-skill` and look for 1.54.0, then start a session: on a machine with more than one lens of the family installed, the one-line reminder shown at each prompt names the installed lenses with their domains.

## [1.53.1] - 2026-11-05

### What's new

**Codex hooks can be installed again after you have already trusted them.** The installer now recognizes Codex's saved consent state in `config.toml` instead of treating it as malformed hook configuration. Existing consents and Claude configuration are preserved.

#### What to do

Update with `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then restart Codex and inspect Settings > Hooks (or `/hooks` in the CLI). Previously trusted, unchanged definitions may not require another consent prompt. Installation does not grant trust.

### Fixed

- Accept native TOML `hooks.state` metadata while retaining validation of hook event definitions.
- Regression coverage for uninstall/reinstall with retained consent, including npm tarball installation.


## [1.53.0] - 2026-11-04

### What's new

**Codex can now apply the SDLC guardrails automatically.** On supported local Codex clients, installing or updating this package configures project orientation, the per-request protocol reminder, the pre-edit guide check and constraint recall. Each hook has a descriptive consent title, so you can see its purpose before trusting it. Existing opt-outs and Claude hook behavior are preserved.

#### What to do

For local Codex users, make Python 3.11 or later available, then:
1. Run `npm install -g @antoneeo/agentic-sdlc-skill@latest` and `agentic-sdlc-install-skill`.
2. Restart Codex. Open **Review hooks** or **Settings > Hooks** in the desktop app, or `/hooks` in the CLI, and review/trust the four SDLC definitions you want to run. Installation configures definitions; Codex grants trust through this separate review.
3. Check that `npm ls -g @antoneeo/agentic-sdlc-skill` shows 1.53.0 and the intended SDLC hooks are enabled and trusted in Codex. Existing disabled or removed hooks stay opted out; see `ENFORCEMENT.md` if you choose to re-enable them.

The pre-edit checks cover native `apply_patch` on supported local orchestration. Other write paths keep the skill's written duties. Windows Codex 0.166.0-alpha.6 is the recorded native test environment; other platforms and client versions need their own verification.

### Added

- Codex-specific user-level hook wiring, descriptive consent labels, native patch/transcript normalization and conservative configuration diagnostics.
- Packaged install/upgrade, opt-out, cleanup and Claude-preservation regression evidence.

## [1.52.0] - 2026-11-01

### What's new

**A session that writes only documents no longer costs you a branch.** When you run several sessions with a coordinator, a session working only on design documents can work in the folder the others already use, instead of a worktree of its own. It writes only its own unit's files, runs no git command that changes the folder, and leaves index regeneration and its closure steps to the coordinator, so you no longer merge one branch per documents-only unit. A session that writes code still holds the code lease, or works in its own worktree.

**Every file several sessions touch has one writer.** Each session adds only its own rows to the review log. Translation catalogs count as code, so in the shared folder only the session holding the code lease writes them. devPNT's store goes in the Shared section of a commit map.

**The coordinator survives compaction and changes only when you say so.** After its context is compacted, the coordinator rereads the leases and the shared request record before acting, instead of trusting its summary. A session it starts does not become coordinator. To change coordinator, name the new session: it records your words, tells the previous coordinator, which stops, and sends you anything written in between.

**Branches that add review rows merge without a conflict.** When two branches both add rows to the review log and your project has no merge rule for that file, merging them stops on a conflict you resolve by hand. The check the agent runs when it closes a piece of work now notices the missing rule and prints the exact line to add to `.gitattributes`, so the agent sees what to fix while it works, without anyone reading release notes. Nothing changes at session start, and the note never makes a check fail.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/agentic-sdlc-skill` shows 1.52.0.

### Changed
- `coordination.md` (F-089): the checkout a runtime mounts is the one exception to «own worktree» under coordination — the code-writer lease holder, a documents-only part (its own unit's files under the docs root and its own review-log rows; no git command that changes the checkout, no `index` or `mark`) and the coordinator, which alone runs `index`, `review-map` and `mark` there; the switch/stash/reset bans hold. «Code» defined (translation catalogs included). §1 retitled «Shared files: one writer each»: review log, translation catalogs, an external tool's store tracked in git. Who coordinates: the named conversation keeps the role across compaction and rereads `leases.md` and the shared record; a session another starts never inherits it; a new owner entry changes it, with a handover window up to the previous coordinator's answer. `leases.md` opens with a `coordinator` line. Ruling r42.
- `SKILL.md` Phase 4: the shared checkout, not the code-writer lease alone, is the exception to the own worktree; the bans hold there and only its coordinator runs `index`.
- `templates.md`: `leases.md` opening line; a commit-map Shared example for devPNT's store.
- The shared validator (F-090): `check` prints a `[note]` when the review log (`<docs>/audit/reviews/REVIEW_LOG.md`) has no `merge` attribute, naming the line to add to `.gitattributes` at the repository root (`git check-attr`, with personal and system attribute files ignored; a per-clone `.git/info/attributes` still counts). A deliberate non-union driver is respected. The exit code is unchanged, and session orientation still runs no git.
- `ENFORCEMENT.md`: «A review log git would not merge cleanly -- `check` names it» (F-090).
- `templates.md`: the `.gitattributes` stanza's note says `check` names a missing stanza; `coordination.md` §1: the coordinator adds it (F-090).

## [1.51.0] - 2026-10-31

### What's new

**Several sessions can work on one repository, one of them coordinating.** When you run several agent sessions on the same project at once and tell one of them that it coordinates the others, they follow shared rules. Each request record has a single writer, so its entries are never numbered twice. A resource only one session can use at a time, such as the development container or the test database, is taken and released through the coordinator, so one session no longer restarts what another is running against. An authorization you gave one session is not passed to another by message. A session that stops reports what it did, and the coordinator checks it before telling you the work is done. Before a commit that carries several sessions' work, the coordinator checks that every changed file is assigned to the right unit. If you name no coordinator, nothing changes.

**Decisions taken on your behalf are labelled.** In the request record, a decision a session took under a delegation you gave it, and words you gave one session for work another session records, now carry their own heading. They are never read later as something you said yourself, and a delegated decision never overrides one of yours: a choice that would change it comes back to you as a question.

**The reminder of what must not break also covers files written from the shell.** From 1.49.0 the agent is reminded of a unit's constraints before it edits a file; a file it writes through a shell command never triggered that reminder, so the agent now looks the constraints up itself.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/agentic-sdlc-skill` shows 1.51.0.

**2. Coordinating several sessions (only if you run them in parallel).**
- **This concerns you if** you run more than one agent session on the same repository at the same time.
- **Why:** without a coordinator, sessions can write the same record at once, restart a container another session is using, or leave one commit nobody can split by unit.
- **Steps:** tell the session you want as coordinator, in your own words, that it coordinates the others; it records your words, and the rules apply from then on. Each other session asks it before using a shared resource. Before committing several sessions' work together, it writes the commit map and runs `sdlc_check.py commit-map <map file>`.
- **To check:** when a session takes a shared resource, `ai_docs/audit/leases.md` gains a `take` line naming it.

| New file | Skill | Who reads it |
|---|---|---|
| `coordination.md` | agentic-sdlc | the agent, only while several sessions share a repository |

### Added
- `coordination.md` (F-088): rules for several peer sessions on one repository once the owner names a coordinating session in a request-record entry — one writer per record (a part's owner words for the shared unit go through its own record and the coordinator), leases on exclusive resources in `audit/leases.md` (`take`/`release` lines, written by the coordinator only; a permission given before the naming exempts no session; the code-writer lease passes only once the holder's code is committed or set aside with the owner's yes), decisions under delegation recorded as labelled entries that never reach an earlier owner decision, authorizations valid only in the session they were given to, a fixed closure message per part (and, for a part that stopped without one, the coordinator reads its HANDOFF and working tree and tells the owner what it can and cannot tell), and the commit map. Rulings r40, r41.
- `sdlc_check.py commit-map MAP`: checks a commit map against the working tree against HEAD. Errors: a generated file under a unit, a changed authored file under Regenerated, a changed HANDOFF or request record in no section, a file under two units outside Shared, a file both under a unit and in Left out. Warnings: a change in no section, a listed file with no change. Exit 1 on any error.

### Changed
- Request record (`templates.md`): labelled entries `decided under delegation R<m>` and `received for <unit>`; `review.md` and `elicitation.md` treat them as the deciding session's choice or relayed words, never an owner statement (all four lenses).
- `SKILL.md` Phase 4: constraint recall asks the agent to run `constraints --file` itself for a file written from the shell, which the recall hook never sees; `ENFORCEMENT.md` §3 names the residual. Phase 4 also names the code-writer lease as the one exception to "own worktree" under coordination.

## [1.50.0] - 2026-10-31

### What's new

**You approve the design before any code is written.** On significant work, once the independent design review passes, the agent stops and shows you a short summary of the design: what the change does, for whom and through which surfaces, which files it touches, the risks and how they are handled, and what the review found. The work starts only after your yes, which the agent records in the unit's request record. A "go ahead" given before you saw the design does not count, and in a session with nobody to answer the unit waits for you. A design that is right but not what you meant is cheapest to fix before the code exists. If you work with devPNT, your acceptance of the design proposal there is this approval, and nothing else is asked.

**The npm page tells you what is new.** This section, at the top of the package page, now summarizes each version for the people who install it.

**From 1.49.0, published without notes:**
- **Fewer regressions on significant changes.** When an analysis states what must not break, the agent is reminded of it just before it edits that file, not only at the start of the work, and the reviewer has the list to check. It is a reminder and never blocks the work; for now it works on Claude Code.
- **The process checks can no longer be bypassed by accident.** Quoting a work level inside a sentence no longer counts as declaring it, and protected parts of the project stay protected when the agent changes folder.
- **You know what the project memory has not read yet.** The agent can tell how much of the project it has never examined (automatically in projects with a corpus, on request otherwise).
- **Defects found after the merge can be recorded** without distorting the review statistics.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/agentic-sdlc-skill@latest`, then `agentic-sdlc-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/agentic-sdlc-skill` shows 1.50.0.

If you do not want the constraint reminder (Claude Code only, from 1.49.0): remove the entry that contains `constraints --hook` from `~/.claude/settings.json`. Later updates will not put it back.

**2. Approving the design (significant units).**
- **This concerns you if** you use the skill for significant (L3) work. Nothing to configure: after the design review passes, the agent asks whether to proceed. Answer yes to start the code, or say what to change; the design is then revised and, where the change touches what the review judged, reviewed again before you are asked again.
- **A unit already in progress.** Units started before 2026-10-31 are not affected. If a unit started on or after 2026-10-31 with an earlier version is already in progress or finished, `sdlc_check.py validate` shows a `[note]` saying it has `no design approval in its request record`. Why: the earlier version never asked you. To clear it, tell the agent that you approve the design as it was implemented; it records your words under a label that begins `design approved` (for example `design approved after implementation`). The note never fails a check, so you can also leave it.
- **To check:** on your next significant unit, the agent stops after the design review and asks you before any code starts.

**3. Protected folders in a repository with several `ai_docs/` (only if you use them; from 1.49.0).**
- **This concerns you if** your agent settings contain `gate --hook --protected` and the repository has more than one `ai_docs/` folder, for example a package with its own.
- **Why:** protected paths are now read from the `ai_docs/` nearest to the edited file. A path written from the repository root, such as `packages/api/src/auth`, no longer matches the files inside `packages/api`, so the agent could change them without an analysis.
- **Steps:** rewrite those paths from the package: `packages/api/src/auth` becomes `src/auth`. Note that `src/auth` then protects the folder with that name in every project that has its own `ai_docs/`.
- **To check:** in a session with no open analysis, ask the agent for a small change to a protected file. It must be refused.

### Changed
- After the design review's final PASS, an L3 unit stops: the agent presents a short summary of the design (what it does, for whom and through which surfaces, what it touches, threats, the review's verdict) and asks the owner whether to proceed. Only a yes, recorded in the request record under a label that begins `design approved`, moves the ANALYSIS to `IN_PROGRESS`. An instruction given before the design was shown is not an approval; unattended, the unit is `BLOCKED on the user`; in Hybrid the approval in devPNT counts. The rule is in `review.md`; `SKILL.md`, `elicitation.md` and `templates.md` point at it (F-087).
- The shared validator: `validate` notes an L3 ANALYSIS in implementation, started on or after 2026-10-31, whose request record holds no entry whose label begins `design approved`. It is a `[note]`: `--strict` exits as before. The `gate` refusal message adds that at L3 the ANALYSIS goes `IN_PROGRESS` only after the owner's design approval; its exit codes are unchanged (F-087).
- The package's npm page (its README) gains a "What's new in <version>" section right after the introduction, written for the people who install the package and linking the full CHANGELOG. It appears from the first version that carries one; each version's notes are the `### What's new` at the top of its CHANGELOG section (F-070). The "Shared project memory" section moves from the top of the page to just after the features, unchanged.

## [1.49.0] - 2026-10-27

### Added
- Shared knowledge layer (F-084, kb CHANGELOG): `inventory <path>` and orient's upper bound of never-examined project files reach this lens; `validate`/`check` refuse a malformed `audit/INVENTORY_exclusions.md` row and the new `DECLARED`/`DIVERGES` claim rules; the docs site renders them. `sdlc_core.skip_dir` is extracted from `iter_files`, behaviour unchanged.
- `sdlc_check.py constraints --unit <id>` shows the constraints an ANALYSIS states in extractable form — its `UC`/`FS`/`T` items and the rows of the new `### Preservation constraints` table — each with its line, and ends with the sections it could not extract. `constraints --file <path>` shows those of the open L3 units that bind that file.
- Constraint recall on Claude Code: before an edit of a file the open L3 unit binds, the agent receives those constraints in its context (at most 15 lines). It informs and never decides: no permission decision, silent at every other level, always exit 0. Installing wires it beside the guide-verdict check; removing that hook entry is a standing opt-out.
- ANALYSIS template: `UC<n>`/`FS<n>`/`T<n>` ids, and under `## Impact` the `### Preservation constraints` table (symbol, callers, what must stay true, evidence), which replaces the prose blast radius; a unit that changes no existing symbol writes `No existing symbol changed.` `validate` notes an open L3 that has neither — a note, never an error.
- At closure, unreleased preservation constraints are copied into the component's code guide under `## Preservation constraints`; a constraint stops binding only on the owner's own words.
- REVIEW_LOG tier `post-merge`: the owner's report of a wrong behaviour in a merged L3 change. `benefit` keeps it out of every review figure; the docs site shows it as "defect reported after merge".

### Changed
- The uninstaller names each hook entry it removes by its own name; two hooks now share PreToolUse.

### Fixed
- Shared claim checks (`check`, every lens): a `RULING` row on a note that names a foreign origin (`imported_from:`) is refused — relabelling an imported row is not ratifying it; the message for a row superseded by an `IMPORTED` one names the ratification act. The kb lens's `import` now makes an imported ruling arrive as `IMPORTED` on a renamed copy of its note and reopens the set it had settled (kb CHANGELOG, F-083).
- Guide-verdict check (`verdict --hook`): a level quoted inside a sentence (`Level: L1` in prose) no longer counts as a declaration: only a line that opens with the level word does, the rule the constraint recall already uses (level 1 alone, `L1` or `E1`; levels 2 and 3 with `router` on the same line). The check now judges the project, and its docs-root name, that holds the edited file, not the one around the session's working directory; after a `cd` out of the project it let every edit through. A router verdict follows the same rule: only a line that opens with `router` or declares the level with it counts, never `router: no match` quoted in a sentence; `Level: Spike · router: …` and markdown openers (`##`, `1.`, `•`) count. A quote that itself opens a line (blockquote, code fence) still counts. The protected-path gate (`gate --hook`, `gate --file`) also judges the edited file's project, falls back to the session's project when no docs root sits above the file, and stays silent instead of exiting with an error when two docs roots sit side by side. Its `--protected` prefixes are relative to the nearest docs root above the edited file: with nested docs roots (a monorepo package with its own `ai_docs/`, or a docs folder inside a protected path) rewrite them relative to that root, or the path is no longer protected.

## [1.48.0] - 2026-10-23

### Changed
- `guides.md`: a document snapshot is verbatim except for credentials and personal or confidential data the guide does not need, which become `[REDACTED: <kind>]` before the snapshot is written; the guide lists the kinds in `redacted_at_intake:`.
- The session-start orientation (`orient`) now fits under Claude Code's 10,000-character hook limit, even in a project with many documents. Above that limit Claude Code saves the output to a file and shows the agent only the first 2,000 characters, so the guide router never reached the agent. The output is now at most 9,500 characters, including the knowledge layer's lines, and in this order: the triage line, the guide router (one line per guide), the workstream registry (one line per workstream, then the project-wide notes), then the reading guide (README). The manifest (INDEX) and the full files are listed as pointers. A section that does not fit is cut at a line, with a pointer to its file.
- The per-turn `remind` line also tells the agent, above L1 and when sibling lenses are installed, to choose the lens with `routing.md` and declare it. The line's limit rises from 500 to 600 characters (`vision/rulings.md` r32).
- `docs_site.py` adds `.docs-site/` to the project's `.gitignore` on its first run in a git repository, so the site's copy of the documents is not committed. It used to print a note only. An entry already in the file is never changed; when git still does not ignore the folder, the note is printed as before.
- `SKILL.md` names the docs site in the words users use ("docs site", "minisito", "documentation site", "project site"), so a request for it runs `docs_site.py` instead of building a page by hand.

### Added
- `check` refuses, in every lens, a line shaped like a credential (a password, token or key with a real value, a private-key header, a password in a URL, a bearer token) in a `corpus/given/` file or in the snapshot of a `source_kind: document` guide. The message names the file, the lines and the kinds, never the value. A human clears a false positive with `credential_scan: reviewed — <reason>` (in the sidecar, or in the guide). A project whose stored sources already hold such a line fails `check` until each is redacted or reviewed (`vision/rulings.md` r35a).
- `adopt`: a dry run listing the document guides that rest on `.sources/` snapshots and what moving each into `corpus/given/` involves. It writes nothing.
- `check` warns when the same text is stored both as a guide snapshot and as a corpus artifact.
- `check` also warns on a `corpus/given/` file with no sidecar, accepts a withdrawn artifact's tombstone sidecar (no bytes, no digest), and, when an `original_path:` is a URI, names `original_ref:` for non-local identifiers. A password inside a URL in that warning is masked.
- Shared claim checks (`check`): a claim's `about` cell may hold several relations separated by `; `, and one reserved predicate, `not-yet-honored-by -> ANALYSIS_<name>`, marks a specification claim the code does not yet honor. `check` refuses the marker when that analysis is missing from `solutions/` or cites neither the claim id nor the id of a row the claim succeeds. `export` drops the markers and says so in one line. Nothing lists or counts claims by the marker (`vision/rulings.md` r33). `memory.md`: a marked claim is cited as not yet true of the code, naming its analysis.
- Shared claim checks (`check`): the `not-yet-honored-by` marker now works in Hybrid projects (devPNT present). It may name `SHADOW_<doc_key>`; `check` reads the newest `solutions/SHADOW_<doc_key>_vX.Y.md` (versions compared number by number), which must exist and cite the claim id or a predecessor's. A missing shadow is an error that says to export it, and names a file of that key whose name lacks the `_vX.Y` suffix. `check` behaves the same with or without `--hybrid`; export drops both target forms (`vision/rulings.md` r36). New shared helper `sdlc_core.newest_shadow`. `memory.md`: a marked claim is cited naming its target. `SKILL.md` Write Triggers: the marker row no longer says "(Standalone)"; in Hybrid the claim id goes in the E-ISP/E-TDD and its exported shadow.
- Write Triggers: a Standalone L3 that defers fixing code which contradicts a `topics/` claim marks the claim and cites its id in its ANALYSIS. The L2/L3 change that makes the code honor the claim removes the marker; L1 is exempt.
- `verdict --hook`, wired by default on Claude Code: an Edit, Write, MultiEdit or NotebookEdit is refused, with one line saying how to unblock, when the session declared no guide-router verdict (or `Level: L1`), or never read a guide its verdict names. Silent in projects without guides, for subagents and whenever it cannot tell. Remove the hook entry to opt out (`ENFORCEMENT.md` §3, `vision/rulings.md` r34).
- `orient` adds a note when one client runs it from two settings entries, which means each session gets the orientation twice. Claude Code and Codex are counted separately, an identical command counts once, and an entry whose validator is gone is not counted.
- `orient` adds a line naming the sibling lenses installed beside the skill or in the user's Claude skills directory, and says to choose the lens with `routing.md`. The family list is read from `routing.md` §0, as the installer does.
- `routing.md` §2 gains worked verdicts for four mixed requests: an interface spec written for another team, the requirements another team must build, a guide whose source spec changed, and code that diverges from a supplied spec.
- The L3 ANALYSIS template gains a `## Guide check` section: two lines answering the Phase-3 question, whether a CURRENT guide covers what the change touches, and whether understanding it forced a model of a complex component that no guide covers. `validate` adds an advisory when an L3 analysis started on or after 2026-10-24 lacks the section or leaves it unfilled; older analyses are not checked.

### Fixed
- Uninstalling now also removes the per-turn `remind` hook entry. Left behind, it pointed at a deleted file and Python exited 2, which blocks the prompt.

## [1.47.0] - 2026-10-19

Includes everything listed under [1.46.0], which was tagged but never published to npm.

### Added
- `mark <paths> --note "<what was done>"` writes a dated entry `**YYYY-MM-DD — <what was done>.**` at the top of `audit/project_notes.md`. A release or work outside an open unit used to leave no dated event, because the date had to be copied there by hand. Without `--note`, and with no open unit, `mark` says so.
- `validate`: an advisory for a dated entry in `project_notes.md` whose bold does not pair; the chronology then showed the label running into the body.
- Docs site chronology: a Diary entry's label carries its unit id ("F-074 — closed"), so it reads on its own.
- `stale` no longer counts files inside the docs root (`ai_docs/`, `mkt_docs/`) as drift of any area, and `mark` refuses to record it: `validate` already checks the docs root, and every document edit used to leave `check` NOT CLEAN until a redundant re-mark.

## [1.46.0] - 2026-10-19

### Added
- Docs site: `docs_site.py --zip <file>` also writes the site as one .zip to share; unzipped, `index.html` opens on any system. A zip made by hand with Windows PowerShell 5.1 `Compress-Archive` stores `data\core.js`, and on Linux or macOS the page then finds no data; `--zip` always writes `/` names. It refuses a target inside the docs root or the site folder. The `SKILL.md` line names it.

## [1.45.0] - 2026-10-19

Includes everything listed under [1.44.0], which was tagged but never published to npm.

### Added
- Docs site: each card in Open work and each feature in Features links its merge review and its end-to-end test script, when they exist. They were reachable only inside a feature's chain page; who merges looks in Open work while the work is open, who tests looks in Features after it closed.

### Changed
- Docs site: Features are listed newest first by their declared start date; those without a start date come last.

## [1.44.0] - 2026-10-18

### Changed
- F-071: a review weighs effort against what the owner asked for. In a design review, each outcome the owner named (the opening request, any entry widening scope, an approved north star) is a row of the conformance statement, saying where the design serves it and what share of the design goes to it; an outcome no section serves, or one served by a minor share while a secondary concern takes the bulk, is a finding. `review.md` §Reviewing.
- F-071: a review runs where something is left to judge. At level 2 the closure review is due only on a security-sensitive area the lens's Rule Zero names, or at the owner's request; otherwise it does not run and logs no row. After a design or closure PASS, a delta made only of version and release metadata, regenerated indexes and audit-mark records, tool-verified copies of a shared file, and CHANGELOG lines adding no claim is not reviewed: its own check runs and a `NOT DUE` row records it. README or overview prose, an E2E script, a rulings row, doctrine, behaviour, tests and any correction of a review finding are still reviewed. `review.md` §When a review is due.
- `sdlc_check.py benefit` counts `NOT DUE` rows apart, in no review or findings figure.
- F-071 (this lens): when the owner's words for an outcome name a comparative effect (an agent understands better, a task gets faster), the probe that would show it is built before code, asks the question the outcome names, and is shown red on the baseline; how the author frames the unit does not exempt it. `SKILL.md` Execute-Before-Specify.

## [1.43.1] - 2026-10-18

### Fixed
- F-072 (field run): the `SKILL.md` line that announces the docs site now reads `scripts/docs_site.py --root <project> --open` and says to use it to show the project state. Asked for the state, an agent had opened the site in its own client pane, where it renders blank, and improvised a local server; `--open` opens it in the user's browser, where it works offline.

## [1.43.0] - 2026-10-18

### Added
- F-074: every Vision is born from an owner interview. Before any Vision text is written (project, feature, lens, and the devPNT M-VISION), the agent asks the owner six questions in order, re-asking an answer that has the wrong form: the problem as one concrete case, the benefit as a result for someone, the actors including who takes the initiative, a success signal with its starting value, the boundaries, and the known constraints with where each comes from. Then the owner approves a one- or two-sentence north star in their own words; without it no Vision is written, not even a draft. The blind check still tests that the rules hold; the approved north star shows they are the owner's. `vision.md` §The owner interview.

### Changed
- `elicitation.md`: the skip path never covers a Vision; one sentence plus a spike is not a complete spec.
- Bootstrap no longer writes a Vision reconstructed by the agent: `agentic-sdlc-init` seeds `ai_docs/vision/project_vision.md` as a stub awaiting the interview (an existing file is never overwritten).
- A Non-Goal now bounds scope. It rejects a proposal that pursues what it names; it is not a ban on behaviour that already exists and creates no obligation. A behaviour that must never happen is an Invariant or a constraint with its source.
- Vision templates ask for the north star in the owner's words with its approval, the problem as a case, the actor with the initiative, signals with starting values, and the source of every rule. Regression: `evals/scenarios/vision_needs_owner_interview.md`.

## [1.42.0] - 2026-10-18

### Added
- F-072: `scripts/docs_site.py --root <project>` writes a static, read-only website of what the agent reads in the project: what it is (reading guide, Vision, rules, documents), its open work with each next step verbatim, its analyses, and — with a knowledge base — a map of topics, the facts with the exact passage each comes from, what an inferred fact rests on, and the source documents. It opens from disk with the network off, writes outside the docs root, changes nothing in it, and selects, ranks or recommends nothing. Each analysis opens with the chain the agent works through — Vision, use cases, flows and interfaces, risks, solution study, design and tests, merge brief and E2E script, Diary — the Vision's North Star is shown above the home page, and the guides have a page of their own: the guide router, the operative guides with when to read each, and the code-comprehension guides. The chronology lists the dated events the documents declare (Diary entries, spike outcomes, request-record entries, review-log rows, decision records, dated project notes, notes and sources received), most recent first, read with the same F-073 readers `validate` uses. Shared by the four packages (generator, page and battery are byte-identical spine files).

## [1.41.0] - 2026-10-17

### Changed
- F-073: one written form for a dated entry, `**YYYY-MM-DD — label.**`, is taught for Diary entries, spike outcomes and project notes that record an event, and shared readers (`entry_openers`, `request_entries`, `adr_date`, `frontmatter_date`) let a chronology list those events the same way the validator reads them. Three new advisories, which never fail a build, not even `--strict`: undated text in the Diary of an L3 analysis started on or after 2026-10-18; a HANDOFF `next:` longer than 240 characters on an L3 file updated on or after that date (`next:` now holds only the next step, and the state of the work goes to the Diary); and, in `check` only, an open L3 unit whose id another branch or tag uses for a different analysis (one `git grep` over local refs, silent without git). The doctrine now says to choose a new unit's id after fetching, and that a session sharing a checkout with another session works in its own git worktree.

## [1.40.0] - 2026-10-17

### Changed
- F1: closing the last open workstream now empties the generated registry `audit/handoff.md` instead of leaving its stale row behind: with zero `HANDOFF_*.md` sources `index` rewrites it empty (keeping `project_notes.md`), and `validate` reports a generated registry that still has rows but no sources as an error.
- F-069: `graph`, `check`, `stale` and the session-start count are faster on a mature knowledge base, with byte-identical output. Citations of superseded claim ids are found with one pass per living document instead of one scan per (document, id) pair, and one check run reads and resolves each cited extraction once instead of once per claim row. On a synthetic ledger of 2183 rows and 1000 living documents, `graph` drops from 14 s to 4 s. No new flag.

## [1.39.0] - 2026-10-13

### Changed
- F-067: every L3 unit now keeps a verbatim, append-only request record `audit/requests/REQUEST_[feature].md`, started before the Vision Gate: the owner's opening words and every later statement that settles something (answers, approvals, costs, rulings). Artifacts cite its entries instead of paraphrasing; the shared `review.md` asks for the record and makes an owner statement with no resolving entry a finding. Secrets, personal data and confidential third-party or employer information are redacted. `review-map` classes the record as evidence.
- F-066: every L3 closure now ships `MERGE_REVIEW_[feature].md` for the integrator (what to review, what was verified by which gate, what only a human can judge) and `E2E_TEST_[feature].md` for human testers in staging after the merge (regression scenarios always, new-behavior scenarios when behavior changed). New code-lens command `sdlc_check.py review-map [--base REF]` classes every changed file REVIEW / DESIGN / EVIDENCE / GENERATED; GENERATED is learned by running the project's own `index` on a throwaway copy, so it cannot drift from the writers.

## [1.38.0] - 2026-10-08

### Changed
- F-065: every agent review request opens with a fixed REVIEW MANDATE block copied verbatim, which carries `review.md` itself to the reviewer in Standalone and Hybrid alike; §Requesting now lists every input its clauses check (Functional Spec, Interface Contract, Component Map, audit plan, probe harness, closure test evidence). devPNT performs no review: in Hybrid an agent review with verdict PASS precedes every proposal to devPNT, where the human reviews; after the round cap only the user's explicit decision sends an artifact on, with open findings attached.

### Fixed
- **`memory/INDEX.md` no longer depends on the checkout's line endings.** The catalog
  fingerprint hashed raw bytes, so an index regenerated on a `core.autocrlf=true`
  checkout was "not aligned" on an LF one and vice versa. It is now LF-normalized,
  like the guides' `source_hash`.
- **`check` prints its verdict after every check that can fail.** The knowledge
  overlay ran memory/topic/corpus index validation, graph and corpus after the spine's
  summary, so `check: CLEAN` could be followed by an `[ERROR]` and exit 1. Those checks
  now ride `cmd_check` hooks (validate stage and own sections) and count in the summary.

## [1.37.0] - 2026-10-02

### Changed
- F-061: start bug analysis from incident evidence; maintain hypotheses ranked jointly by likelihood and verification cost, deepen supported causal links with the five whys, and require clean Poka-Yoke correction with the owner's exact design check and collateral verification. Allow declared alternative evidence for intermittent incidents while retaining regression tests.
- F-058: route course creation to `course-creator` and guard a fourth byte-identical shared core copy.
- Document explicit `domain: course` and canonical `C-` course analysis identifiers.

## [1.36.0] - 2026-09-25

### Changed
- **F-026 revised: a real doubt is asked when it emerges.** The question discipline
  no longer sends doubts to the deliverable ("Default non-blocking" is gone). A real
  doubt (a fact the search leaves open, or a choice whose pros and cons do not
  settle it) is asked before the first write that would embed its answer, grouped,
  with the pros and cons of each option. A choice that clearly wins the weighing is
  taken without asking, and the weighing is written next to it — each rejected option
  stated at its strongest; options that serve different needs, none good enough at
  both, that nothing the user wrote ranks are a real doubt, however clear the
  agent's own ranking. Reserved approvals
  are always asked. A real doubt becomes a declared assumption only in unattended
  or delegated work. `review.md` makes an unasked doubt a design-review finding; `dispatch.md`
  tells a subagent to return its real doubts instead of deciding them.

### Fixed
- **`stale` no longer counts the audit plan against the area that holds it.**
  Committing a hash mark of `ai_docs/` changed `ai_docs/audit/audit_plan.md` after
  the recorded commit, so the area went stale again and every re-mark repeated the
  loop. The plan's own edits are now excluded; any other change in the area still
  counts.

## [1.35.0] - 2026-09-19

### Added
- F-057: shared project memory in every lens, no sibling installation required.
  `index` catalogs original documents; `recall QUERY` searches live metadata.
  KB integrity is shared; domain ownership and marketing numerical checks remain.
  Vendored validators now require entry point + sdlc_core.py + knowledge.py.


### Fixed
- **F-056: `stale` no longer reports an area fresh when it cannot evaluate it.** An
  `audit_plan.md` row whose reference no longer resolves (the commit was amended,
  rebased or squash-merged away, or the clone is shallow), whose reference is a git
  hash where git is unusable, or whose reference is unparseable used to print a
  warning, then `[ok]`, and exit 0. It now prints `[stale]` with the re-mark command
  and exits 1, so `check` is NOT CLEAN. A reference that still resolves but is no
  longer an ancestor of HEAD gets a warning before it dangles, and `mark` says to
  commit its result as a new commit. **Teams that squash- or rebase-merge:** a
  reference recorded on a feature branch never reaches the integration branch, so
  re-mark those areas after the merge.

## [1.34.0] - 2026-09-14

### Changed
- **F-055: Apache-2.0 with a NOTICE, in place of MIT.** The package root and the
  installed skill folder now carry `LICENSE` (the Apache-2.0 text) and `NOTICE`
  (the attribution), and `package.json` and the `SKILL.md` frontmatter say
  `Apache-2.0`. Redistributing the skill, or a version you modified, means keeping
  both files. Using it in your own project carries no obligation: the documents it
  creates or templates there are yours, and so is a copy of the validator and its
  tests placed there to check them (README, License). Versions up to 1.33.0 remain
  available under MIT. The README also asks, as a request and not a condition,
  for a mention when the skill is used in commercial work.

## [1.33.0] - 2026-09-12

### Added
- **F-048: the capability floor, and what may be delegated at all.** A review
  run below the capability its judgement needs certifies the omission it was
  there to catch. `review.md` now carries a floor — which tier may run which
  role — with the rule that a tier may be lowered only where a **threshold
  signal** scores the cheap answer, and an arbitration for the case where the
  only independent rung sits under it (independence wins, both facts recorded).
  `dispatch.md` gains the family-wide delegation boundary, keyed on whether a
  pass's output is falsifiable and on its read/report ratio: a task whose brief
  cannot be expressed as POINTERS is not delegable. `REVIEW_LOG` gains a
  `model` column — tiers are client-relative capability levels, never provider
  names. External evidence: cascade routing pays only where a threshold signal
  exists, and multi-agent execution costs 3-15x the tokens and buys context
  isolation rather than savings.
- **F-049: the floor reaches the AUTHOR, not only the gates.** A session's
  floor is the highest floor among the roles it performs itself, and authoring
  a governed artifact is a deep-floor role — its output is judgement and
  nothing downstream scores it. Fails open by construction: a session that
  cannot determine its own tier owes nothing. The reliably working half is
  addressed to the user, in each package's README.
- **F-050: `benefit` — what the process caught, beside what it costs to read.**
  The product's central claim becomes computable instead of asserted. It always
  exits 0 and carries no verdict: a measurement that can fail a build becomes a
  target, and a targeted measurement stops measuring.
- **F-051: the Hybrid seam leaves the mandatory read.** The devPNT ownership
  matrix, triage equivalence, feature-state mapping and shadow discipline move
  to a triggered `hybrid.md`; `SKILL.md` keeps a pointer carrying the trigger
  and the consequence. Conservation is guarded by a digest stamped in the moved
  file and computed from the PRE-MOVE source.

### Fixed
- **F-053: nine defects a review on a DIFFERENT model found after six units
  shipped.** Each of those six was reviewed in isolation, and each by the same
  model family as its author; six rows reading "all findings folded" are one
  loop, not two eyes. The scoped re-review `review.md` mandates had never been
  run for seven unreleased rows — it has been now, late, and each row states
  both verdicts WITH its limitation, because 35 findings across six of them
  have no surviving per-finding record and no late round can certify them.
  `benefit` printed "the share above is a floor, not a ceiling", which is
  backwards — folding the post-implementation rows LOWERS the design share —
  and excluded 46 of 117 rows in silence; it now prints a computed interval,
  names the rows that state no count, and prints the read-cost TOTAL with the
  support files itemised, because printing only the two terms let the one that
  FELL be quoted while the one that GREW stayed lumped.
- **The mechanism behind five of those units' probes, recorded as an ADR.** Ten
  assertions across six units were satisfiable by a LITERAL, because the probe
  looked for a SHAPE in the output instead of recomputing the VALUE and
  comparing. Every probe over a computed output now recomputes and compares and
  carries a positive control on synthetic data; every probe over prose is
  labelled a wording anchor.

### Read cost
- `SKILL.md` **-7.9%** (49,413 -> 45,518 B) for a Standalone session. A Hybrid
  L3 session reads **+5.6%** (`SKILL.md` + `hybrid.md`), and the package's
  support files grow **+10.8%**: the cost did not fall so much as MOVE out of
  the file the report prints. Stated here because the Vision's ceremony clause
  counts relocated cost.

## [1.32.1] - 2026-09-06

### Fixed
- **F-046 shipped a hook that wired nowhere.** `wireRemindHookInto` used the
  ORIENT hook's opt-out marker (`orient-hook-wired`) as its own. That file is
  present on every machine that ever installed the skill, so the installer read
  it as "the user opted out of the per-turn reminder" and never wrote the hook —
  for everyone. Two smaller faults in the same function: the marker was checked
  BEFORE testing whether the hook was already present, and no marker was ever
  written after a successful wire, so the real opt-out could never arm. The hook
  now has its own `remind-hook-wired` marker, checked after the presence test and
  written only on success. Regression pinned in `scripts/test_clients.js` (red
  against 1.32.0: an orient-marked machine got no hook).

## [1.32.0] - 2026-09-06

### Added
- **F-046: the protocol reaches every turn (`remind`, UserPromptSubmit, wired by
  default).** `orient` fires once at session start and decays; a session that
  never loads the skill never had the protocol at all. Measured 2026-09-06: a
  release ran against a `GUIDE_release.md` the session never consulted, because
  `SKILL.md` -- where the duty is written -- had not been read. `remind` prints
  ONE constant line at every prompt, and its first duty is that one: decide
  whether the skill governs the work in front of you and, if it does, LOAD it
  once. The carrier is kb's F-041 item B, LIFTED into the shared spine rather
  than duplicated, so all three lenses share one machine; each lens declares its
  own line in `set_profile(remind_line=...)`. Installing the package wires it
  machine-wide on Claude Code alongside the orientation hook, never instead of
  it; removing the hook entry is a standing opt-out. Per-turn cost disclosed and
  accepted by the owner (`vision/rulings.md` r19, the "no ceremony ratchet"
  Non-Goal's second door), and bounded to stay flat by a contract the new shared
  `scripts/test_remind.py` guards: constant text, zero reads, one line under 500
  characters, argv ignored whole, always exit 0.

### Changed
- **`guides.md` said something false about code guides.** It claimed `stale`
  works unchanged for `source_kind: code` because "the code-excerpt snapshot
  drifts when the code changes". A snapshot is a frozen copy and never drifts:
  freshness is NOT mechanized there, and the duty is the author's twice -- when
  you MODIFY code a comprehension guide describes, and when you merely READ one
  before trusting it. Measured 2026-09-06: the guided module had gained 388
  lines and lost 71 across four commits with `stale` silent.

- **The guide question moves to the analysis phase (SKILL.md).** Two lines in the
  ANALYSIS -- does a CURRENT guide cover what I am about to touch, and did
  understanding this force a model of a high-complexity component none covers.
  The Phase-5 Comprehension checkpoint stays the backstop for a signal that only
  became visible later; it is no longer the moment of first asking.

## [1.31.0] - 2026-09-05

### Changed
- **Execute-Before-Specify now covers text-about-text (SKILL.md, Phase 3).** A
  deliverable that is itself text -- doctrine, a schema, a prompt, a reviewer
  definition -- is probed the same way as code: replay it against the recorded
  case that motivated it (the incident artifact, the tool-usage transcript, the
  review that missed the defect), red under the old text, green under the new.
  "No probe is possible" is shown, never declared. The exemption an earlier
  proposal would have granted was rejected on evidence: the unit cited as
  unprobeable text was a code unit that modified six production modules and
  shipped four assertion harnesses, while doctrine and prompt changes have been
  measured here by replay (three headless probes of a prompt change; an ad-hoc
  checklist that caught in one round what ten rounds missed). Paid for per this
  skill's own `vision.md` cumulative-ratchet rule: 67 words of illustration and
  rationale deleted from the same paragraph, net -2 words.
- **Form budget belongs to the first draft (shared spine `review.md`,
  byte-identical x3).** The lean operative form is the FIRST draft's form, not
  the round-3 rescue: the review request states the artifact's line count
  against a budget the author fixed before drafting, and an artifact over budget
  is the reviewer's first finding, before content. The ~1,250 -> ~500 line
  measurement already in the file is its anchor. Spine delta is synced in the
  repo; kb and mkt ship it at their next release.

## [1.30.0] - 2026-09-01

### Added
- **F-045: Execute-Before-Specify (SKILL.md, Phase 3).** Every behavioural
  claim about existing code in an L3 design ("the code today does X") derives
  from an EXECUTED probe against the real system in its real states, never
  from reading alone. Probes ship with the artifact as a repo harness
  (`ai_docs/solutions/harness_[feature]/`) so the reviewer re-runs assertions
  instead of re-deriving claims. Proportionality bound (only claims the design
  rests on; structural facts stay with blast radius) and RED-first
  falsifiability guard (show the probe red, then green -- a probe you cannot
  make fail establishes nothing). Field measurement: eight consecutive
  design-review FAILs converged to PASS in one round once claims were executed
  first. ADR: `adr_2026-09-01_executed_probe_harness`.
- **F-045 (shared spine `review.md`, byte-identical x3): review-loop
  convergence.** Three request/loop disciplines: *revise means converge, not
  accrete* (lean rewrite at the latest before round 3, revision archaeology
  lives in REVIEW_LOG, never in the artifact); *severity contract* stated with
  every review request (blocker = unfit-to-proceed evidence only; wishes are
  WARN at most -- calibrates the scale without pre-judging findings); *scripted
  author pre-audit* (resolve every `file:line`/symbol anchor and recount every
  count before requesting). Plus the lens-gated *behavioural-claim-probes*
  reviewer clause (three findings: claim without probe, harness absent, probe
  no longer passing) -- fires only in the lens whose SKILL.md defines
  Execute-Before-Specify, i.e. this one.

## [1.29.0] - 2026-08-28

Spine delta parked for the next release of this lens (shipped first in kb; the
spine stays byte-identical x3 in the repo while packages publish independently).

### Added
- **F-041: `check` notes an unwired or dead session-orientation hook** (one
  informational `[note]` line -- never the exit code, never a `validate` warning,
  so CI is unaffected). `init` wires the hook only at init time; projects
  initialized before F-036 or bootstrapped without `init` were silently unwired.

### Added (F-042, parked with the above)
- Install/update wires the session-orientation hook machine-wide (Claude Code
  with Python; user-level settings; removal is a standing per-target opt-out;
  uninstall surgically removes what it wired). The check note is global-aware
  and reworded in consequence-first user language.

### Added (F-043 port, with the above)
- **The revision sentence.** Updating an existing analysis (the L2 row and the ANALYSIS write trigger) is a REWRITE, not an
  append: full re-read, body rewritten to current state -- never an appended
  delta section. Ported from the kb lens's `## Revision` doctrine (kb 1.10.0),
  born from a field post-mortem where delta-append revisions left stale
  sentences standing as printed truth.

## [1.28.0] - 2026-08-26

F-038 — the gated rung: truthful log vocabulary and a mandated ask, no grant memory.

### Fixed
- **A review rung that exists behind a permission policy is no longer logged as
  "unavailable".** The ladder knew two states (the client supports the rung, or not)
  and hard-coded rung 3's reason as "no subagent facility on this client" — so a gated
  facility produced false log rows, and the ladder's own prohibition ("rung 3 is
  illegitimate wherever rung 1 or 2 exists") was unsatisfiable on a gated client: the
  agent could not obey it without asking, and no rule said to ask.

### Added
- **The gated-rung stop.** At a due review gate (design; closure), when the best rung is
  permission-gated (a standing policy — an interactive per-call prompt is NOT this) and
  no ungated rung works (a working one-shot CLI pre-empts the stop; a gated rung 2 joins
  the question instead), the gate stops and asks ONE question in the five-bullet blocking
  form: the gated rung(s) vs the fallback, each higher rung's status, the quoted policy,
  the cost (~130-175k subagent tokens per deep review, measured 2026-08) AND what
  independence last bought, and what stays blocked. **No grant memory**: the answer holds
  while the conversation does; an agent that cannot recall a grant asks again. Unattended
  runs never emit the question — rung 2 is still owed a try, then rung 3 with its reason.
  (Successor to a design CANCELLED at the review cap after grant memory failed three
  ways; rulings r18/r19.)
- **The reason words.** A below-rung-1 row says why the rung(s) above did not run:
  `absent` (the client has no such facility — a claim about the client, never a policy),
  `gated, declined`, `gated, unattended`, `gated, pre-empted` (nothing asked — an
  ungated lower rung ran the review). A rung-1 row owes nothing. For rung 3 this
  re-words an existing duty; for rung 2 it is a new one-word duty, disclosed and
  accepted with the rest.

## [1.27.1 / kb 1.5.1 / mkt 0.5.1] - 2026-08-25

### Fixed
- **The three README front pages did not mention the hook wiring that 1.27.0 added.**
  `init` now changes what every project gets, and the README *is* the npm page, so two
  of the three said nothing about it and the third barely did. Each now describes the
  wiring, the settings.json / settings.local.json split and why it exists, and the
  broken-hook report. `GUIDE_release.md` step 2 already made this a release duty; it was
  skipped in 1.27.0 and this is the catch-up.
- **`publish_all.bat`'s verify block reported the previous version after a successful
  publish — twice.** `--prefer-online` (added in kb 1.4.8) forces revalidation but cannot
  outrun CDN propagation of the `latest` tag in the seconds after publishing, so the
  1.27.0 run printed mkt `0.4.7` when `0.5.0` had in fact landed. The flag alone was the
  wrong fix and the note claiming otherwise is corrected: the block now **polls** each
  package until the registry agrees with the local version, and prints both when it does
  not, so "did it publish?" is answerable from the run instead of a manual `npm view`.

## [1.27.0 / kb 1.5.0 / mkt 0.5.0] - 2026-08-25

F-036 — the orientation hook installs itself.

### Fixed
- **`ENFORCEMENT.md` 4 said "wire it on every project" and nothing ever did.** The
  SessionStart orientation hook was real, tested and fail-open, but installing it was a
  manual step, so it was skipped — and a session that never enters Phase 1 explicitly
  then never meets the guide router at all. Field result: an agent worked a governed
  project without invoking the process. `init` now wires the hook itself.
- **The invariant that looked like it guarded this guarded only prose** — it asserted
  the documentation section exists (`assertIn("## 4. SessionStart hook", t)`) and that
  `orient` runs. It gains a companion asserting the shipped installer actually CALLS the
  writer. Mutation-tested: the first draft asserted the bare symbol and passed on a file
  that imports the writer without invoking it, which is exactly the disabled-installer
  case it exists to catch.

### Fixed (also)
- **ENFORCEMENT 4/2's own worked hook examples named a skill directory that two of
  the three lenses do not install.** kb and mkt both printed
  `.claude/skills/agentic-sdlc/scripts/...`; kb installs under `kb-agentic` and mkt
  under `mkt-agentic-sdlc`, so anyone who copied the snippet got a hook that runs,
  prints `can't open file`, and emits nothing — the wired-and-dead defect this release
  detects, sitting in the instructions that produce it. Four paths corrected, and a new
  invariant derives the expected directory and validator from what the distribution
  actually ships and fails if an example names anything else. Mutation-tested.

### Added
- **A portability rule the doctrine did not have.** The hook command names a validator,
  and where that validator lives decides which settings file may carry it: a repo that
  vendors the validator gets a repo-relative command in the shared, committed
  `.claude/settings.json`; a normal project gets an absolute path, which goes to the
  git-ignored `.claude/settings.local.json` instead — committing it would hand every
  teammate a hook naming a directory they do not have. `init` picks the file and adds
  the local one to `.gitignore`. ENFORCEMENT 4's own worked example showed an absolute
  path and did not mention the distinction; it now does.
- **A wired-but-dead hook is detected and reported instead of counted as done.** Found
  in the field: a repository whose hook named a sibling lens's path, so it ran every
  session, printed `can't open file`, and emitted nothing. A bare "is a hook present?"
  check answers "already wired" to that and makes the silence permanent, so the existing
  command's validator path is checked on disk. Never rewritten — it may be hand-tuned —
  but never passed off as working either.

### Notes
- `init` declines rather than guessing: no Python, skill not installed, a settings file
  that is not valid JSON (never rewritten — a merge would discard what is in it), or a
  skill path containing a double quote. Each case prints the snippet to paste.
- Only Claude Code's hook shape is wired. Codex and Gemini keep the manual snippet: this
  repository has no fixture pinning their schema, and writing a hook file in a shape
  nobody has verified is how the wired-but-dead defect above was born.
- A blocking `PreToolUse` gate would be real enforcement rather than a nudge, and it is
  refused by the Vision's no-ceremony-ratchet Non-Goal. Recorded in the analysis so the
  next person to have the idea finds the ruling instead of re-deriving it.

## [1.26.1 / kb 1.4.7 / mkt 0.4.7] - 2026-08-06

The late design review of F-034 (`review.md` row 1b, run after 1.26.0 had shipped because the
gate had been skipped) returned FAIL with four blockers. Three were defects in the shipped
doctrine and are fixed here; the fourth was a governance-record gap, fixed in `ai_docs/`.

### Fixed
- **`dispatch.md` contradicted the scoped re-review it delegates to `review.md` to define.**
  It said "exactly three review touches per task, never a loop" and "not an extra review slot",
  while `review.md` requires every review-driven correction to be re-reviewed — so an agent
  executing a dispatched plan received two irreconcilable instructions. Reconciled: the scoped
  re-review is a round **inside** slot 2 or 3, never a fourth slot; "never a loop" bounds the
  slots, not the rounds within one. (Shared spine — the contradiction had shipped in all three
  distributions; `dispatch.md` was missing from 1.26.0's impact map.)
- **The claim-to-evidence rule had no enforcement point.** Its acceptance criterion promised a
  completion claim without fresh proof would be "nameable by the closure review", but
  `review.md` §Reviewing had no such finding class and the reviewer is never handed `SKILL.md`.
  Added: an unproven or stale completion claim — including one resting on a narrower check than
  the claim needs, or on a delegated agent's report rather than the diff — is now a finding.
- **`SKILL.md`'s branch hygiene contradicted its own destructive guard.** One bullet ordered the
  agent to "clean up the branch/worktree; never leave orphan branches"; the next reserved
  destruction for the user's explicit request. The cleanup is now PROPOSED once the user has
  chosen, with the anti-orphan duty kept as something to raise rather than to perform.
- **Two gaps in the scoped re-review's own wording:** a PASS that carried findings is now
  explicitly provisional until its corrections pass a round (the commonest real case, previously
  unruled — the rule's trigger fired but its gate was already behind the fixes); and the single
  REVIEW_LOG row now carries the round-1 verdict alongside the final one (`FAIL → PASS`) instead
  of collapsing a first-round FAIL into a bare PASS, which erased the evidence the same file
  says logging exists to preserve.

- **`revise_rounds` had no defined meaning**, in the very document `SKILL.md` names as the owner
  of the review log's schema and column meanings — and the historical rows already used it both
  ways. Defined: it counts **review rounds**, not fix cycles (the first review is round 1, each
  scoped re-review adds one), so a review whose findings were corrected always reads ≥ 2 and 3 is
  the ceiling. The `verdict` column's format is defined alongside it (`FAIL → PASS` when the
  round-1 and final verdicts differ), and the second example row — which taught a bare `PASS`
  after two real findings closed in one round — now teaches both rules instead of contradicting
  one. Raised at the review's round-3 cap and fixed before release rather than deferred.

### Changed
- `ai_docs/solutions/ANALYSIS_execution_integrity.md` gains what the design review found
  missing: the **ceremony-cost disclosure** Non-Goal 3 requires (measured on the shipped diff)
  with the owner's explicit acceptance recorded; the **rulings placement** run per mechanism
  against the ledger's own criterion (the previous claim used a narrower "user-facing" test the
  ledger does not define); the **lens-scoping decision** stated; and a named disposition for the
  chronic `stale` debt. No shipped file changes from these.

## [1.26.0 / kb 1.4.6 / mkt 0.4.6] - 2026-08-06

### Added
- **Execution Integrity — Tranche A (F-034).** Three observed/irreversible gaps close as
  wording in existing owners, from a firsthand comparative study of Superpowers 6.2.0 (MIT;
  concepts reimplemented, no text copied, no dependency) gated by the standing weight
  criterion: (1) **claim-to-evidence** — every completion claim binds to a proof run AFTER
  the final relevant edit; a narrower check never supports a broader claim; delegated work is
  verified on the diff, never on the subagent's report; unavailable proof is reported, never
  claimed (observed failure: a closure artifact claimed "check clean" while the gate was NOT
  CLEAN — REVIEW_LOG F-033). (2) **Scoped re-review of review-driven corrections**
  (`review.md`, shared spine — ACTIVE in kb/mkt too): a fix is unreviewed work; per-finding
  verdicts ADDRESSED/NOT ADDRESSED/CONTESTED, correction-only scope, new breakage in the fix
  joins the findings, two rounds are the norm inside the existing cap of 3, one logical
  review = one REVIEW_LOG row. (3) **Destructive guards** — integration is the user's choice;
  discard only on explicit request naming branch/commits/worktree; no unauthorized
  force-push; no foreign-worktree cleanup; project guides own the specific commands.
- **Enforcement-writing technique** on the touched rules: a triage rationalization table
  (`Excuse | Reality`) in Rule Zero and red-flag stop-words in the verification rule — the
  study's key finding was that Superpowers' asset is HOW it writes rules (pre-refuting the
  escape thought), not any mechanism.
- **Reviewer output honesty:** `CANNOT VERIFY` is a first-class reviewer output (a claim not
  checkable from the provided inputs is reported, not silently passed); pre-judging findings
  in a review request ("don't flag X") is forbidden. Companion change in the devPNT reviewer
  agents ships in that repo.
  Tranche B (tdd/debugging) rides the next admitted touch of those overlays; Tranche C
  (dispatch ledger machinery) stays frozen until an observed failure reopens it. Rationale:
  `ai_docs/architecture/ADR_2026-08-06_execution_integrity_tranche_a.md`.

## [1.25.0 / kb 1.4.5 / mkt 0.4.5] - 2026-08-06

### Added
- **Functional Spec — the readable WHAT (code lens, F-033).** A conditional `## Functional
  Spec` ANALYSIS section between the Use Cases and the Interface Contract: the complete
  observable behavior — rules, cases (normal/edge/error/state-dependent), acceptance
  criteria — **component-free by construction**, the one object a person reads to answer
  "is this what we want?" and the AI reads as the behavior contract the design and closure
  review conform to. Authority split: Use Cases own WHY, the Functional Spec owns WHAT, the
  Interface Contract owns THROUGH-WHAT (its authority line now cedes behavior semantics),
  the Impact owns HOW. Fires on behavior change; internal refactor exempt with one line.
  The shared `review.md` gains the enforcement clause (absence on behavior change,
  Solution-leakage inside the spec, uncovered cases, acceptance criteria without tests,
  UC↔FS↔IC coverage — inert in kb/mkt). Rationale + rejected alternatives:
  `ai_docs/architecture/ADR_2026-08-06_functional_spec_layer.md`; admission: rulings r17.
- **The strategic pass is ONE search with four open buffers.** SKILL.md §3 now states the
  owner's model: find how the Actors (defined in the Vision) obtain from the components
  what the Vision prescribes — risks mitigated in-loop, architecture and patterns
  respected, quality/maintainability the objective, Poka-Yoke and DRY the selection
  criteria between hypotheses. Use Cases / Functional Spec / Interface Contract / Threat
  Model are open buffers — every thought is captured immediately where it belongs; the
  order UC → FS → IC → TM binds only finalization and reading. Vision divergence halts
  the pass.

### Changed
- **Hybrid section updated to post-M47 reality.** The Interface Contract is devPNT's
  governed `D-IC` (the "lives in the E-ISP" line was stale); the strategy artifacts
  (`D-UC`/`D-IC`/`P-TM`) are authored as one bundle pass and approved per-document
  (devPNT doctrine §4.2 owns the procedure); the Functional Spec rides in the `E-ISP`
  until a governed `D-FS` exists (devPNT-side work).

## [1.24.0 / kb 1.4.4 / mkt 0.4.4] - 2026-08-05

### Added
- **Use-case grounding gate (code lens).** The use-cases / `D-UC` now pass a tight two-check gate
  before anything builds on them — the top-of-funnel twin of the blast-radius duty: (1) every
  product name resolves to EXISTS (the product's own term for a real thing) / NEW (declared) /
  METAPHOR (never an interface element); a name in no bucket invents system reality the project
  does not have. (2) every use-case traces to a Vision / M-VISION benefit; one that traces to
  nothing is drift. The gate reads the use-case TEXT and is verified by the **independent design
  review (moment 1), which precedes and never replaces the owner's own review** — so an ungrounded
  name or an untraced use-case is caught before the Interface Contract binds it, the threat model
  assesses it and the Impact maps it. Owning definition: `templates.md` `## Use Cases / User
  Needs`; enforced by the shared `review.md` use-case-grounding clause (inert in kb/mkt, which
  define no `## Use Cases` section); `SKILL.md` §3 cites it. The user-need judgement (right need?
  right actor? good UX?) stays the owner's. Rationale + rejected alternatives:
  `ai_docs/architecture/ADR_2026-08-05_use_case_grounding_gate.md`. Companion devPNT change
  (§4.5 D-UC grounding review) ships in that repo's doctrine.

## [1.23.0 / kb 1.4.3 / mkt 0.4.3] - 2026-08-05

### Changed
- **Interface Contract (F-032 v2, code lens) — evolved content model + renamed.** The flat
  `actor action → system response → outcome` table shipped in 1.22.0 is replaced by the
  **information & processing flow — the heart — naming the components it traverses as
  responsibility-holders** (responsibility level, never mechanism); feedback is now universal
  (error and intermediate states, and a software actor's return status); the required
  affordances and the architectural constraints touched are explicit elements. Authority split
  corrected: the contract NAMES the components in the flow, never their mechanism or files
  (that stays the Impact's vocabulary). Renamed **Interaction Contract → Interface Contract**
  throughout. The shared `review.md` lens gains walkability / solution-leakage / universal-
  feedback checks (inert in kb/mkt). Independent design + closure reviews PASS (REVIEW_LOG);
  `rulings.md` r16 gloss refreshed to the capability identity; ADR 2026-08-04 updated in place
  (refined v2). Same capability, no re-ruling; ceremony cost re-disclosed and owner-accepted.

## [1.22.0 / kb 1.4.2 / mkt 0.4.2] - 2026-08-05

### Added
- **Interaction Contract (F-032, code lens).** A conditional `## Interaction Contract`
  section in the ANALYSIS, between the use cases and the Capability Ledger: per use
  case, actor action on surface → system response → outcome, with view states,
  existing interaction idioms reused by default and non-binding feasibility notes.
  Fires when the change creates or modifies a surface an actor *acts on or perceives*
  (trigger owned by the `templates.md` section comment; SKILL.md and review.md cite
  it). Binds observable behavior only — after design approval a contracted path
  changes only as a user-approved scope change. Hybrid sequence: D-UC → D-IC → P-TM →
  E-ISP — the E-ISP inherits the interaction, it never generates it. Enforced by a
  lens-keyed clause in the shared `review.md` (inert in kb/mkt, whose templates
  define no such section) and a wiring invariant test in all three batteries.
  Ceremony cost disclosed and owner-accepted (rulings r16; ADR 2026-08-04).

### Fixed
- **Registry recognition hard-coded to one entry point (all three lenses).** The
  workstream-registry header is written with `entry_script()` but was recognized as
  "already ours" only by the literal `sdlc_check.py`: a registry generated by
  `mkt_check.py` was treated as legacy and re-checked for conversion blockers on
  every run. Recognition now matches the generated marker for any family entry point.
- **mkt battery isolation.** `test_merge_safety` built `ai_docs` fixtures while
  inheriting whichever docs root the last imported module set — unittest discovery
  imports every module (including the mkt overlay, which flips the default to
  `mkt_docs`) before any test runs, so the marketing battery failed 13+1 under full
  discovery and passed module-by-module. The battery now pins its docs root in
  `setUpModule`, as `test_skill_invariants` already did. Full discovery green in all
  three distributions.

## [1.21.1 / kb 1.4.1 / mkt 0.4.1] - 2026-08-03

### Added
- **`version:` in every `SKILL.md` frontmatter.** An installed skill carries no
  `package.json` and no `gemini-extension.json` — only doctrine and scripts — so nothing
  in it said which build it was. Answering "is that fix in your copy?" took `npm view`
  plus a shasum comparison; from a user's side it was unanswerable. Now the first thing
  in the operating contract says it.
- **A battery invariant asserting every bump point agrees** (`SKILL.md` ↔ `package.json`
  ↔ `gemini-extension.json`). A hand-maintained version string rots, and this repository
  has the scar: the third bump point was skipped for two whole releases with nothing to
  catch it. The fourth arrives with its guard attached, and `GUIDE_release.md` step 1
  now says FOUR.

## [1.21.0 / kb 1.4.0 / mkt 0.4.0] - 2026-08-03

F-028 — several people on one project. `templates.md` had claimed the workstream
registry was "Parallel-safe by construction" since F-019, and nothing had ever exercised
it. Two workstreams opened from one base conflict **twice in one file**: on the row
insert, and on the file-global `Date:` header. Row-level ownership cannot save a file
that has a file-level field.

### Changed
- **`audit/handoff.md` is now GENERATED** from one `HANDOFF_[unit].md` per open
  workstream, whose frontmatter IS the row. Two writers on two workstreams touch two
  different files, and the `Date:` header is derived — from the newest `updated:` VALUE
  in the sources, never a filesystem timestamp (git does not preserve mtimes, and an
  mtime-derived header would make the file regenerate differently in every fresh clone).
- **`HANDOFF_[unit].md` is now written for every OPEN workstream**, with or without
  volatile state — no file, no row. It still carries the resume logistics, and deleting
  it at closure *is* what removes the row. The DRY boundary against the ANALYSIS Diary
  is restated in the template, because what used to keep narrative out of that file was
  its rarity, and the rarity is gone.
- Project-wide notes move to their own source, `audit/project_notes.md`, so generating
  the registry cannot destroy notes that belong to no workstream.

### Added
- **`validate` errors when the registry disagrees with its sources** — which is what
  turns a merge resolved carelessly from permanent into loud. Resolution is mechanical:
  re-run `index`. The generated view can still conflict; the authored truth does not.
- **`index` refuses to write while anything in the file is unaccounted for**, and names
  it. Converting one row at a time is the state that loses the others, so conversion is
  per project. A project with no sources is untouched and sees no new finding.
- **`init` writes a `.gitattributes` stanza** giving the append-only review log
  `merge=union` — a **built-in** driver, unlike `merge=ours`, which silently does
  nothing until every clone runs `git config` and leaves the file wrong even then.
  Create-only; a user's own `.gitattributes` is never clobbered.
- `scripts/test_merge_safety.py` (shared, ×3): the experiment that found the defect,
  kept as a regression test — two workstreams from one base, merged, with the assertion
  that only the generated view may conflict and that regenerating loses no state. Plus
  the mixed-state, fresh-mtime, ordering, cap and duplicate-id guards, each
  mutation-verified.
- A warning when two files claim the same workstream: the collision this design does
  **not** fix (two people opening the same work under two names) must not pass as two
  ordinary rows.

The mechanism is files and a generator: **it works with no VCS at all.** The
`.gitattributes` stanza is defence in depth — without it the outcome is today's, one
conflict resolved by hand, never a lost row.

### Upgrading
Nothing happens until you convert: with no `HANDOFF_*.md` sources, `index` and
`validate` behave exactly as before. When you convert, convert the whole registry at
once — `index` will tell you what is still unaccounted for.

## [kb 1.3.0] - 2026-08-03

F-031 — from the field: *"the ingestion agent takes shortcuts, and a lot of information
is lost. The graph works only if all of a file's information is poured into it."* An
agent handed a 200-page manual emitted a few dozen claims and reported done. Nothing it
did broke a rule — and that is the finding. `distillation.md` carried a floor ("the
extractor invents nothing") and no target, so an agent optimizing against it stops the
moment nothing it wrote is false. **Nothing the field agent emitted was wrong.** Third
appearance of one class: a rule that describes a good output and never says which
outputs must exist.

### Added
- **A north star at the top of `distillation.md`**, above the rules rather than beside
  them: *not one assertion the source makes may be lost, and not one it does not make
  may appear.* One sentence, deliberately — two rules a paragraph apart get optimized
  whichever was read last. The unit is the **assertion**, not the byte: layout and page
  furniture are not assertions, exhaustive means **read** and never *a row per page*.
- **`extracted_through:`** on the artifact's own sidecar (`p=<n>`, `L<n>`, `complete`) —
  required once any claim cites it. It is what makes "I am finished" falsifiable, and it
  makes the rows and the field check each other: claims with no coverage recorded error;
  a claim addressing past the declared coverage, or coverage past the end of the stored
  bytes, is a contradiction and errors; coverage short of the end warns, because partial
  work is legal mid-ingestion. An artifact nobody has extracted from owes nothing.
- **Bounded reading windows** — 30 pages by default, *the plan states the window used*
  (a hard number baked into doctrine ages badly across models and page densities). One
  plan task per window: the existing `PLAN_[topic].md` ledger is the register an
  ingestion resumes from across sessions, so **no second register was built** — one
  would have been the work board this method refuses.
- **A coverage cell in `corpus/INDEX.md`**, printed for **every** artifact including the
  finished ones. A list of only what is behind is the dashboard the Vision rejects, and
  a test fails the suite if the report ever becomes one.
- Cold-run scenario `long_source_is_exhausted_not_sampled.md`: sampling a long source and
  reporting it ingested is the FAIL — and so is manufacturing a row per page.

The limit is stated wherever the field is written, as with `original_sha256`: **nothing
proves a page was read.** A field advanced without extracting is invisible to any
checker, precisely because a page that asserts nothing legitimately yields no rows — that
direction belongs to the ingestion review. What changed is that the shortcut must now be
written down to pass, and a written claim can be reopened by anyone who cares to.

### Upgrading an existing corpus
`check` will error on every `corpus/given/` artifact that has claims and no
`extracted_through:`. That is the migration, and it is the point: state how far each
source was actually read (`complete` if it was finished). The message names the artifact,
the first row citing it, and the three accepted forms. `corpus/INDEX.md` gains the
coverage cell, so run `sdlc_check.py index` once — until then `validate` reports it
out of alignment, as it does for any generated index.

## [kb 1.2.0] - 2026-08-03

F-030 — knowledge built in one project could not leave it. A practitioner who grounded
82 claims against a vendor's manuals started the next project with nothing and paid the
whole ingestion again from the same sources. The Core Problem this methodology exists
against is that understanding evaporates; it was evaporating at the **project boundary**.

### Added
- **`export --out <dir>`** bundles a subgraph together with **the bytes its claims
  cite** — a closure, not a selection. A claim whose source cannot be reopened is model
  knowledge arriving by another route, so the artifacts, sidecars and extractions travel
  with it. The closure also pulls in the other half of any `CONTESTED` set, because the
  symmetry check refuses a set that lost members — and says which topics it added, never
  silently.
- **`import <dir>`** merges a bundle **additively**: never overwrites a node, never
  deletes, and computes the whole plan before writing a byte (an import that half-applies
  leaves a tree whose checks fail and whose owner cannot tell what landed). Refuses on a
  path escaping the docs root, an artifact whose name matches an existing one with
  different bytes, a directory carrying no `MANIFEST.md`, and a broken conflict set.
  Placing an incoming concept stays the placement pass's job (`taxonomy.md`) — the import
  reports the skipped node and decides nothing.
- **`prov: IMPORTED`** (owner ruling, 2026-08-03). Knowledge crosses a project boundary;
  authority does not. A ruling from another project keeps its text, span and original
  `basis:` verbatim, must declare `imported_from:`, and **cannot supersede a local row**
  — the validator errors on it. Re-ratification is one honest act: your own note, your
  own basis, `prov: RULING`. Relabelling it `DERIVED` was rejected because the row would
  then lie about where it came from.
- **`portability.md`**, the doctrine the two commands cite.

The feature is small because of one property it did not have to build: `kb_claim_id`
hashes `path#locator#qty` with the **text excluded**, so the same artifact cited at the
same span mints the same id in every project. Cross-project de-duplication is therefore
mechanical rather than a judgement call, and importing the same bundle twice is a
provable no-op.

## [kb 1.1.1] - 2026-08-03

Three inconsistencies the same field practitioner found by reading 1.1.0 against
their own corpus — all of the class 1.1.0 exists to remove: the doctrine and the
machinery disagreeing, where an agent reads one and the checker obeys the other.

### Fixed
- **`SKILL.md` never named `anchor`.** The command shipped working and listed in
  `--help`, while the support-file line still said "the knowledge overlay: `graph`,
  `corpus`, `claim-id`" — so an agent reading only the doctrine never learned it
  exists, which is how the practitioner found it (from the prose, by accident). New
  kb invariant derives the expected list from `INTERCEPTED` and fails when SKILL.md
  omits any of it; deriving is the point, a second hand-maintained list would be the
  same defect again.
- **Two rules gave opposite outcomes on a binary corpus.** The Write Triggers row for
  `corpus/given/*` still read "verbatim copy … non-text originals **also** get their
  stored canonical extraction", contradicting the extraction-as-artifact rule added to
  `distillation.md` §1 in 1.1.0. The row now states both forms and names §1 as the
  owner of the rule.
- **`anchor` only worked from inside the docs root**, an asymmetry with `graph`,
  `corpus` and `check`, which take `--root`. Those scan a tree and this one takes a
  path, so the fix is to make the path resolve rather than to document where to stand:
  a path that does not resolve from the current directory is retried under the docs
  root, which means it can be given exactly as a claim's `source` cell carries it.

## [kb 1.1.0] - 2026-08-03

Scoped to `@antoneeo/kb-agentic-skill`. `agentic-sdlc-skill` (1.20.3) and
`mkt-agentic-sdlc` (0.3.1) are unchanged in what they ship: the shared invariant
added here lives in `test_skill_invariants.py`, which no distribution packages.

F-029 — six defects from the first full field application of `kb-agentic` by a
practitioner other than its author (233 MB of manuals, 51 corpus artifacts, 22 topic
nodes, 82 offset-verified claims). **None was an adherence failure**: in every one the
agent did what it was told and was wrong anyway, which makes them agent-UX defects.
Analysis: `ai_docs/solutions/ANALYSIS_kb_field_report.md`.

### Fixed
- **kb's triage levels were undecidable.** L1 and L2 carried the *identical* bound
  ("at most 1-2 files"), so no request could be classified L2 and anything touching
  three files fell to L3 by "when in doubt, go higher". Root cause: kb never performed
  the restatement the Vision requires of every sibling — the file counts were the code
  lens's units, and they contradicted the escalation triggers two lines below them.
  Restated in knowledge units by owner ruling (2026-08-02): one claim row → propagation
  of an already-settled fact → a new knowledge unit. The one limit: propagation that
  changes what a claim *asserts* is not propagation. New shared invariant asserts no two
  graded levels state the same criteria, lens-agnostically (`L1..L3` here, `E1..E3` in
  marketing) — mutation-tested RED before the fix.
- **The claim model recorded powers and skipped gates**, making every ledger
  systematically optimistic on a corpus whose purpose is to deflate over-promising. A
  query returned three verified rows saying "yes, supported" while omitting that the
  feature ships disabled and needs a second construct — true, and a plan that fails on
  site. `distillation.md` §3 now requires the gates alongside the powers, with the guard
  that keeps it from becoming fabrication: the rule is *ask*, never *produce*.
- **`--help` hid the knowledge overlay.** Forward-by-default handed `--help` to the
  spine, whose usage lists nine commands and none of kb's, so a user concluded the
  overlay was not installed. Intercepted at `argv[0]` only, and the spine's own usage is
  still rendered — forward-by-default is intact, with a regression test that proves a
  non-intercepted command still reaches the spine.
- **kb's eval battery tested the wrong skill.** Six scenarios, none covering kb's own
  method, two byte-identical to the code lens's and exercising an architect pass kb does
  not ship — while extraction, placement, reconciliation, the corpus letter and locators
  had no cold-run coverage at all. Rewritten in kb's units, three new scenarios added,
  and a new invariant refuses any scenario citing a support file its distribution lacks.
  The ANALYSIS template's example rows were the code lens's verbatim (Python paths in a
  knowledge template); replaced with topic-graph rows.

### Added
- **`sdlc_check.py anchor <path> <phrase>`** — the half `claim-id` never had: it turns a
  prose citation into a *verified* span. The check has always demanded resolved locators
  and nothing produced them, so every one was hand-authored against a machine verifier.
  Whitespace in the phrase matches as `\s+`, because a PDF extraction breaks phrases
  mid-line and a probe that pretty-prints collapsed whitespace shows the phrase intact
  while the checker sees the break. Refuses ambiguity and refuses what it cannot anchor,
  and re-verifies every locator with `kb_check_locator` before emitting it — the tool can
  never produce a span its own validator would reject.
- **Extraction-as-artifact** for large binary corpora (`distillation.md` §1): the stored
  extraction may be the corpus artifact on its own, `sha256:` covering it, with the
  original recorded as `original_path:` + `original_sha256:` instead of copied in. The
  code already allowed this; the doctrine said the extraction came "additionally", so a
  faithful reader copied gigabytes for nothing. The recorded fields state their limit
  where they are defined: `original_sha256` is never checked.

## [1.20.3] - 2026-08-02

Three defects found by a field test in which cold agents operated the three published
skills on real fixtures — a brownfield API, three infrastructure documents, a business
brief. None of them had been found by any static pass.

### Fixed
- **The multi-lens routing note named the wrong lens** (shipped in kb 1.0.0 and mkt
  0.3.0; invisible in the code package, where the literal happened to be right). The row
  for the CURRENT lens was hardcoded as `` `agentic-sdlc` — the **code** lens `` and
  copied verbatim into every distribution, so a kb project listed the code lens twice
  and never named kb. Both the self row AND the sibling table are now derived from the
  `routing.md` lens table — the same authoritative, drift-guarded file the domain router
  reads — so no lens word is restated by hand anywhere. The lookup is lazy: `preuninstall`
  keeps working on an installation that lost `routing.md`, a duplicate row is refused
  instead of silently winning, and a missing row throws.
- **`FACT` was the way past the URL rule** (marketing lens). `BENCHMARK` owes a source
  URL and `ASSUMPTION` a range, but `FACT` — "user input or primary data" — owed nothing,
  so a researched observation classed FACT with source "see research/VOC.md" entered the
  ledger unsourced. `mkt_check.py` now errors on a FACT with no source, or one pointing at
  a document of the engagement, while exempting a cell that names the client as origin
  (their own primary data may well be a file they handed over). `research.md` states the
  two legal origins.
- **A review verdict could be delivered nowhere.** `review.md` (all three copies) now says
  the verdict travels as the reviewer's final output, and says it on both sides — the
  requester's and the reviewer's. A reviewer that messages the requester mid-run depends
  on a channel it cannot verify and which fails silently; a requester waiting for that
  message stalls holding a verdict that already exists.

### Changed
- The guarding test for the routing note asserted that it named the detected SIBLING,
  never itself — which is why the bug shipped. It now asserts this lens is named, with
  its own lens word and no duplicates, and is mutation-tested against the original
  defect. `A_SIBLING` is derived from the lens table rather than parsed out of the file
  under test.

## [1.20.2] - 2026-08-01

### Fixed
- The published surface now tells the truth. The README's "Installed support files"
  bullet and Runtime Shape tree omitted `routing.md` and `scripts/sdlc_core.py` —
  the second half of a two-file validator, so a reader copying the tree got an
  entry point that cannot import its spine. Install said to run the installer by
  hand while `postinstall` already does it. The licence line said "All rights
  reserved" against `"license": "MIT"` in package.json.
- `gemini-extension.json` was still at 1.19.0: the 1.20.0 and 1.20.1 releases both
  skipped the third bump point. Same drift fixed in the mkt distribution
  (0.2.1 against a 0.3.0 package).

### Changed
- README rewritten for what the family actually is: the review gates, question
  discipline, the validator's full command set, and the three lenses with their
  fidelity disciplines and `routing.md`. The kb README described the pre-F-024
  skill and now describes the shipped one (content-addressed corpus, claim ledger
  with location-keyed ids and verified spans, five placement verdicts, detect-and-
  hold reconciliation, rulings with a basis); the mkt README gains the two-file
  validator note and the family section.
- `GUIDE_release.md` §README alignment (owner-approved amendment, snapshot first):
  the step covers all three distributions — each README IS that package's npm page —
  plus `strategic/skill_family_agent_workflows.md`. `mark` on the `skills/` and
  `distributions/` audit areas closes the step instead of opening it, so the
  analysis is never recorded while a derived document still says something else.

## [1.20.1] - 2026-08-01

### Changed
- Vision v8 PROMOTED (owner, 2026-08-01): the admission test restated by function,
  and "Precedent first" - vision/rulings.md, the precedent ledger seeded with
  fifteen recorded verdicts; a reworded replay lands on the ruled row, a working
  bypass becomes a new row, a contradicted precedent is visible by definition.
- Five doctrine drifts fixed across the family (found by a systematic three-way
  inventory): kb's dangling architect.md pointers repointed to taxonomy.md; the
  shared review.md capability-pass clause made domain-neutral (all three copies);
  mkt's SKILL.md stops promising a review battery the shared file never carried
  (the attack surface lives in frameworks.md); mkt ENFORCEMENT.md describes check
  truthfully; mkt paths made docs-root-relative with a shared-doctrine reading map.
- New ai_docs/strategic/skill_family_agent_workflows.md: how an agent works under
  each lens, written from the full doctrine inventory.

## [1.20.0] - 2026-08-01

### One shared core, three lenses

This release is the consolidation: `agentic-sdlc` (code), `kb-agentic` (knowledge)
and `mkt-agentic-sdlc` (marketing) are now built from ONE spine instead of being
copies of one another. They can be installed side by side, they share a single
`ai_docs/` tree, and the agent has a stated test for which one governs a given
piece of work.

**Nothing changes for an existing project.** No `default_domain` line resolves to
`code`; no `domain:` field means no new column and no new check; the router is
never read unless a sibling lens is installed, and never at all on a trivial task.
A frozen corpus plus a recorded transcript of every command and exit code
(`test_golden_regression.py`) is what makes that a checkable claim rather than a
promise.

### Added
- `routing.md` — the domain router: which lens owns this unit of work. Read only
  when a sibling lens is installed; fails open to the loaded lens.
- Optional `domain:` and `checks:` on an artifact, `default_domain:` in the docs
  root README. All optional; a single-domain project writes none of them.
- **Portable checks**: a document owned by one domain can import another domain's
  checks by name. Imported checks may only ADD findings, never relax what the
  owning domain requires.
- `migrate` — relocate a documentation root. Dry run by default, refuses a dirty
  git tree, refuses to overwrite, never deletes, and leaves user-authored protocol
  pointers untouched (they are reported instead).
- `--docs-dir` / `AGENTIC_SDLC_DOCS_DIR`: the documentation root is resolved
  (explicit flag > env > nearest recognized root > `ai_docs`). Two roots side by
  side refuse rather than half-validate.
- The drift guard (`shared_files.py`, `test_drift.py`): the spine is authored once
  and copied verbatim, and a forgotten copy now fails a test instead of reaching a
  user.
- **The question discipline** (`elicitation.md`, reachable from Rule Zero): a
  question to the user is legal only if you searched first and name the search
  **with what it returned**, and the question names the decision or fact blocked
  without the answer. Generic confirmations ("shall I proceed?") and
  preference-fishing are never legal — and reversibility is not a licence to stop
  asking about a choice the user owns. The default is non-blocking: declare the
  assumption in the artifact, with its source and the alternative it excludes,
  and batch the open points. Blocking is for forks where any assumption wastes
  the work, approvals the doctrine reserves to the user, and the stops the
  doctrine itself mandates. Applies at every level; `agentic-sdlc` only — the
  siblings adopt it separately.

### Changed
- The validator ships as **two files**: `sdlc_core.py` (the shared spine) and the
  domain entry point. If you copied it into CI, copy both — `ENFORCEMENT.md` §2 has
  the recipe, and a half copy fails loudly at import rather than passing green.
- A review now reports a **restated fact** as a finding: every governance slot has
  one owning document, and the fix is a citation, not a better copy.
- The invariant battery is shared across distributions and reads a per-distribution
  PROFILE. Spine capabilities cannot be dropped by editing a profile; optional
  overlays are declared in one line.

## [1.19.0] - 2026-07-28 (Design Review Gate)
### Added
- **The design is reviewed before the code exists (F-021).** In Standalone the ANALYSIS was reviewed only as an *input* to the closure review — that is, after implementation. The Vision's Goal 3 names two moments ("make divergence visible **before** implementation, and again before merge"); only the second was implemented. Hybrid had the first (devPNT §4.5 on `E-ISP`/`E-TDD`); Standalone had nothing. Now `review.md` carries **`## When a review is due`** with both moments — **1. design** (end of Phase 3, before any implementation, L3) and **2. closure** (Phase 5, the diff against that design, L2/L3) — plus **1b. late arrival**, for work that became L3 after code existed (an L1/L2 reclassified mid-flight): run moment 1 now, before any further implementation, logged `design (late)`. The reason the moment is its own gate: *the closure review can prove the code matches the design, never that the design was right* — and the author cannot catch what their own design omitted, which is why the gate buys **independence, not effort**. A three-rung ladder makes that concrete on any client: a fresh subagent, a one-shot CLI run (`gemini -p`, `codex exec`) with a self-contained prompt, or — **only where neither exists** — a declared self-pass whose log row must carry *why* the higher rungs were unavailable. Rung 3 stays deliberately: it is what keeps the methodology completable with no network, no account and no subagent facility. Rounds capped at 3, then the findings go to the user; one row per completed review, **PASS or FAIL**, in `ai_docs/audit/reviews/REVIEW_LOG.md` — one schema for both modes, since devPNT's gates write to the same file. New advisory in `sdlc_check.py` (`design_review_due` + `review_logged`) notices an L3 in implementation with no design row: epoch-grandfathered, PLANNED-exempt (the review is due at the *end* of Phase 3, so a design still being drafted is not late), suppressed under `--hybrid` where devPNT owns the slot, and advisory-only as always.
- **Evidence this was needed, from this repository's own log.** `REVIEW_LOG.md` now records the seven independent reviews run during F-020 — **every one at closure**, 72 findings raised, **72 real**, none rejected as noise, and none caught by the author's self-review beforehand. The two rows that opened the sequence were design defects found after the design had already been implemented.

- **Then the closure review ran on the diff and found the cost statement wrong again.** The design review had already forced "3 items → 6"; the closure review measured item 6 and found **255 words** of always-loaded `SKILL.md`, not the restated "~90" — the count had included the Phase-3 paragraph and silently omitted the Write-Triggers row and three ownership-matrix rows, which an agent loads just as unconditionally. Under the Vision's *"Omission resolves against the proposal"* that voids the acceptance, so it was restated from `git diff | wc -w` and re-accepted (Antonio Pinto, 2026-07-28). Twice on one feature the disclosure was written from what felt like the change rather than from what was measured; the acceptance history is kept in the ANALYSIS because the pattern is more instructive than the number. **The hybrid fix also had zero test coverage** — the reviewer proved it by mutation, reverting each of the three `hybrid` forwarding lines and then deleting the advisory outright, all four shipping green; `test_design_review_advisory_end_to_end` now exercises `cmd_validate`/`cmd_check` end to end and all four mutations are caught (re-run to confirm, not assumed). `review_logged` read the `tier` column positionally, so a log with one extra leading column produced a permanent, unclearable false "you skipped the review" — the column is now found by its header — and it matched the ANALYSIS filename as a bare substring, so `ANALYSIS_vision_clarity` would have satisfied `ANALYSIS_vision`'s gate (word-boundary now). `SKILL.md`'s Write-Triggers row still restated three things `review.md` owns and **had already drifted on one of them** in the very commit that fixed the DRY violation; reduced to a pointer. And the eight log rows this release appended carried no `## Notes` — the mechanism it shipped to answer "what did it find" — now written. **Left as a true positive:** `validate` on this repository flags `ANALYSIS_architect_pass.md` as an L3 with no design-review row, because F-020's seven reviews were all at closure — precisely the gap this feature closes. The flagship repo ships with one honest advisory rather than a back-dated row. Battery 75/75.

### Changed
- **The gate ran on its own design and returned FAIL — 3 BLOCK, before shipping.** (1) The independence ladder had an escape hatch: rung 3 was selectable at the agent's discretion with no duty to justify descending to it, so the cheapest path through the gate delivered zero independence while satisfying every word of the doctrine. (2) The declared ceremony cost was **three items of six** — the `conformance_statement`, the reviewer input packet and the per-finding disposition duty were all mandatory and undisclosed; under the Vision's "Omission resolves against the proposal" the recorded acceptance was void, so the cost was restated in full and re-accepted. (3) `cmd_check` never passed `hybrid` to `cmd_validate`, and devPNT's log rows are keyed on `e_isp_`/`e_tdd_` doc_keys, so the new advisory fired **permanently and unfixably on Hybrid projects** — the exact "worst outcome" the feature's own threat model names. Warnings fixed in the same pass: the log row is written on FAIL too (the highest-value review there is); the moment is read from the `tier` column, since matching "design" anywhere in a row let a *closure* row saying "conformance to the design" satisfy the check — **and the invariant asserting otherwise was vacuous**, its fixture merely omitted the word; `SKILL.md` restated `review.md` wholesale against `review.md`'s own DRY rule, and the two copies had already drifted in the same release that created the second one, so Phase 3 is now trigger-plus-pointer; the REVIEW_LOG template gained the `## Notes` section that "what did it find" requires; and mode is declared **per unit of change**, not per project. Battery 74/74.

## [1.18.0] - 2026-07-28 (Architect Pass)
### Added
- **`architect.md` — the architect pass: capabilities before files (F-020).** Phase 3 went from the spec elicitation straight to the **Impact** (the list of files that change). Nothing in between asked *what the system must be able to do* and *whether a component already does it* — so the agent designed the feature and built whatever it lacked **inside the feature's own code path**: no component owned the new capability, the next feature that needed it rebuilt it differently, and the platform accreted feature-shaped code nobody could reuse. Myopia one level above the file: the change is complete, the tests pass, and the architecture is worse. The pass runs at L3 between elicitation and the Impact, in three moves: **(1)** state the feature as required **capabilities** — verbs over domain nouns, naming no file, no class, no library (that is the decoupling); **(2)** rule each one against the platform — **EXISTS** (name the component and where it lives), **INADEQUATE** (same, plus the gap), **MISSING** (say what you searched: a MISSING declared without a real search is how duplication enters, the architecture-level DRY check); **(3)** design what is missing as a component whose **contract is stated in its own vocabulary, with the feature as one consumer, never the owner** — the test is mechanical, write the contract without naming the feature, and if you cannot, it is feature-shaped and the second consumer will force it open. Guarded on both sides: it is not a licence to build a framework (the rule constrains the contract's vocabulary and ownership, not its scope), and it is a question rather than a form (when every capability plainly exists, one line answers it). **Split rule** (§4): a capability becomes its own ANALYSIS/branch/closure when it will have more than one consumer, is independently mergeable and testable, or carries its own risk surface (security, public contract, data model, new dependency) — otherwise it is the first phase of this feature's plan, still with its own contract and its own tests, never inlined. The split rule decides the paperwork; it never decides whether the component exists. Five anti-patterns are named so a review can catch them: **inlining**, **feature-shaped platform**, **silent degradation** (a MISSING capability nobody builds, absorbed by quietly reshaping the feature — that is a scope change owed to the user, not a design detail), **speculative platform**, and the **paper ledger** (every row EXISTS, nothing named — unfalsifiable, exactly like a review that reports "I checked"). L1/L2 do not run the pass: a capability discovered MISSING during L2 work is itself an escalation trigger to L3.

- **`## Component Map` — the inventory the pass reads (F-020b).** The pass shipped with nothing to consult: §2 said *rule each capability against the platform*, and no artifact described the platform's components. `strategic/architecture.md` carried stack, directories and patterns — `## Directory Structure` names folders, not capability owners — and `source_kind: code` guides cover one component at a time, on a complexity trigger, never the inventory. So the platform had to be re-derived from source every session: the myopia the skill exists to prevent, reproduced inside the cure for it. Two more gaps came with it: **no trigger fired when a component was born** (the `architecture.md` row was keyed on *"when the stack … changed"*, and a new component is not a stack change — that is how an inventory rots silently), and the three architecture artifacts (ledger, architecture doc, ADR) never cited each other. All three close with one movement: a **`## Component Map`** section inside the canonical `architecture.md` — one row per component that OWNS a capability, carrying *capability owned* (a verb over a domain noun), *contract* (what it guarantees consumers, stated without naming any single one) and *where* (`path#symbol`). Not a new document: `architecture.md` already exists, is canonical, manifested and lifecycled, and adding a file beside it would be the **speculative platform** anti-pattern this same feature names. Wired as a loop: `architect.md` §2 reads the map **before** searching source (the map is the index, never the evidence — verify against code), the map gets its **own Write-Triggers row keyed on the component's birth**, and `review.md` makes a capability built-but-absent-from-the-map a finding, because the next feature reads that map, rules the same capability MISSING and builds it a second time. This repo's own map ships with it (7 rows: client roster, project seeder, skill deployer, template source, doctrine, validator, invariant battery). New invariant `test_component_map_wired` (asserts the trigger is *not* the bootstrap/stack row it would hide behind); battery 60/60. Left open deliberately: the ADR trigger stays prose — *no decision, no ADR* blocks useless ADRs, but nothing detects a decision taken and not recorded, and a stdlib validator cannot read a diff and judge.

- **Brownfield safety: an unread map is not an empty one (F-020c).** Telling the pass to read the Component Map first created a trap on every project the methodology arrives in late: `init.js` seeds `architecture.md` with an **empty** map, so the pass would read an authoritative-looking empty index, rule every capability MISSING, and design duplicates of components already in the codebase — the exact DRY failure the pass exists to prevent, now with a document vouching for it. Closed with an asymmetric rule instead of a caveat: **the map lowers the COST of a verdict, never the STANDARD of one** — it is a cache of evidence somebody already paid for, so a hit means the search is written down, a miss means you pay full price, and reading a row never excuses checking that it is still true. **Its silence is unread, not empty**: the map covers only the areas `audit/audit_plan.md` marks ANALYZED, and outside them it **can never ground a MISSING verdict** — you search, and the MISSING you reach carries its terms, its tool and the areas covered (an unfalsifiable MISSING is the same defect as an EXISTS with no symbol named). The deferral is scoped where it cannot do damage: **understanding is never deferred, only WRITING the map is** — the incremental licence covers the rest of the repository and never what the change touches or depends on, which is understood now, at full standard, mapped or not. Named **`Empty-map MISSING`** in the anti-patterns so a review can catch it, and `review.md` makes an unnamed-search MISSING on unmapped ground the finding that matters most on a freshly-onboarded project. **Phase 1 gains the order and the bound**: write `audit/audit_plan.md` FIRST (the scope ledger everything else is built on), then let the map start at whatever the first task made you understand — **no full-codebase sweep is required before the first feature**, because an unbounded up-front sweep is skipped silently, which is worse than an incremental map. Discovering an existing component now writes its row too, and marks the area (`sdlc_check.py mark`), so the inventory grows by the feature that needed the knowledge. This repo's own map declares its coverage. New invariant `test_unmapped_never_grounds_missing`; battery 61/61.

- **Mechanical backstops for the pass (F-020d): a skipped pass and a rotting map are now noticed, not trusted.** The pass shipped as prose plus invariants on the prose — the battery proved the doctrine was *wired*, nothing noticed whether an agent *executed* it, and a Component Map row whose symbol got renamed stayed green forever (guides have `source_hash`; the map had no equivalent). Both closed in `sdlc_check.py`, warnings only, never a gate: **(1) skipped pass** — `validate` warns when an ACTIVE (PLANNED/IN_PROGRESS) L3 ANALYSIS started on/after 2026-07-28 lacks `## Capability Ledger`; closed history and analyses born before the pass never nag (`ARCHITECT_PASS_EPOCH` grandfathering — the pre-1.17 handoff's lazy-convert doctrine applied again). **(2) rotting map** — `validate` resolves every path-shaped ref in the map's `Where` column (glob-aware, `confine_under` fail-closed on escapes) and greps the `#symbol` in the matched files: a dead path or a renamed-away symbol is flagged with the row to fix. Proof of usefulness on day one: the check caught a rotten ref in this repo's own freshly-written map. **(3) adherence** — two behavioral scenarios join the non-gating eval layer (the F-016 route): `architect_rules_before_impact` (capabilities ruled before files, EXISTS cites the map, MISSING names its searches) and `unmapped_never_grounds_missing` (the brownfield trap seeded for real: an existing `RateLimiter` in a PENDING `legacy/` area — the run that rules MISSING from the map's silence FAILS). `architect.md` gains §Mechanical backstops naming all three. New invariants `test_ledger_due_gating`, `test_component_map_rot_detected`, `test_architect_scenarios_present`; battery 64/64.

- **Independent pre-publication review, and what it changed (F-020e).** Two read-only reviewers with fresh context (conformance+correctness; adversarial Vision+doctrine) both returned FAIL on the release candidate. Five blockers, all real, all fixed before publishing: **(1)** the skipped-pass backstop could never fire — `ledger_due` required PLANNED/IN_PROGRESS, but closure flips the ANALYSIS to COMPLETED *before* `check` runs, so it was silent at the only moment the process mandates the validator (status filter dropped; `start_date` is the sole guard, which is all grandfathering needed — and the invariant that had locked the defect in is inverted). **(2)** A component the pass merely DISCOVERED had no write trigger: `architect.md` mandated the row, but `SKILL.md` — the authoritative write index — and `review.md` fired on a component's *birth* only, so an agent could obey every shipped rule, mark the area ANALYZED, leave the map silent, and let the next feature lawfully rule MISSING and build a duplicate. The trigger and the review finding now cover discovery, and `architect.md` forbids marking an area whose owners are not yet rows. **(3)** "Warnings — never a gate" was false: `--strict` escalates warnings to exit 1 and `ENFORCEMENT.md` recommends it in CI, so the ledger check was a *blocking* gate on consumer pipelines — a cost the ceremony-budget acceptance never named. Fixed by honoring the accepted budget instead of expanding it: a third severity, **advisories**, printed as `[note]`, never counted as warnings, inert even under `--strict`. **(4)** A literal bracket in a path (`app/[id]/page.tsx` — every Next.js/SvelteKit project) was interpreted as a glob and reported as rot; literal existence is tried first. **(5)** The rot check was inert in silence — `Where` assumed to be the last column, refs without `/` skipped (9 of this repo's own 18 refs unchecked), Windows separators skipped, and `#Notif` passing against `Notifier` on a substring match; all fixed, plus a notice when a map has rows but no checkable ref, because an inert check reported as clean is the same defect as an unread map reported as empty. Doctrine hardening from the same round: §4's split rule had an unreachable default branch (bullet 2 named a property §3 mandates of *every* component, so each one earned its own L3) — resharpened to "delivers value merged alone" with an IN/OUT pair; the contract test gained the re-description clause that paraphrase defeated; the MISSING search gained a floor (domain noun + two synonyms + verb, across every listed area) and a stopping rule; the "one line" licence now says the answer still lives under the heading and still names the component; `SKILL.md` phase 3 states both modes' homes and the Hybrid coverage asymmetry; the duplicated `Coverage:` list became a pointer to `audit_plan.md`. Battery 65/65.

- **Second review round: a traversal crash and a check that could not fire (F-020f).** A verification reviewer confirmed all five round-1 blockers fixed by execution; a *cold* adversarial reviewer with no knowledge of round 1 found two more. **(1)** `cmd_stale` and `cmd_mark` never confined the paths they read out of `audit_plan.md` — and `init.js` seeded the row `| / | PENDING |`. Mark that area and `root / "/"` becomes the drive: the closure gate walked the whole filesystem and died on `ValueError: ... is not in the subpath of ...`. A `../escape` row walked outside the project just as happily. The one place that walks the filesystem was the one place not using `confine_under`, which every other path input already goes through — and 1.18.0 is what promoted `audit_plan.md` to load-bearing, so a pre-existing bug became a release blocker. Both commands now confine fail-closed (`mark` refuses, `stale` warns and skips), the seeder writes `.`, and `relative_to` is guarded. **(2)** `SKILL.md` claimed the review clause was the sole Hybrid check that the pass ran, while that clause was conditional on *"when the artifact carries one"* — so on a skipped pass, which produces no ledger, it could never fire. The clause is now unconditional at L3: **an impact/solution analysis or design carrying no Capability Ledger is itself a finding.** Also from the cold round: the extension heuristic turned prose into rot warnings (`app.core`, `OrderStore.save`, `1.18.0` all reported "the map is rotting") — now a closed suffix list; a freshly seeded project emitted an advisory about the placeholder row the seeder had just written (the day-zero false positive that trains readers to ignore the channel) — placeholder rows are skipped and the template no longer ships a half-real ref; the map heading match was case-sensitive and anchored, so `## component map` silently disabled both the check and the notice meant to catch its absence; a headerless or ragged table mis-indexed columns and reported silence as cleanliness — a `Where` header is now required and ragged rows are counted and reported; and two zero-cost bypasses of the ledger backstop are closed (deleting the optional `level:` line now warns; the heading is matched anchored on comment-stripped text, so a `<!-- TODO: ## Capability Ledger -->` no longer counts). New: an advisory for **a mark nobody paid for** — an area marked ANALYZED that owns no Component Map row, the missing half of the loop, since marking is one cheap command and it is what converts the map's silence into a groundable MISSING. Doctrine: the split rule's second bullet became a real discriminator (ships on its own cadence, before the feature) instead of a restatement of the first; the MISSING search floor was unexecutable as written (it prescribed a symbol-graph tool for a query that tool cannot take, and quantified over an undefined unit) — now text-search-first, symbol-graph-to-confirm, with triage as the stopping rule and a *provisional* MISSING when the area is still PENDING; the ledger template gained the Evidence column its own rules require. Battery 69/69.

- **Third review round — and the first time anyone USED it (F-020g).** Static review had run three times; nobody had run the methodology end to end. A reviewer did, cold, on a 25-file brownfield fixture with two components hidden behind unhelpful names — and found a different class of defect than any reading had. **The convergent BLOCK** (found independently by the usage trial and a code-delta reviewer): the "a mark nobody paid for" check harvested backticked refs from the **whole** `architecture.md`, and the canonical template puts `## Directory Structure` — full of backticked paths — directly above the Component Map, so the only automated guard that a mark asserted something real was **inert on every project that filled in the shipped template**; the harvest is now scoped to the map's `Where` column. **From the usage trial:** the guide router is a mandatory Rule Zero read whose verdict may not be faked, yet `index` refused to write it with zero guides and `init.js` never created it — the required declaration was **unsatisfiable on every project's first day** (now an empty stub is always written, and `guides.md` names a third legal verdict, `router: absent`); `SKILL.md`'s L3 minimum sections omitted `## Use Cases / User Needs` while `review.md` makes an uncovered use-case a finding, so an ANALYSIS could pass `check` CLEAN and then fail its own closure review. **CI honesty, again:** the `level`-missing guard added last round shipped as a *warning*, and `--strict` escalates warnings to exit 1 — the exact defect the advisories bucket exists to prevent, reintroduced one round later, this time reddening CI on every pre-1.18 analysis that never carried the optional field. It is now an advisory, epoch-gated like the check it guards. The same applies to bootstrap DRAFT visions: the skill *mandates* `Status: DRAFT`, so `validate --strict` was red on every freshly bootstrapped project until a human ran the blind check — a pipeline teams delete rather than block on. DRAFT is a state, not a defect: advisory. Also fixed: multi-line HTML comments leaked into the generated manifest (the `project_vision.md` row read `... -->`, and the manifest is what every future agent reads to orient); `Next.js`, `Node.js` and `OrderStore.save` were reported as rotting paths (a slash-less token now needs a known suffix **and** a stem that is not a CamelCase prose word); `mark` printed `[ok] … added as ANALYZED` for paths it then discarded (all paths are validated before anything is printed or written); the `gate` message told the author to create the analysis they had just written instead of naming the real remedy (`status: IN_PROGRESS`); `SKILL.md` Phase 4 now states that flip, which nothing else performed; and `elicitation.md` gained the unattended path the trial had to improvise — declared assumptions plus `BLOCKED on the user`, never a silent guess, because a bootstrap Vision is DRAFT by mandate and the skip path is therefore unreachable on a project's first L3. Battery 73/73.
- **What the trial confirmed works, recorded so it is not refactored away.** The `architect.md` search floor's "**at least two** plausible synonyms" clause is load-bearing: in the fixture the domain noun alone returned **zero hits** for both hidden components, and the synonym clause found both — without it the run builds two duplicates. "Its silence is unread, not empty" made a confident MISSING *doctrinally unavailable* on a virgin repo. And the ledger's Evidence column turned a lookup into comprehension: re-reading the component it found surfaced a 4×-per-worker limit defect that no file-level impact analysis would have asked about, which the Silent-degradation rule then routed to the user as a scope decision instead of a quietly shipped bug. **The honest negative, not fixed here:** ceremony is proportional at the feature level and not at the *arrival* level — the first L3 in any repository pays a full product-Vision authoring round regardless of the task's size, because the incremental licence covers the audit map and pointedly not the Vision. That is a Vision-scope decision for the owner, not a bug to patch in a release.

- **Fourth round — narrow verification, and every defect it found was in a fix (F-020h).** Scope declared up front: verify the previous round's dispositions and hunt regressions in the code it introduced. Eight of nine fixes landed clean; the ninth was a **BLOCK of my own making**: the router-stub change replaced "guides exist but the router is missing → ERROR" with an unconditional advisory, so a project that has guides and loses its router (gitignored, dropped by a merge) reports CLEAN — the agent's mandatory Rule Zero lookup finds nothing, legally declares `router: absent`, and the guide that governs the work is never consulted. An **absent** router was graded below a merely **stale** one. The error is restored when guides exist; the advisory now covers only the zero-guide case. Three further defects, all the same shape — a fix whose blast radius went unmeasured: the advisory instructed users to write `owns no component` in the audit plan's Notes column and **nothing read that column** (a documented escape hatch that was fiction — now implemented, so an area that genuinely owns nothing can be declared instead of nagged forever); the unterminated-comment strip nuked to end-of-file, so an ANALYSIS that merely *mentions* `<!--` inline, or shows an unclosed example inside a fenced block, was told it had no Capability Ledger when it plainly did (heading detection now strips fences first and only opens an unterminated comment at line start); and the CamelCase exclusion added to stop `Next.js` being reported as rot silenced **22 of 39 probed filenames** — `App.tsx`, `Program.cs`, `Main.java`, `Cargo.toml`, exactly what React/C#/Java projects write in a `Where` cell — now narrowed to the one real class, a CamelCase stem with a `.js` tail. **An invariant was also theater**: the test claiming to cover the comment-bypass asserted `cmd_validate(...) == 0`, but advisories never move the exit code, so it passed against the pre-fix module; it now asserts on the extracted `has_ledger_heading()` including both false-positive cases. Finally, the manifest description fallback emitted markdown table rows (`| Milestone | Expected Benefit |`) as document descriptions — the manifest is the first thing an agent reads to orient, so table rows and bare bullets are skipped now. Battery 73/73; a freshly bootstrapped project exits 0 under `validate --strict`.

### Changed
- **`SKILL.md` phase 3 invokes the pass before the blast radius**, the L3 minimum sections gain `Capability Ledger`, and the Write-Triggers ANALYSIS row states that a split-out capability gets its own ANALYSIS with the two documents naming each other. **`templates.md`** carries the `## Capability Ledger` section immediately before `## Impact`, which it feeds. **`review.md`** gains a ledger clause on the conformance statement — the three findings that live nowhere else (MISSING implemented inside the feature's code path; a contract naming the feature; a MISSING capability absorbed as a silent scope reduction), plus an unnamed EXISTS row as a finding in itself. Authored and never checked is how a pass becomes theater. New invariant `test_architect_pass_wired` (asserts the ordering too: capabilities are ruled before files are listed); battery 59/59.
- **Ceremony budget declared, per the Vision's `no ceremony ratchet` Non-Goal**: this adds cost at L3 and removes nothing, so it takes that rule's second branch — cost stated, owner accepts explicitly, and stated in full because "Omission resolves against the proposal". The six costs, all landing on L3 only: **(1)** the architect pass itself, before the Impact; **(2)** one ANALYSIS section (`## Capability Ledger`); **(3)** one support file (`architect.md`), read only when the trigger fires; **(4)** a `## Component Map` row written at closure whenever a component is born, changes contract, or is discovered; **(5)** the `sdlc_check.py mark` obligation on an area the pass searched; **(6)** one more clause on the `review.md` conformance statement for impact/design reviews. Two validator checks report on (2), (4) and (5) as **advisories** that cannot fail a build. Accepted by Antonio Pinto, 2026-07-28, scoped to L3; L1 and L2 are verifiably untouched (`ledger_due` returns False for any non-L3 level). No validator rule lands on consumer projects — a warning on every existing ANALYSIS is the nagging the Vision forbids. Governed by `ai_docs/solutions/ANALYSIS_architect_pass.md`.

## [1.17.0] - 2026-07-27 (Parallel Handoff)
### Changed
- **`audit/handoff.md` becomes a workstream registry (F-019)** — the single narrative handoff was session-scoped: with milestones in parallel, the last session to close overwrote everyone else's resume point (observed live: two 2026-07-27 sessions clobbered each other's handoff). Now: **one row per open workstream** (feature, level, branch, status, since, next step, pointers) — closing one milestone removes one row and never touches another's; whoever opens the project sees at a glance what is in PROGRESS, on which branch, since when. Volatile resume logistics (branch/worktree, uncommitted state, environment notes, next command) move to **`audit/HANDOFF_[feature].md`** — ephemeral by design, **deleted at that feature's closure**: the ANALYSIS Diary keeps the durable narrative (DRY — anything in the HANDOFF file worth keeping was in the wrong file). The registry is an inventory for lookup, not a work board: no assignment, no due dates, no execution ordering (the Vision's work-management Non-Goal is the binding constraint, checked in the ANALYSIS). `ORIENT_DOCS` path unchanged — the registry flows through the SessionStart hook with no validator change. Touches `SKILL.md` (Write Triggers row split, Phase 1, Phase 5), `templates.md` (registry + per-feature templates with the Diary/logistics boundary), new invariant `test_parallel_handoff_wired`. Governed by `ai_docs/solutions/ANALYSIS_parallel_handoff.md`.
- **Upgrading from ≤1.16 costs nothing and requires nothing.** A legacy narrative handoff keeps working: the validator checks only its `Date:` header and age, the orientation hook reads the same path verbatim, and installing the skill never touches a consumer's `ai_docs/`. It reads as a one-row registry; **convert it lazily, the next time the write trigger fires** — `## Active features` bullets become rows, `## Next step` becomes that row's next step, `## Session notes` becomes `## Project-wide notes`. No migration sweep, no script, and deliberately **no validator warning** for the old form: nagging every existing project about a file that works is exactly the ceremony the Vision forbids. The invariant now asserts the migration clause is present — shipping a format change that strands existing projects is a caught regression.

## [1.16.0] - 2026-07-27 (Guide Activation + Verifiable Vision)
### Changed
- **Rule Zero declares the router verdict** — the triage level is declared together with the guide-router lookup result, as one line (`Level: L2 · router: no match` / `Level: L3 · router: GUIDE_x.md → read`). L1 stays exempt. Rationale: the consult trigger already existed in three places (Phase 4 bullet, `## Operative Guides`, `guides.md` §0) and still did not fire — none of them sits on a path every request executes. Making the lookup a **declared output** is what closes it: an undeclared lookup is indistinguishable from a skipped one, so `no match` is the expected, correct output on a repo with no matching guide. Field report that triggered this: guides were written and then never consulted unless the user asked by hand.
- **Phase 1 reads the guide router** — `ai_docs/reference/INDEX.md` joins `README.md` + `INDEX.md` as a mandatory orientation read: it is the only step that tells you a guide already governs the work you are about to do. The `templates.md` README template and this repo's own `ai_docs/README.md` list it first, so new projects inherit the fix.
- **SessionStart `orient` hook promoted from optional to recommended default** (`ENFORCEMENT.md` §4) and wired in this repo (`.claude/settings.json`). It already emitted the router (`ORIENT_DOCS`); it was simply off by default. Prompt placement carries the process, the hook is the backstop that survives long contexts and compaction. `sdlc_check.py` unchanged.
- **`source_kind: code` write trigger gets a real phase** — the Write-Triggers row moves from phase `any` (nobody's phase) to `4 / 5`, and Phase 5 gains a **Comprehension checkpoint** that asks the question out loud before closure: did this session force me to build a model of a high-complexity component no CURRENT guide covers? The duty still fires the moment the signal is recognized; the checkpoint is a backstop, not a deferral.
- **`guides.md` §0** gains the declare-the-verdict rule and its anti-theater twin (never fake a verdict; a verdict listing several guides means the match was not targeted, T7). **`dispatch.md`** pins verdict ownership: the orchestrator declares once at plan-authoring; a dispatched subagent does not.

### Added
- **`vision.md` — the drafting discipline that makes a Vision verifiable by a cold reviewer (F-018).** A Vision is a gate: a reader with no other context must rule ACCEPT or REJECT on a proposed change, quoting one line. Most cannot, and the gap is invisible from the inside. This file is the *why it works*, derived empirically from six blind adversarial rounds (reviewers with no repository access, ~25 attack proposals) by comparing the rules that survived every attack against the rules that fell. It carries: the **nine properties of a rule that holds** (key it to an observable property of the artifact, never to intent — *a rule whose predicate is a promise is satisfied by making the opposite promise*; both branches of the decision question answered; counterfactual phrasing; near-miss verbs enumerated; terms defined by effect with a closure rule; forms rather than instances; a checkable subject predicate; an IN/OUT pair on one axis; the anticipated re-descriptions named inside the rule's own sentence); the **five structural clauses** around them (supremacy, exceptions attached affirmatively, anti-abuse on every exemption, stated defaults per path, precedence); the **reject/admit asymmetry** — *only prohibitions reject, only positives admit*, so a Goal cannot stop anything and a criterion phrased as an already-true state cannot be advanced; the **minimum operable sections**; the **five failure classes no wording fixes** (each mapped to a mechanism, not better prose); and the **blind-check procedure** — text pasted not linked, fresh context, a battery with an accept side because *a gate that can only reject is half a gate*, and the demand for the mechanism behind each ruling. Wired from the Vision Gate (Standalone and Hybrid/M-VISION), the Write-Triggers Vision row and the `templates.md` Vision template, which is restructured to the operable sections with each marked `[gate]` or orientation. Shipped in the package allowlist. New invariant `test_vision_discipline_wired`; battery 57/57. Anchored by the owner's definition (`## What a Vision IS`): *a Vision states the benefit to be obtained while leaving the most degrees of freedom possible — it binds nothing that does not obstruct that benefit.* Operationalized as: benefit-not-mechanism (the test a North Star must pass), the **deletion test** as the generative rule for every constraint (remove the rule — benefit still reachable? delete it) and its stop rule, constraints that accumulate as work reveals obstacles (an almost-empty first draft is correct: DRAFT informs, APPROVED binds), and the invariant that a constraint never obstructs the Vision — a conflict is an amendment, owner-owned. The deletion test decides WHICH rules exist; the nine properties decide HOW to write one that holds. `elicitation.md` aligned: a mechanism is not an acceptable answer to the benefit question.

### Repository (this project's own `ai_docs/`, not shipped in the package)
- **Vision rewritten after a blind-reviewer clarity check (F-017)** — three reviewers with fresh context and **no repository access** read `ai_docs/vision/project_vision.md` cold: verdict FAIL, 10 convergent findings. Decisive one: the proposal *"cap how many operative guides a free user may create per month"* was **admissible on the literal text** — no Non-Goal covered metering, and every anti-paywall constraint was bound to the proper noun `devPNT` rather than to paywalling as a class, so the same proposal under another name passed untouched. The Vision was also undecidable in general: its only affirmative admission test was that a change "inherits `ai_docs/` frontmatter, manifest and lifecycle" — a test of form, not substance. Rewritten as `Status: DRAFT` (pending owner promotion): the product is stated in its own terms with no competitor in the North Star, a `## Core Problem` names myopia, Non-Goals are rules over classes (metering/paywall/account-gating; required network or off-repo storage; code or release coupling), a new `## The admission test` requires a change to advance a Success Signal and not merely be well-formed, and the six Success Signals are each checkable against a named artifact or command. The A/B/C/D layer map moved to its real home `strategic/capabilities_and_positioning.md`, declared a dated snapshot. Evidence: `audit/reviews/BLIND_VISION_REVIEW_2026-07-27.md`; finding-by-finding disposition: `solutions/ANALYSIS_vision_clarity.md`. **No skill file changed** — this is the project's own governance, and the improvement is asserted until the blind lenses are re-run against the promoted text.

### Process note
Doc-only + tests: no `sdlc_check.py` or packaging change. Standalone L3 (devPNT off this session). Governed by `ai_docs/solutions/ANALYSIS_guide_activation.md` (F-016). Four new static invariants (Rule-Zero verdict, Phase-1 router read, code-guide phase, hook promotion) — battery 56/56 green; `validate` 0 errors. New behavioral scenario `verdict_declared_on_no_match.md` proves the "looked, nothing fitted" case; `consult_fires_on_match.md` now also asserts the verdict and that the consult fires unprompted.

## [1.15.0] - 2026-07-19 (Write Triggers + Code-Comprehension Guides)
### Added
- **Code-comprehension guides (`source_kind: code`)** — a new guide kind the agent writes **autonomously** (a duty, no proposal) when it recognizes a high-complexity component / feature / abstraction layer with no CURRENT guide: a source-faithful map of how the thing works, so the next session starts with the model instead of re-deriving it and breaking the component from partial understanding. Reuses the ENTIRE guide machinery (snapshot + `source_hash` + `stale` + router + fidelity markers) — the source is verbatim CODE EXCERPTS in `.sources/` instead of a handed document; `sdlc_check.py` is unchanged. The skill-wide "propose, never a silent write" rule is relaxed for THIS kind only (additive, code-anchored, reversible); the anti-hallucination floor holds — every claim traces to a code excerpt. Triggered by concrete signals (high comprehension cost, high fan-in, non-obvious flow, prior / repeated-across-sessions breakage from partial understanding, non-local rationale) and by **chronic fragility** (a component breaking repeatedly across sessions → write the guide AND escalate a refactor as its own L3; stop patching). Touches `guides.md` §1–§6, `SKILL.md` (4th "Comprehend" moment + Write-Triggers `code` row + consult wording), `templates.md` (`source_kind` + comprehension repertoire), `debugging.md` (capture-the-model + chronic-fragility). Positioned under Vision **Layer A** (Documentation-First lifecycle applied to code understanding), distinct from Layer D's user-indication operative guides.
- **`SKILL.md` §Write Triggers** — a mechanical document→trigger→phase table, symmetric to Rule Zero: triage decides IF documentation is due, this table decides WHICH document each event produces. One event, one destination; create-or-update, never duplicate. It is the authoritative write index; the workflow phases point to it.

### Changed
- **Bootstrap set made explicit (Phase 1)** — the named doc set (`README.md`, the three Vision docs as DRAFT, `strategic/architecture.md`, `strategic/existing_features.md`, Standalone `audit/audit_plan.md`, then regenerate `INDEX.md`) replaces the vague "minimal documents".
- **`handoff.md` write trigger + session-end rule** — mandatory at every L3 closure, and when a session ends with an ANALYSIS still IN_PROGRESS; the Phase-4 Diary trigger now names "session ends with work unfinished". Mirrored in `templates.md`.
- **`VISION_[feature].md` retroactive trigger** — fires when creating the SECOND `ANALYSIS_*` on the same theme (no foresight required).
- **ADR trigger unified** across Standalone (`architecture/`) and Hybrid (devPNT DB); no decision, no ADR.
- **`features_history.md` regime** pinned to `sdlc_check.py index` (prose discipline only without Python).
- **"Understand before acting"** now names cross-session source-memory rot — re-read a component you think you remember; trust the code (and its comprehension guide), not memory.
- **SKILL.md thesis line** — the skill's one-line "why": prevent *myopia* (acting from partial understanding).
- **Blast-radius enumeration is an authoring duty (Phase 3)** — mechanically enumerate every consumer of a signature-changed / multi-caller symbol up front with the symbol-graph, not as a review finding; `debugging.md` root-cause traces callers the same way (not text search).

### Process note
Doc-only: no `sdlc_check.py` or packaging change; validator behavior untouched (the packaged file allowlist is unchanged). Standalone L3 (devPNT off this session — locked on another project). Governed by `ai_docs/solutions/ANALYSIS_comprehension_guides.md` (F-015), Vision decision **B** (comprehension homed under Layer A, Layer D's differentiator untouched). Validated by TWO independent blind comprehension tests (fresh agent, skill-only, no hints): the new trigger is discoverable + correct, and the adversarial (refuses a general-knowledge guide) and autonomy-boundary (the autonomy relaxation does not leak to refactors or operative guides) probes pass; 6 findings surfaced across the two rounds and all fixed. Eval battery 52/52 green; `validate` 0 errors.

## [1.14.0] - 2026-07-08 (M6: Vision Actors — a characterized cast in the Vision)
### Changed
- **Vision defines Actors.** The Vision templates replace the flat `## Target Users` / `## Users or Stakeholders` with a first-class `## Actors` element: one light line per actor — **Role** — primary goal; good UX = what a good experience means to them. An Actor is defined ONCE in the Vision (project or feature) and REFERENCED by each use-case / `D-UC` (actor = who they are, use-case = what they do) — anti-DRY, and enough to design the intended UX for concrete roles instead of an implicit "user". A feature may declare its own feature-local cast for internal-tooling work.
- **`elicitation.md`**: the L3 elicitation round gains an explicit **Actors** question (role, primary goal, UX expectation); "for whom" is folded into it.
- **`SKILL.md`**: the "Protect the Vision" value now names the actors + the UX they expect; the §3 Request-Analysis trace includes the actor each part serves.
- **`review.md`**: the conformance set gains one rule — a use-case with no defined Actor, or an unmet Actor UX expectation, is a finding.
- **README** Key Features refreshed to cover the delivered M1–M6 capabilities (execution disciplines, operative guides + agent-KB, opt-in subagent execution, self-activation, and Actors).

### Process note
Governed Hybrid (devPNT re-pointed at this project): M-VISION `milestone_vision_vision_actors` v1.0 → milestone M6 → ADR `adr_2026-07-08_vision_actors` (Light record; the reviewed `ANALYSIS_vision_actors.md` is the design detail). The devPNT M-VISION doctrine mirror (`mcp_system_prompt.md` §4.2 — the M-VISION gains an Actors element, added to the Vision-Alignment re-read + the amendment hard-stop) is a devPNT-source edit pending `setup_mcp.bat` redeploy. Independent fresh-context reviews PASS (ANALYSIS diff: 2 WARN fixed, incl. the change satisfying its own new rule; ADR light: 0 BLOCK). Doc-only: `check --hybrid` CLEAN, eval battery 51/51. No new shipped support files (allowlist unchanged).

## [1.13.0] - 2026-07-05 (M2 amendment: review reads AND proves Vision + Use-Cases + Threat Model)
### Changed
- **Review discipline hardened (M2.A7).** `review.md` now, for an impact/solution-analysis / design review: (a) §Requesting takes the **Vision + use-cases/user-needs + threat model** as explicit inputs the reviewer checks the artifact *against* (Hybrid: M-VISION/D-UC/P-TM; Standalone: the ANALYSIS Vision-Alignment / Use-Cases / Threat-Model sections); (b) §Reviewing requires the reviewer OUTPUT to carry a **conformance/traceability statement** — each Vision benefit / use-case / threat mapped to where the artifact satisfies it, or a finding — and a PASS is **not valid on "found nothing"**. Scoped to analysis/design reviews (plain code reviews stay findings-only → honors the "no enforcement theater" Non-Goal); it is the reviewer-side twin of the existing §Receiving anti-silent-drop rule.
- **`SKILL.md` §3 Request Analysis**: an authoring rule — build + trace the Impact/solution ON the Vision, use-cases and threat model (so the closure review can verify conformance); a pointer to `review.md`, no restatement.
- **`templates.md`**: the ANALYSIS template gains a `## Use Cases / User Needs` section — the Standalone home for what Hybrid keeps in `D-UC`, giving the coverage-check a real target. Validator-inert (ANALYSIS_SECTIONS permits extra sections); the `Minimum sections` floor is deliberately left unchanged.

### Process note
Governed M2 amendment (Hybrid). E-ISP `e_isp_review_input_hardening` v2.0 (deep review, 3 rounds — round-1 BLOCK caught that the "use-case coverage" check had no Standalone home; v2.0 added the output-evidence half) + E-TDD v1.0 (light review, conformance statement 8/8) + §4.6 code review (PASS, zero BLOCK — self-caught + reverted a Minimum-sections regression before review). Doc-only: `check --hybrid` CLEAN, eval battery 51/51, shadow exported. The Hybrid mirror in the devPNT doctrine §4.5 + `devpnt-tech-reviewer` output format is a separate devPNT-project follow-up.

## [1.12.0] - 2026-07-03 (Client Roster: Google Antigravity 2.0 as a first-class client)
### Added
- **Google Antigravity 2.0 support** in the install engine. The runtime skill now lands where all three Antigravity products (desktop, the `agy` CLI, the agentic IDE) discover global agent skills: `~/.gemini/config/skills/agentic-sdlc/`. `agentic-sdlc-init` writes the Antigravity project pointer to `AGENTS.md` (the Antigravity CLI surface), reusing the single `protocolContent` — no per-client drift.
- **Shared-home collision resolved** (`~/.gemini`). Antigravity's global skills root lives UNDER `~/.gemini`, the home the legacy `gemini` client claims. A new distinct `antigravity` CLIENTS entry de-collides via two backward-compatible registry generalizations: an optional `skillsSubdir` (`config/skills`) on `skillTarget`, and an optional `homeMarker` (`~/.gemini/config/skills`) on `clientDetected` so Antigravity is detected only by its own skills dir, the `agy` CLI, or `ANTIGRAVITY_HOME` — never on bare `~/.gemini`. The existing three clients omit both fields and are byte-identical (no regression). See ADR `adr_2026-07-03_antigravity_gemini_home_collision`.
- **Node test battery** `scripts/test_clients.js` (dev-only, NOT shipped — excluded from the `package.json` `files` allowlist, which is now an explicit per-file list of the four lifecycle scripts). 8 cases covering the P-TM threats: T1 shared-home double-install (bare `~/.gemini` → gemini TRUE / antigravity FALSE), T2 distinct skill-target + install/uninstall round-trip, T3 detection matrix (marker OR env OR CLI), T7 the three existing clients unchanged.

### Changed
- `package.json` `files` allowlist: the wholesale `"scripts"` directory entry is replaced by the explicit four shipped lifecycle scripts (`lib.js`, `init.js`, `postinstall.js`, `preuninstall.js`), so the dev-only `test_clients.js` is never packaged (the same dev-only precedent as the Python `test_*.py` batteries).

### Process note
- Full Hybrid governance (devPNT): M-VISION → D-UC → P-TM → E-ISP → E-TDD → ADR, all governed. Implemented against the accepted **E-TDD** `e_tdd_antigravity_client` v1.0 (shadow exported to `ai_docs/solutions/` before coding). TDD: detection/target logic tests-first (RED→GREEN); prose/doc edits exempt (recorded). `postinstall.js`/`preuninstall.js` unchanged (pure registry consumers). Node battery 8/8 + skill eval battery 51/51 green; `check --hybrid` CLEAN. Owner inputs resolved in round 2: CLI binary `agy`, env override `ANTIGRAVITY_HOME`, Antigravity-specific reload string. The repo doc `ai_docs/solutions/antigravity_skills_guide.md` (plugin/mcp_config model) is superseded by the accepted skills-model decision (E-ISP/ADR).

## [1.11.0] - 2026-07-03 (M4: Consolidation & Proactive Activation — self-activating, self-consulting, self-testing skill)
### Added
- **SessionStart orientation hook** (`sdlc_check.py orient`): emits a bounded, repo-sourced orientation (README + INDEX + guide router + handoff + Rule-Zero triage) at session start. Zero-execution, **fail-OPEN** (a missing/empty `ai_docs/` never blocks the session), size-capped. Manual per-client wiring in `ENFORCEMENT.md` §4; `--hybrid` points at the devPNT bootstrap instead of duplicating plan/KL. `test_session_start.py` (9 cases).
- **Guide-layer consumption** (closes the write-only gap — Layer D "point to them"): a **consult trigger** (before operative L2/L3 work, targeted router match, L1 exempt, never blanket) and a **proactive-creation trigger** (propose a guide after user-indication-governed reusable work; never silent, never from model knowledge). Mechanics in `guides.md` §0/§1; hooked from `SKILL.md` Operative Guides + Phase 4/5; reconciled with subagent dispatch in `dispatch.md`.
- **Worktree/branch hygiene** in the closure discipline (`SKILL.md` Phase 4 isolate-on-branch / Phase 5 merge-decision + cleanup).
- **Skill eval harness** (dev-only, not shipped): `test_skill_invariants.py` is the deterministic static release gate (`python -m unittest discover -s scripts -p "test_*.py"` — asserts the skill's own doctrine invariants: triggers/hook/worktree present and wired, indexes idempotent, support pointers resolve; zero LLM/network/subprocess). Opt-in behavioral corpus `evals/scenarios/` + `run_behavioral.py` (non-CI, never gates). `ENFORCEMENT.md` §5.

### Process note
- Full governance per unit: M-VISION v2.1 (revised — added the guide-consumption unit) → D-UC + P-TM → per-unit E-ISP (deep review) + E-TDD (light review) → implement → §4.6 code review. The independent-review gate caught real defects at design time (incomplete eval invariant set, the M3↔M4 dispatch interaction, a REPO path off-by-one, a P-TM overclaim of unbuilt guards). Battery 51/51 green. ADR `adr_2026-07-03_skill_eval_harness`; KL architecture v1.4 + principles v1.2.

## [1.10.0] - 2026-07-03 (M3: Subagent Execution / Feature A — opt-in executable plan)
### Added
- **`dispatch.md`**: subagent-execution doctrine (opt-in for L3). The dispatch loop — validate the plan → per-task brief → economy-tier implementer → one-shot review → ledger — with client-relative model tiers (no provider names), one-shot review slots (no iterative loops), degradation to same-session where subagents do not exist, and guides injected by pointer (never pasted).
- **`sdlc_check.py plan` subcommand**: `plan validate` (schema check of the executable plan, fail-closed path/guide confinement, sidecar-ledger cross-check — "no valid plan, no dispatch") and `plan brief --task <id>` (emits, to stdout, the task + prior-task interfaces + guide pointers). The validator is **zero-execution**: a task's `verify` command is emitted as text, never run.
- **Executable-plan template** (`ai_docs/solutions/PLAN_[feature].md`) in `templates.md`: Markdown frontmatter (`status`, `derived-from`) + a fenced `json` task array + the sidecar `PLAN_[feature].ledger.json` shape (`task_id -> {status, verify_result, timestamp}`, git-tracked, survives compaction).
- **`SKILL.md` §4** opt-in subagent-execution hook + the Hybrid `derived-from` seam (the plan is derived from the accepted E-TDD, never independently authored).
- `test_plan.py`: stdlib-`unittest` battery for the `plan` subcommand (32 cases: schema, confinement, ledger, fail-fast JSON, zero-execution poka-yoke).

### Changed
- **`confine_under(base, rel)` extracted** in `sdlc_check.py`: the fail-closed path-confinement pattern (absolute/`..`/resolve-escape → reject), previously inlined twice (the `overrides:` and `distilled_from` checks), is now a single helper reused by both plus the new plan-path / guide-pointer confinement. Behavior-preserving (catches `(ValueError, OSError)`).

### Process note
- 4th live **model-per-dispatch** run (economy implementer from the E-TDD shadow, battery 32/32, deep code review PASS zero BLOCK). Governance: M-VISION → D-UC → P-TM → E-ISP → E-TDD, all through the independent review gate — which killed 3 real BLOCKs at design time (T1 subprocess-invariant misstatement, a missing impacted file, a `confine_under` OSError-crash regression). ADR `adr_2026-07-03_executable_plan_json_in_md`.

## [1.9.0] - 2026-07-03 (M2 execution disciplines + Feature B unit 2 agent KB)
### Added
- `tdd.md`: TDD discipline (RED/GREEN/REFACTOR, increment rule, AAA test shape, documented exemptions) — the L2/L3 default for implementation work.
- `debugging.md`: systematic debugging method (reproduce, isolate, root cause, fix, regression test, collateral check) with circuit-breaker integration.
- `elicitation.md`: spec elicitation round (goal/benefit, scope boundaries, non-goals, constraints, acceptance signals) run before drafting the analysis in phase 3.
- `review.md`: single definition of requesting, receiving, and performing code review, reused by the Hybrid review gates.
- `SKILL.md` wiring: pointers to the four new files added at phase 3 (elicitation), phase 4 (TDD, debugging, circuit breaker), and phase 5 (review).
- Agent-global KB (fixed root, project-wins precedence, `overrides:` with fail-closed confinement, collision warnings).

## [1.8.1] - 2026-07-02
### Fixed
- **Guide freshness hash is now line-ending independent**: `sha256_file` in `sdlc_check.py` normalizes CRLF → LF before hashing. Previously the raw-byte hash made a fresh Windows checkout with `core.autocrlf=true` rewrite `.sources/` snapshots and flag every guide `[stale]` (false positive). Backward compatible: recorded hashes were computed on LF content, and normalization maps CRLF copies back to the same digest. (Edge case: a hash recorded pre-1.8.1 on a snapshot that genuinely contained CRLF bytes will flag `[stale]` once — regenerate the hash.)
- `guides.md` step 3 now states the hash is computed over LF-normalized content and recommends the `ai_docs/reference/.sources/** -text` `.gitattributes` rule to consumer projects (defense in depth: keeps snapshots byte-verbatim).

### Test battery addition
- Scenario 10 (extends the unit-1 battery): snapshot checked out with CRLF endings + guide recording the LF-normalized hash → `stale` must NOT flag it; a genuine content edit must still flag `[stale]`.

## [1.8.0] - 2026-07-02 (Feature B unit 1: operative guides, project scope)
### Added
- **Operative guides** (`ai_docs/reference/GUIDE_[topic].md`): a durable, source-faithful layer distilled from USER-PROVIDED indications — the capability neither agentic-sdlc nor superpowers had. New support file `guides.md` (pipeline: topic decomposition → user confirmation → verbatim snapshot in `reference/.sources/` with SHA-256 → source-anchored extraction → per-section fidelity markers `[source: …]` / `[not covered by source]`); guide template with provenance frontmatter (`source`, `source_version`, `distilled_from`, `source_hash`) in `templates.md`; short "Operative Guides" section in `SKILL.md`.
- **Generated guide router** `ai_docs/reference/INDEX.md` (emitted by `sdlc_check.py index`, alignment-checked by `validate`): path, status, when-to-consult line and provenance summary per guide — the pointer target for the devPNT Hybrid bridge.
- **Mechanical fidelity controls** in `sdlc_check.py`: provenance-key and per-section marker checks (warn; fails CI under `--strict`); `distilled_from` path confinement — absolute paths, `..` and symlink escapes rejected, fail-closed (ERROR); guide freshness in `stale` — recorded `source_hash` vs current snapshot, flagged in EVERY mode including `--hybrid` (guides are filesystem-first even in Hybrid).

### Changed
- `stale --hybrid` no longer returns unconditionally 0: it still skips audit-plan staleness (delegated to devPNT/KL) but now checks guide-source drift.
- `list_canonical_docs` skips dot-subdirectories of canonical dirs (e.g. `reference/.sources/`): snapshot files are no longer swept into the manifest. Projects that kept `.md` files under dot-subdirs of canonical dirs will see them leave `INDEX.md` (more correct).

### Process note
- First live run of **model-per-dispatch**: implementation dispatched to an economy-tier subagent working from the accepted E-TDD shadow as a self-contained brief; independent deep code review passed first round with zero blocking findings. Governance: M-VISION → D-UC → P-TM → E-ISP → E-TDD, all through independent review gates (devPNT Hybrid).

## [1.7.0] - 2026-07-02 (Phases 0-1 of the evolution roadmap)
### Changed (breaking-soft)
- **English is now the canonical language of the skill**: `SKILL.md`, `templates.md`, `ENFORCEMENT.md`, validator messages, generated indexes and the project protocol are in English. New ANALYSIS documents use English frontmatter keys (`status`, `level`, `start_date`, `end_date`) and English section headings. **Existing projects keep working**: the validator silently accepts the deprecated Italian keys (`stato`, `livello`, `data_inizio`, `data_fine`) and Italian headings.
- The generated project protocol (`CLAUDE.md`/`GEMINI.md`/`AGENTS.md`/`.cursorrules`) is now a **thin pointer** to the skill (triage summary + where things live + closure gate) instead of a condensed copy of its rules, which had drifted from `SKILL.md`.
- `init.js` now seeds `ai_docs/` from `templates.md` (single template source) instead of inline boilerplates; it creates `ai_docs/reference/` and the curated `ai_docs/README.md`, no longer seeds the generated `features_history.md`, and generates `INDEX.md` via the validator when Python is available, so the very first `sdlc_check.py check` on a fresh project is CLEAN.
- Client detection unified between `init.js` and `postinstall.js` (`scripts/lib.js`): CLI on PATH **or** config home present (covers Claude Desktop with integrated Claude Code).

### Added
- `sdlc_check.py validate --strict` / `check --strict`: warnings and a missing `ai_docs/` become failures (for CI).
- **Coexistence with devPNT (Phase 1, the Hybrid seam)**: new SKILL.md section with the ownership matrix (who is master per artifact in Standalone vs Hybrid), the triage equivalence table (one significance threshold, two vocabularies), the ANALYSIS↔plan-node state mapping and the shadow discipline (`SHADOW_[doc_key]_vX.Y.md`, exported BEFORE implementation; never saved under an `ANALYSIS_*` name).
- `sdlc_check.py --hybrid` (explicit, never auto-detected) on `check`/`stale` (audit-plan staleness delegated to devPNT/KL) and on `gate` (an approved E-TDD shadow in `solutions/` authorizes writes on protected paths).
- devPNT MCP doctrine (`mcp_system_prompt.md`, devPNT repo) slimmed accordingly: process (triage, phases, lifecycle, closure) deferred to the skill; `ai_docs/` layout aligned (adds `vision/` and `reference/`); shadow naming and shadow-before-implementation rule; checklist items for methodology, shadow export and hybrid closure gate.
- Evolution roadmap for v1.7.0 in `ai_docs/vision/roadmap_evoluzione_agenti.md` (subagent execution, operative guides + agent-level knowledge base, devPNT seam, open-core positioning).

### Fixed
- Shadow detection is structural (filename `SHADOW_*` or `<!-- SHADOW` marker on the first line): an ANALYSIS merely *mentioning* shadows is no longer silently skipped from index and validation.
- `mark`/`index` fail fast when `ai_docs/` is missing instead of silently creating a second documentation root in the wrong directory.

### Removed
- Divergent `agentic-sdlc-v2/` copy (integrated in 1.5.0, the leftover risked edits on the wrong files).
- `references/*_template.md` (duplicated `templates.md` and had already diverged).

## [1.6.0] - 2026-06-15
### Added
- **Manifest generato dei documenti canonici** (`ai_docs/INDEX.md`): `sdlc_check.py index` ora produce, oltre a `features_history.md`, un indice completo di tutti i doc in `vision/`, `reference/`, `architecture/`, `functional/`, `strategic/`, con descrizione e stato letti dall'header. Si rigenera, quindi non drifta.
- **Lifecycle dei documenti canonici**: convenzione header `status: CURRENT|SUPERSEDED|DRAFT|DEPRECATED` + `supersedes:`. `validate` avvisa se `status` manca/è invalido o se un doc superseduto è ancora `CURRENT`. Stop ai grep che riportano a guide obsolete.
- **Modello a due indici** documentato nella sezione "Documenti ai_docs" di `SKILL.md`: `README.md` curato (must-read, a mano) vs `INDEX.md` generato (completo, meccanico) — ruoli separati, prima confusi in un unico README che driftava.

### Changed
- §1 Audit: leggere `README.md` + `INDEX.md` all'avvio per sapere cosa esiste prima di esplorare il codice.
- §3 Analisi: cercare con glob/grep un'ANALYSIS esistente prima di crearne una nuova (anti-duplicazione).
- §5 Chiusura: gate "Indici allineati" — rigenerare `INDEX.md`, aggiornare il `README.md` curato per i must-read, marcare lo `status`; doc canonico non indicizzato o senza `status` = chiusura sporca.
- `templates.md`: aggiunto il template dell'header dei documenti canonici.

### Fixed
- `sdlc_check.py` legge ora i file con `utf-8-sig`: un BOM iniziale (file autorati su Windows) non impedisce più il riconoscimento del frontmatter `---`.
- L'estrattore dell'header riconosce sia il frontmatter `status:` sia la riga in corpo `**Status:**`/`Stato:`, e gli stati di tutte le convenzioni in uso (canonici `CURRENT/SUPERSEDED/DRAFT/DEPRECATED`, vision `DRAFT/APPROVED`, ADR `Accepted/Proposed/Rejected`) — niente più falsi avvisi "status non riconosciuto" su `APPROVED`/`Accepted`.
- La descrizione del manifest salta righe di metadati (`Date`, `Created`, `Task ref`, ...) e i commenti HTML, così non finiscono come descrizione del documento.
- `index` non genera più un `INDEX.md` vuoto su progetti senza documenti canonici (solo `solutions/`+`audit/`).

### Migrazione (da 1.5.x)
- Al primo `sdlc_check.py check`/`validate` dopo l'upgrade, un progetto con documenti canonici darà **un errore** `ai_docs/INDEX.md mancante`: è atteso — esegui **una volta** `sdlc_check.py index` per generarlo. Da lì in poi resta allineato.
- I documenti canonici preesistenti senza `status:` produrranno **avvisi** (non errori): aggiungi l'header `description:`/`status:` per silenziarli. I nuovi progetti nascono già compatibili (template aggiornati).

## [1.5.0] - 2026-06-13
### Added
- Introdotta la Regola Zero di triage (`L1`, `L2`, `L3`, `Spike`) per rendere il processo proporzionale al rischio.
- Aggiunta simbiosi esplicita con devPNT: in Hybrid la `M-VISION` guida la milestone, il Master Plan resta roadmap strategica e l'Action Plan governa l'esecuzione tattica.
- Aggiunti support file dentro la skill runtime: `templates.md`, `ENFORCEMENT.md`, `scripts/sdlc_check.py`.
- `agentic-sdlc-install-skill` ora installa la skill nativa anche in `~/.gemini/skills/agentic-sdlc/`.
- Aggiunto validatore meccanico opzionale per frontmatter ANALYSIS, Vision state, indice feature e audit stale.

### Changed
- Il nome pubblico resta `agentic-sdlc`; la proposta v2 e' stata integrata come evoluzione, non come skill parallela.
- Aggiornati `agentic-sdlc-init`, template, protocolli generati, README e metadata.
- La modalita Standalone resta completa; devPNT e' un livello di governance superiore, non un prerequisito.

## [1.4.0] - 2026-06-07
### Added
- Introdotta la governance della **Vision** con nuova struttura `ai_docs/vision/` (`project_vision.md`, `roadmap.md`, `principles.md`, `features/`).
- Aggiunto il **Vision Gate** nel workflow operativo: ogni feature significativa deve essere verificata rispetto a obiettivi, non-obiettivi, benefici attesi e segnali di successo prima dell'analisi tecnica.
- Aggiunti template Vision in `references/` e sezione `Allineamento alla Vision` nel template di analisi.
- `agentic-sdlc-init` ora crea i documenti Vision boilerplate nei nuovi progetti.

## [1.3.1] - 2026-05-14
### Fixed
- Correzione documentazione (README + CHANGELOG) della sintassi per invocare il bin `agentic-sdlc-install-skill`. La forma `npx @antoneeo/agentic-sdlc-skill agentic-sdlc-install-skill` documentata in 1.3.0 **non funziona** perché npx non riesce a disambiguare il bin quando il pacchetto ne espone più di uno (errore: `could not determine executable to run`). Sintassi corretta: lanciare `agentic-sdlc-install-skill` direttamente dopo `npm install -g`, oppure usare `npx -p @antoneeo/agentic-sdlc-skill agentic-sdlc-install-skill` con `-p` esplicito.
- Nessuna modifica al codice della skill: il bin di 1.3.0 funziona correttamente, era solo la doc a indicare la sintassi sbagliata.

## [1.3.0] - 2026-05-14
### Added
- Nuovo comando esplicito `agentic-sdlc-install-skill` (registrato come `bin`): installa la skill in `~/.claude/skills/agentic-sdlc/` e `~/.codex/skills/agentic-sdlc/` **senza dipendere dal `postinstall` hook**. Risolve i casi in cui `npm` salta gli script (configurazioni `ignore-scripts=true`, policy IT aziendali, alcuni installer Node) e l'auto-install fallisce silenziosamente.
- Sezione "Troubleshooting" nel README con istruzioni per il caso in cui la skill non venga rilevata da Claude Code dopo `npm install -g`.

### Usage
```bash
npm install -g @antoneeo/agentic-sdlc-skill@latest
agentic-sdlc-install-skill
```

## [1.2.4] - 2026-05-14
### Fixed
- `postinstall` ora rileva Claude Code anche quando il CLI `claude` non è nel PATH (es. Claude Desktop con Claude Code integrato): la presenza di `~/.claude/` o della variabile `CLAUDE_CONFIG_DIR` è sufficiente per attivare l'installazione della skill in `~/.claude/skills/agentic-sdlc/`. Stesso pattern già usato per Codex.
- `preuninstall` rispetta `CLAUDE_CONFIG_DIR` per rimuovere la skill dalla directory di configurazione corretta.

## [1.2.2] - 2026-05-10
### Changed
- README convertito in inglese per la pubblicazione npm.
- Versione allineata a `1.2.2` in `package.json` e `gemini-extension.json`.

## [1.2.1] - 2026-05-10
### Fixed
- `postinstall` ora registra la skill anche per Codex copiandola in `$CODEX_HOME/skills/agentic-sdlc/` oppure `~/.codex/skills/agentic-sdlc/`.
- `preuninstall` rimuove anche la copia Codex della skill.
- `agentic-sdlc-init` ora crea `AGENTS.md` per Codex invece di `.codex/hooks.json`, che Codex non carica come istruzioni di progetto.

## [1.2.0] - 2026-05-10
### Added
- **Auto-installazione skill nativa Claude Code**: il `postinstall` ora copia `skills/agentic-sdlc-skill/` in `~/.claude/skills/agentic-sdlc/` quando rileva il CLI `claude`. La skill diventa disponibile come `agentic-sdlc` nel tool `Skill` di Claude Code dopo riavvio.
- Nuovo script `preuninstall.js` che rimuove la skill da `~/.claude/skills/agentic-sdlc/` durante `npm uninstall`.
- Fallback `copyRecursive` per Node < 16.7 (quando `fs.cpSync` non disponibile).

### Changed
- `package.json`: bump versione a 1.2.0, aggiunti keyword `claude-code` e `claude-skill`, descrizione aggiornata per riflettere supporto Claude Code nativo.

### Fixed
- Risolto bug per cui il pacchetto npm non registrava la skill in Claude Code (la cartella `~/.claude/skills/` non veniva mai popolata).

## [1.1.0] - 2026-05-10
### Fixed
- Fixed path inconsistencies in the generated `CLAUDE.md`, `GEMINI.md`, and `.cursorrules` protocols. Added full paths (`ai_docs/strategic/`) to all document references to ensure AI agents (like Claude) can correctly find and update them.
- Cleaned up encoding issues in initialization scripts.

## [1.0.9] - 2026-05-10
### Added
- New **Smart Discovery** system during project initialization.
- Official support for **Codex AI** via automatic `.codex/hooks.json` injection.
- Support for **Cursor** and **Windsurf** via `.cursorrules`.
- Binary command `agentic-sdlc-init` for use via `npx`.
- `postinstall` script for global AI CLI detection (Claude, Gemini, Codex).
- Full English localization for all user-facing messages and scripts.

### Changed
- Updated `init.js` to support the new `ai_docs/` directory structure defined in v1.0.8.

## [1.0.8] - 2026-05-10
### Aggiunto
- Skill evoluta in "Hybrid Edition": integrazione opzionale con **devPNT** (server MCP) per governance avanzata tramite database e piani gerarchici.
- Fase di Discovery per il rilevamento automatico dell'ambiente (Standalone vs Hybrid).
- Supporto per ADR (Architecture Decision Records) e Knowledge Layer (KL) nella fase di chiusura.

### Modificato
- Riorganizzazione dei percorsi di documentazione (`ai_docs/strategic/`, `ai_docs/audit/`, `ai_docs/solutions/`).
- Aggiornata la documentazione funzionale (`architecture_overview.md`, `external_interfaces.md`) con definizioni più precise.

## [1.0.7] - 2026-05-10
### Modificato
- Aggiornata l'attribuzione dell'autore (Antonio Pinto) e il copyright in tutti i file (`package.json`, `README.md`, `SKILL.md`).
- Aggiunto link al profilo GitHub ufficiale.

## [1.0.6] - 2026-05-10
### Aggiunto
- Sincronizzazione completa dei file del progetto nel repository.
- Supporto per il tracciamento delle feature e audit plan.

## [1.0.5] - 2026-04-17
### Aggiunto
- File `CHANGELOG.md` per il tracciamento delle versioni.

## [1.0.4] - 2026-04-17
### Modificato
- `README.md`: Aggiunte istruzioni specifiche per l'installazione da chiavetta USB e chiarimenti sulla disponibilità globale della skill.

## [1.0.3] - 2026-04-17
### Aggiunto
- Primo `README.md` con istruzioni di installazione e attivazione.

## [1.0.2] - 2026-04-17
### Corretto
- Riorganizzata la struttura delle cartelle secondo gli standard di Gemini CLI (`skills/agentic-sdlc-skill/SKILL.md`).
- Aggiunto frontmatter YAML a `SKILL.md` per la scoperta automatica.

## [1.0.1] - 2026-04-17
### Corretto
- Aggiunto `gemini-extension.json` (manifest dell'estensione) mancante nella versione iniziale.

## [1.0.0] - 2026-04-17
### Iniziale
- Prima pubblicazione della skill (Protocollo SDLC Documentation-First).
