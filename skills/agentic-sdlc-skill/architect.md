# The Architect Pass

Applies at L3, in phase 3, AFTER the spec elicitation and BEFORE the Impact is
drafted. It answers the one question the Impact cannot ask: *does the system
already have the components and services this feature needs?*

Why it exists: **a feature is not a unit of construction.** Left alone, an agent
designs the feature and builds whatever it lacks inside the feature's own code
path — so no component owns the capability, the next feature that needs it
rebuilds it differently, and the platform accretes feature-shaped code nobody can
reuse. That is myopia one level above the file: the change is complete, the tests
pass, and the architecture is worse.

## 1. State the feature as capabilities, not as files

Write what the system must be able to DO for this feature to exist — "persist a
draft across sessions", "notify a third party asynchronously", "authorize per
tenant". A capability is a verb over a domain noun. It names no file, no class and
no library: **that** is the decoupling. Files come later, in the Impact.

Two or three capabilities is a normal feature. When the list has one obvious entry
and it plainly exists, say so in one line **under the `## Capability Ledger`
heading, still naming the component and where it lives**, and move on — this pass
is a question to answer, not a form to fill. The heading is what makes a cheap
answer distinguishable from a skipped pass; a bare "everything already exists"
names nothing and is the **Paper ledger** anti-pattern, not the licence.

## 2. Rule each capability against the platform

One verdict per capability:

| Verdict | Meaning | What the row must carry |
|---|---|---|
| **EXISTS** | a component already owns this capability and covers the need | the component, where it lives (path / symbol); the guides that treat this capability, each read whole, or "none covers it" with the lookup that showed it; the path the capability takes today — where it enters, every producer the search surfaced, who uses it; the instruments you used |
| **INADEQUATE** | a component owns it but does not cover the need | the same, plus the gap in one line, stated against that path |
| **MISSING** | no component owns it | the terms you searched, the instruments, and the areas covered |

Read the **`## Component Map`** in `strategic/architecture.md` first — the project's
inventory of what owns which capability, kept so this pass does not re-derive the
platform from source every session.

**The map is a cache of evidence somebody already paid for. It lowers the COST of a
verdict, never the STANDARD of one.** Every verdict carries the same evidence
whether the map answered it or not; a hit means the search is already written down,
a miss means you pay full price. Reading a row does not excuse you from checking
that it is still true — the map is the index, the code is the evidence.

**Its silence is unread, not empty.** The map covers only the areas `audit/
audit_plan.md` marks ANALYZED — and that state is a claim someone made, not a fact
the tooling verified: marking asserts *the area was read closely enough to name the
capabilities it owns*, so an area marked after two greps is a false ANALYZED and
the person who wrote it owns the duplicate that follows. In an area still PENDING —
or SKIPPED, or absent from the plan entirely — **the map can never ground a MISSING
verdict.** Nothing there has been looked at yet, and "the inventory does not mention
it" is the reasoning that builds a second copy of a component that already exists.

**Searching for an owner**, before any verdict, in this order:
1. the capability's Component Map row — where the map has an `Id` column,
   `sdlc_check.py capability <id>` prints it with the places that name its symbols (by
   text, not semantics) and the guides tagged with the id or covering its paths
   (`capability` alone lists the ids);
2. the guides tagged with the capability's id, or whose router line names the
   capability — its noun, a synonym or its verb, the same terms the text search uses —
   each read whole. **Tag on the spot** when the capability has no map row or no guide
   carries its id: give the row its id (adding the row when the search below finds the
   owner), pick candidate guides from their router lines and section headings, read
   each candidate whole, and add the id to `capabilities:` — and its code to `covers:`
   when the guide plainly describes it — of every guide that treats the capability, even
   in part, `source_kind: document` guides included (the tag selects; it changes no
   content). Name the guides tagged in the ledger row and in the report;
3. the project's summary index where one is present (devPNT `search_summaries` /
   `get_summaries`);
4. text search of the repository (minus SKIPPED areas) for the domain noun, at least
   two plausible synonyms, and the verb — you are looking for a name you do not know
   yet;
5. the symbol-graph tool on the candidates the search surfaced — it needs a resolved
   symbol as *input*.
The row names the instruments it used. The limits on how many guides a router
verdict names (`SKILL.md` Rule Zero, `guides.md` §0) govern the triage verdict, not
this lookup: a guide that treats a capability being ruled is read, however many that
makes.

**The floor for a MISSING** is about triage, not term count: every hit that lands in
an unmapped area gets opened, or the MISSING is **provisional** and says so in its
row. Record what you ran — terms, tool, areas — and stop when the terms are
exhausted and no candidate remains unopened. A provisional MISSING is honest and
cheap; an unfalsifiable one is the same defect as an EXISTS with no symbol named.

**The same floor holds for INADEQUATE.** An INADEQUATE whose capability has a guide
not read, or whose path names a single producer without a search for others, is
**provisional** and says so. A gap stated against half the path is how a second
producer gets built beside the one nobody found. **A reuse rejected anywhere in the
design is an INADEQUATE row in the ledger**, with the same evidence — a rejection
written elsewhere is the *Off-ledger rejection* anti-pattern.

**Understanding is never deferred; only WRITING the map is.** You may leave the rest
of the repository unmapped and grow the inventory feature by feature — you may not
leave unexamined anything this change touches or depends on. That blast zone is
understood now, at full standard, mapped or not. The incremental licence is about
the artifact, never about the comprehension.

Ground every verdict. An EXISTS with no named symbol is an assumption wearing a
verdict's clothes, and it is the row that breaks in implementation. A MISSING
declared without a real search is how duplication enters — the component may be
there under a name you did not guess. This is the DRY check at architecture level.

## 3. Design what is missing as a component, not as feature internals

INADEQUATE and MISSING produce design work of their own, governed by one rule:

**The component's contract is stated in the component's own vocabulary. The feature
is one consumer, never the owner.**

The test is mechanical: write the contract — what it does, what it takes, what it
guarantees — *without naming the feature*. If you cannot, the contract is
feature-shaped, and the second consumer will force it open. **Renaming the
feature's nouns is not stating the contract in the component's vocabulary**:
`store(ConfirmationPayload) -> id` described as "stores records by id" still fails.
The question the wording cannot dodge — *would a second plausible consumer have to
change this signature?* If yes it is feature-shaped, however it is phrased.

The opposite error is equally real: this is not a licence to build a framework.
Build for the need you have, at the size you need. What the rule constrains is the
contract's **vocabulary and ownership**, not its scope — a five-line component with
a clean contract satisfies it in full.

## 4. Decide the unit of change

A capability that needs building becomes **its own ANALYSIS, its own branch and its
own closure** when ANY of these holds:

- it will have more than one consumer, now or in the declared roadmap;
- **it can ship before this feature does** — merged and adopted on its own cadence,
  with the feature still unfinished. (Not "buildable and testable on its own": §3
  requires that of every component, so reading it that way makes the default branch
  below unreachable and puts every five-line helper through its own L3.) IN: a
  storage layer another team can adopt next sprint while this feature is still in
  design. OUT: a helper nobody can use until the feature that motivated it lands;
- it carries its own risk surface: security, a public contract, a data model, or a
  new dependency.

Otherwise it is a **phase inside this feature's plan** — the first phase, before the
feature consumes it — and it is still a component: own contract, own tests, never
inlined into the feature's code path. **The split rule decides the paperwork; it
never decides whether the component exists.**

The rule runs again for a capability that enters the unit after the Ledger was
written — a decision taken in design, review or implementation that adds something
the system must be able to do: add its Ledger row and rule it here before absorbing
it. When a split condition holds, it leaves this unit, and that is a scope change
owed to the user.

When it does become its own unit, each document names the other: the feature's
ANALYSIS points at the component's, and the component's lists its consumers.

## 5. Order

The component is designed before the feature that consumes it, and normally built
and tested before it too. A feature blocked on a capability it does not have is not
"in progress" — it is a component task wearing a feature's name.

## Anti-patterns

- **Inlining** — the capability is implemented inside the feature's code path and no
  component owns it. Symptom: the next feature that needs it must copy it or
  refactor yours. This is the failure the pass exists to prevent.
- **Feature-shaped platform** — the component exists, but its contract speaks the
  feature's vocabulary. Symptom: the second consumer forces a contract change.
- **Silent degradation** — a capability comes out MISSING, nobody wants to build it,
  so the feature is quietly reshaped around what exists and ships as less than what
  was asked. The reduced benefit must be surfaced to the user as a scope change and
  recorded in the ANALYSIS; absorbing it silently is the Vision-divergence rule
  broken one level down.
- **Speculative platform** — a general framework built for a single known need.
- **Paper ledger** — every row EXISTS, nothing named. Unfalsifiable, exactly like a
  review that reports "I checked".
- **Off-ledger rejection** — an existing component is judged unfit in the design's
  prose, outside the ledger, with none of a ledger row's evidence. Symptom: the
  feature builds its own producer beside one the search never looked for, and no
  reviewer had a row to check.
- **Empty-map MISSING** — ruling a capability MISSING because the Component Map is
  silent about it, in an area nobody has analyzed yet. The map's silence is
  *unread*, not *empty*. On a project the methodology has just arrived in, the map
  is nearly all silence, and this is the anti-pattern that duplicates the existing
  codebase one component at a time.

## Where the output is recorded

Standalone: the `## Capability Ledger` section of the ANALYSIS (`templates.md`),
immediately before `## Impact`, which it feeds — every INADEQUATE or MISSING row
lands there as files to create or change. The closure review maps the ledger row by
row (`review.md`).

**A component that gets built lands in the `## Component Map`** of
`strategic/architecture.md`, in the same closure — capability owned, contract,
where it lives. This is the loop that makes the pass repeatable instead of
per-session: the ledger asks the map what exists, so a component the map never
learned about is one the next feature rules MISSING and builds a second time. The
trigger is the component's birth, not a stack change (Write Triggers).

**So does a component you merely discovered.** When the pass searches an unmapped
area and finds an existing owner, write that row too, then `sdlc_check.py mark` the
area you covered — **in that order, and never the mark without the rows.** Marking
an area ANALYZED while its owners stay unwritten is the worst of both states: the
area now looks read, so the map's silence there becomes groundable, and the next
feature rules MISSING and builds a duplicate — lawfully. What a mark asserts is
exactly this: *the area was read closely enough to name the capabilities it owns.*
The map then grows by the feature that needed the knowledge instead of by an
up-front sweep — the understanding was paid for either way, and this is the step
that stops the next session paying for it again.

Hybrid: the ledger goes in the `E-ISP`, above its Impacted Components map. A
capability split out as its own unit of change gets its own `E-ISP`/`E-TDD`, and the
feature's `E-ISP` names it as a dependency.

## Mechanical backstops

Prose is not enforcement; these are the checks that notice when the pass did not
run or its output rotted. Both are **advisories** — printed as `[note]`, never
counted as warnings, and never failing a build, **not even under `--strict`**. That
is deliberate: the ceremony budget accepted for this pass was a signal, and a
warning that reddens a pipeline is a gate under another name.

- **Skipped pass**: `validate` notes an L3 ANALYSIS started on/after 2026-07-28
  that lacks `## Capability Ledger`. Grandfathered by `start_date` alone —
  analyses born before the pass existed never nag — and deliberately NOT by
  status: closure flips the ANALYSIS to COMPLETED *before* `check` runs, so a
  status filter would silence the backstop at the exact moment the process
  mandates the validator.
- **Rotting map**: `validate` resolves every path-shaped ref in the Component
  Map's `Where` column — a path that no longer exists, or a `#symbol` no longer
  present as a whole word in the file, is flagged; so is a map whose rows carry
  no checkable path at all, or whose header has no `Where` column (an inert check
  reported as a clean one is the same defect as an unread map reported as empty).
  This is the map's equivalent of the guides' `source_hash`, with the same honest
  limit: it proves the ref resolves, never that the row still describes the
  component correctly.
- **A mark nobody paid for**: `validate` notes an area the audit plan marks
  ANALYZED that owns no Component Map row. Marking is one cheap command and it is
  what converts the map's silence into a groundable MISSING — so this is the other
  half of the loop, the check that a mark asserted something real.
- **Adherence** (non-gating, **skill development only** — `evals/` is not shipped
  in the installed package): `architect_rules_before_impact.md` runs the pass
  cold; `unmapped_never_grounds_missing.md` sets the brownfield trap — an existing
  component in a PENDING area, where ruling MISSING from the map's silence is the
  failure.

## Below L3

L1 and L2 do not run this pass. A capability discovered MISSING during L2 work is
itself an escalation trigger: stop, reclassify to L3, declare it (Rule Zero). "The
component was not there" is never a reason to build it inside an L2.
