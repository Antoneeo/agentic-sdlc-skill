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

echo "mode=$MODE failed=$FAILS"
exit $FAILS
