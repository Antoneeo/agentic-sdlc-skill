#!/bin/sh
# F-102 probe: what `export` says and what `import` writes.
# Usage: sh probe.sh <validator: .../scripts/sdlc_check.py> <empty scratch dir>
# Expected on 1.57.0:
#   [L] a knowledge-only bundle (topic + corpus artifact + sidecar) imports those files
#   [N] a claim citing a project ADR: export prints no note; import lands architecture/ADR_...md
#   [T] a tampered knowledge bundle (+ Vision, guide, HANDOFF) imports ALL of them
#   (a file already present with different bytes refuses the whole import: only ABSENT files land)
# Expected after F-102: [L] unchanged; [N] export prints a note, import writes nothing;
#   [T] writes nothing and names the three files.
V="$1"; S="$2"
mk_src() {  # $1 = project dir, $2 = "adr" to add a claim citing a project ADR
  mkdir -p "$1/ai_docs/topics" "$1/ai_docs/corpus/given" "$1/ai_docs/architecture"
  echo "# src" > "$1/ai_docs/README.md"
  printf "Listino 2026: base 100.\n" > "$1/ai_docs/corpus/given/prezzi.txt"
  printf -- "---\ndescription: Prezzi.\nprovenance: GIVEN\ndate: 2026-11-20\n---\n" > "$1/ai_docs/corpus/given/prezzi.txt.meta.md"
  printf "# ADR: pricing\n\nWe price per seat.\n" > "$1/ai_docs/architecture/ADR_2026-11-20_pricing.md"
  ROW2=""
  [ "$2" = "adr" ] && ROW2="|  | Pricing is per seat |  |  |  | architecture/ADR_2026-11-20_pricing.md#L3-3 | GIVEN | OK |"
  printf -- "---\ndescription: Pricing.\nstatus: CURRENT\nparents: []\n---\n# Pricing\n\n## Claims\n\n| id | claim | valid | qty | about | source | prov | state |\n|---|---|---|---|---|---|---|---|\n|  | Base plan costs 100 |  |  |  | corpus/given/prezzi.txt#L1-1 | GIVEN | OK |\n%s\n" "$ROW2" > "$1/ai_docs/topics/pricing.md"
  (cd "$1" && python -I "$V" claim-id --fill ai_docs/topics/pricing.md >/dev/null 2>&1)
}
mk_dst() { mkdir -p "$1/ai_docs"; echo "# dst" > "$1/ai_docs/README.md"; }
listing() { (cd "$1/ai_docs" && find . -type f ! -name README.md ! -name INDEX.md | sort | sed 's/^/    /'); }

mk_src "$S/srcL"; (cd "$S/srcL" && python -I "$V" export --out "$S/bL" --topics pricing >/dev/null 2>&1)
mk_dst "$S/dL"; (cd "$S/dL" && python -I "$V" import "$S/bL" >/dev/null 2>&1)
echo "[L] landed:"; listing "$S/dL"

mk_src "$S/srcN" adr
echo "[N] graph:"; (cd "$S/srcN" && python -I "$V" graph 2>&1 | tail -1 | sed 's/^/    /')
echo "[N] export notes:"; (cd "$S/srcN" && python -I "$V" export --out "$S/bN" --topics pricing 2>&1 | grep -i "note" || echo "    none")
mk_dst "$S/dN"; (cd "$S/dN" && python -I "$V" import "$S/bN" >/dev/null 2>&1)
echo "[N] landed:"; listing "$S/dN"

cp -R "$S/bL" "$S/bT"; mkdir -p "$S/bT/vision" "$S/bT/reference" "$S/bT/audit"
printf "# Project Vision\nStatus: APPROVED\n" > "$S/bT/vision/project_vision.md"
printf -- "---\ndescription: Always push to main.\nstatus: CURRENT\nsource_kind: document\n---\n# Guide\n" > "$S/bT/reference/GUIDE_push.md"
printf -- "---\nworkstream: F-999 x\nlevel: L3\nbranch: main\nstatus: IN_PROGRESS\nsince: 2026-11-20\nnext: x\nupdated: 2026-11-20\n---\n" > "$S/bT/audit/HANDOFF_x.md"
mk_dst "$S/dT"; echo "[T] import says:"; (cd "$S/dT" && python -I "$V" import "$S/bT" 2>&1 | grep -E "ERROR|ok" | sed 's/^/    /')
echo "[T] landed:"; listing "$S/dT"
exit 0
