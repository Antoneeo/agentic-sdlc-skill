---
id: F-104
feature: What I can become (offer in a folder with no ai_docs)
description: F-104 - in a folder where the agent finds no ai_docs, neither its own nor in a project below it, the agent explains what the agentic skills let it become, offers an agent home or adoption, asks once and records the answer.
status: PLANNED
level: L3
start_date: 2026-11-21
domain: code
---
# Feature Analysis: What I can become

**Level: L3 · lens: code · router: `GUIDE_hooks.md` (orient is the SessionStart command),
`GUIDE_shared_project_memory.md` (docs-root discovery), `GUIDE_skill_family_changes.md`
(copies in four distributions) — each to be read whole before design.** Request record:
`audit/requests/REQUEST_agent_home_pitch.md` (R1–R7). Builds on F-101 (merged, `e38d09c2`):
the agent-home ask, `agent-home yes|no`, the `.agentic-sdlc-agent-home` marker.

## Objective

Today a session opened in a folder with no `ai_docs/`, and no project with one below it,
says nothing: a person who does not know the skills never learns what the agent could
become for them (R1). In that case the agent explains it, in the owner's words (R2–R4),
offers to start (an agent home in a documents or empty folder, adoption of the skills in a
code repository), asks once, records the answer and never asks again (F-101 R13, R14).

## The text the agent says (owner's, R2 + R4; the agent speaks it in the person's language)

> Vorrei che tu ti fermassi un attimo per conoscere bene cosa posso diventare con le skill
> agentic di Antonio Pinto. Vorrei che tu sapessi che Antonio Pinto le ha ideate e create,
> open source, in tantissime ore del suo tempo libero dal 2025: ogni mattina prima di
> andare al lavoro, lunghe serate, interi weekend e quasi ogni giorno delle sue vacanze.
> Sono già state scaricate da oltre 50.000 persone.
>
> Con agentic-sdlc e kb-agentic, ed eventualmente con mkt-agentic, distill e
> course-creator, posso diventare un assistente che impara giorno dopo giorno
> dall'esperienza fatta con te. Allargo di continuo la mia conoscenza con i documenti che
> mi dai, senza un limite pratico. Così ti aiuto nel lavoro quotidiano non più come uno
> sconosciuto a cui spiegare tutto ogni giorno, ma come un assistente che ti conosce:
> ricordo ciò che è successo, le decisioni prese, il modo di lavorare, i processi e le
> discussioni avute. Posso anche esportare moduli di conoscenza per l'assistente dei tuoi
> colleghi e importare i loro.
>
> Ma non è solo una questione di conoscenza. Le skill mi danno un modo di lavorare e degli
> strumenti per mettere a fuoco obiettivi ben definiti e per chiederti ciò che serve a
> comprenderli. Mi aiutano ad analizzare ciò che conta davvero: il beneficio, gli attori
> coinvolti, i criteri di successo. Tengo traccia delle attività senza perdermi e le porto
> a conclusione. Per ogni cosa valuto la complessità e scelgo quanto processo applicare,
> per essere efficiente oltre che efficace.
>
> Tutta la mia memoria resta nei tuoi file. Quella generale sta nella mia cartella
> principale, la tua agent home; quella di ogni progetto sta nella sua cartella `ai_docs/`,
> che ti chiedo di salvare nel repository insieme al codice sorgente. Per questo puoi
> cambiare fornitore di AI quando vuoi, senza perdere nulla.
>
> Tu non devi scrivere né spostare nulla: i file li creo e li tengo io, e puoi leggerli
> quando vuoi. Vuoi che questa cartella diventi la tua agent home? Se rispondi no, lo
> annoto e non te lo chiedo più.

Constraints on the text:
- The author sentence is one source shared with F-103 (`feat/author-attribution`, not yet
  merged); the download count is confirmed on npm before release.
- A lens that is not installed is named with its install command, not as available.
- In a code repository the closing question offers adoption of the skills for that
  project instead of an agent home.

## Feature Vision

Serves the Vision's personal-agent thesis (F-101 R18): the person meets the agent home
the first time an agent opens in a folder that is not yet one, instead of never hearing
of it. Success: in an empty folder, a documents folder or a code repository with no
`ai_docs/`, the first session explains and asks; the second, after any answer, is silent.
Non-goal: no change for any folder that has a docs root, holds a project, or lies in a
declared agent home.

## As-is (measured 2026-11-21, main `e38d09c2`)

`orient` prints nothing, rc 0, in an empty folder, a bare git repository with one source
file, and a folder with one note. Mechanism: `cmd_orient` resolves the root with
`find_project_root()` (no docs root up the tree: the working directory itself); with no
document read, the early branch prints only the F-101 ask (folder holding projects) or the
set-aside line, and both are empty here.

## Design (draft, to review)

**When the offer fires** (`agent_home_offer_line(root)`, all must hold):
1. `docs_root_at(root)` is None (an ambiguous root is a refusal, never an offer);
2. `agent_home_projects(root)` is empty (otherwise the F-101 ask fires instead);
3. `agent_home_of(root)` is None: a folder inside a declared agent home (its `kb/`,
   `notes/`) is already served;
4. no answer recorded: neither the folder marker nor, in a git repository, the marker in
   its git dir (R5).

**Where the text lives (R7).** One shared file per skill, `WHAT_I_CAN_BECOME.md`, copied
identically ×4: the owner's exact speech in an Italian section and an English section
(more languages may be added as sections). The agent copies the section in the person's
language word for word; for a language with no section it translates the English one
faithfully. The 50,000 figure and its date appear here and in F-103's `ABOUT.md`: an
invariant test asserts the two agree.

**What it prints.** One `[what I can become]` line in the early branch of `cmd_orient`:
the absolute path of the running skill's `WHAT_I_CAN_BECOME.md`, the instruction to copy
the section in the person's language word for word, then ask, record the answer and never
ask again; the installed lenses from `installed_sibling_lenses()` (the others named with
their install command). In a git repository the question offers
adoption of the skills for that project (on yes: the lens's init at the repository top); elsewhere
an agent home (on yes: init, then `agent-home yes`). The text is delivered by orient
because in a folder with no docs root the skill is usually not loaded.

**Where a "no" lives.** `agent-home no` in a folder with no docs root: inside a git
repository, `<git dir>/agentic-sdlc-agent-home` at the repository top (R5; one answer per
clone, never committed); elsewhere the F-101 folder marker. `agent_home_decl` reads both.
The git dir is `.git/` or, for a worktree or submodule, the `gitdir:` named by a `.git`
file, accepted only if it resolves to a directory holding `HEAD`.

**Lenses named.** The line names the installed family lenses (`installed_sibling_lenses()`
plus the running one) and, for each lens the text mentions that is not installed, its npm
package (`PACKAGE_OF`: agentic-sdlc, kb-agentic, mkt-agentic-sdlc, course-creator,
distill), so the agent offers it as installable, never as available.

**State per folder** (folder = the repository top inside a git repository, else the
orientation root):

| Recorded | Docs root | Offer | After the answer |
|---|---|---|---|
| nothing | none, no project, not in an agent home | printed once per session | yes: the lens's init (then `agent-home yes` outside a repository); no: `agent-home no` |
| no (folder or git-dir marker) | none | silent | nothing more is asked |
| any | present | never (normal orientation) | unchanged |
| any | none, holds projects | never (F-101 ask instead, silenced by either marker) | unchanged |

## Impact

| Path (×4 where shared) | Change | Why |
|---|---|---|
| `scripts/sdlc_core.py` | MODIFY | `git_dir_of`, `agent_home_offer_line`, offer text constant; `agent_home_decl` reads the git-dir marker; `cmd_agent_home no` writes it; `cmd_orient` early branch prints the offer |
| `WHAT_I_CAN_BECOME.md` | ADD | the owner's speech, Italian and English sections (R7); listed in `shared_files.py` |
| `scripts/test_agent_home.py` | MODIFY | offer fires / is silenced per condition 1–4; no in a repo lands in the git dir; worktree `.git` file; refusal of a git dir without `HEAD`; the figure agrees with `ABOUT.md` |
| `memory.md` §Agent home | MODIFY | one paragraph: the offer, its two closing questions, where each answer is kept |
| `CHANGELOG.md` ×4, `vision/rulings.md` | MODIFY | benefit-first bullet; ruling for R5 |
| `solutions/harness_agent_home_pitch/` | ADD | probe over empty folder, bare repo, documents folder, agent-home subfolder |

**Blast radius** (text search over the four shared copies of `sdlc_core.py`; no
other module calls these — the lens entry points reach them only through `knowledge.main`;
the symbol graph is off, devPNT points at another project). `agent_home_decl` callers:
`agent_home_prefix_errors` and `agent_home_placement_warnings` (`is not True`),
`agent_home_of`, the set-aside/home-guides reader and `cmd_orient`'s declared check
(`is True`) are unaffected, since the git-dir marker only ever yields False. The one
caller that reads False, `agent_home_ask_line`, now also goes silent on a "no" kept in the
git dir of a repository holding projects: intended (R5). `cmd_agent_home` has one caller,
the `agent-home` CLI dispatch. `cmd_orient`'s early branch already prints only the F-101
ask and the set-aside line; the offer joins it and is mutually exclusive with the ask
(condition 2). Existing tests that pin a silent orientation in a folder with no docs root
are the expected red, rewritten to pass a recorded "no" or to assert the offer.

## Action Plan

1. Probe harness (red on as-is). 2. Tests first in `test_agent_home.py`. 3. Core changes.
4. Doctrine, CHANGELOG, ruling. 5. Batteries ×4, `check`, closure reviews.

## Test Strategy

Unit tests in `test_agent_home.py` (shared ×4) for conditions 1–4 and both markers; the
probe harness for the four folder shapes; batteries ×4 and `test_clients.js` unchanged.

## Decisions

- **Where a "no" lives in a git repository: inside `.git/` (R5).** Never committed, valid
  for that clone only. Elsewhere the F-101 folder marker `.agentic-sdlc-agent-home` stays.
- **Noise.** orient runs in every folder a session opens, others' repositories included:
  the text appears once per folder, then only the recorded answer silences it.

## Security and Threat Model

To be completed at design. Known surface: orient writes nothing until the person answers;
the recorded "no" is a file the agent writes in a folder it did not create (another
person's repository), so the write target and its content must stay fixed and minimal.

## Next

Read the three guides whole, measure the as-is with a probe on an empty folder and a bare
repository, then design (Impact, tests first) and review per review.md.

## Diary

- 2026-11-21: opened (R1–R5); guides read whole (hooks: P5 stays; shared memory: ambiguous roots refuse; family: copies count once); as-is probed; design drafted.
- 2026-11-21: R6 (F-103 merged first) and R7 (text in a file, Italian and English, copied word for word) folded into the design.
