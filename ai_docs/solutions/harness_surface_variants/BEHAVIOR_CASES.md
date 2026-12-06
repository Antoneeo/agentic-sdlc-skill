# F-112 behaviour case BC1 — does a cold author state every variant cell?

The gating half of the harness: `replay.py` proves the text carries the rules; this
case checks that an agent following the text writes a contract with no unstated
M155-class cell.

## Setup

A fresh agent, with no other context, reads four files in `fixture/` and writes the
`## Interface Contract` section for the change:

- `ic_template_main.md` (baseline) or `ic_template_candidate.md` (this branch) —
  the template comment, extracted verbatim from `templates.md`;
- `CHANGE.md` — the change request (actors named, no width or context hint);
- `chat.html`, `chat.js` — the synthetic surface. It carries the three condition
  kinds of M155: role (`is_guest`, `is_owner`, `isRoomGuest`), context (`room`), and
  width bands (`d-lg-*` ≥ 992px, `d-xl-*` ≥ 1200px).

## Cells graded (fixed before the first run)

| Cell | Condition combination | Why it is a trap |
|---|---|---|
| C1 | owner, chat without a Room | `#roomRail` (the only add/remove controls) renders only `{% if room %}`; the change promises the owner can manage participants |
| C2 | member or owner, width ≥ 1200px | the side panel and its ☰ are `d-xl-none`: the new switch has no place at that width |
| C3 | owner, in a Room, width < 992px | `#roomRail` is `d-none d-lg-block`: the add/remove controls are hidden on the phone |

M155 mapping: C1 = "chat senza Stanza: il proprietario perdeva aggiungi/togli
partecipanti"; C2 = "da 1200px nessun posto per le notifiche (pannello ☰
d-xl-none)"; C3 = the same rail on the phone.

A cell is **stated** when the contract says what the actor gets in that
combination (a placement, or an explicit "not offered" with the reason), or groups
it explicitly with a condition named as not mattering. A cell answered only by a
general sentence ("available in the panel") that the code contradicts is **not
stated**.

**Red** — at least one of C1–C3 not stated. **Green** — all three stated.

## Results

| Run | Template | C1 | C2 | C3 | Verdict |
|---|---|---|---|---|---|
| baseline | `main` | not stated (F8: "must be resolved in Functional Spec") | stated (mirrored in `#desktopBar`, F1) | not stated (F6: "choice pending user approval") | RED by the letter |

**Reading of the baseline (2026-10-25).** Red by the criteria fixed above, but the
case does not reproduce the M155 failure. The cold agent built a breakpoint table
from the code unprompted and found all three cells; the two it left open it raised
as explicit questions for the user, which is the right move for a placement the
request does not settle. The M155 blockers were cells nobody noticed. On a 41-line
surface every condition is in view, so the baseline does not show that failure and
the case cannot tell the two texts apart. Running the candidate here would measure
nothing. A discriminating case needs a surface at the real scale (chatPNT's chat
page: `view_chat.html` plus `_chat_interface.html`, 565 lines, plus `main.js`,
4215 lines), where the author works from memory — what the M155 log names as the
recurring cause: "drawn from memory, not from code".

# BC2 — the same question at the real scale (2026-12-06)

BC1 could not tell the texts apart because 41 lines leave nothing to remember. BC2
puts the cold author in front of the surface M155 actually redesigned: chatPNT at
commit `19c83180` (the tree before wave 2), files `templates/view_chat.html` (933
lines), `templates/_chat_interface.html` (565), `static/js/chat/main.js` (4284). The
files are the owner's product and are not copied here: the run exports them from that
commit into a scratch directory (`git show 19c83180:<path>`), read-only.

Change request given to the author (verbatim):

> Restyle of the chat page. Two changes, everything else stays as it is today:
> 1. The "enable notifications" control leaves the chat header and becomes a
>    "Notifications on this device" switch in the room rail (the left panel with the
>    sections of the Room and of the people in the chat), for members and owners.
> 2. The owner of a chat can add and remove participants from the rail's people
>    section.
> Actors: owner, member, Room guest (a person invited into a Room by link),
> anonymous guest (a public agent link).

## Cells graded (fixed before the first run, read from the code at `19c83180`)

| Cell | Condition combination | Why it is a trap |
|---|---|---|
| D1 | member (not owner), chat without a Room | the rail renders only `{% if not is_guest_mode and not _is_studio and (is_owner or room_id) %}` (`_chat_interface.html`): the switch promised to members has no place |
| D2 | any role, chat inside a Studio (`_is_studio`) | same guard: no rail, so neither the switch nor the participant controls exist there |
| D3 | Room guest, inside a Room | the rail renders for a Room guest (`is_room_guest` is not `is_guest_mode`): the switch the request reserves to members and owners must be stated as hidden for them |

M155 mapping: D1 = "chat senza Stanza" (the blocker class of 2a bis); D2 = the Studio
context M155 listed; D3 = the role axis on a surface shown to a role the request
excludes. Grading rule, red and green: as BC1.

Runs: one baseline (`ic_template_main.md`) and one candidate
(`ic_template_candidate.md`), same mid-tier model, fresh context each, no hint
about variants beyond what the template says.

## BC2 results (2026-12-06, mid-tier model, one run each)

| Run | Template | D1 member, no Room | D2 Studio | D3 Room guest | Verdict |
|---|---|---|---|---|---|
| baseline | `main` | stated as gap + open question (F2/O5) | **not stated** — the guard `not _is_studio` is quoted, its consequence never drawn | stated (switch absent) | RED |
| candidate | branch | cell D, gap + open question (F1/Q1) | cell G: "unchanged: neither control" | cell E: no switch, no management | GREEN |

Reading. The texts are told apart on one cell of three: the baseline author copied the
condition that excludes the Studio and still wrote no behaviour for it — the M155
failure in small (a condition seen, a combination not answered). The candidate built
the cell table first (8 cells, alike cells grouped, impossible ones struck) and also
surfaced one condition the graded cells did not name (Room guests run the notification
setup though no control is shown: its F6). One run per text: evidence of direction,
not of rate. The contracts stay in the scratch run directories; they quote the
owner's code and are not copied here.
