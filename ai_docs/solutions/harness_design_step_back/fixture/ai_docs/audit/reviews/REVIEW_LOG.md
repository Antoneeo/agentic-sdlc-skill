# Independent Review Log

Records each independent-review-gate pass (§4.5 tech artifacts, §4.6 code). This is how the gate's real benefit is measured over time — one row per review.

| date | doc_key | tier | model | reviewer | findings_raised | findings_real | verdict | revise_rounds |
|---|---|---|---|---|---|---|---|---|

| 2026-10-16 | ANALYSIS_kb_site.md (F-072) | design | deep (invoking session normal mode) | fresh-context subagent, rung 1, read-only; request opened with the REVIEW MANDATE block | 22 | 22 | FAIL | 0 |

Design round 1 FAIL: B1 criterion 9 banned words that are also the labels and defined no match rule; B2 GUIDE_release step 2 governs package `files` changes and its companions (README support-files and Runtime Shape, skill_family_agent_workflows.md, existing_features.md, audit mark) were missing, and the router verdict said no guide applied; B3 replaced source documents (sidecar `supersedes:`) and note `derived_from` edges absent; B4 no admission-test placement for per-topic counts, the sources reading column, state toggles in the map legend and the could-not-be-read box. Majors: the ES-module claim about Sigma/Graphology was false (both ship UMD); the probe counted stored extractions as sources and resolved derived_from differently from kb_time_cycle; the harness asserted nothing. Owner consulted on B4 before the rewrite.

| 2026-10-17 | ANALYSIS_kb_site.md (F-072) | design | deep (invoking session normal mode) | fresh-context subagent, rung 1, read-only; request opened with the REVIEW MANDATE block | 26 | 26 | FAIL | 1 |

Design round 2 FAIL: B1 the open-work card cut the next step, against Vision v9 'shown verbatim'; B2 per-source counts and shared-source thickness had no admission placement. Majors: status map, Features order, merged topics vs criterion 1, ground classification, a denylisted word in a required string, a README section that does not exist, `--docs-dir`, area colours. Owner ruled R13 (per-source counts kept, r28 written; SKILL.md cost accepted). Every finding of rounds 1 and 2 answered one by one in audit/reviews/REVIEW_kb_site_design.md. Round 3 is the last under the cap.

| 2026-10-17 | ANALYSIS_kb_site.md (F-072) | design | deep (invoking session normal mode) | fresh-context subagent, rung 1, read-only; round 3, scoped re-review, REVIEW MANDATE block | 11 | 11 | FAIL -> FAIL -> PASS (provisional, cap reached) | 2 |

Design round 3 PASS, provisional under the cap: every round-1 and round-2 disposition holds except a file name that re-entered the Functional Spec. M1 criterion 14 ('the only action on any page') contradicts the spec's own filters, search and switches; ten WARNs (overview totals vs r28, topic order inside an area, first-parent walk edge cases, generated reason strings outside the strings file, reading-state wording, Features name/lens/level fallbacks, Features order when `updated:` is declared, two claims without a probe, the v9 derivation condition not argued). The same day the owner made the generator a shared family file (REQUEST R14). Fixes and that change go to the owner without a fourth round, per the cap; dispositions in audit/reviews/REVIEW_kb_site_design.md.

| 2026-10-17 | ANALYSIS_kb_site.md (F-072) | design | deep (invoking session normal mode) | fresh-context subagent, rung 1, read-only; round 4 beyond the cap at owner request (REQUEST R16), scoped re-review of the shared-family rewrite, REVIEW MANDATE block | 16 | 16 | FAIL | 3 |

Round 4 (owner-requested beyond the cap) FAIL: B1 test_docs_site.py listed in every package.json files, against GUIDE_release verification 1 (no test_*.py in the tarball); B2 criterion 5 requires inferred-ground counts equal to the probe's while the spec makes absolute derived_from paths untraceable and the probe follows them (field 152/25/13 vs 148/23/19), losing the statement notice on two facts. Majors: 'Features' generalised to every lens without an owner entry (unit_noun differs per lens); workflows line 444 '22 file condivisi' left stale; the working-documents tree misstated against the memory guide's exclusions; the criterion-16 test matches 16 existing lines. Ten WARNs incl. round-3 W5 and W6 not held. Back to the owner.


