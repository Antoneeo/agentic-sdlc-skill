#!/bin/sh
# F-101 probes. Expected after F-101: [D] lists GUIDE_pricing.md; [E] F-AP-101 matched.
# On 1.57.0 (the state they were written against): [D] none; [E] F-AP-101 None.
# Usage: sh probe_export_ids.sh <validator: .../scripts/sdlc_check.py> <empty scratch dir>
V="$1"; S="$2"
# [D] export carries a topic but NOT a guide whose topics: names it (expected: no reference/ in bundle)
mkdir -p "$S/p/ai_docs/topics" "$S/p/ai_docs/reference"
printf -- "---\ndescription: Pricing.\nstatus: CURRENT\nparents: []\n---\n# Pricing\n" > "$S/p/ai_docs/topics/pricing.md"
printf -- "---\ndescription: How to price.\nstatus: CURRENT\nsource_kind: document\ntopics: [pricing]\n---\n# Guide: pricing\n" > "$S/p/ai_docs/reference/GUIDE_pricing.md"
echo "# P" > "$S/p/ai_docs/README.md"
(cd "$S/p" && python -I "$V" export --out "$S/bundle" --topics pricing >/dev/null 2>&1)
echo "[D] guide in bundle:"; ls "$S/bundle/reference" 2>/dev/null || echo "  none"
# [E] the unit-id pattern rejects a person-prefixed id (expected: F-101 matched, F-AP-101 None)
python -I -c "
import re, sys; sys.path.insert(0, sys.argv[1]); import sdlc_core as c
for s in ('F-101', 'F-AP-101'): m = c.UNIT_ID_RE.search(s); print('[E]', s, m and m.group(1))" "$(dirname "$V")"
