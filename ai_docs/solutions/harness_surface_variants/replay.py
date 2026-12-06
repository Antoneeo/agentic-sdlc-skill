"""F-112 replay: does a doctrine text rule on the chatPNT M155 incident?

Usage: python replay.py --doctrine DIR   (DIR holds templates.md, review.md, architect.md)

Each rule is (anchor in the doctrine) AND (fact measured on the incident snapshot in
incident/). Red = the doctrine in DIR does not carry the rule; green = it does and
the incident triggers it. Each rule also runs a CONTROL built to make its fact
silent: a rule whose fact fires on the control proves nothing. Exit 0 only when
every rule fires and every control is silent (expected for the proposed text); exit
1 otherwise (expected for main's text).

This is the cheap half: it proves the text carries each rule and the incident facts
trigger it, never that a cold agent obeys it. The gating half is BEHAVIOR_CASES.md.
"""
import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INC = HERE / "incident"


def norm(text):
    return re.sub(r"\s+", " ", text)


def read(path):
    return norm(path.read_text(encoding="utf-8"))


def section(text, start, end):
    """Text from the first `start` to the next `end` after it ('' when absent)."""
    i = text.find(start)
    if i < 0:
        return ""
    j = text.find(end, i + len(start))
    return text[i:j if j > 0 else None]


# ---- the incident ---------------------------------------------------------

LOG = (INC / "review_log_m155.md").read_text(encoding="utf-8").splitlines()
ROWS = [norm(l) for l in LOG if l.startswith("| 2026-")]
REQ = read(INC / "request_m155.md")
S7 = read(INC / "inventory_s7.md")


def entry(rid):
    return section(REQ, f"## {rid} ", "## R")


def bis_rows():
    """2a bis rows; the rounds after the cap name the drafts, not the increment."""
    return [r for r in ROWS if "2a bis" in r or "w2a v1.1" in r]


CONTROL_ROW = next(r for r in ROWS if "D-IC 2a, la conversazione" in r)


def fact_fs1(rows):
    """A blocker sits on a width band the coverage matrix (section 7) has no axis for."""
    return any("BLOCK" in r and "1200" in r for r in rows) and "1200" not in S7


def fact_fs2(text):
    """A datum the page does not hold, found after the contract was drafted."""
    return "dato nuovo" in text and "D-IC" in text


def fact_fs3(text, rows):
    """A capability added after the design, and later review rounds all landing on it."""
    widened = "tutte le pagine" in text
    late = [r for r in rows if re.search(r"\(r[45]\)", r)]
    return widened and bool(late) and all("S5" in r or "notifiche" in r for r in late)


def fact_fs4(rows):
    """A correction placed in the wrong function."""
    return any("nel punto sbagliato" in r for r in rows)


def fact_fs5(rows):
    """Two consecutive rounds whose blockers sit in one area (r4, r5: notifications, S5).
    Limit, stated: in M155 this first holds at r5, where the split was proposed by
    judgement anyway; the rule makes that judgement a duty, it fires no earlier there."""
    pair = [r for r in rows if re.search(r"\(r[45]\)", r)]
    return len(pair) == 2 and all("S5" in r or "notifiche" in r for r in pair)


# ---- the doctrine ---------------------------------------------------------

def anchors(doc):
    tpl = read(doc / "templates.md")
    rev = read(doc / "review.md")
    arc = read(doc / "architect.md")
    ic_tpl = section(tpl, "## Interface Contract", "-->")
    ic_rev = section(rev, "**Interface Contract (same reviews", "- **Behavioural-claim probes")
    corr = section(rev, "### Review-driven corrections", "## Reviewing")
    split = section(rev, "**Propose a split when one area keeps failing.**", "**The owner approves")
    ledger = section(rev, "**Capability Ledger", "- **Interface Contract (same reviews")
    unit = section(arc, "## 4. Decide the unit of change", "## 5. Order")
    return {
        "FS1": "variant set" in ic_tpl and "read from the code" in ic_tpl
               and "variant set" in ic_rev,
        "FS2": "EXISTS" in ic_tpl and "kind of datum" in ic_tpl
               and "kind of datum in no bucket" in ic_rev,
        "FS3": "after the Ledger" in unit and "after the Ledger" in ledger,
        "FS4": "relies on it" in corr and "its dependants" in corr,
        "FS5": "two consecutive rounds" in split and "own unit" in split,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doctrine", required=True, type=Path)
    doc = ap.parse_args().doctrine
    a = anchors(doc)
    bis = bis_rows()
    facts = {
        "FS1": (fact_fs1(bis), fact_fs1([CONTROL_ROW])),
        "FS2": (fact_fs2(entry("R52")), fact_fs2(entry("R53"))),
        "FS3": (fact_fs3(entry("R51"), bis), fact_fs3(entry("R53"), bis)),
        "FS4": (fact_fs4(bis), fact_fs4([CONTROL_ROW])),
        "FS5": (fact_fs5(bis), fact_fs5([CONTROL_ROW])),
    }
    ok = True
    for rule in sorted(a):
        fact, control = facts[rule]
        fires = a[rule] and fact
        ok &= fires and not control
        print(f"{rule}: anchor={'yes' if a[rule] else 'NO'} fact={'yes' if fact else 'NO'}"
              f" control={'SILENT' if not control else 'FIRES'} -> {'GREEN' if fires and not control else 'RED'}")
    print("RESULT:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
