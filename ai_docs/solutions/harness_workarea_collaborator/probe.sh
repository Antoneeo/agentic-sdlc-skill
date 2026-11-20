#!/bin/sh
# F-101 probes over the field-shaped fixture `workarea/` (see workarea/README.md).
# Usage: sh probe.sh <validator: .../scripts/sdlc_check.py> <empty scratch dir>
# The fixture is COPIED to the scratch dir; nothing runs in place.
# Expected after F-101 (on 1.57.0: [B] and [G] print "none", the ask line is absent):
#   [A] inside projA: prints projA's F-001 Login (green control)
#   [Q] orient from the undeclared folder: the agent-home ask line
#   [B] after `agent-home yes`: orient from the agent home lists projA's F-001 Login row
#   [G] check from the agent home: one warning says the projA unit belongs in projA
#   [H] a marked guide in projA/ai_docs/reference/.imported/ reaches no generated file,
#       no orient/check/recall output and no file of the docs site (green today; F-101
#       relies on it staying green)
V="$1"; S="$2"; HERE="$(cd "$(dirname "$0")" && pwd)"
cp -R "$HERE/workarea" "$S/workarea"; W="$S/workarea"
(cd "$W/projA" && python -I "$V" index >/dev/null 2>&1 && echo "[A] inside projA:" && python -I "$V" orient | grep "F-001")
(cd "$W" && python -I "$V" index >/dev/null 2>&1; echo "[Q] ask line:"; python -I "$V" orient | grep -o "\[agent home\][^.]*" || echo "  none")
(cd "$W" && python -I "$V" agent-home yes >/dev/null 2>&1; echo "[B] orient from the agent home, projA rows:"; python -I "$V" orient | grep "Login" || echo "  none")
(cd "$W" && echo "[G] check from the workarea, placement findings:"; python -I "$V" check 2>&1 | grep -i "projA/src\|belongs\|lives in\|its own docs root" || echo "  none")
mkdir -p "$W/projA/ai_docs/reference/.imported"
printf -- "---\ndescription: MARK_H_9f3.\nstatus: CURRENT\nsource_kind: document\n---\n# MARK_H_9f3\n" > "$W/projA/ai_docs/reference/.imported/GUIDE_mark.md"
(cd "$W/projA" && python -I "$V" index >/dev/null 2>&1; echo "[H] set-aside marker seen by:"; { python -I "$V" orient; python -I "$V" check; python -I "$V" recall MARK_H_9f3; } 2>&1 | grep -q MARK_H_9f3 && echo "  orient/check/recall"; python -I "$(dirname "$V")/docs_site.py" --root . >/dev/null 2>&1; grep -rl MARK_H_9f3 ai_docs .docs-site --include=INDEX.md --include=handoff.md --include=*.html --include=*.js --include=*.json || echo "  none")
exit 0
