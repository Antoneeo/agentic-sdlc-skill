#!/bin/sh
# F-109 probe: what a module exported from a software project carries, and what
# the receiver is told about its guides. Every line is an assertion; the exit
# code is the number of failed ones.
# Usage: sh probe.sh <validator: .../scripts/sdlc_check.py> <empty scratch dir> [today|after]
#   today (default): the behaviour of 1.58.0 the analysis states -- green on 1.58.0.
#   after: the behaviour F-109 designs -- red on 1.58.0, green once implemented.
V="$1"; S="$2"; MODE="${3:-today}"; FAILS=0
ok()  { echo "  ok   $1"; }
bad() { echo "  FAIL $1"; FAILS=$((FAILS + 1)); }
has()  { if printf '%s' "$2" | grep -q -e "$3"; then ok "$1"; else bad "$1"; fi; }
hasnt(){ if printf '%s' "$2" | grep -q -e "$3"; then bad "$1"; else ok "$1"; fi; }
isfile()  { if [ -f "$2" ]; then ok "$1"; else bad "$1"; fi; }
nofile()  { if [ -e "$2" ]; then bad "$1"; else ok "$1"; fi; }
run() { (cd "$1" && shift && python -I "$V" "$@" 2>&1); }

mk_src() {  # $1 = dir; $2 = "topics" adds a KB topic; $3 = "cite" makes a claim cite the analysis
  D="$1/ai_docs"
  mkdir -p "$D/solutions" "$D/architecture" "$D/reference/.sources" "$D/corpus/given" "$D/topics"
  echo "# src" > "$D/README.md"
  printf -- "---\nid: F-001\nfeature: Billing engine\nstatus: COMPLETED\nlevel: L3\nstart_date: 2026-11-01\nend_date: 2026-11-10\ndomain: code\n---\n# Feature Analysis: Billing engine\n\n## Objective\nInvoices are rounded per line. See architecture/ADR_2026-11-01_rounding.md.\n" > "$D/solutions/ANALYSIS_billing.md"
  printf "# ADR: rounding\n\nRound per line, never per invoice.\n" > "$D/architecture/ADR_2026-11-01_rounding.md"
  printf "def round_line(x): ...\n" > "$D/reference/.sources/billing-engine.md"
  printf -- "---\ndescription: Consult before changing the billing engine.\nstatus: CURRENT\nsource_kind: code\nsource: billing.py\ndistilled_from: ai_docs/reference/.sources/billing-engine.md\ntopics: [billing]\n---\n# Guide: billing engine\n\n## Rounding\n[source: billing-engine.md#round_line]\nRounded per line. Why: solutions/ANALYSIS_billing.md and architecture/ADR_2026-11-01_rounding.md.\n" > "$D/reference/GUIDE_billing_engine.md"
  for g in release git; do
    printf "%s rules\n" "$g" > "$D/reference/.sources/$g.md"
    printf -- "---\ndescription: Team %s conventions.\nstatus: CURRENT\nsource_kind: document\nsource: owner\ndistilled_from: ai_docs/reference/.sources/%s.md\ntopics: [%s]\n---\n# Guide: %s\n" "$g" "$g" "$g" "$g" > "$D/reference/GUIDE_$g.md"
  done
  if [ "$2" = "topics" ]; then
    printf "Invoices are rounded per line.\n" > "$D/corpus/given/spec.txt"
    printf -- "---\ndescription: Billing spec.\nprovenance: GIVEN\ndate: 2026-11-01\n---\n" > "$D/corpus/given/spec.txt.meta.md"
    ROW2=""
    [ "$3" = "cite" ] && ROW2="|  | The engine rounds per line |  |  |  | solutions/ANALYSIS_billing.md#L13-13 | GIVEN | OK |"
    printf -- "---\ndescription: Billing.\nstatus: CURRENT\nparents: []\n---\n# Billing\n\n## Claims\n\n| id | claim | valid | qty | about | source | prov | state |\n|---|---|---|---|---|---|---|---|\n|  | Invoices are rounded per line |  |  |  | corpus/given/spec.txt#L1-1 | GIVEN | OK |\n%s\n" "$ROW2" > "$D/topics/billing.md"
    run "$1" claim-id --fill ai_docs/topics/billing.md >/dev/null
  fi
}
mk_dst() { mkdir -p "$1/ai_docs"; echo "# dst" > "$1/ai_docs/README.md"; }
SET_ASIDE="ai_docs/reference/.imported"

echo "== [A] software project with no topic node"
mk_src "$S/srcA"
if [ "$MODE" = today ]; then
  has   "[A1] --topics billing: no such topic"          "$(run "$S/srcA" export --out "$S/bA1" --topics billing)" "no such topic: billing"
  has   "[A2] --topics ANALYSIS_billing: no such topic" "$(run "$S/srcA" export --out "$S/bA2" --topics ANALYSIS_billing)" "no such topic: ANALYSIS_billing"
  OUT=$(run "$S/srcA" export --out "$S/bA3")
  has   "[A3] whole export carries 3 guides"            "$OUT" "guides: 3 (bundle version 2)"
  nofile "[A3] no ANALYSIS in the bundle"               "$S/bA3/solutions/ANALYSIS_billing.md"
  nofile "[A3] no ADR in the bundle"                    "$S/bA3/architecture/ADR_2026-11-01_rounding.md"
  hasnt "[A3] no output line names a feature document"  "$OUT" "ANALYSIS_billing\|ADR_2026"
else
  OUT=$(run "$S/srcA" export --out "$S/bA1" --features billing)
  isfile "[A1] --features billing carries the analysis" "$S/bA1/solutions/ANALYSIS_billing.md"
  isfile "[A1] ...and the ADR it cites"                 "$S/bA1/architecture/ADR_2026-11-01_rounding.md"
  has   "[A1] the output names the analysis as carried" "$OUT" "feature document solutions/ANALYSIS_billing.md: carried"
  has   "[A2] --features nosuch refuses"                "$(run "$S/srcA" export --out "$S/bA2" --features nosuch)" "ERROR"
  nofile "[A2] ...and writes nothing"                   "$S/bA2/MANIFEST.md"
fi

echo "== [B] the same project with a KB topic 'billing'"
mk_src "$S/srcB" topics
OUT=$(run "$S/srcB" export --out "$S/bB1" --topics billing)
MAN=$(cat "$S/bB1/MANIFEST.md" 2>/dev/null)
isfile "[B1] --topics billing carries GUIDE_git.md"     "$S/bB1/reference/GUIDE_git.md"
isfile "[B1] ...and GUIDE_release.md"                   "$S/bB1/reference/GUIDE_release.md"
has   "[B1] manifest lists the guides"                  "$MAN" "^guides: \[GUIDE_billing_engine.md, GUIDE_git.md, GUIDE_release.md\]"
if [ "$MODE" = today ]; then
  hasnt "[B1] manifest ties no guide to the topic"      "$MAN" "guides_required"
  hasnt "[B1] output marks no guide as needed"          "$OUT" "needed"
else
  has   "[B1] manifest marks the billing guide needed"  "$MAN" "^guides_required: \[GUIDE_billing_engine.md\]"
  has   "[B1] output marks it needed"                   "$OUT" "guide GUIDE_billing_engine.md: .*needed"
  has   "[B1] output marks GUIDE_git.md not needed"     "$OUT" "guide GUIDE_git.md: .*not needed"
fi

echo "== [C] the receiver of B1"
mk_dst "$S/dC"
OUT=$(run "$S/dC" import "$S/bB1")
ORI=$(run "$S/dC" orient)
has   "[C] three guides set aside"                      "$OUT" "guides: 3 "
has   "[C] the set-aside billing guide cites an absent analysis" "$(cat "$S/dC/$SET_ASIDE/GUIDE_billing_engine.md")" "solutions/ANALYSIS_billing.md"
nofile "[C] ...which is nowhere in the receiver's tree" "$S/dC/ai_docs/solutions/ANALYSIS_billing.md"
if [ "$MODE" = today ]; then
  has   "[C] import lists the guides flat, alphabetical" "$OUT" "(GUIDE_billing_engine.md, GUIDE_git.md, GUIDE_release.md)"
  has   "[C] orient lists them flat, alphabetical"      "$ORI" "governing nothing: GUIDE_billing_engine.md, GUIDE_git.md, GUIDE_release.md\."
  hasnt "[C] neither says the analysis is missing"      "$OUT$ORI" "ANALYSIS_billing"
else
  has   "[C] import gives the needed guide first, marked" "$OUT" "needed by this module (GUIDE_billing_engine.md)"
  has   "[C] orient says the module needs it"           "$ORI" "GUIDE_billing_engine.md (needed"
fi

echo "== [D] a claim that cites the analysis directly (F-102 population)"
mk_src "$S/srcD" topics cite
OUT=$(run "$S/srcD" export --out "$S/bD" --topics billing)
mk_dst "$S/dD"
IMP=$(run "$S/dD" import "$S/bD")
if [ "$MODE" = today ]; then
  isfile "[D] the cited analysis travels at its own path" "$S/bD/solutions/ANALYSIS_billing.md"
  has   "[D] export notes it"                           "$OUT" "solutions/ANALYSIS_billing.md is cited but is not a topic or corpus file"
  has   "[D] import refuses the whole bundle"           "$IMP" "nothing was written"
else
  has   "[D] import still refuses: a claim source is never a set-aside document" "$IMP" "nothing was written"
  nofile "[D] ...and sets nothing aside"                "$S/dD/$SET_ASIDE/features"
fi

echo "== [E] bundles a 1.58.0 receiver may meet"
cp -R "$S/bB1" "$S/bE1"; mkdir -p "$S/bE1/solutions"; cp "$S/srcB/ai_docs/solutions/ANALYSIS_billing.md" "$S/bE1/solutions/"
mk_dst "$S/dE1"
has   "[E1] a feature document added by hand refuses a version-2 bundle" "$(run "$S/dE1" import "$S/bE1")" "nothing was written"
cp -R "$S/bB1" "$S/bE2"; sed -i 's/^kb_bundle: 2/kb_bundle: 3/' "$S/bE2/MANIFEST.md"
mk_dst "$S/dE2"
if [ "$MODE" = today ]; then
  has "[E2] kb_bundle: 3 gets the newer-version refusal" "$(run "$S/dE2" import "$S/bE2")" "written by a newer version"
fi
cp -R "$S/bB1" "$S/bE3"; sed -i 's/^guides: \[/guides_required: [GUIDE_billing_engine.md]\nguides: [/' "$S/bE3/MANIFEST.md"
mk_dst "$S/dE3"
has   "[E3] an unknown manifest key does not stop a version-2 import" "$(run "$S/dE3" import "$S/bE3")" "\[ok\] imported"

echo "== [F] a foreign IN_PROGRESS analysis below the set-aside place is seen by no index or recall"
mk_dst "$S/dF"; mkdir -p "$S/dF/$SET_ASIDE/features/srcA" "$S/dF/src"
sed 's/^status: COMPLETED/status: IN_PROGRESS/' "$S/srcA/ai_docs/solutions/ANALYSIS_billing.md" > "$S/dF/$SET_ASIDE/features/srcA/ANALYSIS_billing.md"
hasnt "[F] features_history does not list it"           "$(run "$S/dF" index; cat "$S/dF/ai_docs/strategic/features_history.md" 2>/dev/null)" "Billing engine"
hasnt "[F] recall does not find it"                     "$(run "$S/dF" recall billing)" "ANALYSIS_billing"

echo "== [G] the module note"
cp -R "$S/bB1" "$S/bG1"; printf -- "\n---\nmodule: billing-rules\nkb_bundle: 3\nsource_project: other\n---\n# Module note\n\n## What this module is for\nThe billing rules.\n\n## What you need to do\nNothing.\n\n## What is left out on purpose\nNothing.\n\n## What to expect after import\nNo warning.\n" >> "$S/bG1/MANIFEST.md"
mk_dst "$S/dG1"; mk_dst "$S/dG0"; run "$S/dG0" import "$S/bB1" >/dev/null
has   "[G1] a note in the manifest body does not stop a version-2 import" "$(run "$S/dG1" import "$S/bG1")" "\[ok\] imported"
if [ "$MODE" = today ]; then
  if diff -r "$S/dG0/ai_docs" "$S/dG1/ai_docs" >/dev/null; then ok "[G1] ...and the imported tree is the same as without it"; else bad "[G1] ...and the imported tree is the same as without it"; fi
fi
printf -- "---\nmodule: billing-rules\n---\n# Module note\n\n## What this module is for\nThe billing rules.\n\n## What you need to do\nPut GUIDE_billing_engine.md in force.\n\n## What is left out on purpose\nThe release procedure.\n\n## What to expect after import\nNo warning.\n" > "$S/note.md"
if [ "$MODE" = today ]; then
  hasnt "[G2] a note left in the bundle by hand reaches no orientation" "$(run "$S/dG1" orient)" "billing-rules\|Module note"
else
  OUT=$(run "$S/srcB" export --out "$S/bG2" --topics billing --note "$S/note.md")
  has   "[G2] export embeds the note in the manifest"   "$(cat "$S/bG2/MANIFEST.md" 2>/dev/null)" "## What this module is for"
  hasnt "[G2] ...and warns of no missing note"          "$OUT" "no module note"
  has   "[G3] export without a note says so"            "$(run "$S/srcB" export --out "$S/bG3" --topics billing)" "no module note"
  printf "# Module note\n\nJust read it.\n" > "$S/bad.md"
  has   "[G4] a note missing a section refuses the export" "$(run "$S/srcB" export --out "$S/bG4" --topics billing --note "$S/bad.md")" "ERROR"
  mk_dst "$S/dG2"; IMP=$(run "$S/dG2" import "$S/bG2")
  isfile "[G5] import sets the note aside under the module's name" "$S/dG2/$SET_ASIDE/modules/srcB/billing-rules.md"
  hasnt "[G5] ...and prints none of its text"           "$IMP" "Put GUIDE_billing_engine.md in force"
  has   "[G6] orient names the note, not its text"      "$(run "$S/dG2" orient)" "billing-rules"
fi

echo "== [H] a topic exported without its parent: clean at the source, not at the receiver"
mk_src "$S/srcH" topics
printf -- "---\ndescription: Procedures.\nstatus: CURRENT\nparents: []\n---\n# Procedures\n" > "$S/srcH/ai_docs/topics/procedures.md"
sed -i 's/^parents: \[\]/parents: [procedures]/' "$S/srcH/ai_docs/topics/billing.md"
SRCG=$(run "$S/srcH" graph)
run "$S/srcH" export --out "$S/bH" --topics billing --no-guides >/dev/null
mk_dst "$S/dH"; run "$S/dH" import "$S/bH" >/dev/null
DSTG=$(run "$S/dH" graph)
has   "[H] graph is clean in the exporting project"     "$SRCG" "topic graph and claim ledger consistent"
hasnt "[H] ...with no error line"                         "$SRCG" "ERROR"
if [ "$MODE" = today ]; then
  has   "[H] ...and not in the receiving one"           "$DSTG" "Graph: 1 errors"
  has   "[H] the receiver's graph names the missing parent" "$DSTG" "procedures"
else
  has   "[H] the receiver's graph is clean: the parent was detached in the copy" "$DSTG" "topic graph and claim ledger consistent"
  has   "[H] the topic in the exporting project keeps its parent" "$(cat "$S/srcH/ai_docs/topics/billing.md")" "parents: \[procedures\]"
fi

echo "== [I] exporting again into the same folder (what a correction round does)"
mk_src "$S/srcI" topics
run "$S/srcI" export --out "$S/bI" --topics billing >/dev/null
run "$S/srcI" record ai_docs/reference/GUIDE_release.md personal=true >/dev/null
OUT=$(run "$S/srcI" export --out "$S/bI" --topics billing)
if [ "$MODE" = today ]; then
  has   "[I] the second export says the guide is not carried" "$OUT" "guide GUIDE_release.md: not carried"
  isfile "[I] ...but the file of the first export is still in the folder" "$S/bI/reference/GUIDE_release.md"
  mk_dst "$S/dI"
  has   "[I] ...and the receiver gets it set aside"     "$(run "$S/dI" import "$S/bI")" "GUIDE_release.md"
else
  has   "[I] export into a folder that is not empty refuses" "$OUT" "ERROR"
fi

echo "== [J] children, relations, and what a partial export leaves behind"
mk_src "$S/srcJ" topics
JD="$S/srcJ/ai_docs"
printf "Tax is added after rounding.\nDiscounts apply first.\n" > "$JD/corpus/given/more.txt"
printf -- "---\ndescription: More.\nprovenance: GIVEN\ndate: 2026-11-01\n---\n" > "$JD/corpus/given/more.txt.meta.md"
JH="## Claims\n\n| id | claim | valid | qty | about | source | prov | state |\n|---|---|---|---|---|---|---|---|\n"
printf -- "---\ndescription: Taxes.\nstatus: CURRENT\nparents: []\n---\n# Taxes\n\n${JH}|  | Tax is added after rounding |  |  |  | corpus/given/more.txt#L1-1 | GIVEN | OK |\n" > "$JD/topics/taxes.md"
printf -- "---\ndescription: Discounts in billing.\nstatus: CURRENT\nparents: [billing]\n---\n# Discounts\n\n${JH}|  | Discounts apply first |  |  |  | corpus/given/more.txt#L2-2 | GIVEN | OK |\n" > "$JD/topics/discounts.md"
sed -i 's/|  | Invoices are rounded per line |  |  |  |/|  | Invoices are rounded per line |  |  | depends-on -> taxes |/' "$JD/topics/billing.md"
for tp in billing taxes discounts; do run "$S/srcJ" claim-id --fill ai_docs/topics/$tp.md >/dev/null; done
has   "[J] the exporting project's graph is clean"      "$(run "$S/srcJ" graph)" "topic graph and claim ledger consistent"
OUT=$(run "$S/srcJ" export --out "$S/bJ" --topics billing)
nofile "[J] a child of the chosen topic does not travel unless named" "$S/bJ/topics/discounts.md"
nofile "[J] nor does the topic a claim relates to"      "$S/bJ/topics/taxes.md"
mk_dst "$S/dJ"; run "$S/dJ" import "$S/bJ" >/dev/null
has   "[J] the receiver's graph is clean with the relation pointing at no topic" "$(run "$S/dJ" graph)" "topic graph and claim ledger consistent"
if [ "$MODE" = today ]; then
  hasnt "[J] the export names neither"                  "$OUT" "discounts\|taxes"
  has   "[J] no way to see the selection without writing it" "$(run "$S/srcJ" export --plan --topics billing)" "unrecognized arguments\|required"
  has   "[J] a guide's scope cannot be recorded"        "$(run "$S/srcJ" record ai_docs/reference/GUIDE_git.md applies=here)" "nothing written"
else
  has   "[J] the export names the child left behind"    "$OUT" "topic discounts: below billing, stays here"
  has   "[J] ...and the relation whose topic stays"     "$OUT" "depends-on -> taxes"
  BEFORE=$(find "$S" -type f | wc -l)
  PLAN=$(run "$S/srcJ" export --plan --topics billing)
  has   "[J] the plan lists the child"                  "$PLAN" "discounts"
  if [ "$BEFORE" = "$(find "$S" -type f | wc -l)" ]; then ok "[J] ...and writes no file"; else bad "[J] ...and writes no file"; fi
  run "$S/srcJ" record ai_docs/reference/GUIDE_git.md applies=here >/dev/null
  OUT=$(run "$S/srcJ" export --out "$S/bJ2" --topics billing)
  nofile "[J] a guide recorded as applying here only stays home on a partial export" "$S/bJ2/reference/GUIDE_git.md"
  has   "[J] ...and is named with the reason"           "$OUT" "guide GUIDE_git.md: stays here"
  isfile "[J] a guide with no recorded scope still travels" "$S/bJ2/reference/GUIDE_release.md"
  run "$S/srcJ" export --out "$S/bJ3" >/dev/null
  isfile "[J] a whole export still carries every guide not personal" "$S/bJ3/reference/GUIDE_git.md"
fi

echo "== [K] a topic's related link to a topic that stays, and a guide's scope crossing"
mk_src "$S/srcK" topics
printf -- "---\ndescription: Taxes.\nstatus: CURRENT\nparents: []\n---\n# Taxes\n" > "$S/srcK/ai_docs/topics/taxes.md"
sed -i 's/^parents: \[\]/parents: []\nrelated: taxes/' "$S/srcK/ai_docs/topics/billing.md"
has   "[K] graph is clean in the exporting project"     "$(run "$S/srcK" graph)" "topic graph and claim ledger consistent"
run "$S/srcK" export --out "$S/bK" --topics billing --no-guides >/dev/null
mk_dst "$S/dK"; run "$S/dK" import "$S/bK" >/dev/null
DSTG=$(run "$S/dK" graph)
if [ "$MODE" = today ]; then
  has   "[K] the receiver's graph fails on the related topic" "$DSTG" "related 'taxes' resolves to no live node"
else
  has   "[K] the receiver's graph is clean: the link was dropped in the copy" "$DSTG" "topic graph and claim ledger consistent"
fi
sed -i 's/^status: CURRENT/status: CURRENT\napplies: here/' "$S/srcK/ai_docs/reference/GUIDE_git.md"
run "$S/srcK" export --out "$S/bK2" >/dev/null
if [ "$MODE" = today ]; then
  has   "[K] a scope written in a guide's header travels in the copy" "$(cat "$S/bK2/reference/GUIDE_git.md")" "^applies: here"
else
  hasnt "[K] a guide's copy in the bundle carries no scope" "$(cat "$S/bK2/reference/GUIDE_git.md")" "^applies:"
  has   "[K] ...while the project's guide keeps it"     "$(cat "$S/srcK/ai_docs/reference/GUIDE_git.md")" "^applies: here"
fi

echo "mode=$MODE failed=$FAILS"
exit $FAILS
