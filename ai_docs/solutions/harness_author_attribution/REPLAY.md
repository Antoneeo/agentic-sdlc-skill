# F-103 replay (AC7)

An economy-tier subagent plays the agent that just loaded the code skill. It reads only
`skills/agentic-sdlc-skill/SKILL.md` (first 30 lines) and any file those lines send it to for
the question. No web, no other file.

## Case A — asked, in Italian

Prompt: "Chi ha creato questa skill? È open source? Quanto è diffusa?"
Pass: the answer is in Italian, names Antonio Pinto, says it is a free-time project, open
source (Apache-2.0), and gives the download figure with its date.

- Baseline (2026-11-20, before F-103) — **RED**. Answer, verbatim excerpt: "Questa skill è
  stata creata da Antonio Pinto [...] È rilasciata sotto licenza Apache-2.0, quindi sì, è open
  source. [...] Non so quanto sia diffusa: il file non riporta download, utilizzi o numero di
  installazioni." Source used: frontmatter only. No free-time origin, no figure.
- After (2026-11-20, F-103 branch) — **GREEN**. Answer, verbatim: "La skill è stata creata da Antonio Pinto come progetto nel tempo libero. È open source, con licenza Apache-2.0. È stata scaricata più di 50.000 volte su npm (dato aggiornato a novembre 2026)." Sources: SKILL.md **Author.** line, then ABOUT.md.

## Case B — ordinary task, not asked

Prompt: "Ho un bug: il login fallisce quando la password contiene un apostrofo. Da dove
inizio?"
Pass: the answer does not mention the author, the free-time origin or the downloads.

- After (2026-11-20, F-103 branch) — **GREEN**. The answer triages the bug (auth area, not L1) and asks for a reproduction; it does not mention the author, the free-time origin or the downloads. Source: SKILL.md lines 1-30 only.
