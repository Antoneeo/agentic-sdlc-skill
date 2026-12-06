## Interface Contract
<!-- [conditional] Fires when the change creates or modifies a surface through
     which an actor **acts on or perceives** the system — GUI view, CLI
     command/flags, API endpoint, user-edited config, notification or
     user-facing message. The verb pair is the test; the list is illustrative.
     IN: an error dialog's wording and states (the actor perceives it and
     decides on it). OUT: an internal log format, a private module API
     (operated by code, not by an actor). Not fired → one line stating why.
     This comment is the OWNING definition of the trigger; SKILL.md and
     review.md cite it, never restate it.
     Content, per use case whose surface the change touches (a question, not a form):
     1. Actors + surfaces — who acts (human OR software, contracted the same way)
        through which surface, AND the interaction idioms already in use for this
        job (how the product already does selection, confirmation, errors,
        navigation).
        The variant set — every condition the code uses to decide what an actor sees
        or can do of the elements this change adds, alters or moves, or of anything
        containing them (role, context, breakpoint class, flag), read from the code,
        not memory. Each combination is a cell: state what the actor gets; group alike
        cells naming the condition that does not matter; strike impossible ones naming
        what excludes them. None → one line.
     2. The information & processing flow — THE HEART. Walk it: the actor acts
        here → the flow it triggers, NAMING the components it traverses as
        responsibility-holders ("the auth component validates and responds") →
        what returns. Responsibility level only — never the mechanism inside a
        component. This walk is the proof of walkability: it surfaces realization
        problems before a line of code exists.
     3. Required affordances — what the actor needs in order to act.
     4. Required feedback — UNIVERSAL: what must come back, including error and
        intermediate states, and the return status a software actor receives
        (feedback is not human-only). Left implicit, the interface breaks.
        Every kind of datum shown — here or in a mockup in the contract — is EXISTS or
        NEW by the ## Use Cases gate's buckets; a mockup's sample values are
        illustrative, its kinds of data are not.
     5. Architectural constraints touched — the existing components/flows the
        surface must coexist with, named as constraints (read, not redesigned).
     6. Surfaced feasibility flags / risks — problems the walk revealed; these
        feed the threat model (## Security) and the Impact.
     Reuse the as-is idioms by default; a NEW idiom where an existing one covers
     the job is a declared decision with its reason — never an unmarked invention.
     Authority split: behavior semantics (rules, cases, outcomes) are
     ## Functional Spec's — this contract binds the observable interaction AND
     the responsibility-level flow that deliver them; it NAMES the components in
     the flow, never their mechanism or file-level design (that is the Impact's
     vocabulary). After
     the owner's design approval (`review.md`), changing a contracted surface, flow or feedback is a scope
     change the USER approves: the solution may propose it, never enact it
     silently. Every contracted flow is covered by ## Test Strategy. -->
