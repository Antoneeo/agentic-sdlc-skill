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

echo "== [G] the module guide"
cp -R "$S/bB1" "$S/bG1"; printf -- "\n---\nmodule: billing-rules\nversion: 1\nkb_bundle: 3\nsource_project: other\n---\n# Module guide\n\n## What this module is for\nThe billing rules.\n\n## What you need to do\nNothing.\n\n## What is left out on purpose\nNothing.\n\n## What to expect after import\nNo warning.\n\n## If you already hold an earlier version\nThis is the first.\n" >> "$S/bG1/MANIFEST.md"
mk_dst "$S/dG1"; mk_dst "$S/dG0"; run "$S/dG0" import "$S/bB1" >/dev/null
has   "[G1] a guide in the manifest body does not stop a version-2 import" "$(run "$S/dG1" import "$S/bG1")" "\[ok\] imported"
if [ "$MODE" = today ]; then
  if diff -r "$S/dG0/ai_docs" "$S/dG1/ai_docs" >/dev/null; then ok "[G1] ...and the imported tree is the same as without it"; else bad "[G1] ...and the imported tree is the same as without it"; fi
fi
printf -- "---\nmodule: billing-rules\nversion: 1\n---\n# Module guide\n\n## What this module is for\nThe billing rules.\n\n## What you need to do\nPut GUIDE_billing_engine.md in force.\n\n## What is left out on purpose\nThe release procedure.\n\n## What to expect after import\nNo warning.\n\n## If you already hold an earlier version\nThis is the first.\n" > "$S/guide.md"
if [ "$MODE" = today ]; then
  hasnt "[G2] a guide left in the bundle by hand reaches no orientation" "$(run "$S/dG1" orient)" "billing-rules\|Module guide"
else
  OUT=$(run "$S/srcB" export --out "$S/bG2" --topics billing --guide "$S/guide.md" --module billing-rules --module-version 1)
  has   "[G2] export embeds the guide in the manifest"   "$(cat "$S/bG2/MANIFEST.md" 2>/dev/null)" "## What this module is for"
  hasnt "[G2] ...and warns of no missing guide"          "$OUT" "no module guide"
  has   "[G3] export without a guide says so"            "$(run "$S/srcB" export --out "$S/bG3" --topics billing)" "no module guide"
  printf "# Module guide\n\nJust read it.\n" > "$S/bad.md"
  has   "[G4] a guide missing a section refuses the export" "$(run "$S/srcB" export --out "$S/bG4" --topics billing --guide "$S/bad.md" --module billing-rules --module-version 1)" "ERROR"
  mk_dst "$S/dG2"; IMP=$(run "$S/dG2" import "$S/bG2")
  isfile "[G5] import sets the guide aside under the module's name" "$S/dG2/$SET_ASIDE/modules/srcB/billing-rules/GUIDE.md"
  hasnt "[G5] ...and prints none of its text"           "$IMP" "Put GUIDE_billing_engine.md in force"
  has   "[G6] orient names the guide, not its text"      "$(run "$S/dG2" orient)" "billing-rules"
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
  has   "[H] the receiver's graph is clean: the import dropped the parent it does not hold" "$DSTG" "topic graph and claim ledger consistent"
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
  has   "[K] the receiver's graph is clean: the import dropped the link it does not hold" "$DSTG" "topic graph and claim ledger consistent"
fi
sed -i 's/^status: CURRENT/status: CURRENT\napplies: here/' "$S/srcK/ai_docs/reference/GUIDE_git.md"
run "$S/srcK" export --out "$S/bK2" >/dev/null
if [ "$MODE" = today ]; then
  has   "[K] a scope written in a guide's header travels in the copy" "$(cat "$S/bK2/reference/GUIDE_git.md")" "^applies: here"
else
  hasnt "[K] a guide's copy in the bundle carries no scope" "$(cat "$S/bK2/reference/GUIDE_git.md")" "^applies:"
  has   "[K] ...while the project's guide keeps it"     "$(cat "$S/srcK/ai_docs/reference/GUIDE_git.md")" "^applies: here"
fi

echo "== [L] a newer version of a module the receiver already holds"
LD="$S/srcL/ai_docs"; mkdir -p "$LD/topics" "$LD/corpus/given"; echo "# src" > "$LD/README.md"
LH="## Claims\n\n| id | claim | valid | qty | about | source | prov | state |\n|---|---|---|---|---|---|---|---|\n"
printf "Rule one: encrypt at rest.\n" > "$LD/corpus/given/rules-v1.txt"
printf -- "---\ndescription: Rules v1.\nprovenance: GIVEN\ndate: 2026-11-01\n---\n" > "$LD/corpus/given/rules-v1.txt.meta.md"
printf -- "---\ndescription: Rules.\nstatus: CURRENT\nparents: []\n---\n# Rules\n\n${LH}|  | Rule one: encrypt at rest |  |  |  | corpus/given/rules-v1.txt#L1-1 | GIVEN | OK |\n" > "$LD/topics/rules.md"
run "$S/srcL" claim-id --fill ai_docs/topics/rules.md >/dev/null
mk_dst "$S/dL"
if [ "$MODE" = today ]; then
  run "$S/srcL" export --out "$S/bL1" --topics rules --no-guides >/dev/null
  run "$S/dL" import "$S/bL1" >/dev/null
else
  run "$S/srcL" export --out "$S/bL1" --topics rules --sealed --module rules --module-version 1 >/dev/null
  has   "[L] a sealed bundle is refused without the person's assent" "$(run "$S/dL" import "$S/bL1")" "sealed"
  nofile "[L] ...and nothing lands"                     "$S/dL/ai_docs/topics/rules.md"
  run "$S/dL" import "$S/bL1" --sealed-ok >/dev/null
fi
printf "Rule one: encrypt at rest.\nRule two: rotate keys yearly.\n" > "$LD/corpus/given/rules-v2.txt"
printf -- "---\ndescription: Rules v2.\nprovenance: GIVEN\ndate: 2026-12-01\n---\n" > "$LD/corpus/given/rules-v2.txt.meta.md"
printf "|  | Rule two: rotate keys yearly |  |  |  | corpus/given/rules-v2.txt#L2-2 | GIVEN | OK |\n" >> "$LD/topics/rules.md"
run "$S/srcL" claim-id --fill ai_docs/topics/rules.md >/dev/null
if [ "$MODE" = today ]; then
  run "$S/srcL" export --out "$S/bL2" --topics rules --no-guides >/dev/null
  OUT=$(run "$S/dL" import "$S/bL2")
  isfile "[L] the new version's document lands"         "$S/dL/ai_docs/corpus/given/rules-v2.txt"
  has   "[L] the topic is not updated"                  "$OUT" "topics/rules.md already exists: NOT overwritten"
  hasnt "[L] ...so the receiver's topic lacks the new rule" "$(cat "$S/dL/ai_docs/topics/rules.md")" "Rule two"
  has   "[L] ...and its graph is clean all the same"    "$(run "$S/dL" graph)" "topic graph and claim ledger consistent"
else
  run "$S/srcL" export --out "$S/bL2" --topics rules --sealed --module rules --module-version 2 >/dev/null
  OUT=$(run "$S/dL" import "$S/bL2" --sealed-ok)
  has   "[L] the update replaces the sealed topic"      "$(cat "$S/dL/ai_docs/topics/rules.md")" "Rule two"
  has   "[L] ...and says from which version to which"   "$OUT" "rules: 1 -> 2"
  hasnt "[L] check is quiet on untouched sealed rows"    "$(run "$S/dL" check)" "sealed row"
  sed -i 's/Rule one: encrypt at rest |/Rule one: encrypt when convenient |/' "$S/dL/ai_docs/topics/rules.md"
  has   "[L] check fails on a sealed row whose text changed" "$(run "$S/dL" check)" "sealed row"
  run "$S/srcL" export --out "$S/bL3" --topics rules --sealed --module rules --module-version 3 >/dev/null
  has   "[L] an update over a changed sealed row refuses" "$(run "$S/dL" import "$S/bL3" --sealed-ok)" "nothing was written"
  has   "[L] an older version refuses"                  "$(run "$S/dL" import "$S/bL1" --sealed-ok)" "nothing was written"
fi

echo "== [M] a local row that contests an imported row"
mk_dst "$S/dM"; run "$S/srcL" export --out "$S/bM" --topics rules --no-guides >/dev/null; run "$S/dM" import "$S/bM" >/dev/null
RID=$(sed -n 's/^| \([0-9a-f]\{12\}\) | Rule one.*/\1/p' "$S/dM/ai_docs/topics/rules.md")
printf "Rule one does not apply to caches.\n" > "$S/dM/ai_docs/corpus/given/local.txt"
printf -- "---\ndescription: Local.\nprovenance: GIVEN\ndate: 2026-12-02\n---\n" > "$S/dM/ai_docs/corpus/given/local.txt.meta.md"
printf -- "---\ndescription: Our caches.\nstatus: CURRENT\nparents: [rules]\n---\n# Caches\n\n${LH}|  | Rule one does not apply to caches |  |  |  | corpus/given/local.txt#L1-1 | GIVEN | CONTESTED ${RID} |\n" > "$S/dM/ai_docs/topics/caches.md"
run "$S/dM" claim-id --fill ai_docs/topics/caches.md >/dev/null
has   "[M] the imported row's id was read"              "$RID" "^[0-9a-f]\{12\}$"
if [ "$MODE" = today ]; then
  has   "[M] contesting it from a local topic alone is refused: the imported row must be edited" "$(run "$S/dM" graph)" "CONTESTED is not symmetric"
else
  mk_dst "$S/dM2"; run "$S/srcL" export --out "$S/bM2" --topics rules --sealed --module rules --module-version 9 >/dev/null
  run "$S/dM2" import "$S/bM2" --sealed-ok >/dev/null
  mkdir -p "$S/dM2/ai_docs/corpus/given"; cp "$S/dM/ai_docs/corpus/given/local.txt" "$S/dM/ai_docs/corpus/given/local.txt.meta.md" "$S/dM2/ai_docs/corpus/given/"
  cp "$S/dM/ai_docs/topics/caches.md" "$S/dM2/ai_docs/topics/caches.md"
  LID=$(sed -n 's/^| \([0-9a-f]\{12\}\) | Rule one does not.*/\1/p' "$S/dM2/ai_docs/topics/caches.md")
  sed -i "s/\(Rule one: encrypt at rest .*\)| OK |/\1| CONTESTED ${LID} |/" "$S/dM2/ai_docs/topics/rules.md"
  has   "[M] a sealed row's state can be written: the contest is symmetric and the graph is clean" "$(run "$S/dM2" graph)" "topic graph and claim ledger consistent"
  hasnt "[M] ...and check does not call the row changed" "$(run "$S/dM2" check)" "sealed row"
fi

echo "== [N] the receiver already holds a topic of that name, and the same claim"
mkn() {  # $1 dir, $2 slug of the topic
  ND="$1/ai_docs"; mkdir -p "$ND/topics" "$ND/corpus/given"; echo "# p" > "$ND/README.md"
  printf "IPerCom supports 200 devices per riser.\nIPerCom needs firmware 4.\n" > "$ND/corpus/given/ipercom-spec.txt"
  printf -- "---\ndescription: Spec.\nprovenance: GIVEN\ndate: 2026-11-01\n---\n" > "$ND/corpus/given/ipercom-spec.txt.meta.md"
  printf -- "---\ndescription: Video door entry.\nstatus: CURRENT\nparents: []\n---\n# Videocitofonia\n" > "$ND/topics/videocitofonia.md"
  printf -- "---\ndescription: IPerCom.\nstatus: CURRENT\nparents: [videocitofonia]\n---\n# IPerCom\n\n${LH}|  | IPerCom supports 200 devices per riser |  |  |  | corpus/given/ipercom-spec.txt#L1-1 | GIVEN | OK |\n" > "$ND/topics/$2.md"
  run "$1" claim-id --fill ai_docs/topics/$2.md >/dev/null
}
mkn "$S/srcN" ipercom; mkn "$S/dN" ipercom
printf "|  | IPerCom needs firmware 4 |  |  |  | corpus/given/ipercom-spec.txt#L2-2 | GIVEN | OK |\n" >> "$S/srcN/ai_docs/topics/ipercom.md"
run "$S/srcN" claim-id --fill ai_docs/topics/ipercom.md >/dev/null
if [ "$MODE" = today ]; then
  run "$S/srcN" export --out "$S/bN" --topics ipercom --no-guides >/dev/null
  has   "[N] the bundle's copy keeps the parent as written" "$(cat "$S/bN/topics/ipercom.md")" "^parents: \[videocitofonia\]"
  OUT=$(run "$S/dN" import "$S/bN")
  has   "[N] a topic of that name exists: nothing of it is imported" "$OUT" "topics/ipercom.md already exists: NOT overwritten"
  hasnt "[N] ...so the receiver lacks the module's other claim" "$(cat "$S/dN/ai_docs/topics/ipercom.md")" "firmware 4"
  mkn "$S/srcN2" ipercom-official; sed -i 's/^parents: \[videocitofonia\]/parents: []/' "$S/srcN2/ai_docs/topics/ipercom-official.md"
  run "$S/srcN2" export --out "$S/bN2" --topics ipercom-official --no-guides >/dev/null
  run "$S/dN" import "$S/bN2" >/dev/null
  has   "[N] the same claim arriving in a topic of another name is a duplicate id" "$(run "$S/dN" graph)" "duplicate id"
else
  run "$S/srcN" export --out "$S/bN" --topics ipercom --no-guides --module ipercom --module-version 1 >/dev/null
  OUT=$(run "$S/dN" import "$S/bN")
  has   "[N] a topic of that name exists: its rows wait to be placed" "$OUT" "topic ipercom: a topic of that name exists here -- waiting"
  hasnt "[N] ...and nothing was merged by the import itself" "$(cat "$S/dN/ai_docs/topics/ipercom.md")" "firmware 4"
  OUT=$(run "$S/dN" imported place ipercom/ipercom --into ipercom)
  has   "[N] placing it adds the claim the receiver lacked" "$(cat "$S/dN/ai_docs/topics/ipercom.md")" "firmware 4"
  has   "[N] ...says which rows were already here and which to reconcile" "$OUT" "1 already here by id, 1 added"
  has   "[N] ...and the graph is clean, with no duplicate" "$(run "$S/dN" graph)" "topic graph and claim ledger consistent"
  has   "[N] the receiver's topic keeps its own parent"  "$(cat "$S/dN/ai_docs/topics/ipercom.md")" "^parents: \[videocitofonia\]"
  has   "[N] the row the receiver already held is still its own" "$(run "$S/dN" imported origin "$(sed -n 's/^| \([0-9a-f]\{12\}\) | IPerCom supports.*/\1/p' "$S/dN/ai_docs/topics/ipercom.md")")" "this project's own"
  has   "[N] the origin of a row can be asked by its id" "$(run "$S/dN" imported origin "$(sed -n 's/^| \([0-9a-f]\{12\}\) | IPerCom needs.*/\1/p' "$S/dN/ai_docs/topics/ipercom.md")")" "ipercom 1"
fi

echo "== [O] a ruling crossing a project boundary"
OD="$S/srcO/ai_docs"; mkdir -p "$OD/topics" "$OD/corpus/given" "$OD/corpus/notes"; echo "# src" > "$OD/README.md"
printf "The poll runs every 30 s.\n" > "$OD/corpus/given/poll.txt"
printf -- "---\ndescription: Poll.\nprovenance: GIVEN\ndate: 2026-11-01\n---\n" > "$OD/corpus/given/poll.txt.meta.md"
printf -- "---\norigin: ruling\nbasis: measured on the bench\ndate: 2026-11-20\n---\nThe interval is 60 s.\n" > "$OD/corpus/notes/RULING_interval.md"
printf -- "---\ndescription: Polling.\nstatus: CURRENT\nparents: []\n---\n# Polling\n\n${LH}|  | the interval is 60 s |  |  |  | corpus/notes/RULING_interval.md#L6-6 | RULING | OK |\n" > "$OD/topics/polling.md"
run "$S/srcO" claim-id --fill ai_docs/topics/polling.md >/dev/null
ORID=$(sed -n 's/^| \([0-9a-f]\{12\}\) | the interval is 60 s.*/\1/p' "$OD/topics/polling.md")
printf "|  | every 30 s |  |  |  | corpus/given/poll.txt#L1-1 | GIVEN | SUPERSEDED ${ORID} |\n" >> "$OD/topics/polling.md"
run "$S/srcO" claim-id --fill ai_docs/topics/polling.md >/dev/null
has   "[O] the exporting project's graph is clean"      "$(run "$S/srcO" graph)" "topic graph and claim ledger consistent"
if [ "$MODE" = today ]; then
  run "$S/srcO" export --out "$S/bO" --topics polling --no-guides >/dev/null
  mk_dst "$S/dO"; run "$S/dO" import "$S/bO" >/dev/null
  has   "[O] the ruling lands as another project's"     "$(cat "$S/dO/ai_docs/topics/polling.md")" "| IMPORTED |"
  hasnt "[O] ...under a new id: the one it had is gone" "$(cat "$S/dO/ai_docs/topics/polling.md")" "^| ${ORID} "
  mk_dst "$S/dO2"; mkdir -p "$S/dO2/ai_docs/topics"
  printf -- "---\ndescription: Our polling.\nstatus: CURRENT\nparents: []\n---\n# Polling\n" > "$S/dO2/ai_docs/topics/polling.md"
  run "$S/dO2" import "$S/bO" >/dev/null
  hasnt "[O] where the topic's name exists, no row is converted or written" "$(cat "$S/dO2/ai_docs/topics/polling.md")" "IMPORTED\|interval"
else
  run "$S/srcO" export --out "$S/bO" --topics polling --no-guides --module polling --module-version 1 >/dev/null
  mk_dst "$S/dO2"; mkdir -p "$S/dO2/ai_docs/topics"
  printf -- "---\ndescription: Our polling.\nstatus: CURRENT\nparents: []\n---\n# Polling\n\n${LH}" > "$S/dO2/ai_docs/topics/polling.md"
  run "$S/dO2" import "$S/bO" >/dev/null
  run "$S/dO2" imported place polling/polling --into polling >/dev/null
  has   "[O] a ruling placed from a waiting topic is another project's" "$(cat "$S/dO2/ai_docs/topics/polling.md")" "| IMPORTED |"
  has   "[O] ...and the graph is clean"                 "$(run "$S/dO2" graph)" "topic graph and claim ledger consistent"
fi

echo "mode=$MODE failed=$FAILS"
exit $FAILS
