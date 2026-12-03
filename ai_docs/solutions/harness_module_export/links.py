"""F-109 probe: which mechanical links tie each guide of a real project to a
module (a set of topic slugs and/or feature analyses)? Prints names only.
Usage: python links.py <docs root> <topic slugs, comma> <analysis stems, comma>"""
import re, sys
from pathlib import Path
docs = Path(sys.argv[1]); slugs = [s for s in sys.argv[2].split(",") if s]
feats = [s for s in sys.argv[3].split(",") if s] if len(sys.argv) > 3 else []
def fm(text):
    out = {}
    if text.startswith("---"):
        for line in text.split("\n---", 1)[0].splitlines()[1:]:
            if ":" in line:
                k, v = line.split(":", 1); out[k.strip()] = v.strip()
    return out
carried_text, ids, arts = {}, set(), set()
for s in slugs:
    p = docs / "topics" / (s + ".md")
    t = p.read_text(encoding="utf-8", errors="replace"); carried_text["topics/%s.md" % s] = t
    for row in t.splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) >= 8 and re.fullmatch(r"[0-9a-f]{12}", cells[0]):
            ids.add(cells[0])
            for src in cells[5].split(";"):
                arts.add(src.strip().rsplit("#", 1)[0])
for f in feats:
    p = docs / "solutions" / (f + ".md")
    carried_text["solutions/%s.md" % f] = p.read_text(encoding="utf-8", errors="replace")
print("module: %d topic(s), %d feature doc(s), %d claim ids, %d cited artifacts" % (len(slugs), len(feats), len(ids), len(arts)))
guides = sorted((docs / "reference").glob("GUIDE_*.md"))
for g in guides:
    t = g.read_text(encoding="utf-8", errors="replace"); m = fm(t); why = []
    tp = [x.strip() for x in m.get("topics", "").strip("[]").split(",") if x.strip()]
    if set(tp) & set(slugs): why.append("frontmatter topics: names a carried topic")
    if any(re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(s), t) for s in slugs): why.append("text names a carried topic slug")
    n = len(set(re.findall(r"\b[0-9a-f]{12}\b", t)) & ids)
    if n: why.append("text cites %d carried claim id(s)" % n)
    if any(a and a in t for a in arts): why.append("text names a carried artifact")
    if any(f in t for f in feats): why.append("text names a carried feature document")
    df = m.get("distilled_from", "")
    if any(a and df.endswith(a) for a in arts): why.append("distilled from a carried artifact")
    back = [k for k, ct in carried_text.items() if g.name in ct or g.stem in ct]
    if back: why.append("named by %s" % ", ".join(back))
    print("  %-48s personal=%-5s topics=%-28s %s" % (g.name, m.get("personal", "-"), ",".join(tp) or "-", "; ".join(why) or "NO LINK"))
