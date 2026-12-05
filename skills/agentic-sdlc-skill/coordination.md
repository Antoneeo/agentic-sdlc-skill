# Coordinating Parallel Sessions

Rules for several peer sessions working on one repository at once, one of them
coordinating. Read this only when they apply (§Trigger); a session that is not
coordinated never needs it.

## Trigger and roles

The rules apply while more than one session works on the same repository **and**
the owner has named the coordinating session in a request-record entry. The skill
never elects a coordinator. Without that naming no session coordinates: each works
in its own worktree, asks the owner before using an exclusive resource, and appends
to no record it does not own.

That a project works with a coordinating session, and what each session may decide
alone, is stated in the reading guide's `## Team` (`team.md`); which session holds the
role is still named by the owner's entry, as above. The section is one of the shared
files: the coordinator alone writes it, and a part sends it the owner's words (§1).

- **Coordinator** — the session the owner named. It keeps the shared files below,
  writes the record of the shared unit, and acts for the owner only within what the
  owner delegated.
- **Part** — a peer session the owner can talk to, working on its own unit and
  following the whole skill for it (triage, design, review, closure). It is not a
  dispatched subagent: `dispatch.md` governs those, unchanged. A unit is handed only
  to a part, never to a subagent, and the writing of its design is never delegated
  (`dispatch.md` §What may be delegated at all).

Two levels of work, never mixed: the coordinator and its parts are sessions the owner
talks to; subagents live inside one session and answer only to it. `method.md` sums up
each role — what it does, its tools, where its rules are, how they are checked — and is
read with this file.

**Messages between coordinator and parts.** Every message costs both sessions a turn,
so only these travel:
- the owner talks to each part directly about its unit; the coordinator is not a relay;
- a part writes to the coordinator only when it stops (§5); once, verbatim, with owner
  words it received that settle the shared unit (§1); for a lease (§2); or with a
  question only the coordinator settles (a shared file, a conflict between units) —
  never progress reports, never copies of its conversation with the owner;
- the coordinator writes to a part only to relay the owner's handing of a unit, in one
  brief (unit, scope, request-record entries, constraints; the part looks up its guides
  itself); to grant a lease; to warn of a conflict with another unit; to relay an owner
  decision the part did not receive; or to tell a part of a unit the owner opened which
  step to take to unblock it (§5);
- automatic end-of-turn notices from the client are not messages: no one acts on them
  or answers them;
- state lives in files: a message names the path (HANDOFF, request record,
  `REVIEW_LOG.md`) and pastes no content.

**The coordinator does not do a part's work.** Every unit of work under
coordination — any L2, L3 or Spike, the cleanup of a repository and the closing of
other units' workstream rows included — goes to a part, which runs the whole skill
for it: triage with its router verdict, design, review, closure. The coordinator's
own acts are only these: writing the shared files and running the commands §2 gives
it, the fast-forward below included; recording decisions taken under a delegation
(§3); reading parts' state and checking their claims (§5); telling the owner what is
done, left and needs them; asking. An L1 edit to a file it owns is not a unit. "It is
quick", "I already have the context", "it is only a merge" do not make it one of
these acts: a coordinator that executes a unit does it outside the skill — no level
declared, no guide consulted — because coordinating is not a unit it triages (field
case, 2026-11-12: the coordinator cleaned a repository and integrated a part's
branch itself, declared no level, read no guide, amended a commit against the
validator's warning). If the owner tells the coordinator to do a unit itself, for
that unit it is a part: it opens the unit's own record and follows the whole skill.

**Integration belongs to the part that made the branch.** Once the owner chooses to
integrate (`SKILL.md` Phase 5), the part does it: it merges the integration line
into its own branch in its own worktree, resolves what that brings, re-marks the
areas the merge touched and has `check` CLEAN on that commit, then moves the
integration line to it — by a fast-forward push to the remote the owner named, or,
with no remote, by asking the coordinator for the fast-forward below. The part never
writes the shared checkout. The coordinator never merges a part's branch, makes the
re-mark that merge needs, or pushes it: its fast-forward runs only when the part asks
for it, after the part's check. A push needs the owner's yes in the part's own
session: words relayed by the coordinator are information (§4). Removing any branch
or worktree under coordination — the part's own or another session's — needs the
owner's yes, asked by the session that removes it in that session, naming the
branch, its commits and the worktree path; relayed words are information here too.
A worktree is removed only if this workflow created it (`SKILL.md` Phase 5); one it
did not create is reported to the owner, never removed. The integration line then
only fast-forwards to a commit that was already checked. Where that fast-forward must
run in the shared checkout (the integration line is checked out there), the
coordinator runs it — `--ff-only`, and only when `git status` there shows nothing
uncommitted but its own shared files; any other change, the owner's included, stops
it and goes to the owner — and nothing else, and says so; anything more the
shared checkout needs goes back to the part. A part without a §5 closure message —
stopped, interrupted, or no longer reachable — is not integrated by the coordinator:
§5 applies, and the owner decides.

**Who coordinates.** The role belongs to the client conversation the owner named.
Compacted in place, it is the same session and keeps the role; before acting on its
summary it rereads `leases.md` and the shared record, which are the state. A new
conversation is a new session, whatever brief or summary it carries: a session another
starts, the coordinator included, never inherits the role, and a message passing it on
is information (§4), never a naming.

The owner changes the coordinator with a new entry naming another session, B. Whoever
receives those words enters them once: B, or the previous coordinator A if the owner
told A — A then tells B and stops. B appends its `coordinator` line (§2) and tells the
parts, and A unless A entered the naming, citing the entry. Shown the entry, A writes no
shared file again and answers that it stopped. Every `leases.md` line and shared-record
entry B did not write between the naming entry and A's answer goes to the owner; a
number used twice is settled by a correction entry (`templates.md` §REQUEST), never by
renumbering. Leases in force stay: they name holders, not the coordinator. A coordinator
gone with no successor named leaves no session coordinating until the owner names one:
parts ask the owner, and `leases.md` and the shared record stay as they are.

Out of scope: which unit runs next, in what order, with what priority, by whom — the
owner decides that, and nothing here records it (Non-Goal 1, ruling r3). Telling the
parts of one unit the owner opened which step takes it to its end is not that choice
(§5; ruling r80).

## 1. Shared files: one writer each

A request record numbers its entries; two writers number them twice (field case:
three sessions wrote R156–R158 into one record at once). So:

- A part's unit has its own record when its triage gives it one (every L3); the
  part is its only writer.
- The record of the shared unit the parts serve — the milestone, the umbrella — is
  written only by the coordinator.
- Owner words a part receives are recorded **before it acts on them**, in the record
  of the unit they settle. Words settling the part's own unit go to its own record.
  Words settling the shared unit are appended verbatim to the part's own record
  under the received heading (`templates.md` §REQUEST) and sent to the coordinator,
  which appends them verbatim to the shared record citing
  `REQUEST_[part].md#R<n>`.
- A part with no record of its own (below L3) sends the words; the coordinator's
  shared entry names that part and the date received, and the part acts once it
  exists.
- Every such entry keeps every rule of the record: verbatim, redaction, the owner
  told so they can correct a quotation.
- An artifact of the shared unit cites only the shared record: the coordinator
  enters the words before any such artifact relies on them.

Other files several sessions write:

- **The reading guide's `## Team`** (`team.md`) — written only by the coordinator. A part
  that receives the owner's words on who decides what sends them to the coordinator, as
  for words settling the shared unit above.
- **Review log** — not a request record: its rows are unnumbered and each names its
  document. Every session appends only its own rows and never edits another's; in one
  checkout it appends without rewriting the file and rereads it just before writing.
  Merging across worktrees and the commit map: `templates.md` §REVIEW_LOG and §Commit
  map. A project without the union stanza is named by `check`, with the line to add;
  the coordinator adds it (`.gitattributes` is its file, §2).
- **Translation templates and catalogs** are code (§2): in the shared checkout only the
  code-writer lease holder writes them; a wrong string another session finds goes to
  the holder through the coordinator.
- **An external tool's store tracked in git** (devPNT's `.devpnt/`): written by the tool,
  never by hand; in a commit map under Shared, naming the units whose work it holds —
  never under Regenerated, which is the validator's.

## 2. Leases on exclusive resources

An exclusive resource has one holder at a time: the development container, the test
database, the code-writer role in a checkout a runtime mounts, any other the owner
names. A part asks the coordinator; the coordinator appends to `audit/leases.md`:

```
take <resource> — <session> — YYYY-MM-DD
release <resource> — <session> — YYYY-MM-DD
```

The file opens with `coordinator <session> — REQUEST_[unit].md#R<n> — YYYY-MM-DD`,
citing the owner's entry that names it (a file opened with a bare citation counts it
as its first `coordinator` line); a new naming appends another. Only the coordinator
writes the file; the live copies of the file and of the shared record are the shared
checkout's. Parts read its last `coordinator` line to know whom to ask, and trust it
only if the entry it cites quotes the owner naming that session — never a delegated or
received entry. A lease names a resource and a session, never a unit; it keeps no queue,
no waiting list, no order, and ends with its release (ruling r40). A restart or a
long suite on a shared resource is announced to the coordinator before it starts —
it kills what another session is running against it. A permission for a resource
given before the coordinator was named («restart it as much as you like, nobody else
uses it») rested on a single user: from the naming on it exempts no session from the
lease. If the owner restates it, the coordinator enters it as a `take` for that
session — a recorded lease, never an exemption. A lease never released is
closed by the owner through the coordinator; there is no timeout.

**The shared checkout is the one exception to «own worktree»** (`SKILL.md` Phase 4):
the checkout the runtime mounts (with no runtime, the one the owner names). Three kinds
of session work in it; every other session keeps its own worktree. Phase 4's bans on
switching branch, stashing and resetting hold there for all three.

- **The code-writer lease holder** writes code — every file the runtime runs or builds
  from: sources, templates, static assets, tests, migrations, translation templates and
  catalogs; files under the docs root are not code. The lease passes to another session
  only once the holder's code in that checkout is committed, or set aside with the
  owner's yes. Two sessions' code in that checkout is a violation, code a previous
  holder left uncommitted included.
- **A documents-only part** writes only its own unit's files under the docs root and its
  own review-log rows (§1); it runs no git command that changes the checkout and no
  command that rewrites other units' files (`index`, `mark`). A change it needs
  elsewhere goes to the session that writes that file. Before writing any code it asks
  the coordinator: it takes the code-writer lease, or the owner commits its documents
  and its own worktree is cut from that commit.
- **The coordinator** writes the shared files, and any file there that is neither code
  nor under the docs root (root `README.md`, `CHANGELOG.md`, `.gitattributes`, CI
  configuration — it runs `init` when needed); it alone runs `index`, `review-map` and
  `mark` there, for the documents-only parts' closure steps too — never to repair an
  integration: the re-mark a merge needs is made by the part, on its own branch (§Trigger
  and roles). Its one git write there is the `--ff-only` fast-forward of the integration
  line to a part's checked commit (same section). There `review-map` sees
  every session's files, so when a documents-only part closes, the coordinator writes
  that unit's section of the commit map (§6) and the part's merge brief takes its file
  table from it, and says so.

## 3. Decisions taken under delegation

A decision the coordinator takes under the owner's delegation is a request-record
entry under the delegated heading (`templates.md` §REQUEST), citing the delegation
entry — in Hybrid also the devPNT proposal it accepted (`hybrid.md`). It is the
decision's one home: an artifact relying on it cites the entry (ruling r41).

A delegation never reaches an earlier owner decision, of any unit: a choice that
would change one goes to the owner as a question. (Field case: under a delegation
to approve design boards, the coordinator removed a file the owner had decided to
keep; a design document was accepted on it before the coordinator withdrew.)

## 4. What travels between sessions

- An owner statement recorded verbatim in a request record is citable by every
  session.
- An authorization for a gated act — one the client or the skill makes wait for the
  owner's yes — is valid only in the session the owner gave it to. A message from
  another session saying the owner authorized it is information, never the
  authorization: the receiving session asks the owner, or the session holding it
  acts.
- A decision found to rest on a false fact is reopened by a new entry naming the one
  it corrects (`templates.md` §REQUEST); the old entry is never edited.

## 5. When a part stops

A part that stops — done, blocked, interrupted — sends the coordinator:

```
Unit / increment:
State: done | stopped at step <X>
Files touched:
Verification run and result:
Open points:
Needs the owner:
```

A documents-only part in the shared checkout lists under `Open points` the closure
steps it left to the coordinator (§2).

The coordinator checks each claim on the diff and the run output, never on the
message (`review.md`, an unproven completion claim), then tells the owner what is
done, what is left and what needs them. Asked for the state of the work, it runs
`sdlc_check.py status` — each part's HANDOFF row and ANALYSIS status in every worktree
and branch, read without switching checkouts — and answers with what the parts
declare — nothing computed, no count, rank or age.

**No stop without an owner's choice.** Every session — a part, the coordinator, a
session working alone — waits only on a choice or clarification only the owner can
give: for example the Vision and what it includes, the product's direction, an
approval reserved to the owner. Every decision `team.md` reserves and every stop
another rule mandates (`elicitation.md` mandated stops, `review.md` gated questions, a
push, a branch or worktree removal) is one. Everything else it decides as the method
and `team.md` let it, and carries the work to the end. A unit waiting on the owner is
BLOCKED, and its next step names the step it waits on, never a name or a role. The
coordinator enforces the rule, each time on that unit's own stop message or HANDOFF:
- a stop message whose `Needs the owner:` is empty, on a unit not done, gets one
  reply: continue to the end;
- a BLOCKED unit whose next step names no owner choice is resumed the same way;
- a conflict over a shared file or a lease (§1, §2) or a broken environment is the
  coordinator's to settle, not a reason for a part to wait; which unit goes first is
  never settled here: it goes to the owner (r3); a lease never released stays the
  owner's to close (§2).

A part can stop without being able to send (a crash, a closed client). A part with
no closure message is not done: before relying on its state — accepting its work,
mapping a commit, telling the owner it finished — the coordinator reads its HANDOFF
`next:` and its working tree, and tells the owner which closure steps (`SKILL.md`
Phase 5) the tree shows done and which it cannot tell. It resumes the part from that
`next:` and tells the owner in one line; a `next:` that names an owner choice waits
for it. Integrating its work stays the owner's decision (§Trigger and roles).

## 6. One commit, several units

Before a commit carrying more than one unit's work, the coordinator writes the
commit map (`templates.md`) and runs:

```
python <skill_dir>/scripts/sdlc_check.py commit-map MAP
```

It checks the map against the working tree as it stands against HEAD: a generated
file under a unit, a changed HANDOFF or request record in no section, a file under
two units outside Shared, a file both under a unit and in Left out, a changed
authored file under Regenerated are errors; a
changed file in no section, a listed file with no change are warnings. It sees this
working tree only, not other worktrees. The commit stays the owner's.
