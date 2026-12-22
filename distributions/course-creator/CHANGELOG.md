# Changelog


## [0.1.0-beta.30] - 2026-12-22

### What's new

**When a design drifts, the agent stops and tells you.** On significant work, when your requirements change after the first draft, a review of the work fails again, the agent asks itself whether it would still build the design the way it is being built, judging the result against what you want today and not the history of the work. An independent reviewer checks that reflection. If the answer is no, you hear what went wrong, why it is coming out badly and how to put it right, and you choose; if yes, the work goes on and you are asked nothing (F-118).

**If you wired the guide check yourself, every new request gets its own.** On Claude Code, in a project with guides, the check now asks the agent to name the guide that governs the work after each of your messages before it edits; one declared earlier in the session no longer lets edits on new work through. This package does not wire the check (F-117).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.30.

Nothing changes in your projects: existing documents stay valid.

### Added

- **A step back on the whole design.** `review.md` §When a review is due: on its signals (a requirement changed after the first draft, a further design-review FAIL) the agent rebuilds the big picture from the sources, describes the design it would make today, compares it with the result and judges; a review of type `step back` checks the reflection; on a no the owner decides. REVIEW_LOG tier `step back`.

### Changed

- **The guide-router verdict counts only after the user's latest message** (Claude Code hook, where you wire it). A verdict or a `Level: L1` declared before it no longer satisfies the check.

## [0.1.0-beta.29] - 2026-12-20

### What's new

**The daily update check of the other skills covers this one too.** If another skill of this family is installed and checks for updates, it also looks at this one. It proposes only stable releases, and this package has published none yet, so for now you keep updating it by hand. Installing this package alone starts no check (F-113).

**The docs site shows more of what the agent works from.** Known defects have a tab of their own, beside the project's other main pages. The audit plan, the request records, the review reports and the knowledge base's list of excluded files now open on the site and are in its document tree, and the home opens with your project's own introduction (F-114, F-115).

**The package page says plainly what is your responsibility.** The skill guides an AI agent without guaranteeing the result: you are responsible for what you approve, merge, publish or run. The license is unchanged.

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.29.

Nothing changes in your projects: existing documents stay valid.

### Added

- **`update-check` (`off`, `on`, `status`).** Covers this skill when another lens of the family wires the check; this package wires no hook for it.
- **Docs site: a Known defects tab, and every document the skills name is shown or excluded with a reason.**

### Changed

- **The package page says plainly what is your responsibility.** The README states that the skill guides an AI agent without guaranteeing the result, that you are responsible for what you approve, merge, publish or run, and that the software comes without warranty, as the license already says. It no longer says that nobody has to read the agent's output line by line. The license is unchanged.

## [0.1.0-beta.28] - 2026-12-06

### What's new

**Review rounds that keep failing in one place stop sooner, and fixes land in the right place.** When two review rounds in a row fail in the same part of a work product, you are asked whether to split that part off instead of running another round. A fix answering a review finding that changes something other parts rely on now comes with the list of what relies on it, and the re-review checks it (F-112).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.28.

Nothing changes in your projects: existing documents stay valid, and the new duties apply to designs and reviews from now on.

### Added

- **Dependants before a review-driven fix, and a split question when rounds keep failing in one area.** `review.md`: a correction that changes something others rely on lists them for the re-reviewer; two consecutive rounds failing in one area lead to a question to the owner about separating it, after the re-anchor check.

## [0.1.0-beta.27] - 2026-12-06

### What's new

**Guides can say which capabilities and code they cover, and one command finds a capability.** Give each row of the Component Map an id; `sdlc_check.py capability <id>` then shows what owns a capability, where it is named and which guides treat it, and `validate` keeps the tags and paths true. The guides you already have keep working as before and are tagged the first time the agent needs them. A guide chosen this way is still read whole (F-110).

**You can ask where the work stands.** `sdlc_check.py status` shows what every unit of work declares about itself in every worktree and branch, blocked ones first, without counting or ranking anything (F-110).

**Subagents are now checked on their guides too.** Where the edit check is wired (by the code package, `agentic-sdlc`), a subagent's edit is now refused until it has read whole every guide its session named to it (F-111).

**A Vision's Non-Goals are no longer called prohibitions.** A Non-Goal says what you do not pursue; a behaviour that must never happen goes among the Invariants; a step through a Non-Goal's territory that is the best way to a Goal is a passage you rule on (F-110).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.27.

**If you work on one project with other people:** once a guide gets its first `capabilities:` tag (the agent adds them as it works) and the guide router is regenerated, `validate` on an older version of the package reports the router "not aligned". Update everyone to this version; `validate` without that error shows it worked.

### Added

- **A Vision's Non-Goals say what you do not pursue, not what is forbidden.** `vision.md` and the templates stop calling them prohibitions; a behaviour that must never happen goes in the Invariants. A step through a Non-Goal's territory that is the best way to a Goal is a necessary passage the owner rules; a Non-Goal that keeps needing passages is amended instead.
- **The design stays with the session that owns the work.** A subagent executes tasks of an approved design and never writes the analysis or the design; when its task reaches a capability whose guide its brief missed, it reads that guide whole and says so.
- **A subagent's edits are checked against the guides its session named to it.** Where the edit check is wired, a subagent's edit is refused until it has read whole every guide its brief, or a later message from its session, names.
- **Guides say which capabilities and code they cover, and one command finds a capability.** A guide can declare `capabilities:` (ids from the Component Map) and `covers:`; `sdlc_check.py capability <id>` prints the map row, the places naming it and the guides that treat it, and `validate` keeps tags and paths true. A guide chosen this way is still read whole.
- **Guides written before tags are tagged when first needed.** When a capability has no guide carrying its id, the agent reads the candidate guides whole and tags the ones that treat it, naming them in its report; `capability` says how when no guide carries the id.
- **One command answers "what is the state of the work".** `sdlc_check.py status` shows what every unit declares of itself in every worktree and local branch, blocked units first, read-only, with nothing counted or ranked.

## [0.1.0-beta.26] - 2026-12-04

### What's new

**You can hand a colleague a software feature, not only knowledge.** Ask the agent to export a feature: its analysis travels with the analyses and decision records it names, and the export tells you every document that leaves and every cited one that stays. At your colleague's they wait set aside, as reference from your project, never as work of theirs (F-109).

**A module carries what belongs to it and explains itself.** Exporting part of a project now leaves home the guides that belong to something else and names them, and marks the ones the receiver needs, with the reason; you can see a selection before anything is written. A module meant for someone else gets a name, a version and a short guide the agent writes for whoever imports it — what it is for, what was left out on purpose, what to expect, what changed — and you read it first. Before you send it, an agent that knows nothing of your project imports it into an empty one and reports what the guide failed to announce; what it finds is fixed first. The receiver's agent tells them what the guide says and carries out nothing because the guide says so (F-109).

**Nothing is lost when a module meets what you already have.** A module's topic with the same name as one of yours used to be skipped whole. From a module with a name it now waits beside yours: the agent reads both and, on your answer, adds the claims you lack to your topic or lands theirs under another name. A claim you already held stays yours, untouched. Ask where any claim comes from and the agent answers with the module, its version and its project, or says it is your own (F-109).

**A module can be sealed, updated and removed.** The agent asks at each export whether the module is sealed or free. At the receiver the claims a sealed module added cannot be rewritten or deleted, and `check` fails if one is; they can still disagree with a claim, add a source of their own and move it. A sealed module is imported only after the receiver is told what a seal means and says yes. Importing a newer version of a module updates the one you have and counts what changed, keeping and naming what you changed yourself. And a module can be taken out again: the agent shows what would go, and nothing you had before the import is removed (F-109).

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.26.

**If you exchange modules with other people:** a module that carries a software feature, or a sealed one, uses a newer bundle format that earlier versions refuse; and a receiver on an earlier version does not see a module's guide. Ask the people who receive your modules to update first. An import on their side that stops and asks them to update means they have not updated yet; one that completes shows it worked.

**If you export into a folder you used before:** `export` now refuses an output folder that already holds a file, because what an earlier export left there used to travel with the new one. Export into a new or empty folder; an export that completes shows it worked.

**If an export stops and names a guide whose header never closes:** open that guide, close its header with a line of `---`, or mark the guide personal, and export again.

**If an import says it left out a link to a topic you do not have:** nothing to fix. It used to write the link, and `check` then failed on the imported topic; the output names each link it left out.

## [0.1.0-beta.25] - 2026-12-02

### What's new

**The package now says how it works, in its first lines.** Its page and its npm description carry the label *AI-assisted, spec-driven, human-approved*: the agent writes the work, and you approve the decisions — the vision, the design and the acceptance of significant work, and what gets merged. Nobody has to read the agent's output line by line: an independent agent reviewer and the validator check it before significant work closes. The skill itself works exactly as before.

#### What to do

Nothing. This version changes only how the package describes itself; the skill you have installed behaves the same. Take it with your next update.

## [0.1.0-beta.24] - 2026-11-23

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
| `ABOUT.md` | course-creator | The agent, when you ask who made the skill |
| `WHAT_I_CAN_BECOME.md` | course-creator | The agent, when you ask what the skills do, and once in a folder with no project documents |

#### What to do

**Everyone who has this package installed:** run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.24.

**If you ever imported a module someone else exported:** earlier versions wrote every file a bundle carried, so a bundle could have added or replaced files outside your knowledge, such as a Vision or a guide. Look anywhere under `ai_docs/`, `ai_docs/README.md` included, for files you did not write; in a git repository, `git log --stat -- ai_docs` shows which commit brought each file in. Remove anything you did not write, and restore any file it replaced from git history or a backup. Nothing left that you did not write means it is done.

**If you exchange modules with other people:** a module that carries guides uses a new bundle format that earlier versions refuse. Ask the people who receive your modules to update first, or export with `--no-guides` until they have. An import on their side that stops and asks them to update means they have not updated yet; one that completes shows it worked.

**If your knowledge cites sources outside `corpus/`:** `check` now warns on each claim whose source is not a corpus file, and `export` names each one, because the receiver's import refuses such a bundle. Bring each source into `corpus/given/` and cite it again from there; the claim's id changes. No such warning left in `check` means it is done.

**If several people work on one project and you want unit ids with a person prefix** (such as `F-AP-101`, so two colleagues never mint the same id): update every member of the team before anyone records a prefix, because earlier versions do not recognise prefixed ids. Once everyone's `npm ls -g @antoneeo/course-creator` shows 0.1.0-beta.24, record the prefix.

## [0.1.0-beta.23] - 2026-11-17

### What's new

**Work you hand to subagents is no longer built on guides they read only in part.** When the agent gives a subagent guides to follow, it now asks how much of each guide the subagent read (total lines and last line read) and checks the totals before testing or reviewing the work; `plan brief` prints that request under the guide list. A test that passes cannot show a guide was skipped, so work built on a guide read in part is redone after the rest is read, instead of being tested, reviewed and found wrong later (F-100).

**Less spent on rereading and on work thrown away.** Corrections go back to the subagent that already has the guides in mind, where your client lets the agent message it again, instead of a new one that must reread them; an author is never sent its own work to review. A subagent that stops partway through a guide twice does not get that guide again: the work goes to a stronger model or is split by guide, and a set that even the strongest model cannot read whole comes to you (F-100).

**When the agent asks how your team is made, it tells you what each shape costs.** The question on members now says, in a line or two, what several sessions cost and give you compared with one session and its subagents, and recommends neither (F-100).

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old ones until restarted. Expect subagents' reports to carry one extra line per guide they were given, and the agent to ask a subagent once for it when it is missing. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.23.

## [0.1.0-beta.22] - 2026-11-16

### What's new

**The team is asked once, at the start, and kept where every session finds it.** At the first new course (L3) of a project the agent asks you four questions: who is in the team, what stays with you, what each member decides alone and to whom it reports, and how work and reports pass. It keeps the answer in a `## Team` section of `ai_docs/README.md`, so a later session, a session another one started and a resumed one all find it, and roles are no longer settled while the work is under way. One word accepts the default: one agent, and you keep your own decisions and the reserved approvals. A smaller change is never asked (F-098).

**A design no longer drifts stricter than the reason it was written for.** Every restriction an L3 course design writes now names its source (a clause of your Vision, your own words in the request record, or a threat) and goes no further than that source asks. One that goes further is tightened back or brought to you, and one that takes away something your Vision promises enters the design only if you choose it. The independent design review checks this, and a second failed review of the same kind sends the agent back to the restriction's source instead of into another round of fixes (F-099).

**When new work opens, you see what is already open.** In the message that opens a new L3 course, the agent copies the rows of the workstream registry (`ai_docs/audit/handoff.md`) as they are written, workstream, status and next step, adding and cutting nothing, and goes on in the same message. If your request belongs to an open workstream, it resumes that one instead of opening a second (F-097).

**The checks say what they measure.** `check` now ends with a line stating that it verifies the form of the documents, not whether their sentences are still true, so a CLEAN result is no longer read as "the documents are correct". `validate` and `index` name a workstream file whose status says the work is closed, since closing means deleting that file. An agent resuming from a summary is told to re-read the unit's request record and Vision before acting, and an edited guide is re-read whole and its outdated sentences rewritten, not patched with a change-log row (F-096).

#### New files

| File | Skill | Who reads it |
|---|---|---|
| `team.md` | course-creator | the agent, at the first new course (L3) of a project |

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine, `team.md` and the validator into your skills directory; sessions already open keep the old ones until restarted. At the first new course (L3) of each project, expect the four team questions: answer them, or reply with one word to accept the default. An existing project may see a new note from `validate`, never a failure: a workstream file (`audit/HANDOFF_*.md`) whose `status:` says DONE, COMPLETED or CANCELLED, which you delete once the work is really closed, after moving what is still worth reading elsewhere, or keep with an open status and a `next:` if it still waits on you; then run `index`. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.22.

## [0.1.0-beta.21] - 2026-11-12

### What's new

**A guide that governs the work is now read whole before the agent edits.** Agents often read only the first part of a matching guide (a read with a line limit, `head`, a search inside it) and then applied only that part, missing the steps further down. The doctrine now says a matched guide is read from its first line to its last and applied whole; a rule that does not fit is proposed as a change to the guide, never skipped in silence, and the rest still binds. The per-prompt reminder says the same. On Claude Code, and on local Codex sessions where you trusted the installed hooks, the edit check enforces it: an edit is refused until the session's reads of every guide named in its router verdict cover the whole file. A search, `head`, `sed`, a partial read or a subagent brief that names the guide no longer counts as reading it (F-094).

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated doctrine and validator into your skills directory; sessions already open keep the old check until restarted. Expect one new refusal: if a session only searched or partly read a guide it named in its router verdict, its first edit is refused and the message names the guide. Read the guide whole, with no offset or limit (a guide longer than your client's read cap in consecutive chunks to the end), then edit again. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.21.

## [0.1.0-beta.20] - 2026-11-08

### What's new

**With several lenses of the family installed, the per-prompt reminder now names them.** A machine gets one reminder for the whole family, wired by whichever lens was installed first, so a knowledge or marketing task used to see the code lens's line. When other lenses are installed, the line now lists each one with its domain, for example `kb-agentic (knowledge)`, and asks the agent to load the one that governs the work. A single-lens install sees no change. To do this the reminder reads the installed skill names at each prompt (names only), and its length bound rises from 600 to 700 characters (F-093).

#### What to do

Everyone who has this package installed: run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions. The install step copies the updated validator into your skills directory and wires the reminder if it is missing; sessions already open keep the old one until restarted. To check it worked, run `npm ls -g @antoneeo/course-creator` and look for 0.1.0-beta.20, then start a session: on a machine with more than one lens of the family installed, the one-line reminder shown at each prompt names the installed lenses with their domains.

## [0.1.0-beta.19] - 2026-11-04

### What's new

**Codex hook checks can recognize the work the agent is doing.** The shared validator recognizes supported native Codex patches and transcript records, and gives more accurate orientation-hook diagnostics when definitions are disabled or cannot be verified. Existing hook setup and opt-outs are preserved.

#### What to do

Run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`, and restart your agent sessions so they load the updated validator. Check that `npm ls -g @antoneeo/course-creator` shows 0.1.0-beta.19. Any configured Codex hooks still require their normal client trust review.

### Changed

- Update the shared validator for Codex event recognition, attributed hook discovery and disabled/unverified configuration handling.

## [0.1.0-beta.18] - 2026-11-01

### What's new

**Branches that add review rows merge without a conflict.** When two branches both add rows to the review log and your project has no merge rule for that file, merging them stops on a conflict you resolve by hand. The check the agent runs when it closes a piece of work now notices the missing rule and prints the exact line to add to `.gitattributes`, so the agent sees what to fix while it works, without anyone reading release notes. Nothing changes at session start, and the note never makes a check fail.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/course-creator` shows 0.1.0-beta.18.

### Changed
- The shared validator (F-090): `check` prints a `[note]` when the review log (`<docs>/audit/reviews/REVIEW_LOG.md`) has no `merge` attribute, naming the line to add to `.gitattributes` at the repository root (`git check-attr`, with personal and system attribute files ignored; a per-clone `.git/info/attributes` still counts). A deliberate non-union driver is respected. The exit code is unchanged, and session orientation still runs no git.
- `ENFORCEMENT.md`: «A review log git would not merge cleanly -- `check` names it» (F-090).

## [0.1.0-beta.17] - 2026-10-31

### What's new

**Decisions taken on your behalf are labelled.** In the request record, a decision a session took under a delegation you gave it, and words you gave one session for work another session records, now carry their own heading. They are never read later as something you said yourself, and a delegated decision never overrides one of yours: a choice that would change it comes back to you as a question.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/course-creator` shows 0.1.0-beta.17.

### Changed
- Request record (`templates.md`, F-088): labelled entries `decided under delegation R<m>` and `received for <unit>`; `review.md` and `elicitation.md` treat them as the deciding session's choice or relayed words, never an owner statement.

## [0.1.0-beta.16] - 2026-10-31

### What's new

**You approve the course design before production.** On significant work, such as a new course or a changed audience, once the independent design review passes, the agent stops and shows you a short summary of the design: what the course will teach and to whom, what it touches, the risks and how they are handled, and what the review found. Production starts only after your yes, which the agent records in the unit's request record. A "go ahead" given before you saw the design does not count, and in a session with nobody to answer the unit waits for you.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/course-creator` shows 0.1.0-beta.16.

**2. Approving the design (significant units).**
- **This concerns you if** you use the skill for significant (L3) work. Nothing to configure: after the design review passes, the agent asks whether to proceed. Answer yes to start the production, or say what to change; the design is then revised and, where the change touches what the review judged, reviewed again before you are asked again.
- **A unit already in progress.** Units started before 2026-10-31 are not affected. If a unit started on or after 2026-10-31 with an earlier version is already in progress or finished, `sdlc_check.py validate` shows a `[note]` saying it has `no design approval in its request record`. Why: the earlier version never asked you. To clear it, tell the agent that you approve the design as it was implemented; it records your words under a label that begins `design approved` (for example `design approved after implementation`). The note never fails a check, so you can also leave it.
- **To check:** on your next significant unit, the agent stops after the design review and asks you before any production starts.

### Changed
- After the design review's final PASS, an L3 unit stops: the agent presents a short summary of the course design and asks the owner whether to proceed; production starts only after a yes, recorded in the request record under a label that begins `design approved`. Unattended, the unit is `BLOCKED on the user`. The L3 row of the triage table reads "design review, owner approval, production". The rule is in the shared `review.md`; `SKILL.md` and `templates.md` point at it (F-087).
- The shared validator: `validate` notes an L3 ANALYSIS in implementation, started on or after 2026-10-31, whose request record holds no entry whose label begins `design approved`. It is a `[note]`: `--strict` exits as before. The `gate` refusal message adds that at L3 the ANALYSIS goes `IN_PROGRESS` only after the owner's design approval; its exit codes are unchanged (F-087).

## [0.1.0-beta.15] - 2026-10-30

### What's new

**An instructor-led course ships with everything its instructor needs.** A course taught by an instructor now comes with `INSTRUCTOR_GUIDE.md`. It tells the instructor what to prepare, the schedule, what not to show the learners, what to do when a live step goes wrong, and what to clean up afterwards. It also lists every material the delivery needs. The course check confirms that each listed material exists, so a missing file shows up before the session instead of during it.

**Feedback is attributed to the right version.** If a slide or unit names the course with a version different from the one the course declares (say "version 1.0" in a course at 1.2), the check names the section and the version it found. Feedback that quotes the version then reaches the version it is about.

**Demo projects stay out of the course's memory.** Materials can be listed anywhere in the project, so demo projects and the generated deck are listed where they are. If a listed demo project with its own repository sits inside `ai_docs/`, the check warns you: its documents would otherwise turn up in project searches as if they were the course's.

**From 0.1.0-beta.14, published without notes:**
- **The process checks can no longer be bypassed by accident.** Quoting a work level inside a sentence no longer counts as declaring it, and protected parts of the project stay protected when the agent changes folder.
- **You know what the project memory has not read yet.** The agent can tell how much of the project it has never examined.

#### What to do

**1. Update (everyone).** The changes arrive only with the update.
1. Run `npm install -g @antoneeo/course-creator@latest`, then `course-creator-install-skill`.
2. Close and reopen your agent sessions: the new version loads only at startup.

To check: `npm ls -g @antoneeo/course-creator` shows 0.1.0-beta.15.

**2. Write the instructor guide (instructor-led courses, and courses that already have one).**
- **This concerns you if** a course's content file (`SLIDE_CONTENT.md` or `COURSE_CONTENT.md`) declares `Delivery mode: instructor-led`: after the update, `check` reports `instructor-led course needs INSTRUCTOR_GUIDE.md before delivery`. It also concerns any course with a `Content contract` that already has an `INSTRUCTOR_GUIDE.md`, which is now checked. Courses that declare no `Content contract` are not affected.
- **Why:** the check refuses an instructor-led course without the guide, and refuses a guide written by hand in another shape, so the course fails `check` until the guide follows the template.
- **Steps.** The commands below use `<skill_dir>`, the folder where `course-creator-install-skill` placed the skill; you can also ask the agent to run them.
  1. Ask the agent: "write INSTRUCTOR_GUIDE.md for this course from the template in templates.md".
  2. Make sure `## Materials` lists every file and folder the delivery needs, with paths from the project root (for example `demo/TH-01/`). A folder path ends with `/`; a file path does not.
  3. If a listed demo project with its own `.git` or `ai_docs/` is inside `ai_docs/`, the check warns you. Move it outside, for example to `demo/` at the project root. Then update its path in `## Materials`, in any fallback cell and in any `ai_docs/...` path the guide cites. Finally run `python <skill_dir>/scripts/sdlc_check.py index --root .`, which regenerates the project memory without the demo files.
  4. If `check` reports `mentions course version X; Course version is Y`, find the line in the named section that names the course with version X, and correct it.
- **To check:** `python <skill_dir>/scripts/sdlc_check.py course <course-folder> --root .` reports `0 error(s)` for that course, and no warning about the guide. `<course-folder>` is the course's folder name under `ai_docs/solutions/courses/`.

**3. Protected folders in a repository with several `ai_docs/` (only if you use them; from 0.1.0-beta.14).**
- **This concerns you if** your agent settings contain `gate --hook --protected` and the repository has more than one `ai_docs/` folder, for example a package with its own.
- **Why:** protected paths are now read from the `ai_docs/` nearest to the edited file. A path written from the repository root, such as `packages/api/src/auth`, no longer matches the files inside `packages/api`, so the agent could change them without an analysis.
- **Steps:** rewrite those paths from the package: `packages/api/src/auth` becomes `src/auth`. Note that `src/auth` then protects the folder with that name in every project that has its own `ai_docs/`.
- **To check:** in a session with no open analysis, ask the agent for a small change to a protected file. It must be refused.

### Added
- Instructor-led courses ship `INSTRUCTOR_GUIDE.md` (`templates.md`, F-086): what to prepare, the schedule, the reserved material (every solution unit by ID), what to do when a live step deviates and which fallback to use, what to clean up afterwards, and the list of every material the delivery needs with who may see it. `course_check` refuses a course whose content declares `Delivery mode: instructor-led` without the guide, and checks a guide wherever one exists in a course that declares a content contract: header equal to `COURSE_PLAN`, all six sections, every listed material present in the project, every cited `ai_docs/` path in the course folder or under a listed material, solution units reserved, deviation risks defined in `P-TM.md`, and scheduled modules present in `COURSE_PLAN` (`-` for a break or closing). A material may be anywhere in the project, so demo projects and the generated deck can be listed where they are. A listed folder inside `ai_docs/` that holds its own repository is warned, because project memory would index its documents as the course's. **An existing instructor-led course fails `check` until its guide is written to the template; a guide written by hand in another shape is refused too.** Courses without a declared content contract are unaffected.
- `course_check` refuses, in a course that declares a content contract (self-study or instructor-led), a line that names the course (the word course/corso, the folder slug or the full title) and mentions a dotted version other than the declared `Course version`, so feedback that quotes the version reaches the right one. A tool's version on a line that does not name the course, and a bare number such as `versione 2`, are not checked.

### Changed
- The package's npm page (its README) gains a "What's new in <version>" section right after the introduction, written for the people who install the package and linking the full CHANGELOG. It appears from the first version that carries one; each version's notes are the `### What's new` at the top of its CHANGELOG section (F-070).

## [0.1.0-beta.14] - 2026-10-27

### Added
- Shared knowledge layer (F-084, kb CHANGELOG): `inventory <path>` and orient's upper bound of never-examined project files reach this lens; `validate`/`check` refuse a malformed `audit/INVENTORY_exclusions.md` row and the new `DECLARED`/`DIVERGES` claim rules; the docs site renders them. `sdlc_core.skip_dir` is extracted from `iter_files`, behaviour unchanged.
- `constraints --unit <id>` and `constraints --file <path>` (shared core): the constraints an ANALYSIS states in extractable form, each with its line, ending with the sections they could not extract.
- `benefit` and the docs site recognize a REVIEW_LOG row with tier `post-merge` (written by the code lens: the owner's report of a wrong behaviour in a merged change): `benefit` keeps it out of every review figure, the docs site shows it as "defect reported after merge". `review.md`: a reviewer derives callers and behaviours before comparing with the constraint view.
- `guides.md`: a code guide may carry a `## Preservation constraints` section copied from a closed unit; it survives regeneration. Nothing else changes in this lens: `validate` adds no note.

### Fixed
- Shared claim checks (`check`): a `RULING` row on a note that names a foreign origin (`imported_from:`) is refused — relabelling an imported row is not ratifying it; the message for a row superseded by an `IMPORTED` one names the ratification act (F-083).
- Guide-verdict check (`verdict --hook`, shared core): a level quoted inside a sentence (`Level: L1` in prose) no longer counts as a declaration: only a line that opens with the level word does, the rule the constraint recall already uses (level 1 alone, `L1` or `E1`; levels 2 and 3 with `router` on the same line). The check now judges the project, and its docs-root name, that holds the edited file, not the one around the session's working directory; after a `cd` out of the project it let every edit through. A router verdict follows the same rule: only a line that opens with `router` or declares the level with it counts, never `router: no match` quoted in a sentence; `Level: Spike · router: …` and markdown openers (`##`, `1.`, `•`) count. A quote that itself opens a line (blockquote, code fence) still counts. The protected-path gate (`gate --hook`, `gate --file`) also judges the edited file's project, falls back to the session's project when no docs root sits above the file, and stays silent instead of exiting with an error when two docs roots sit side by side. Its `--protected` prefixes are relative to the nearest docs root above the edited file: with nested docs roots (a monorepo package with its own `ai_docs/`, or a docs folder inside a protected path) rewrite them relative to that root, or the path is no longer protected.

## [0.1.0-beta.13] - 2026-10-23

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
- Shared claim checks (`check`): the `not-yet-honored-by` marker now works in Hybrid projects (devPNT present). It may name `SHADOW_<doc_key>`; `check` reads the newest `solutions/SHADOW_<doc_key>_vX.Y.md` (versions compared number by number), which must exist and cite the claim id or a predecessor's. A missing shadow is an error that says to export it, and names a file of that key whose name lacks the `_vX.Y` suffix. `check` behaves the same with or without `--hybrid`; export drops both target forms (`vision/rulings.md` r36). New shared helper `sdlc_core.newest_shadow`. `memory.md`: a marked claim is cited naming its target.
- `verdict --hook` (PreToolUse): refuses an edit when the session declared no guide-router verdict, or never read a guide its verdict names; silent in projects without guides and whenever it cannot tell. Not wired by this package (`ENFORCEMENT.md` §3).
- `orient` adds a note when one client runs it from two settings entries, which means each session gets the orientation twice. Claude Code and Codex are counted separately, an identical command counts once, and an entry whose validator is gone is not counted.
- `orient` adds a line naming the sibling lenses installed beside the skill or in the user's Claude skills directory, and says to choose the lens with `routing.md`. The family list is read from `routing.md` §0, as the installer does.
- `routing.md` §2 gains worked verdicts for four mixed requests: an interface spec written for another team, the requirements another team must build, a guide whose source spec changed, and code that diverges from a supplied spec.
- The shared validator adds an advisory for a code-lens (`domain: code`) L3 analysis, started on or after 2026-10-24, that lacks a filled `## Guide check` section. Analyses of this lens are not checked.

## [0.1.0-beta.12] - 2026-10-19

Includes everything listed under [0.1.0-beta.11], which was tagged but never published to npm.

### Added
- `mark <paths> --note "<what was done>"` writes a dated entry `**YYYY-MM-DD — <what was done>.**` at the top of `audit/project_notes.md`. A release or work outside an open unit used to leave no dated event, because the date had to be copied there by hand. Without `--note`, and with no open unit, `mark` says so.
- `validate`: an advisory for a dated entry in `project_notes.md` whose bold does not pair; the chronology then showed the label running into the body.
- Docs site chronology: a Diary entry's label carries its unit id ("F-074 — closed"), so it reads on its own.
- `stale` no longer counts files inside the docs root (`ai_docs/`, `mkt_docs/`) as drift of any area, and `mark` refuses to record it: `validate` already checks the docs root, and every document edit used to leave `check` NOT CLEAN until a redundant re-mark.

## [0.1.0-beta.11] - 2026-10-19

### Added
- Docs site: `docs_site.py --zip <file>` also writes the site as one .zip to share; unzipped, `index.html` opens on any system. A zip made by hand with Windows PowerShell 5.1 `Compress-Archive` stores `data\core.js`, and on Linux or macOS the page then finds no data; `--zip` always writes `/` names. It refuses a target inside the docs root or the site folder. The `SKILL.md` line names it.

## [0.1.0-beta.10] - 2026-10-19

Includes everything listed under [0.1.0-beta.9], which was tagged but never published to npm.

### Added
- Docs site: each card in Open work and each feature in Features links its merge review and its end-to-end test script, when they exist. They were reachable only inside a feature's chain page; who merges looks in Open work while the work is open, who tests looks in Features after it closed.

### Changed
- Docs site: Features are listed newest first by their declared start date; those without a start date come last.

## [0.1.0-beta.9] - 2026-10-18

### Changed
- F-071: a review weighs effort against what the owner asked for. In a design review, each outcome the owner named (the opening request, any entry widening scope, an approved north star) is a row of the conformance statement, saying where the design serves it and what share of the design goes to it; an outcome no section serves, or one served by a minor share while a secondary concern takes the bulk, is a finding. `review.md` §Reviewing.
- F-071: a review runs where something is left to judge. At level 2 the closure review is due only on a security-sensitive area the lens's Rule Zero names, or at the owner's request; otherwise it does not run and logs no row. After a design or closure PASS, a delta made only of version and release metadata, regenerated indexes and audit-mark records, tool-verified copies of a shared file, and CHANGELOG lines adding no claim is not reviewed: its own check runs and a `NOT DUE` row records it. README or overview prose, an E2E script, a rulings row, doctrine, behaviour, tests and any correction of a review finding are still reviewed. `review.md` §When a review is due.
- `sdlc_check.py benefit` counts `NOT DUE` rows apart, in no review or findings figure.

## [0.1.0-beta.8] - 2026-10-18

### Fixed
- F-072 (field run): the `SKILL.md` line that announces the docs site now reads `scripts/docs_site.py --root <project> --open` and says to use it to show the project state. Asked for the state, an agent had opened the site in its own client pane, where it renders blank, and improvised a local server; `--open` opens it in the user's browser, where it works offline.

## [0.1.0-beta.7] - 2026-10-18

### Added
- F-074: every Vision is born from an owner interview. Before any Vision text is written (project, feature, the course Vision, and the devPNT M-VISION), the agent asks the owner six questions in order, re-asking an answer that has the wrong form: the problem as one concrete case, the benefit as a result for someone, the actors including who takes the initiative, a success signal with its starting value, the boundaries, and the known constraints with where each comes from. Then the owner approves a one- or two-sentence north star in their own words; without it no Vision is written, not even a draft. The blind check still tests that the rules hold; the approved north star shows they are the owner's. `vision.md` §The owner interview.

### Changed
- `elicitation.md`: the skip path never covers a Vision; the interview is a planned occasion like the round.
- Bootstrap no longer writes a Vision reconstructed by the agent: the installer seeds `ai_docs/vision/project_vision.md` as a stub awaiting the interview (an existing file is never overwritten).
- A Non-Goal now bounds scope. It rejects a proposal that pursues what it names; it is not a ban on behaviour that already exists and creates no obligation. A behaviour that must never happen is an Invariant or a constraint with its source.
- The course Vision template gains North Star and Problem, learners with the initiative, signals with starting values, Non-Goals as scope, and the source of every constraint.

## [0.1.0-beta.6] - 2026-10-18

### Added
- F-072: `scripts/docs_site.py --root <project>` writes a static, read-only website of what the agent reads in the project: what it is (reading guide, Vision, rules, documents), its open work with each next step verbatim, its courses, and — with a knowledge base — a map of topics, the facts with the exact passage each comes from, what an inferred fact rests on, and the source documents. It opens from disk with the network off, writes outside the docs root, changes nothing in it, and selects, ranks or recommends nothing. Each analysis opens with the chain the agent works through — Vision, use cases, flows and interfaces, risks, solution study, design and tests, merge brief and E2E script, Diary — the Vision's North Star is shown above the home page, and the guides have a page of their own: the guide router, the operative guides with when to read each, and the code-comprehension guides. The chronology lists the dated events the documents declare (Diary entries, spike outcomes, request-record entries, review-log rows, decision records, dated project notes, notes and sources received), most recent first, read with the same F-073 readers `validate` uses. Shared by the four packages (generator, page and battery are byte-identical spine files).

## [0.1.0-beta.5] - 2026-10-17

### Changed
- F-073: one written form for a dated entry, `**YYYY-MM-DD — label.**`, is taught for Diary entries, spike outcomes and project notes that record an event, and shared readers (`entry_openers`, `request_entries`, `adr_date`, `frontmatter_date`) let a chronology list those events the same way the validator reads them. Three new advisories, which never fail a build, not even `--strict`: undated text in the Diary of an L3 analysis started on or after 2026-10-18; a HANDOFF `next:` longer than 240 characters on an L3 file updated on or after that date (`next:` now holds only the next step, and the state of the work goes to the Diary); and, in `check` only, an open L3 unit whose id another branch or tag uses for a different analysis (one `git grep` over local refs, silent without git). The doctrine now says to choose a new unit's id after fetching, and that a session sharing a checkout with another session works in its own git worktree.
- The package publishes on npm `latest`, like the other three: `npm i @antoneeo/course-creator` installs the newest version with no separate promotion. The version keeps its `-beta.N` suffix and the README its experimental statement; the `beta` dist-tag no longer advances.

## [0.1.0-beta.4] - 2026-10-17

### Changed
- F-068 (shared doctrine with kb-agentic): the supersession cascade runs at the unit's closure, once for every supersession since the last one, instead of at each supersession.
- F1: closing the last open workstream now empties the generated registry `audit/handoff.md` instead of leaving its stale row behind: with zero `HANDOFF_*.md` sources `index` rewrites it empty (keeping `project_notes.md`), and `validate` reports a generated registry that still has rows but no sources as an error.
- F-069: `graph`, `check`, `stale` and the session-start count are faster on a mature knowledge base, with byte-identical output. Citations of superseded claim ids are found with one pass per living document instead of one scan per (document, id) pair, and one check run reads and resolves each cited extraction once instead of once per claim row. On a synthetic ledger of 2183 rows and 1000 living documents, `graph` drops from 14 s to 4 s. No new flag.

## [0.1.0-beta.3] - 2026-10-13

### Changed
- F-067: every L3 unit now keeps a verbatim, append-only request record `audit/requests/REQUEST_course_<slug>.md`, started before the Vision Gate: the owner's opening words and every later statement that settles something (answers, approvals, costs, rulings). Artifacts cite its entries instead of paraphrasing; the shared `review.md` asks for the record and makes an owner statement with no resolving entry a finding. Secrets, personal data and confidential third-party or employer information are redacted.

## [0.1.0-beta.2] - 2026-10-08

### Changed
- F-065: every agent review request opens with a fixed REVIEW MANDATE block copied verbatim, which carries `review.md` itself to the reviewer in Standalone and Hybrid alike; §Requesting now lists every input its clauses check (Functional Spec, Interface Contract, Component Map, audit plan, probe harness, closure test evidence). devPNT performs no review: in Hybrid an agent review with verdict PASS precedes every proposal to devPNT, where the human reviews; after the round cap only the user's explicit decision sends an artifact on, with open findings attached.

### Fixed
- Shared memory catalog hashes normalize CRLF/LF, avoiding checkout-dependent index mismatches.
- The validator prints its final check verdict after memory, topic and corpus checks, so their errors count in the summary.

## [0.1.0-beta.1] - 2026-10-02

- First public beta on the beta channel. Diagnostic simulation does not establish human learning; interfaces and method may change.

- A course that teaches work with a tool or agent now trains and checks the person's acts (request, judging the tool's output, reserved decisions), not the operations the tool performs. `learning_design.md` records who performs each act, reads the split from the course Vision and adds a `Learner's act` acceptance row; simulation criteria give no credit for producing the tool's outputs.

### Initial beta contents (previously prepared as 0.1.0, never published)

- Add the course lens with learner profiles, concept prerequisites, sourced explanations, independent diagnostic simulation and real feedback workflow.
- Add course structural validation and the fourth shared spine copy.
- Share `ai_docs/` indexes with the code, knowledge and marketing lenses.
- Validate concept knowledge and prerequisite teaching separately for each declared learner profile; reject undefined profiles.
- Ship a Standalone source-conflict escalation procedure and document the complete four-file CI validator bundle.
