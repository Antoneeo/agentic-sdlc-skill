#!/bin/sh
# F-104 probe [O] over the folder shapes in `shapes/`, COPIED to a scratch dir.
# Usage: sh probe.sh <validator: .../scripts/sdlc_check.py> <empty scratch dir>
# Expected after F-104 ("offer" = the [what I can become] line is printed):
#   empty, notes, repo, repo/src     -> offer
#   group (project at depth 2)      -> silent
#   withproj (project at depth 1)   -> silent: the F-101 ask prints instead
#   home/kb (inside a declared home)-> silent (find_project_root resolves to home)
#   repo/src after `agent-home no`  -> silent, and the marker is inside repo/.git
# On main e38d09c2 (as-is): every shape prints nothing.
V="$1"; S="$2"; HERE="$(cd "$(dirname "$0")" && pwd)"
cp -R "$HERE/shapes" "$S/shapes"; W="$S/shapes"; rm -f "$W/empty/.keep"
(cd "$W/repo" && git init -q)
export GIT_CEILING_DIRECTORIES="$S"
for d in empty notes repo repo/src group withproj home/kb; do
  printf '[O] %-9s ' "$d"; (cd "$W/$d" && python -I "$V" orient 2>&1 | grep -q "what I can become" && echo offer || echo silent)
done
(cd "$W/repo/src" && python -I "$V" agent-home no >/dev/null 2>&1; printf '[O] %-9s ' "no@src"; python -I "$V" orient 2>&1 | grep -q "what I can become" && echo offer || echo silent)
printf '[O] marker   '; ls "$W/repo/.git/agentic-sdlc-agent-home" 2>/dev/null || echo "not in .git"
exit 0
