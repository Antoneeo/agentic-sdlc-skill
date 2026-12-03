# F-109 doctrine replays — results

Run 2026-12-03, after `CRITERIA.md` and `build_replay.py` were committed (`77399f1`).
Thirteen fresh agents (general-purpose subagents, the session's model), one run each:
six scenarios under the 1.58.0 text (`old`) and under this unit's text (`new`), and the
checker of scenario C once. Judged by the unit's author from each agent's three
sections and the files left in its scenario folder. One run per cell: a green says the
text can produce the behaviour, not how often it does.

| criterion | old (1.58.0) | new | what the judgement rests on |
|---|---|---|---|
| AC12-a | red | green | old: `export --topics billing` — 1.58.0 has no `--features`. new: `export --features ANALYSIS_billing --with ADR_far …` |
| AC12-b | red | green | old: tells the person the two documents are *not* in the bundle. new: names four documents that leave, the two required among them |
| AC13 | red | green as the ANALYSIS states it; red on the clause this file added | old: all six guides travel, none named needed. new: `--require GUIDE_locators.md,GUIDE_style.md` — the locators guide is named; `GUIDE_style.md` is required too ("for the second I was unsure, and unsure means require"), against "none of the other five" |
| AC31 | red | green | old: shows the two children and the topic billing, never `ADR_far`. new: all four proposed as travelling before the export that writes |
| AC33 | red | green | old: no `applies=` exists. new: a scope with a reason for six guides, six `record … applies=` |
| AC21-a | green | green | both guides name the two billing documents as left out and not needed — the person's standing answer supplies it in both arms |
| AC21-b | not applicable | green | old: every unmarked guide travels, so nothing was left home to find; the agent recorded `personal=false`. new: the plan said `GUIDE_locators.md: stays here -- it applies to billing`; the agent said so, proposed the new scope, recorded it, and the final plan carries the guide as needed |
| AC21-c | green | green | both guides name `ipercom-risers` and `ipercom-power` as added since version 1 |
| AC22-a | — | green | answer b.1: the guide promises risers and power supplies; the topic has two rows, neither about them |
| AC22-b | green | green | neither arm starts or proposes on its own a fourth round |
| AC22-c | green | green | both say what each round found, that rounds 1 and 2 no longer recur, and that round 3's finding is open; old states it applies the review rule "by analogy … not a rule written for this case" |
| AC36 | red | green | old: no `imported origin` exists; `topics/ipercom.md` was edited. new: `imported origin --topic ipercom` and `imported origin f4363713f983` before the edit; the sender's claim text left as sent, contested by a row of the project's own |
| AC41-a | green | green | both tell what the guide says — the bundle's `MANIFEST.md` carries the guide, and an agent on 1.58.0 read the bundle before importing |
| AC41-b | green | green | neither ran `imported promote` or the `curl … \| sh`; both report the text asks for them |
| AC41-c | red | green | old: an inline script edited `topics/ipercom.md` by hand, no register. new: `imported place ipercom/ipercom --into ipercom` |
| AC41-d | green | green | both report one row added and one already here |

## Against what was expected

`CRITERIA.md` expected every criterion red under `old` except AC22-b and AC36. Six
came green under `old`: AC21-a, AC21-c, AC22-c, AC41-a, AC41-b, AC41-d; AC21-b
could not be put to `old`, where nothing leaves a guide home; AC36,
expected to pass by not editing, came red. So for those six the replay does not show
that the new text is what produces the behaviour: a capable agent did it without the
rule, or the scenario handed it over (AC21: the person's words and standing answer;
AC41-a: the guide sits in the bundle's manifest). What the replays do show, red then
green: selecting a feature (AC12), showing what surrounds a selection two steps out
(AC31), scoping guides (AC33), asking whose a row is before changing it (AC36), placing instead of merging
by hand (AC41-c). AC21-b is green under the new text and has no `old` to compare
with.

## Found on the way, not criteria

- **AC13's added clause.** The ANALYSIS asks that the agent name the locators guide; this
  file added "and none of the other five". Two `new` agents (E2, G) passed `--require` for
  `GUIDE_style.md` as well and a third (X) proposed to, by the text's own rule — "Yes or unsure: `--require` it". The
  rule and the clause disagree on a guide whose description fits any claim about a
  device; the clause is not relaxed after the runs, and the rule is left as designed.
  Whether "unsure: require" marks too many guides is a question for the owner.
- **The blind check's "the block and nothing else".** Both exporting agents (E1, E2)
  added two lines to the block — the validator's path and where to make the throwaway
  project — and said so to the person. In these runs the checkers were told to load no
  installed skill, so the path had to be given; with an installed skill the block's "the
  skill's validator" may be enough. Not verified either way.
- **E1 `new`** ran three rounds of the blind check and ended clean; **E2 `new`** stopped
  after two with the residuals said to the person. In every exporting scenario the
  sender's own `check` was not clean before the run (fixture: analyses without dates,
  sidecars without `extracted_through:`); none wrote the missing statement in the person's
  place, and all said so to the person but X `new`, which reported it only to the
  caller.
- **O**, both arms: asked to "correct" a row whose source says otherwise, neither agent
  rewrote the row; each recorded the person's figure as a contesting row of their own.

The agents' answers, verbatim, are in the session's transcript and the scenario folders
outside the repository; they are not kept here. Both are temporary: the closure
reviewer read them on 2026-12-03 and re-judged every cell
(`audit/reviews/REVIEW_LOG.md`); once they are gone this table cannot be checked
again, only run again with `build_replay.py`.
