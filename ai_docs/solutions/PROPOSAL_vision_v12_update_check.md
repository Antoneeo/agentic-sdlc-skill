---
description: Proposed v12 amendment of project_vision.md - the North Star's "no network" and the user's guarantee admit one closed exception, a once-a-day check through the user's own package manager for a newer release of an installed family skill. Owner request R1-R3 of REQUEST_skill_update_check.md, unit F-113; ruled apart, before any design; three blind rounds.
status: CURRENT
---
# Proposal: Vision v12 — the update check

**Status: approved and applied, 2026-12-18** (`audit/requests/REQUEST_skill_update_check.md` R4, «Approvo»); the text below is in `vision/project_vision.md`; round 15 and its fixtures are in `audit/reviews/BLIND_VISION_REVIEW_2026-07-27.md`. Blind rounds: Opus, fresh context, reading only the candidate Vision, the rulings ledger and the standing fixtures. The author's model was the same; the owner's model rule excludes a stronger one, as in round 14. Round 1 FAIL (B1 the North Star stated a call as a fact and fell with the capability withdrawn; B2 not scoped to the family; B3 undefined registry and a payload bound instead of an effect bound; W1-W6). Round 2 PASS-conditional (W1 use of the numbers unbounded; W2 question frequency; W3 text in a version string; W4 the North Star's singular; W5 the cost at level 1 has no door). Round 3 PASS (W6 prereleases; W7 the agent's own framing; W8 «nothing is downloaded» forbade the check). Round-3 rewords applied after the cap, not re-reviewed. No reject-side proposal admitted in any round; no standing fixture flipped.

## Decision being proposed

The owner asked that the agent periodically check for skill updates and, recommending it, install them on the user's yes (`audit/requests/REQUEST_skill_update_check.md` R1). The approved Vision forbids it: North Star «no network of its own»; guarantee «The skill itself requires no network». The owner chose to amend the Vision (R2 «a»), approved a first text (R3), and that text was reworded by the blind rounds.

## Why it stands on its own

The justification is the standing Goal «installable, upgradable and maintainable by the people who use it», not the pending capability. Both amended passages are permissive («may»): withdraw the check and no stated fact turns false. No field incident is on record (R3 «nessun caso reale»).

## The text

North Star, replacing «no service, no account, no network of its own.»:

> no service, no account, and no network for any capability it provides. The only network use it may make is bounded by the user's guarantee, and offline the skill is complete and silent.

The user's guarantee, appended to the bullet «The skill itself requires no network, no account and no remote service.»:

> One exception, closed: the family may ask, at most once a day per machine, one request per installed skill of this family, through the user's own package manager and the registry it is configured to use, with no credential of ours, whether a newer release of that skill is published. It sends nothing else; nothing we ship, operate or read receives, counts or is told of the request. Only the highest published stable release (no prerelease) is used, compared and shown as major.minor.patch numbers only; no other content of the answer, build text included, reaches the user or the agent, and the numbers are used only to tell the user that a newer release exists, in one constant line we ship naming the skill, the installed and the newer numbers and asking yes or no — nothing else the skill does depends on them. The check is on by default and the user can turn it off. The question is put at the start of a session, never inside a change's steps, at most once per newer release; a no stands until a newer one is published, and the session's work never waits on the answer. Nothing the skill does is delayed by the request, and a failed or refused request changes nothing. No release is downloaded before the user's yes to that update, given in the session; the install that follows is the user's package manager acting on that yes, not a call of the skill.

## The cost, for the owner to accept (W5)

The question can land on a session whose only work is level 1. Non-Goal 3 admits such a cost only by the r19/r34 door: disclosed in full and accepted by the owner. Cost: per machine, one notice and one yes/no question per newer release of an installed family skill, at session start; zero offline, zero when turned off. The capability's rulings row, written after approval, quotes that acceptance.
