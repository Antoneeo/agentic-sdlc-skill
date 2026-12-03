#!/usr/bin/env python3
"""Shared project memory and knowledge integrity. No entry-point profile side effects.

Extracted from the KB overlay; the kb_* API and stored formats remain compatible.
Every distribution ships this module alongside its entry point and sdlc_core.py.
"""
import argparse
import codecs
import contextlib
import io
import json
import os
import hashlib
import ntpath
import posixpath
import re
import sys
import time
from pathlib import Path
import sdlc_core
from sdlc_core import *  # compatibility with the existing KB implementation
from sdlc_core import _map_refs
from sdlc_core import _memory_safe  # F-101: moved to the core, the agent home reader confines with it

# --------------------------------------------------------------- claim ledger
# F-025. The machine detects and holds; it never decides. Every function below
# is pure and stdlib — the battery calls them directly.

CLAIM_COLUMNS = ("id", "claim", "valid", "qty", "about", "source", "prov", "state")
CLAIM_HEADING = "## Claims"
PROVENANCES = ("GIVEN", "ELICITED", "DERIVED", "RULING", "IMPORTED", "DECLARED")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
OWNS_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}/[a-z0-9][a-z0-9-]{0,63}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOC_PAGE_RE = re.compile(r"^p=(\d+)@(\d+)-(\d+)$")
LOC_LINE_RE = re.compile(r"^L(\d+)-(\d+)$")
LOC_CELL_RE = re.compile(r"^Sheet[^!]+![A-Z]+\d+$")
# F-031. How far a source has been read, in the unit its locators address.
EXTRACTED_THROUGH_RE = re.compile(r"^(?:complete|p=(\d+)|L(\d+))$")

# Unit conventions, documented in templates.md. effort in person-days
# (8h day, 5d week, 21d month); duration in calendar days; cost within ONE
# currency (no exchange rates offline); count unit-matched.
QTY_UNITS = {
    "effort":   {"h": 0.125, "d": 1.0, "w": 5.0, "mo": 21.0, "fte-mo": 21.0},
    "duration": {"h": 1.0 / 24, "d": 1.0, "w": 7.0, "mo": 30.0},
}


def kb_qty_norm(text):
    """'12000 EUR cost' -> ('cost', 12000.0, 'EUR') or None for '-'.

    Raises ValueError on anything else: a malformed quantity must be a finding,
    never a silently-ignored cell.
    """
    text = (text or "").strip()
    if text in ("", "-"):
        return None
    parts = text.split()
    if len(parts) != 3:
        raise ValueError("qty must be '<value> <unit> <kind>' or '-': %r" % text)
    value, unit, kind = parts
    try:
        value = float(value)
    except ValueError:
        raise ValueError("qty value is not a number: %r" % text)
    if kind not in ("effort", "cost", "duration", "count"):
        raise ValueError("qty kind must be effort/cost/duration/count: %r" % text)
    if kind in QTY_UNITS and unit not in QTY_UNITS[kind]:
        raise ValueError("unknown %s unit %r (known: %s)"
                         % (kind, unit, "/".join(sorted(QTY_UNITS[kind]))))
    return kind, value, unit


def kb_qty_key(text):
    """The id component: 'cost:12000:EUR', or '' when the row carries no qty."""
    q = kb_qty_norm(text)
    if q is None:
        return ""
    kind, value, unit = q
    return "%s:%s:%s" % (kind, ("%g" % value), unit)


def kb_qty_sum(rows_qty):
    """Sum ('kind', value, unit) triples of ONE kind. Returns (total, unit).

    effort/duration normalise to days; cost sums within one currency and
    REFUSES a mixed-currency set; count requires one unit. Mixed kinds refuse.
    """
    triples = [kb_qty_norm(q) for q in rows_qty]
    triples = [t for t in triples if t]
    if not triples:
        return None
    kinds = {t[0] for t in triples}
    if len(kinds) > 1:
        raise ValueError("mixed qty kinds cannot sum: %s" % "/".join(sorted(kinds)))
    kind = triples[0][0]
    if kind in QTY_UNITS:
        total = sum(v * QTY_UNITS[kind][u] for _, v, u in triples)
        return total, "d"
    units = {t[2] for t in triples}
    if len(units) > 1:
        raise ValueError("mixed %s units cannot sum offline: %s"
                         % (kind, "/".join(sorted(units))))
    return sum(v for _, v, _ in triples), triples[0][2]


def kb_claim_id(source_path, locator, qty_key=""):
    """First 12 hex of sha256(path#locator#qty). Text excluded on purpose:
    an LLM re-extraction paraphrases; the location and the figure do not move."""
    payload = "%s#%s#%s" % (source_path, locator, qty_key)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


# F-047: bundling tells for the atomicity note in kb_check_claims. Literal
# substrings, deliberately few and conservative: the note is a hint, and a
# noisy hint trains readers to skip notes. Field-calibrated on the motivating
# reviewer-comment shape ("states X, that Y, and that Z").
KB_BUNDLE_HINTS = (", and that ", "; ", ", while ", " and also ")

# F-080: `about` holds relations joined by ';', and one reserved predicate whose
# target is the Standalone ANALYSIS recording a deferred fix of code that does
# not yet honor the claim. The mark has no reverse direction: nothing lists,
# counts or selects claims by it -- only the claim checks and export read it.
KB_NOT_HONORED = "not-yet-honored-by"
KB_ABOUT_RE = re.compile(r"^([a-z0-9-]+) -> ([a-z0-9-]+)$")
KB_NOT_HONORED_RE = re.compile(r"^%s -> ((?:ANALYSIS|SHADOW)_[A-Za-z0-9_-]+)$"
                               % KB_NOT_HONORED)


def kb_about_parts(cell):
    """The ';'-joined parts of an `about` cell; [] for '-' or empty."""
    if cell.strip() in ("", "-"):
        return []
    return [part.strip() for part in cell.split(";")]


def kb_unquote(value):
    """Strip ONE pair of wrapping YAML quotes (then re-strip whitespace).
    load_frontmatter keeps values verbatim by design; paths with spaces force
    quoting, so value-consuming readers unquote at the point of use. Field
    defect 2026-08-28: 102 false dangling original_path warns on one real
    corpus, and a quoted supersedes: would silently MISS the supersession."""
    v = (value or "").strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"):
        return v[1:-1].strip()
    return v


def frontmatter_date(meta):
    """A note's or a sidecar's `date:` as `YYYY-MM-DD`, or None (F-073).
    Quotes stripped, a datetime suffix tolerated, an impossible date refused --
    the one parser behind orient's recency probe and any chronology reader."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})", kb_unquote((meta or {}).get("date")))
    if not m:
        return None
    try:
        import datetime as _dt
        _dt.date.fromisoformat(m.group(1))
    except ValueError:
        return None
    return m.group(1)


def kb_parse_scope(text):
    """'-' | 'from X' | 'until X' | 'from X until Y' | 'if <cond>' ->
    ('always',) | ('window', from, until) | ('if', cond). Raises on junk."""
    text = (text or "").strip()
    if text in ("", "-"):
        return ("always",)
    if text.startswith("if "):
        return ("if", text[3:].strip())
    m = re.match(r"^(?:from (\S+))?\s*(?:until (\S+))?$", text)
    if not m or (m.group(1) is None and m.group(2) is None):
        raise ValueError("valid must be '-', 'from X', 'until X', "
                         "'from X until Y' or 'if <cond>': %r" % text)
    lo, hi = m.group(1), m.group(2)
    for d in (lo, hi):
        if d is not None and not DATE_RE.match(d):
            raise ValueError("scope dates are YYYY-MM-DD: %r" % text)
    return ("window", lo, hi)


def kb_scopes_overlap(a, b):
    """Half-open windows: `from` inclusive, `until` exclusive — so
    'until 2026-03-01' and 'from 2026-03-01' are DISJOINT. 'if' conditions are
    free text, undecidable, therefore treated as overlapping everything."""
    sa, sb = kb_parse_scope(a), kb_parse_scope(b)
    if sa[0] == "if" or sb[0] == "if" or sa[0] == "always" or sb[0] == "always":
        return True
    _, alo, ahi = sa
    _, blo, bhi = sb
    lo = max(alo or "0000-00-00", blo or "0000-00-00")
    hi = min(ahi or "9999-99-99", bhi or "9999-99-99")
    return lo < hi


def kb_parse_claims(text):
    """Rows of the `## Claims` table -> (rows, errors).

    Exact arity in BOTH directions: a short row and a long row both error —
    never padded, never truncated. (The mkt find_table pattern this copies
    tolerates a ragged tail; here a stray `|` in a hostile cell must be loud.)
    Each row: dict with CLAIM_COLUMNS keys + '_line' (1-based, for findings).
    """
    rows, errors = [], []
    lines = text.split("\n")
    try:
        start = next(i for i, ln in enumerate(lines)
                     if ln.strip() == CLAIM_HEADING)
    except StopIteration:
        return [], []
    header_seen = False
    for i in range(start + 1, len(lines)):
        ln = lines[i].strip()
        if ln.startswith("## "):
            break
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if not header_seen:
            header_seen = True          # header row
            if [c.lower() for c in cells] != list(CLAIM_COLUMNS):
                errors.append((i + 1, "claim table header must be exactly: "
                               + " | ".join(CLAIM_COLUMNS)))
                return [], errors
            continue
        if set(ln) <= {"|", "-", " ", ":"}:
            continue                    # separator row
        if len(cells) != len(CLAIM_COLUMNS):
            errors.append((i + 1, "claim row has %d cells, expected %d "
                           "(a '|' inside a cell must be escaped)"
                           % (len(cells), len(CLAIM_COLUMNS))))
            continue
        row = dict(zip(CLAIM_COLUMNS, cells))
        row["_line"] = i + 1
        rows.append(row)
    return rows, errors


def kb_fill_ids(text):
    """Fill empty id cells from source#locator#qty. The byte diff is confined
    to id cells: everything else comes back verbatim (TL-T6)."""
    lines = text.split("\n")
    rows, _ = kb_parse_claims(text)
    for row in rows:
        if row["id"]:
            continue
        src = row["source"].split(";")[0].strip()
        if "#" not in src:
            continue
        path, loc = src.rsplit("#", 1)
        try:
            qk = kb_qty_key(row["qty"])
        except ValueError:
            continue
        new_id = kb_claim_id(path, loc, qk)
        ln = lines[row["_line"] - 1]
        head, rest = ln.split("|", 2)[0], ln.split("|", 2)[2]
        first_cell = ln.split("|", 2)[1]
        lines[row["_line"] - 1] = "%s|%s|%s" % (
            head, first_cell.replace(first_cell.strip() or "\x00", new_id)
            if first_cell.strip() else " " + new_id + " ", rest)
    return "\n".join(lines)


def _note_frontmatter(root, rel):
    """The frontmatter that DECLARES the cited file, and the path it came from.

    A corpus artifact carries none of its own: `given/x.txt` is bytes, and what
    says how those bytes were obtained is the `x.txt.meta.md` sidecar beside it.
    Resolving the cited path alone returned `{}` for such a file -- which the
    caller cannot tell apart from "resolved, field absent" -- and that made
    DERIVED, RULING and IMPORTED impossible for every claim citing `given/`.

    Sidecar FIRST when one exists, the cited file otherwise. Not "non-.md ->
    sidecar": a verbatim `.md` source stored in `given/` is declared by its
    sidecar exactly like a `.txt` extraction, and reading its own frontmatter
    would read the SOURCE's, which says nothing about how it was extracted. A
    `corpus/notes/*.md` note has no sidecar and still resolves to its own.

    Returns `(meta, label)`. The label names the file actually read, so a
    finding can say where it looked instead of sending the reader to the wrong
    file -- the same defect this release fixes in the duplicate-id message.
    """
    base = sdlc_core.confine_under(root, rel)
    if base is None or base == root.resolve():
        # None: the path escapes the docs root, and the source loop said so.
        # Equal to the root: an empty or dot-only path cell (a source written
        # `#L1-2`, with no file before the locator). Forming a sidecar name
        # from that would step back OUT of the root through `base.parent` and
        # read `<docs-root>.meta.md` -- outside the tree this helper confines.
        return None, rel
    if not base.is_file():
        # The cited file is gone. Its sidecar may still be lying there, but a
        # claim on a missing artifact is already an error from the source loop,
        # and answering from an orphan sidecar would add a second finding about
        # a file that is not there.
        return None, rel
    side = base.parent / (base.name + ".meta.md")
    if side.is_file():
        return (sdlc_core.load_frontmatter(
            sdlc_core.read_text(side).splitlines()) or {}, rel + ".meta.md")
    return (sdlc_core.load_frontmatter(
        sdlc_core.read_text(base).splitlines()) or {}, rel)


def _kb_pointer_resolves(p):
    """A recorded pointer resolves when it names a FILE we can stat.

    `is_file()` and not `exists()`: `original_path` names a document, so a
    directory that happens to sit at that path is not the original. Any OSError
    is "does not resolve" and never a traceback -- the field points OUTSIDE the
    docs root by design, so the validator has to survive whatever lives there
    (an unreadable parent on a network vault, a name too long, a reparse point).
    """
    try:
        return p.is_file()
    except OSError:
        return False


def _kb_original_candidates(op, root):
    """Every place a recorded `original_path` could legitimately be, in order.

    `Path.is_absolute()` is NOT the test, and using it was a real defect: on
    Windows a rooted-but-driveless path -- `/vault/manuals/xyz.pdf`, the exact
    form this project's own templates print -- is not absolute, so it was
    joined under the docs root and silently rewritten onto the docs root's
    DRIVE. That produced a warning quoting a path nobody wrote, and could hide
    a genuinely dangling pointer behind a file that happened to exist there.
    Anything EITHER platform calls rooted is now taken as written; only a
    genuinely relative pointer is joined.

    A relative pointer is tried against the docs root's parent (the project
    root in the standard layout) and against the docs root itself, because
    `--root` and `migrate` both allow a docs root that does not sit directly
    under the project root.
    """
    raw = (op or "").strip()
    forms = [raw]
    if "\\" in raw:
        # A path authored on Windows and read anywhere. Tried as a SECOND form,
        # never instead of the first: a backslash is a legal character in a
        # POSIX filename, and rewriting it unconditionally invented a path.
        forms.append(raw.replace("\\", "/"))
    out, seen = [], set()
    for f in forms:
        cands = ([Path(f)] if (ntpath.isabs(f) or posixpath.isabs(f))
                 else [root.parent / f, root / f])
        for c in cands:
            if str(c) not in seen:
                seen.add(str(c))
                out.append(c)
    return out


def kb_check_claims(root):
    """All mechanical claim checks over topics/*.md. Returns (errors, warnings,
    notes) as message lists. Findings only — never per-node status lines."""
    errors, warnings, notes = [], [], []
    topics = root / "topics"
    if not topics.is_dir():
        return errors, warnings, notes
    all_ids = {}     # id -> "file:line"
    all_rows = {}    # id -> (row, rel)
    # Frontmatter is now resolved for every row, GIVEN included, so a ledger
    # citing one artifact from 80 rows would otherwise stat and decode that
    # artifact's sidecar 80 times. Keyed by the cited path, per run.
    fm_cache = {}

    def _declaring_frontmatter(rel):
        if rel not in fm_cache:
            fm_cache[rel] = _note_frontmatter(root, rel)
        return fm_cache[rel]
    # F-069: the same per-run memo for the source paths themselves -- each
    # distinct path is resolved and stat'ed once, and each cited extraction
    # read once (loc_cache, owned here, dropped when this call returns).
    src_cache = {}
    loc_cache = {}

    def _resolved(path_s):
        if path_s not in src_cache:
            t = sdlc_core.confine_under(root, path_s)
            src_cache[path_s] = (t, t is not None and t.is_file())
        return src_cache[path_s]
    per_file_rows = []
    marked = []      # (where, row, [ANALYSIS_ targets]) -- F-080
    for p in sorted(topics.glob("*.md")):
        rel = "topics/" + p.name
        text = sdlc_core.read_text(p)
        rows, perrs = kb_parse_claims(text)
        for line, msg in perrs:
            errors.append("%s:%d: %s" % (rel, line, msg))
        per_file_rows.append((rel, rows))
        for row in rows:
            where = "%s:%d" % (rel, row["_line"])
            # --- source: resolve, confine, span-check ---
            sources = [s.strip() for s in row["source"].split(";") if s.strip()]
            if not sources:
                errors.append("%s: claim has no source" % where)
                continue
            first = sources[0]
            for src in sources:
                if "#" not in src:
                    errors.append("%s: source %r has no locator" % (where, src))
                    continue
                path_s, loc = src.rsplit("#", 1)
                target, is_file = _resolved(path_s)
                if target is None:
                    errors.append("%s: source %r escapes the docs root" % (where, src))
                    continue
                if not is_file:
                    errors.append("%s: source %r does not resolve — a claim whose "
                                  "origin cannot be reopened is model knowledge"
                                  % (where, src))
                    continue
                if not kb_corpus_file(posixpath.normpath(path_s.replace("\\", "/"))):
                    # F-102: the source travels with the claim, and only corpus
                    # files land in a receiving project.
                    warnings.append("%s: source %r is not a corpus file -- every "
                                    "source enters the corpus first (distillation.md "
                                    "§1): bring it into corpus/given/ and cite it "
                                    "there; for a guide, cite the given/ artifact it "
                                    "was distilled from, or do not hold the statement "
                                    "as a claim" % (where, src))
                kb_check_locator(target, loc, where, errors, loc_cache)
            # --- provenance ---
            prov = row["prov"]
            # Resolved ONCE, for every provenance: the non-GIVEN classes read it
            # for their required field, and GIVEN reads it to notice that the
            # artifact declares a weaker chain than the row claims.
            meta, meta_where = (None, "")
            if "#" in first:
                meta, meta_where = _declaring_frontmatter(first.rsplit("#", 1)[0])
            # F-084: a declaration (a document this project SENT) can never pass
            # for evidence, nor evidence for a declaration -- checked on EVERY
            # source position, because corroboration appends sources to a row.
            declared_srcs = []
            for src in sources:
                if "#" not in src:
                    continue
                path_s = src.rsplit("#", 1)[0]
                if _resolved(path_s)[1]:
                    smeta, swhere = _declaring_frontmatter(path_s)
                    if ((smeta or {}).get("provenance") or "").strip().upper() == "DECLARED":
                        declared_srcs.append((path_s, smeta, swhere))
            if prov == "DECLARED":
                decl_paths = set(d[0] for d in declared_srcs)
                for src in sources:
                    path_s = src.rsplit("#", 1)[0] if "#" in src else src
                    if not _resolved(path_s)[1]:
                        continue  # unresolvable source already reported
                    if not path_s.startswith("corpus/given/") or path_s not in decl_paths:
                        errors.append("%s: DECLARED row cites %s, which is not a "
                                      "corpus/given/ artifact whose sidecar says "
                                      "'provenance: DECLARED' -- a declaration rests "
                                      "only on the document that was sent" % (where, path_s))
                for path_s, smeta, swhere in declared_srcs:
                    if not (smeta.get("recipient") or "").strip():
                        errors.append("%s: DECLARED source (%s) carries no "
                                      "'recipient:' -- a declaration names to whom it "
                                      "was made" % (where, swhere))
            elif declared_srcs:
                errors.append("%s: prov %s, but %s declares 'provenance: DECLARED' -- "
                              "a document this project sent is a declaration, not "
                              "evidence: file the row as DECLARED on that artifact "
                              "alone (a declaration never corroborates another row)"
                              % (where, prov, declared_srcs[0][2]))
            if prov not in PROVENANCES:
                errors.append("%s: prov %r not in %s" % (where, prov, "/".join(PROVENANCES)))
            elif prov in ("DERIVED", "RULING", "ELICITED", "IMPORTED"):
                if meta is None:
                    pass  # unresolvable source already reported
                elif prov == "DERIVED" and not meta.get("derived_from"):
                    errors.append("%s: DERIVED claim's source (%s) carries no "
                                  "'derived_from:' — model knowledge disguised as "
                                  "a source" % (where, meta_where))
                elif prov == "RULING" and meta.get("imported_from"):
                    # F-083: relabelling an imported row RULING would make another
                    # owner's note carry a decision here. Ratifying is deciding:
                    # a note of your own, with your own basis.
                    errors.append("%s: RULING source (%s) names a foreign origin "
                                  "(imported_from: %s) — another project's note "
                                  "cannot carry your ruling. Write your own note "
                                  "with your own 'basis:' and put the RULING on it "
                                  "(portability.md §4)"
                                  % (where, meta_where, meta.get("imported_from")))
                elif prov == "RULING" and not meta.get("basis"):
                    errors.append("%s: RULING source (%s) carries no 'basis:' — a "
                                  "preference is not a fact; no basis, no ruling"
                                  % (where, meta_where))
                elif prov == "IMPORTED" and not meta.get("imported_from"):
                    # F-030: IMPORTED exists so a foreign decision cannot pass for
                    # a local one. Without the origin the class says nothing and
                    # the row is a RULING with the label filed off.
                    errors.append("%s: IMPORTED source (%s) carries no "
                                  "'imported_from:' — the class exists to name "
                                  "whose decision this was; unnamed, it is a "
                                  "RULING in disguise" % (where, meta_where))
            elif prov == "GIVEN":
                # F-035: a row resting on an OCR, a transcription or a
                # translation is not the same evidence as one resting on a
                # deterministic text layer. The sidecar could say so only in
                # prose, and prose is not a check -- which is how three rows
                # whose evidence was a reading of an image passed as GIVEN.
                declared = ((meta or {}).get("provenance") or "").strip()
                if declared and declared.upper() not in ("GIVEN", "DECLARED"):
                    warnings.append(
                        "%s: prov GIVEN, but %s declares 'provenance: %s' — the "
                        "row reads as first-hand evidence and its artifact does "
                        "not. File the row at the provenance the chain actually "
                        "has, or correct the sidecar" % (where, meta_where, declared))
            # --- grammar cells ---
            try:
                kb_parse_scope(row["valid"])
            except ValueError as e:
                errors.append("%s: %s" % (where, e))
            try:
                qk = kb_qty_key(row["qty"])
            except ValueError as e:
                errors.append("%s: %s" % (where, e))
                qk = None
            marks = []
            for part in kb_about_parts(row["about"]):
                mark = KB_NOT_HONORED_RE.match(part)
                rel_m = KB_ABOUT_RE.match(part)
                if mark:
                    marks.append(mark.group(1))
                elif part.split(" -> ")[0].strip() == KB_NOT_HONORED:
                    errors.append("%s: about %r: '%s' needs an ANALYSIS_<name> "
                                  "target (Hybrid: SHADOW_<doc_key>, unversioned) -- the "
                                  "analysis or design that records the deferred "
                                  "fix" % (where, part, KB_NOT_HONORED))
                elif not rel_m:
                    errors.append("%s: about must be '<predicate> -> <slug>' "
                                  "parts joined by ';', or '-': %r" % (where, part))
            if marks:
                marked.append((where, row, marks))
            # --- atomicity hint (F-047): a row atomic as provenance can be
            # plural as meaning. Text cannot PROVE plurality, so this is a
            # note — never a warning or an error, never the exit code.
            hints = [h for h in KB_BUNDLE_HINTS if h in row["claim"]]
            if hints:
                notes.append("%s: claim text of %s reads like more than one "
                             "assertion (matched %s) — one row asserts one "
                             "thing; if it is a bundle, split it "
                             "(distillation.md section 3, reconciliation.md "
                             "section 'Splitting a bundled row'). Heuristic "
                             "only: a genuinely "
                             "single assertion needs no change"
                             % (where, row["id"] or "(id pending)",
                                ", ".join(repr(h) for h in hints)))
            # --- id: recompute, or note fill-pending ---
            if not row["id"]:
                notes.append("%s: id missing — fill-pending, run "
                             "'sdlc_check.py claim-id --fill %s'" % (where, rel))
            elif qk is not None and "#" in first:
                path_s, loc = first.rsplit("#", 1)
                expect = kb_claim_id(path_s, loc, qk)
                if row["id"] != expect:
                    errors.append("%s: id %s does not recompute from its first "
                                  "source (+qty) — expected %s; the text may be "
                                  "corrected freely, the provenance may not be "
                                  "moved silently" % (where, row["id"], expect))
            if row["id"]:
                if row["id"] in all_ids:
                    # F-035: one message served two different defects. Same id
                    # with the SAME text is a copied row. Same id with DIFFERENT
                    # text is a collision: kb_claim_id hashes path#locator#qty
                    # and excludes the text on purpose, so two distinct
                    # assertions about one span cannot be told apart. The source
                    # and qty do NOT discriminate -- the id already implies them.
                    prev_row = all_rows[row["id"]][0]

                    def _cell(r, k):
                        return (r[k] or "").strip()

                    def _first_src(r):
                        return (r["source"] or "").split(";")[0].strip()

                    same_text = _cell(prev_row, "claim") == _cell(row, "claim")
                    same_span = (_first_src(prev_row) == _first_src(row)
                                 and _cell(prev_row, "qty") == _cell(row, "qty"))
                    if same_text:
                        errors.append("%s: duplicate id %s (also at %s) — uniqueness "
                                      "is global across topics/" % (where, row["id"],
                                                                    all_ids[row["id"]]))
                    elif same_span:
                        # F-047: recommending a merge here was a trap — merging
                        # distinct assertions manufactures a bundled row, trading
                        # this mechanical error for a semantic one no check sees.
                        errors.append(
                            "%s: id %s collides with the row at %s — two "
                            "DIFFERENT rows cite the same span with the same "
                            "qty, and the id function cannot separate them (it "
                            "hashes path#locator#qty and excludes the text on "
                            "purpose). Narrow each locator to the sub-span that "
                            "carries its own assertion — narrow spans make "
                            "atomic rows id-distinct (on a stored .txt, "
                            "p=<page>@<a>-<b> reaches below a line). Merge ONLY "
                            "if the two rows state the same single assertion; "
                            "merging distinct assertions trades this mechanical "
                            "error for a semantic one no check can see — do not "
                            "edit the qty to break the tie"
                            % (where, row["id"], all_ids[row["id"]]))
                    else:
                        # Same id, different text AND different span: the id
                        # cannot have been computed from both rows, so it was
                        # hand-typed or left stale after a source was repointed.
                        # Saying "they cite the same span" here would name a
                        # cause that is provably not this one.
                        errors.append(
                            "%s: id %s is also on the row at %s, which cites a "
                            "different span — the id was not computed from this "
                            "row (hand-typed, or left stale after its source "
                            "moved). Run 'sdlc_check.py claim-id --fill %s'"
                            % (where, row["id"], all_ids[row["id"]], rel))
                else:
                    all_ids[row["id"]] = where
                    all_rows[row["id"]] = (row, rel)
    # --- state machine integrity, global ---
    for _, rows in per_file_rows:
        for row in rows:
            if not row["id"]:
                continue
            where = all_ids.get(row["id"], row["id"])
            state = row["state"]
            if state == "OK":
                continue
            kind, targets = _kb_states(state)
            if not kind:
                errors.append("%s: state must be OK, 'CONTESTED <id>[,..]', "
                              "'SUPERSEDED <id>[,..]' or 'DIVERGES <id>[,..]': %r"
                              % (where, state))
                continue
            row_decl = _kb_is_declared(row)
            if kind == "DIVERGES" and not row_decl:
                errors.append("%s: DIVERGES on a %s row -- only a DECLARED row "
                              "diverges; two sources that disagree are CONTESTED"
                              % (where, row["prov"].strip() or "?"))
                continue
            for t in targets:
                other = all_rows.get(t)
                if other is None:
                    errors.append("%s: %s points at id %s which resolves to no row "
                                  "— deleting one side of a disagreement breaks "
                                  "the check, it does not clean up" % (where, kind, t))
                    continue
                orow, _ = other
                if kind == "DIVERGES":
                    if _kb_is_declared(orow):
                        errors.append("%s: DIVERGES points at %s, a DECLARED row -- a "
                                      "declaration diverges from the ledger, never from "
                                      "another declaration (two sends that disagree "
                                      "are CONTESTED)" % (where, t))
                    elif orow["state"].startswith("SUPERSEDED"):
                        errors.append("%s: DIVERGES points at SUPERSEDED row %s -- "
                                      "re-judge the declaration against its successor"
                                      " (OK if it now agrees)" % (where, t))
                    continue
                if kind in ("SUPERSEDED", "CONTESTED") and row_decl != _kb_is_declared(orow):
                    errors.append("%s: %s %s across a declaration -- a declaration is "
                                  "superseded only by a later declaration and never "
                                  "settles or contests a fact; a declaration that "
                                  "contradicts the ledger is DIVERGES"
                                  % (where, kind, t))
                    continue
                if kind == "SUPERSEDED" and orow["prov"] == "IMPORTED":
                    # F-030, owner ruling 2026-08-03: knowledge crosses a project
                    # boundary, authority does not. An IMPORTED row carries another
                    # owner's decision; letting it supersede a local row would make
                    # that decision binding here without anyone here granting it.
                    # Ratify first (F-083): a note of your own with your own basis,
                    # a RULING row on it, and every row contested with the imported
                    # one SUPERSEDED by that row.
                    errors.append("%s: SUPERSEDED by %s, which is IMPORTED — a "
                                  "foreign decision cannot settle a local row. "
                                  "Ratify it: your own note with your own "
                                  "'basis:', a RULING row on it, and every row "
                                  "CONTESTED with %s SUPERSEDED by that row"
                                  % (where, t, t))
                if kind == "CONTESTED":
                    if orow["state"].startswith("SUPERSEDED"):
                        errors.append("%s: CONTESTED points at SUPERSEDED row %s — "
                                      "the set must be rewritten when a member is "
                                      "superseded" % (where, t))
                    elif not (orow["state"].startswith("CONTESTED")
                              and row["id"] in orow["state"]):
                        errors.append("%s: CONTESTED is not symmetric — %s does not "
                                      "name %s back; one flipped cell must never "
                                      "silently end a disagreement"
                                      % (where, t, row["id"]))
    kb_check_marks(root, marked, per_file_rows, errors)
    return errors, warnings, notes


def kb_check_marks(root, marked, per_file_rows, errors):
    """F-080: each not-yet-honored mark names an ANALYSIS that exists in this
    project and cites the claim id -- or the id of a row this claim succeeds,
    since supersession copies the mark and edits no analysis. F-081: a Hybrid
    mark names SHADOW_<doc_key>, and the newest shadow of that key is read."""
    if not marked:
        return
    preds = {}       # successor id -> ids it supersedes
    for _, rows in per_file_rows:
        for row in rows:
            m = re.match(r"^SUPERSEDED ([0-9a-f, ]+)$", row["state"])
            if row["id"] and m:
                for t in [x.strip() for x in m.group(1).split(",") if x.strip()]:
                    preds.setdefault(t, set()).add(row["id"])
    texts = {}
    for where, row, targets in marked:
        ids, todo = set(), [row["id"]] if row["id"] else []
        while todo:
            cid = todo.pop()
            if cid not in ids:
                ids.add(cid)
                todo.extend(preds.get(cid, ()))
        for target in targets:
            if target not in texts:
                texts[target] = _kb_mark_target(root, target)
            rel, text, stray = texts[target]
            if text is None and target.startswith("SHADOW_"):
                errors.append("%s: %s -> %s: no %s in this project%s. Export the "
                              "shadow from the accepted devPNT version, or remove "
                              "the marker if it did not come from this project -- "
                              "it describes its origin's code"
                              % (where, KB_NOT_HONORED, target, rel,
                                 " (%s is not named _vX.Y)" % stray if stray else ""))
            elif text is None:
                errors.append("%s: %s -> %s: no %s in this project. Remove the "
                              "marker if it did not come from this project -- it "
                              "describes its origin's code" % (where, KB_NOT_HONORED,
                                                              target, rel))
            elif ids and not any(re.search(r"(?<![0-9a-f])%s(?![0-9a-f])" % cid, text)
                                 for cid in ids):
                errors.append("%s: %s does not cite claim %s -- the analysis or "
                              "design that records a deferred fix cites the id it "
                              "defers"
                              % (where, rel, row["id"]))


def _kb_mark_target(root, target):
    """(rel, text or None, stray name or None) for a marker target. ANALYSIS_x
    is solutions/x.md; SHADOW_k is the newest solutions/SHADOW_k_vX.Y.md, and
    when none exists a file of the same exact key with another suffix is
    reported as the stray that was not read (F-081)."""
    if not target.startswith("SHADOW_"):
        rel = "solutions/%s.md" % target
        path = sdlc_core.confine_under(root, rel)
        return rel, (sdlc_core.read_text(path)
                     if path is not None and path.is_file() else None), None
    key = target[len("SHADOW_"):]
    sol = sdlc_core.confine_under(root, "solutions")
    path = sdlc_core.newest_shadow(sol, key) if sol is not None else None
    if path is not None and sdlc_core.confine_under(root, "solutions/" + path.name):
        return "solutions/" + path.name, sdlc_core.read_text(path), None
    stray = sdlc_core.stray_shadow(sol, key) if sol is not None else None
    return "solutions/SHADOW_%s_v<X.Y>.md" % key, None, stray


def kb_drop_marks(text):
    """(text, dropped): the topic text with every not-yet-honored part removed
    from claim rows' `about` cells. Every other byte is kept -- other cells keep
    their spacing, other lines are untouched (F-080: a bundle describes no code)."""
    rows, _ = kb_parse_claims(text)
    lines = text.split("\n")
    col = 1 + CLAIM_COLUMNS.index("about")
    dropped = False
    for row in rows:
        parts = kb_about_parts(row["about"])
        keep = [p for p in parts if not KB_NOT_HONORED_RE.match(p)]
        if len(keep) == len(parts):
            continue
        # The parser strips the pipes at both ends, so a row with no trailing
        # pipe is legal: counted from the left, the about cell sits at `col`
        # either way.
        segs = lines[row["_line"] - 1].split("|")
        if len(segs) not in (len(CLAIM_COLUMNS) + 1, len(CLAIM_COLUMNS) + 2):
            continue
        segs[col] = " %s " % ("; ".join(keep) or "-")
        lines[row["_line"] - 1] = "|".join(segs)
        dropped = True
    return "\n".join(lines), dropped


def _kb_is_declared(row):
    return (row.get("prov") or "").strip().upper() == "DECLARED"


def kb_has_declarations(selected):
    """Whether any selected topic holds a DECLARED row -- a yes/no for export's
    line, never a count (the same rule as F-080's dropped-marker line)."""
    return any(_kb_is_declared(r) for _p, _t, rows in selected.values() for r in rows)


def kb_drop_declarations(text):
    """The topic text without its DECLARED rows (F-084: a declaration is this
    project's commitment to its recipient and stays here). Every other line is
    kept byte for byte. Closed by construction: check refuses any pointer from
    a non-DECLARED row at a DECLARED one, so nothing left behind points at a
    dropped row."""
    rows, _ = kb_parse_claims(text)
    gone = set(r["_line"] for r in rows if _kb_is_declared(r))
    if not gone:
        return text
    return "\n".join(ln for i, ln in enumerate(text.split("\n"), 1) if i not in gone)


def kb_check_locator(target, loc, where, errors, cache=None):
    """A locator must address an existing span of the stored bytes.

    `cache` is an optional dict the CALLER owns for one run (F-069): keyed by
    the path actually read, it holds only what the checks compare against --
    page lengths, a line count, or False for a missing extraction -- never the
    text. Findings are still appended per call, so per row. Without it, every
    call reads the file, as before."""
    m = LOC_PAGE_RE.match(loc)
    if m:
        page, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a >= b:
            errors.append("%s: locator %r has an empty span" % (where, loc))
            return
        # offsets address the stored extraction (<stem>.txt beside the original)
        ext = target if target.suffix == ".txt" else target.with_suffix(".txt")
        key = ("p", ext)
        if cache is None or key not in cache:
            lengths = ([len(pg) for pg in sdlc_core.read_text(ext).split("\f")]
                       if ext.is_file() else False)
            if cache is not None:
                cache[key] = lengths
        else:
            lengths = cache[key]
        if lengths is False:
            errors.append("%s: no stored extraction %s for locator %r — offsets "
                          "must address kept bytes" % (where, ext.name, loc))
            return
        if page < 1 or page > len(lengths):
            errors.append("%s: locator %r addresses page %d of %d" %
                          (where, loc, page, len(lengths)))
        elif b > lengths[page - 1]:
            errors.append("%s: locator %r spans past the end of page %d "
                          "(%d chars)" % (where, loc, page, lengths[page - 1]))
        return
    m = LOC_LINE_RE.match(loc)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if a > b or a < 1:
            errors.append("%s: locator %r has an invalid line range" % (where, loc))
            return
        key = ("L", target)
        if cache is None or key not in cache:
            n = sdlc_core.read_text(target).count("\n") + 1
            if cache is not None:
                cache[key] = n
        else:
            n = cache[key]
        if b > n:
            errors.append("%s: locator %r spans past line %d" % (where, loc, n))
        return
    if not LOC_CELL_RE.match(loc):
        errors.append("%s: locator %r matches no known form "
                      "(p=<n>@<a>-<b> / L<a>-<b> / Sheet<s>!<cell>)" % (where, loc))


def kb_anchor_pattern(phrase, ignore_case=False):
    """A phrase, compiled so it survives the line wraps an extraction introduces.

    Every run of whitespace in the phrase becomes `\\s+`: a PDF extraction breaks
    phrases mid-line, so a literal space matches nothing while a probe that
    pretty-prints collapsed whitespace shows the phrase intact. That gap cost a
    field user two full generation rounds."""
    tokens = [t for t in re.split(r"\s+", phrase.strip()) if t]
    if not tokens:
        return None
    body = r"\s+".join(re.escape(t) for t in tokens)
    return re.compile(body, re.IGNORECASE if ignore_case else 0)


def kb_resolve_anchor(target, phrase, ignore_case=False, page=None):
    """Locate a phrase in stored bytes and return [(locator, context), ...].

    The stored form decides the locator form: form-feeds mean paged bytes and
    offsets are counted inside the page, exactly as `kb_check_locator` reads
    them; otherwise line numbers. Every locator produced here is re-verified with
    that same checker before it is returned, so this can never emit a span its
    own validator would reject."""
    rx = kb_anchor_pattern(phrase, ignore_case)
    if rx is None:
        return []
    # Read what the checker will read: for a non-text original the stored
    # extraction beside it holds the bytes offsets address. `target` stays as
    # given, because that is the path the claim's `source` cell will carry and
    # therefore the path the round-trip below must verify.
    ext = target if target.suffix == ".txt" else target.with_suffix(".txt")
    text = sdlc_core.read_text(ext if ext.is_file() else target)
    hits = []
    if "\f" in text:
        for idx, body in enumerate(text.split("\f"), start=1):
            if page is not None and idx != page:
                continue
            for m in rx.finditer(body):
                hits.append(("p=%d@%d-%d" % (idx, m.start(), m.end()),
                             body[max(0, m.start() - 40):m.end() + 40]))
    else:
        lines = text.splitlines()
        starts, pos = [], 0
        for ln in lines:
            starts.append(pos)
            pos += len(ln) + 1
        for m in rx.finditer(text):
            a = sum(1 for s in starts if s <= m.start())
            b = sum(1 for s in starts if s <= m.end() - 1)
            hits.append(("L%d-%d" % (a, b),
                         text[max(0, m.start() - 40):m.end() + 40]))
    verified = []
    for loc, ctx in hits:
        errs = []
        kb_check_locator(target, loc, "anchor", errs)
        if not errs:
            verified.append((loc, ctx))
    return verified


# ---------------------------------------------------------------- topic graph
# F-024. Findings only; the graph is held in memory, rebuilt per run.

def kb_load_topics(root):
    """topics/*.md -> {slug: meta+body info}. The files ARE the state."""
    nodes = {}
    topics = root / "topics"
    if not topics.is_dir():
        return nodes
    for p in sorted(topics.glob("*.md")):
        if p.name == "INDEX.md":
            continue
        meta = sdlc_core.load_frontmatter(sdlc_core.read_text(p).splitlines()) or {}
        slug = (meta.get("topic") or p.stem).strip()
        nodes[slug] = {"meta": meta, "file": "topics/" + p.name}
    return nodes


def _as_list(v):
    if v is None:
        return []
    if isinstance(v, str):
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            return [x.strip() for x in v[1:-1].split(",") if x.strip()]
        return [v] if v else []
    return list(v)


def kb_graph_check(root):
    """Integrity of the topic graph. Errors/warnings only — never a per-node
    status line (the work-management Non-Goal forbids the collected surface)."""
    errors, warnings = [], []
    nodes = kb_load_topics(root)
    if not nodes:
        return errors, warnings
    import difflib
    live = {s: n for s, n in nodes.items()
            if (n["meta"].get("status") or "").strip() != "SUPERSEDED"}

    def resolve(slug):
        """Follow tombstone redirects to a live slug, or None."""
        seen = set()
        while slug in nodes and slug not in seen:
            seen.add(slug)
            n = nodes[slug]
            if (n["meta"].get("status") or "").strip() == "SUPERSEDED":
                slug = (n["meta"].get("redirect_to") or "").strip()
                continue
            return slug
        return None

    owns_seen = {}
    for slug, n in nodes.items():
        rel = n["file"]
        if not SLUG_RE.match(slug):
            errors.append("%s: slug %r fails the grammar ^[a-z0-9][a-z0-9-]{0,63}$"
                          % (rel, slug))
        if (n["meta"].get("status") or "").strip() == "SUPERSEDED":
            tgt = (n["meta"].get("redirect_to") or "").strip()
            if not tgt or resolve(tgt) is None:
                errors.append("%s: tombstone redirect_to %r resolves to no live node"
                              % (rel, tgt))
            continue
        for parent in _as_list(n["meta"].get("parents")):
            if not SLUG_RE.match(parent):
                errors.append("%s: parent %r fails the slug grammar" % (rel, parent))
            elif resolve(parent) is None:
                errors.append("%s: parent %r resolves to no live node" % (rel, parent))
        for c in _as_list(n["meta"].get("owns")):
            if not OWNS_RE.match(c):
                errors.append("%s: owns entry %r fails the grammar "
                              "<slug>/<concept>" % (rel, c))
            elif c in owns_seen:
                errors.append("%s: concept %r owned twice (also by %s) — one owner "
                              "per concept" % (rel, c, owns_seen[c]))
            else:
                owns_seen[c] = rel
        rl = (n["meta"].get("related") or "").strip()
        if rl and resolve(rl) is None:
            errors.append("%s: related %r resolves to no live node" % (rel, rl))
    # cycles + reachability on primary parents, live nodes only
    roots = [s for s, n in live.items() if not _as_list(n["meta"].get("parents"))]
    for slug, n in live.items():
        seen = set()
        cur = slug
        while cur is not None:
            if cur in seen:
                errors.append("%s: cycle through %r — a detached ring is invisible "
                              "to descent forever" % (n["file"], cur))
                break
            seen.add(cur)
            parents = _as_list(live.get(cur, {}).get("meta", {}).get("parents")) \
                if cur in live else []
            cur = resolve(parents[0]) if parents else None
    if roots:
        reachable = set()
        frontier = list(roots)
        children = {}
        for s, n in live.items():
            for parent in _as_list(n["meta"].get("parents")):
                rp = resolve(parent)
                if rp:
                    children.setdefault(rp, []).append(s)
        while frontier:
            cur = frontier.pop()
            if cur in reachable:
                continue
            reachable.add(cur)
            frontier.extend(children.get(cur, []))
        for slug, n in live.items():
            if slug not in reachable and slug != "unplaced":
                errors.append("%s: unreachable from any root — descent is the only "
                              "retrieval path, so this node is lost, not odd"
                              % n["file"])
    # near-duplicate warning: catches listino/listini, not listino/pricing
    slugs = sorted(live)
    for i, a in enumerate(slugs):
        for b in slugs[i + 1:]:
            pa = _as_list(live[a]["meta"].get("parents"))
            pb = _as_list(live[b]["meta"].get("parents"))
            if pa and pa == pb and difflib.SequenceMatcher(None, a, b).ratio() > 0.85:
                warnings.append("%s and %s: same parents and >0.85 name similarity — "
                                "possible duplicate; the semantic case belongs to "
                                "the router evals" % (a, b))
    return errors, warnings


def kb_build_topic_index(root):
    """slug | description | parents | synonyms — a router, not a status board."""
    nodes = kb_load_topics(root)
    lines = ["# Topic Index", "",
             "<!-- GENERATED by sdlc_check.py index - do not edit by hand -->", "",
             "| topic | description | parents | synonyms |",
             "|---|---|---|---|"]
    for slug in sorted(nodes):
        n = nodes[slug]
        if (n["meta"].get("status") or "").strip() == "SUPERSEDED":
            continue
        lines.append("| %s | %s | %s | %s |" % (
            slug, (n["meta"].get("description") or "").strip(),
            ", ".join(_as_list(n["meta"].get("parents"))),
            ", ".join(_as_list(n["meta"].get("synonyms")))))
    return "\n".join(lines) + "\n"


def kb_parse_extracted_through(value):
    """('complete', None) | ('p', n) | ('L', n), or None when the value is not a
    coverage statement.

    Fail-closed on purpose: a field whose whole job is to be checkable must be
    checkable, so an unreadable value is an error rather than a silent pass."""
    m = EXTRACTED_THROUGH_RE.match((value or "").strip())
    if not m:
        return None
    if m.group(1):
        return "p", int(m.group(1))
    if m.group(2):
        return "L", int(m.group(2))
    return "complete", None


def kb_extraction_extent(artifact, kind):
    """How far the stored bytes go, in the unit `kind` — or None when nothing
    measurable is stored.

    Opens exactly the file `kb_check_locator` opens for that locator form: pages
    live in the stored extraction beside the original, lines in the artifact
    itself. Coverage is therefore measured against the same bytes a locator
    addresses, and a binary is never read as text (a .pdf with no extraction
    beside it is simply unmeasurable — the p= branch needs the .txt)."""
    if kind == "p":
        ext = artifact if artifact.suffix == ".txt" else artifact.with_suffix(".txt")
        if not ext.is_file():
            return None
        return len(sdlc_core.read_text(ext).split("\f"))
    if kind == "L":
        if not artifact.is_file():
            return None
        return sdlc_core.read_text(artifact).count("\n") + 1
    return None


def kb_coverage_cell(artifact, through):
    """The coverage fact for one corpus row.

    EVERY artifact gets one, including the finished ones: printing only the
    incomplete ones would turn this index into 'the set that is not current',
    which the Vision refuses (r9). It is a fact on an existing row, never a
    filter and never a sort key."""
    if not (through or "").strip():
        return "extraction not recorded"
    parsed = kb_parse_extracted_through(through)
    if parsed is None:
        return "extracted through %s (unreadable)" % through.strip()
    kind, n = parsed
    if kind == "complete":
        return "extracted through complete"
    total = kb_extraction_extent(artifact, kind)
    stated = ("p=%d" % n) if kind == "p" else ("L%d" % n)
    return "extracted through %s of %d" % (stated, total) if total \
        else "extracted through %s" % stated


def kb_build_corpus_index(root):
    """One row per corpus artifact, from sidecars and note frontmatter."""
    corpus = root / "corpus"
    lines = ["# Corpus Index", "",
             "<!-- GENERATED by sdlc_check.py index - do not edit by hand -->", ""]
    given = corpus / "given"
    if given.is_dir():
        lines.append("## given/")
        for meta_p in sorted(given.glob("*.meta.md")):
            meta = sdlc_core.load_frontmatter(sdlc_core.read_text(meta_p).splitlines()) or {}
            orig = meta_p.name[:-len(".meta.md")]
            if kb_is_tombstone(meta):
                lines.append("- `%s` — %s — withdrawn" % (
                    orig, (meta.get("date") or "undated")))
                continue
            sup = kb_unquote(meta.get("supersedes"))
            lines.append("- `%s` — %s%s — %s" % (
                orig, (meta.get("date") or "undated"),
                (" — supersedes `%s`" % sup) if sup else "",
                kb_coverage_cell(given / orig, meta.get("extracted_through"))))
    notes = corpus / "notes"
    if notes.is_dir():
        lines.append("")
        lines.append("## notes/")
        for p in sorted(notes.glob("*.md")):
            meta = sdlc_core.load_frontmatter(sdlc_core.read_text(p).splitlines()) or {}
            origin = (meta.get("origin") or
                      ("derived" if meta.get("derived_from") else
                       ("ruling" if meta.get("basis") else "unknown")))
            lines.append("- `%s` — %s" % (p.name, origin))
    return "\n".join(lines) + "\n"


def kb_cited_extents(root):
    """Per artifact file name, what the claim rows say about it: the highest page
    and the highest line any locator addresses (with the row that says so), and
    every row citing it. One walk of topics/, shared by the supersession and the
    coverage checks — two walks of the same tree for two questions is how the
    answers start disagreeing."""
    cited = {}
    topics = root / "topics"
    if not topics.is_dir():
        return cited
    for p in sorted(topics.glob("*.md")):
        for row in kb_parse_claims(sdlc_core.read_text(p))[0]:
            where = "topics/%s:%d" % (p.name, row["_line"])
            for src in row["source"].split(";"):
                src = src.strip()
                if not src:
                    continue
                path_s, loc = src.rsplit("#", 1) if "#" in src else (src, "")
                parts = Path(path_s.strip().replace("\\", "/")).parts
                if parts[-3:-1] != ("corpus", "given"):
                    # Keyed by file name, so a note sharing a name with an
                    # artifact would otherwise be attributed to it and inflate
                    # its extents. Both consumers here ask only about given/.
                    continue
                name = parts[-1]
                e = cited.setdefault(name, {"p": 0, "p_where": None,
                                            "L": 0, "L_where": None, "rows": []})
                e["rows"].append(where)
                m = LOC_PAGE_RE.match(loc.strip())
                if m and int(m.group(1)) > e["p"]:
                    e["p"], e["p_where"] = int(m.group(1)), where
                    continue
                m = LOC_LINE_RE.match(loc.strip())
                if m and int(m.group(2)) > e["L"]:
                    e["L"], e["L_where"] = int(m.group(2)), where
    return cited


def _kb_cited_for(cited, artifact_name):
    """Claims may cite the original or its stored extraction — both address the
    same bytes, so both count as citing this artifact."""
    names = [artifact_name]
    if not artifact_name.endswith(".txt"):
        names.append(Path(artifact_name).with_suffix(".txt").name)
    found = [cited[n] for n in names if n in cited]
    if not found:
        return None
    merged = dict(found[0])
    for e in found[1:]:
        for kind in ("p", "L"):
            if e[kind] > merged[kind]:
                merged[kind], merged[kind + "_where"] = e[kind], e[kind + "_where"]
        merged["rows"] = merged["rows"] + e["rows"]
    return merged


def kb_check_coverage(rel, artifact, through, facts, errors, warnings):
    """`extracted_through:` against the rows and against the stored bytes (F-031).

    Four outcomes, and the boundary between them is the whole point: claims with
    no field errors (an unfalsifiable 'done'); a field that contradicts the bytes
    or the rows errors; a field short of the end warns, because partial work is
    legal mid-ingestion; an artifact nobody extracted from stays silent.

    The limit, stated where the code is: nothing here proves a page was READ. A
    field advanced without extracting is invisible to any checker, since a page
    that asserts nothing legitimately yields no rows — that direction belongs to
    the ingestion review. What this buys is that the shortcut must be written
    down to pass."""
    if not through:
        if facts:
            errors.append("%s: claims cite this artifact and the sidecar has no "
                          "'extracted_through:' — how far a source was read is an "
                          "assertion like any other, and unstated 'I am finished' "
                          "cannot be falsified. Record it: 'p=<n>', 'L<n>', or "
                          "'complete' (first row at %s)" % (rel, facts["rows"][0]))
        return
    parsed = kb_parse_extracted_through(through)
    if parsed is None:
        errors.append("%s: extracted_through: %r is not a coverage statement — use "
                      "'complete', 'p=<n>' or 'L<n>'" % (rel, through))
        return
    kind, n = parsed
    if kind == "complete":
        return
    other = "L" if kind == "p" else "p"
    unit = "pages" if kind == "p" else "lines"
    total = kb_extraction_extent(artifact, kind)
    if facts and facts[other] and not facts[kind]:
        errors.append("%s: coverage is stated in %s while every claim addresses %s "
                      "(%s) — stated in the wrong unit it compares with nothing, "
                      "and nothing here is checkable"
                      % (rel, unit, "lines" if kind == "p" else "pages",
                         facts[other + "_where"]))
        return
    if total and n > total:
        errors.append("%s: extracted_through: %s, past the end of the stored bytes "
                      "(%d %s) — coverage cannot exceed what was stored"
                      % (rel, through, total, unit))
    elif total and n < total:
        warnings.append("%s: extracted through %s of %d %s — ingestion is incomplete "
                        "(legal mid-work: a source is finished when every page has "
                        "been read, not when enough rows exist)"
                        % (rel, through, total, unit))
    if facts and facts[kind] > n:
        reached = ("p=%d" % facts[kind]) if kind == "p" else ("L%d" % facts[kind])
        errors.append("%s: a claim addresses %s, past the declared coverage %s (%s) — "
                      "the sidecar and the rows contradict each other; one of the two "
                      "is wrong" % (rel, reached, through, facts[kind + "_where"]))


def kb_corpus_check(root):
    """Corpus integrity: digests, supersession, coverage, laundered notes.
    Findings only."""
    errors, warnings = [], []
    corpus = root / "corpus"
    if not corpus.is_dir():
        return errors, warnings
    cited = kb_cited_extents(root)
    superseded = set()
    given = corpus / "given"
    if given.is_dir():
        for meta_p in sorted(given.glob("*.meta.md")):
            meta = sdlc_core.load_frontmatter(sdlc_core.read_text(meta_p).splitlines()) or {}
            orig = given / meta_p.name[:-len(".meta.md")]
            rel = "corpus/given/" + orig.name
            if kb_is_tombstone(meta):
                # F-077: a withdrawn artifact keeps its record, never its bytes
                # nor a digest of them -- a digest of the secret-bearing bytes
                # beside a redacted successor tests password guesses offline.
                kept = [k for k in ("sha256", "original_sha256")
                        if (meta.get(k) or "").strip()]
                if kept:
                    errors.append("%s: withdrawn, yet its sidecar keeps %s -- "
                                  "a tombstone keeps no digest of the withdrawn "
                                  "bytes (distillation.md par.1)"
                                  % (rel, ", ".join(k + ":" for k in kept)))
                if orig.is_file():
                    errors.append("%s: withdrawn, yet its bytes are still here -- "
                                  "delete them" % rel)
                continue
            if not orig.is_file():
                errors.append("%s: sidecar exists but the original is gone" % rel)
                continue
            recorded = (meta.get("sha256") or "").strip()
            if recorded:
                actual = kb_sha256_bytes(orig)
                if actual != recorded:
                    errors.append("%s: raw-byte digest changed since ingest — "
                                  "given/ is never edited; this is the check, "
                                  "not a convention" % rel)
            # F-035: `original_sha256` is not verified because we do not hold
            # the bytes -- a limit stated out loud in distillation.md. That
            # reason does not extend to the PATH, which costs one exists(). A
            # corpus whose premise is "every provenance is a real file" cannot
            # let 16 sidecars go dangling behind a green run.
            op = kb_unquote(meta.get("original_path"))
            if op:
                cands = _kb_original_candidates(op, root)
                tried = [str(c) for c in cands]
                resolved = any(_kb_pointer_resolves(c) for c in cands)
                if not resolved:
                    warnings.append(
                        "%s: original_path %r does not resolve (tried %s) — the "
                        "extraction is intact, the pointer to the original is "
                        "not. A warning and not an error: a bundle carries "
                        "artifacts and sidecars, never the originals, so after "
                        "an import this dangles legitimately%s"
                        % (rel, _kb_mask_userinfo(op),
                           _kb_mask_userinfo(", ".join(tried)),
                           " -- a non-local identifier belongs in original_ref:, "
                           "which is recorded and never resolved"
                           if re.match(r"^[A-Za-z][A-Za-z0-9+.\-]+://", op) else ""))
            sup = kb_unquote(meta.get("supersedes"))
            if sup:
                superseded.add(sup)
                sup_side = given / (sup + ".meta.md")
                tomb = sup_side.is_file() and kb_is_tombstone(
                    sdlc_core.load_frontmatter(sdlc_core.read_text(sup_side).splitlines()))
                if not (given / sup).is_file() and not tomb:
                    warnings.append("%s: supersedes %r which is not in given/"
                                    % (rel, sup))
            kb_check_coverage(rel, orig,
                              (meta.get("extracted_through") or "").strip(),
                              _kb_cited_for(cited, orig.name), errors, warnings)
        # F-077: a file nobody declared -- or bytes a withdrawal left behind. A
        # stored extraction `<stem>.txt` beside a declared `<stem>.<ext>` is the
        # declared artifact's own (distillation.md par.1), not a stray.
        declared_stems = set(Path(m.name[:-len(".meta.md")]).stem
                             for m in given.glob("*.meta.md"))
        for p in sorted(given.iterdir()):
            if (p.is_file() and not p.name.endswith(".meta.md")
                    and not (given / (p.name + ".meta.md")).is_file()
                    and not (p.suffix == ".txt" and p.stem in declared_stems)):
                warnings.append("corpus/given/%s: no sidecar -- an artifact nobody "
                                "declared, or bytes a withdrawal left behind" % p.name)
        warnings.extend(_kb_same_text_warnings(root))
    notes = corpus / "notes"
    if notes.is_dir():
        for p in sorted(notes.glob("*.md")):
            meta = sdlc_core.load_frontmatter(sdlc_core.read_text(p).splitlines()) or {}
            if not (meta.get("derived_from") or meta.get("origin")
                    or meta.get("basis")):
                errors.append("corpus/notes/%s: neither 'derived_from:' nor "
                              "'origin:' nor 'basis:' — model knowledge disguised "
                              "as a source" % p.name)
    # claims resting on superseded originals (UC4), from the same single walk
    for name in sorted(superseded):
        for where in (cited.get(name) or {}).get("rows", []):
            warnings.append("%s: claim rests on %s, which a newer version "
                            "supersedes — re-verify or re-place" % (where, name))
    return errors, warnings


# ------------------------------------------------- credentials (F-077)
# A credential stored in given/ cannot be fixed in place: the digest check
# refuses the edit and git keeps the bytes. These shapes are written from the
# formats' own syntax (key=value lines, PEM headers, URL userinfo, bearer
# headers); no vendor key format is matched (distillation.md par.1 lists the
# declared false positives and false negatives). Findings carry line numbers
# and kinds, NEVER the value: the validator's output lands in logs and CI.

KB_CRED_PAIRS = {("api", "key"): "api-key", ("access", "key"): "access-key",
                 ("private", "key"): "private-key",
                 ("client", "secret"): "client-secret", ("secret", "key"): "secret"}
KB_CRED_LAST = {"password": "password", "passwd": "password",
                "passphrase": "password", "secret": "secret", "token": "token",
                "credential": "credentials", "credentials": "credentials",
                "apikey": "api-key", "accesskey": "access-key"}
KB_CRED_ASSIGN_RE = re.compile(
    r"""^\s*(?:export\s+)?(["']?)([A-Za-z0-9_.\-]+)\1\s*[=:]\s*(.*)$""")
KB_CRED_SEGMENT_RE = re.compile(r"[A-Z]?[a-z0-9]+|[A-Z]+(?![a-z])")
KB_CRED_PEM_RE = re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")
KB_CRED_URL_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.\-]*://[^/\s:@]*:([^@\s/]+)@")
KB_CRED_QUERY_RE = re.compile(r"[?&;](?:password|pwd|passwd)=([^&\s;#]+)", re.I)
KB_CRED_BEARER_RE = re.compile(r"\bBearer\s+[A-Za-z0-9\-._~+/]{16,}")
KB_CRED_PLACEHOLDER_RE = re.compile(
    r"<.*>|\$\{.*\}|\{\{.*\}\}|%\(.*\)s|ENC\(.*\)|[*xX]+|[|>][-+]?\d*")
KB_CRED_LINE_MAX = 4096
KB_REVIEWED_RE = re.compile(r"^reviewed\s*[-—–:]\s*\S")


def _kb_cred_real(value):
    """True when a value looks like an actual secret, not a placeholder."""
    v = re.split(r"\s+(?:#|//)", value.strip(), maxsplit=1)[0].strip()
    if v.endswith(","):
        v = v[:-1].rstrip()
    if len(v) >= 2 and v[0] in "\"'" and v[-1] == v[0]:
        v = v[1:-1]
    if not v or re.search(r"\s", v):
        return False
    if v.lower() in ("true", "false", "null", "none", "yes", "no"):
        return False
    if v.startswith("[REDACTED") or KB_CRED_PLACEHOLDER_RE.fullmatch(v):
        return False
    return True


def _kb_cred_key_kind(key):
    segs = [s.lower() for part in re.split(r"[_.\-]", key)
            for s in KB_CRED_SEGMENT_RE.findall(part)]
    if len(segs) >= 2 and tuple(segs[-2:]) in KB_CRED_PAIRS:
        return KB_CRED_PAIRS[tuple(segs[-2:])]
    return KB_CRED_LAST.get(segs[-1]) if segs else None


def kb_credential_line_kind(line):
    """The credential kind one line carries, or None. Never returns the value."""
    line = line[:KB_CRED_LINE_MAX]
    if KB_CRED_PEM_RE.search(line):
        return "private-key"
    m = KB_CRED_ASSIGN_RE.match(line)
    if m:
        kind = _kb_cred_key_kind(m.group(2))
        if kind and _kb_cred_real(m.group(3)):
            return kind
    m = KB_CRED_URL_RE.search(line)
    if m and _kb_cred_real(m.group(1)):
        return "connection-string"
    m = KB_CRED_QUERY_RE.search(line)
    if m and _kb_cred_real(m.group(1)):
        return "connection-string"
    if KB_CRED_BEARER_RE.search(line):
        return "bearer-token"
    return None


def kb_credential_findings(path):
    """[(line_no, kind)] for one file; [] for a binary or unreadable one.

    A NUL in the first 8 KB means binary, unless the file opens with a UTF-16
    byte-order mark (then it is decoded whole). Text is streamed line by line,
    each inspected on its first KB_CRED_LINE_MAX characters."""
    out = []
    try:
        with open(path, "rb") as f:
            head = f.read(8192)
        if head[:2] in (b"\xff\xfe", b"\xfe\xff"):
            lines = Path(path).read_bytes().decode("utf-16", errors="replace").splitlines()
            for n, line in enumerate(lines, 1):
                kind = kb_credential_line_kind(line)
                if kind:
                    out.append((n, kind))
            return out
        if b"\x00" in head:
            return []
        with open(path, encoding="utf-8-sig", errors="replace") as f:
            for n, line in enumerate(f, 1):
                kind = kb_credential_line_kind(line.rstrip("\r\n"))
                if kind:
                    out.append((n, kind))
    except OSError:
        return []
    return out


def _kb_mask_userinfo(text):
    """A password inside a URL never reaches the validator's output -- also once
    a candidate path has turned its `//` into `\\` (Windows join)."""
    return re.sub(r"([/\\][^/\\\s:@]*:)\S*@", r"\1***@", text)


def _kb_reviewed(meta):
    return bool(KB_REVIEWED_RE.match(kb_unquote((meta or {}).get("credential_scan"))))


def _kb_cred_message(rel, found, fix):
    nums = [str(n) for n, _ in found[:10]] + (["..."] if len(found) > 10 else [])
    kinds = sorted(set(k for _, k in found))
    return "%s: %s %s look like a credential (%s) -- %s" % (
        rel, "line" if len(found) == 1 else "lines", ", ".join(nums),
        ", ".join(kinds), fix)


def kb_is_tombstone(meta):
    return bool(kb_unquote((meta or {}).get("withdrawn")))


def kb_credential_errors(root, docs):
    """FS2 errors over given/ artifacts and document-guide snapshots, escapes
    applied. One carrier per command calls this (check, corpus); validate never."""
    errors = []
    given = docs / "corpus" / "given"
    if given.is_dir():
        # A stored extraction `<stem>.txt` has no sidecar of its own: it is the
        # declared `<stem>.<ext>`'s (distillation.md par.1), so its escape lives there.
        by_stem = {}
        for m in sorted(given.glob("*.meta.md")):
            by_stem.setdefault(Path(m.name[:-len(".meta.md")]).stem, m)
        for p in sorted(given.iterdir()):
            if not p.is_file() or p.name.endswith(".meta.md"):
                continue
            side = given / (p.name + ".meta.md")
            if not side.is_file() and p.suffix == ".txt" and p.stem in by_stem:
                side = by_stem[p.stem]
            meta = (sdlc_core.load_frontmatter(sdlc_core.read_text(side).splitlines())
                    or {}) if side.is_file() else {}
            if _kb_reviewed(meta):
                continue
            found = kb_credential_findings(p)
            if found:
                errors.append(_kb_cred_message(
                    "corpus/given/" + p.name, found,
                    "given/ is never edited: redact into a successor and withdraw "
                    "this one (distillation.md par.1), or declare "
                    "`credential_scan: reviewed -- <reason>` in its sidecar"))
    for rel, _p, meta, _t in sdlc_core.list_guides(root):
        if (meta.get("source_kind") or "document").strip() != "document":
            continue
        df = (meta.get("distilled_from") or "").strip()
        src = sdlc_core.confine_under(root, df) if df else None
        if src is None or not src.is_file() or _kb_reviewed(meta):
            continue
        try:
            src.resolve().relative_to(given.resolve())
            continue  # scanned above, once
        except (OSError, ValueError):
            pass
        found = kb_credential_findings(src)
        if found:
            errors.append(_kb_cred_message(
                df, found,
                "redact into a new snapshot (its name changes) and update %s's "
                "distilled_from, source_hash and markers, or declare "
                "`credential_scan: reviewed -- <reason>` in the guide" % rel))
    # F-101 FS8: set-aside guides are not listed as guides, so their snapshots
    # get a walk of their own -- a colleague's secret is caught before promotion.
    aside = docs / KB_SET_ASIDE / ".sources"
    if aside.is_dir() and _memory_safe(docs, aside):
        for p in sorted(aside.iterdir()):
            if not p.is_file() or p.is_symlink():
                continue
            found = kb_credential_findings(p)
            if found:
                errors.append(_kb_cred_message(
                    "%s/.sources/%s" % (KB_SET_ASIDE, p.name), found,
                    "a set-aside snapshot from another project: discard its guide "
                    "(`imported discard`) or ask the sender for a redacted module"))
    # F-109 FS4 (T6): a set-aside feature document is another project's text too
    feats = docs / KB_FEATURES_ASIDE
    if feats.is_dir() and _memory_safe(docs, feats):
        for folder in sorted(feats.iterdir()):
            if not folder.is_dir() or folder.is_symlink():
                continue
            for p in sorted(folder.iterdir()):
                if not p.is_file() or p.is_symlink():
                    continue
                found = kb_credential_findings(p)
                if found:
                    errors.append(_kb_cred_message(
                        "%s/%s/%s" % (KB_FEATURES_ASIDE, folder.name, p.name), found,
                        "a set-aside feature document from another project: delete it or "
                        "ask the sender for a redacted module"))
    # F-109 FS16 (T6): a module's guide is another project's text too
    mods = docs / KB_MODULES_ASIDE
    if mods.is_dir() and _memory_safe(docs, mods):
        for p in sorted(list(mods.glob("*/*/*")) + list(mods.glob("*/*/%s/*" % KB_WAITING))):
            if not p.is_file() or p.is_symlink() or not _memory_safe(docs, p):
                continue
            found = kb_credential_findings(p)
            if found:
                errors.append(_kb_cred_message(
                    "%s/%s" % (KB_MODULES_ASIDE, p.relative_to(mods).as_posix()), found,
                    "a set-aside module file from another project: delete it or ask "
                    "the sender for a redacted module"))
    return errors


def _kb_print_credentials(root, docs):
    errs = kb_credential_errors(root, docs)
    for e in errs:
        print("[ERROR] %s" % e)
    return 1 if errs else 0


def _kb_same_text_warnings(docs):
    """FS6: a .sources/ file and a given/ artifact holding the same text after
    line-ending normalization. Snapshots are hashed once; a given/ artifact is
    hashed only when its size is within a factor of two of some snapshot's (CRLF
    at most doubles a text), so a large extraction corpus is not read for this."""
    src = docs / "reference" / ".sources"
    given = docs / "corpus" / "given"
    if not (src.is_dir() and given.is_dir()):
        return []
    snaps = {}
    sizes = []
    for p in sorted(src.rglob("*")):
        if p.is_file():
            try:
                snaps.setdefault(sdlc_core.sha256_file(p), []).append(p)
                sizes.append(p.stat().st_size)
            except OSError:
                continue
    if not snaps:
        return []
    lo, hi = min(sizes) // 2, max(sizes) * 2
    out = []
    for g in sorted(given.iterdir()):
        if not g.is_file() or g.name.endswith(".meta.md"):
            continue
        try:
            if not lo <= g.stat().st_size <= hi:
                continue
            h = sdlc_core.sha256_file(g)
        except OSError:
            continue
        for s in snaps.get(h, []):
            out.append("reference/.sources/%s and corpus/given/%s hold the same text "
                       "-- one home per source text: re-point the guide to "
                       "corpus/given/ (portability.md par.6, kb-agentic)"
                       % (s.relative_to(src).as_posix(), g.name))
    return out


def kb_sha256_bytes(path):
    """RAW-byte digest for binaries. The spine's sha256_file normalizes CRLF->LF
    (right for text snapshots, wrong for binaries, where a hostile 0D0A/0A pair
    would collide)."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# -------------------------------------------------------- time cycle (F-044)
# The three lists of the kb time cycle, computed ONCE per invocation and fed to
# every surface (check/graph/corpus warn streams, `stale`, orient) -- never a
# leaner re-implementation per surface, which is how under-counting is born.

KB_GENERATED_RE = re.compile(r"GENERATED by \S+ index - do not edit by hand")
KB_HEX12_RE = re.compile(r"^[0-9a-f]{12}$")


# A citation of a claim id is a run of exactly its 12 lowercase hex characters
# NOT embedded in a longer hex run: a git hash sharing a substring must never
# count as a citation (either side, either case). Two such bounded runs cannot
# overlap, so findall returns every one of them.
KB_HEX_TOKEN_RE = re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{12}(?![0-9a-fA-F])")


def _kb_hex_tokens(text):
    """The ids a text cites, extracted in one pass (F-069). Callers test
    membership instead of scanning the text once per id: that per-(document,
    id) scan made the time cycle grow with superseded ids x living documents."""
    return frozenset(KB_HEX_TOKEN_RE.findall(text))


def _kb_df_entries(value):
    """A derived_from cell -> its entries: a single value or the inline list
    `[a, b]`, each kb_unquote'd (quoted paths with spaces are legal YAML)."""
    v = (value or "").strip()
    if not v:
        return []
    if v.startswith("[") and v.endswith("]"):
        return [kb_unquote(e) for e in v[1:-1].split(",") if kb_unquote(e)]
    return [kb_unquote(v)]


def kb_time_cycle(docs):
    """-> {"cited":    [(doc_rel, old_id, missing_ids, succ_ids)],
          "expired":  [(topic_rel, id, until, cited_by)],
          "chain":    [(node_rel, ground_rel, via)],
          "dangling": [(owner_rel, raw_entry)]}      -- each list sorted.

    Read-only, tolerant per file: a malformed table or frontmatter drops that
    file's contribution (the syntax finding belongs to the claims/corpus
    checks). cited: a LIVING document containing a SUPERSEDED id without every
    successor id visible in the same document -- the self-clearing condition,
    so an append-only Diary correction naming the successors is a legal fix.
    Living excludes corpus/given/ (+ sidecars: remedy-free), generated files
    (header marker, ANY lens's entry point), and SUPERSEDED tombstones; the
    OWNING topic self-clears by construction (its state cell carries every
    successor id). expired: `valid` windows whose half-open `until` has
    passed -- computed here, NEVER written back (state writes belong to
    reconciliation). chain: transitive reverse derived_from closure from
    superseded given/ artifacts, edges from BOTH carriers (note frontmatter
    and given/*.meta.md sidecars). dangling: any derived_from entry that
    resolves to nothing -- standing, supersession or not: a chain must be
    walkable BEFORE anything falls."""
    import datetime as _dt
    import posixpath
    cited, expired, chain, dangling = [], [], [], []
    superseded = {}
    windows = []
    topics = docs / "topics"
    if topics.is_dir():
        for p in sorted(topics.glob("*.md")):
            if p.name == "INDEX.md":
                continue
            try:
                rows, _ = kb_parse_claims(sdlc_core.read_text(p))
            except Exception:
                continue
            rel = "topics/" + p.name
            for row in rows:
                rid = (row.get("id") or "").strip()
                if not KB_HEX12_RE.match(rid):
                    continue
                m = re.match(r"^SUPERSEDED ([0-9a-f, ]+)$",
                             (row.get("state") or "").strip())
                if m:
                    succs = tuple(x.strip() for x in m.group(1).split(",")
                                  if KB_HEX12_RE.match(x.strip()))
                    if succs:
                        superseded[rid] = succs
                try:
                    scope = kb_parse_scope(row.get("valid") or "-")
                except Exception:
                    continue
                if scope[0] == "window" and scope[2]:
                    windows.append((rel, rid, scope[2]))
    living = []
    for p in sorted(docs.rglob("*.md")):
        rel = p.relative_to(docs).as_posix()
        if rel.startswith("corpus/given/"):
            continue
        if any(part.startswith(".") for part in rel.split("/")[:-1]):
            continue  # F-101 P6: a dot-folder (reference/.imported/) is no living document
        try:
            text = sdlc_core.read_text(p)
        except Exception:
            continue
        if KB_GENERATED_RE.search(text[:512]):
            continue
        meta = sdlc_core.load_frontmatter(text.splitlines()) or {}
        if (meta.get("status") or "").strip() == "SUPERSEDED":
            continue
        living.append((rel, text))
    # One token pass per living document, and none at all on a KB with no
    # supersession and no validity window (the orient line runs this at every
    # session start).
    tokens = ({rel: _kb_hex_tokens(text) for rel, text in living}
              if superseded or windows else {})
    for rel, _text in living:
        cites = tokens[rel] if tokens else frozenset()
        for old in cites.intersection(superseded):
            succs = superseded[old]
            missing = tuple(x for x in succs if x not in cites)
            if missing:
                cited.append((rel, old, missing, succs))
    today = _dt.date.today().isoformat()
    for topic_rel, rid, until in sorted(windows):
        if until <= today:
            by = tuple(rel for rel, _text in living
                       if rel != topic_rel and rid in tokens[rel])
            expired.append((topic_rel, rid, until, by))
    rev = {}
    node_meta = {}
    sup_arts = set()
    notes_dir = docs / "corpus" / "notes"
    given_dir = docs / "corpus" / "given"

    def _resolve(entry):
        # Normalize BEFORE resolving: `./x`, `a//b`, `a/../b` resolve on the
        # filesystem but would never match the canonical node keys, so the
        # walk would silently stop with neither a chain entry nor a dangling
        # warn (closure-review WARN-1). Backslashed spellings stay loud: no
        # `/` means the bare-name ladder, which dangles them visibly.
        entry = posixpath.normpath(entry)
        if "/" in entry:
            return entry if (docs / entry).is_file() else None
        for base in ("corpus/notes/", "corpus/given/"):
            if (docs / (base + entry)).is_file():
                return base + entry
        return None

    def _edges_of(owner_rel, meta):
        for e in _kb_df_entries(meta.get("derived_from")):
            target = _resolve(e)
            if target is None:
                dangling.append((owner_rel, e))
            else:
                rev.setdefault(target, set()).add(owner_rel)

    if notes_dir.is_dir():
        for p in sorted(notes_dir.glob("*.md")):
            rel = "corpus/notes/" + p.name
            try:
                meta = sdlc_core.load_frontmatter(
                    sdlc_core.read_text(p).splitlines()) or {}
            except Exception:
                continue
            node_meta[rel] = meta
            _edges_of(rel, meta)
    if given_dir.is_dir():
        for mp in sorted(given_dir.glob("*.meta.md")):
            orig_rel = "corpus/given/" + mp.name[:-len(".meta.md")]
            try:
                meta = sdlc_core.load_frontmatter(
                    sdlc_core.read_text(mp).splitlines()) or {}
            except Exception:
                continue
            node_meta[orig_rel] = meta
            _edges_of(orig_rel, meta)
            sup = kb_unquote(meta.get("supersedes"))
            if sup:
                sup_arts.add("corpus/given/" + sup)
    for ground in sorted(sup_arts):
        seen = {ground}
        frontier = [(ground, ())]
        while frontier:
            node, via = frontier.pop()
            for owner in sorted(rev.get(node, ())):
                if owner in seen:
                    continue
                seen.add(owner)
                owner_via = via + (node,)
                tomb = (node_meta.get(owner, {}).get("status")
                        or "").strip() == "SUPERSEDED"
                if owner not in sup_arts and not tomb:
                    chain.append((owner, ground, owner_via))
                frontier.append((owner, owner_via))
    cited.sort()
    expired.sort()
    chain.sort()
    dangling.sort()
    return {"cited": cited, "expired": expired,
            "chain": chain, "dangling": dangling}


def kb_time_cycle_warns(cycle):
    """-> (cited_lines, chain_lines, dangling_lines). ASCII only."""
    cited = ["%s: cites %s, superseded by %s -- successor(s) %s not named; "
             "revise per the Revision doctrine"
             % (rel, old, ", ".join(succs), ", ".join(missing))
             for rel, old, missing, succs in cycle["cited"]]
    chain = []
    for node, ground, via in cycle["chain"]:
        tail = ("supersede the note" if node.startswith("corpus/notes/")
                else "supersede the derivation")
        chain.append("%s: derives (via %s) from %s, which a newer version "
                     "supersedes -- re-derive from the successor or %s"
                     % (node, " -> ".join(via), ground, tail))
    dang = ["%s: derived_from %s resolves to nothing -- the chain is not "
            "walkable" % (o, e) for o, e in cycle["dangling"]]
    return cited, chain, dang


# ------------------------------------------------------- portability (F-030)
# Export a subgraph WITH the bytes its claims cite; import it additively.
#
# The bundle mirrors the docs-root layout on purpose: claim `source` cells are
# docs-root-relative, so nothing is rewritten on import and `kb_claim_id` --
# sha256(path#locator#qty), text excluded -- mints the SAME id in both projects.
# That is what makes de-duplication mechanical instead of a judgement call, and
# it is why this feature is small.

BUNDLE_MANIFEST = "MANIFEST.md"


def kb_claim_sources(row):
    """The docs-root-relative artifact paths a claim row cites (no locators)."""
    out = []
    for src in row["source"].split(";"):
        src = src.strip()
        if src and "#" in src:
            out.append(src.rsplit("#", 1)[0])
        elif src:
            out.append(src)
    return out


def kb_collect_topics(docs):
    """{slug: (path, text, rows)} for every topic node that parses."""
    out = {}
    tdir = docs / "topics"
    if not tdir.is_dir():
        return out
    for p in sorted(tdir.glob("*.md")):
        if p.name == "INDEX.md":
            continue
        text = sdlc_core.read_text(p)
        meta = sdlc_core.load_frontmatter(text.splitlines()) or {}
        rows, _ = kb_parse_claims(text)
        out[(meta.get("topic") or p.stem).strip()] = (p, text, rows)
    return out


def kb_export_closure(docs, slugs):
    """(topics, artifacts, added_for_conflicts, errors).

    Closure in two directions, because a partial export produces a target whose
    own checks fail:
      * every artifact a selected claim cites travels with it -- a claim whose
        source cannot be reopened is model knowledge arriving by another route;
      * every row a CONTESTED row points at travels too, since the symmetry
        check refuses a set that lost half its members. When such a row lives in
        an unselected topic, that topic is ADDED and reported, never dropped.
    """
    all_topics = kb_collect_topics(docs)
    errors = []
    for s in slugs:
        if s not in all_topics:
            errors.append("no such topic: %s" % s)
    if errors:
        return {}, [], [], errors
    selected = dict((s, all_topics[s]) for s in slugs)
    # id -> slug, over the WHOLE graph, so a conflict partner is findable
    owner_of = {}
    declared_ids = set()
    for slug, (_p, _t, rows) in all_topics.items():
        for r in rows:
            if r["id"]:
                owner_of[r["id"]] = slug
                if _kb_is_declared(r):
                    declared_ids.add(r["id"])
    added = []
    pending = list(selected)
    while pending:
        slug = pending.pop()
        for r in selected[slug][2]:
            if _kb_is_declared(r):
                continue  # F-084: a declaration stays in this project
            _kind, refs = _kb_states(r["state"])
            for ref in refs:
                other = owner_of.get(ref)
                if ref in declared_ids:
                    errors.append("claim %s in topic '%s' points at %s, a DECLARED row: "
                                  "declarations are not exported and a fact never "
                                  "points at one -- run check" % (r["id"] or "(no id)",
                                                                   slug, ref))
                elif other is None:
                    errors.append("claim %s in topic '%s' points at id %s, which "
                                  "no topic owns: export would carry a broken set"
                                  % (r["id"] or "(no id)", slug, ref))
                elif other not in selected:
                    selected[other] = all_topics[other]
                    added.append(other)
                    pending.append(other)
    artifacts = []
    seen = set()
    for slug, (_p, _t, rows) in sorted(selected.items()):
        for r in rows:
            if _kb_is_declared(r):
                continue  # its artifact stays with the declaration
            for rel in kb_claim_sources(r):
                for cand in (rel, rel + ".meta.md",
                             rel[:-len(Path(rel).suffix)] + ".txt" if Path(rel).suffix else rel):
                    if cand in seen:
                        continue
                    if cand.endswith(".meta.md") and (docs / cand).is_file() and \
                            kb_is_tombstone(sdlc_core.load_frontmatter(
                                sdlc_core.read_text(docs / cand).splitlines())):
                        continue  # F-077: a tombstone never travels
                    if (docs / cand).is_file():
                        seen.add(cand)
                        artifacts.append(cand)
    return selected, artifacts, added, errors


def kb_bundle_write(docs, out, selected, artifacts, project, guides=None,
                    features=None, needed=None, module=None, guide=None, sealed=False):
    """Write the bundle. Mirrors the docs-root layout; no path is rewritten.
    Returns whether a not-yet-honored mark was dropped (F-080) -- a yes/no,
    never a count: a count of dropped marks is a count of claims by the mark.
    `guides` (F-101, kb_guide_selection's carried list): each guide, with the
    snapshot or corpus artifact it rests on; any guide makes the bundle
    version 2, so an importer that cannot set guides aside refuses it.
    `features` (F-109, the docs-relative feature documents) make it version 3;
    `needed` ({guide name: [link codes]}) is written as the module's needed
    guides. A guide's copy never carries `applies:` -- a scope is this
    project's own judgement (FS21). `module` ((name, version), FS26) is written
    in the header; `guide` (the module guide's text as it travels, FS15) after
    the manifest's own body, and raises no version: an importer that does not
    know it reads the header only."""
    features, needed = list(features or ()), dict(needed or {})
    out.mkdir(parents=True, exist_ok=True)
    (out / "topics").mkdir(exist_ok=True)
    dropped = False
    for slug, (p, text, _rows) in sorted(selected.items()):
        text, d = kb_drop_marks(text)
        dropped = dropped or d
        text = kb_drop_declarations(text)
        (out / "topics" / p.name).write_text(text, encoding="utf-8")
    carried = ["reference/" + g["name"] for g in guides or ()]
    carried += [rel for g in guides or () for rel in g["files"] if rel not in artifacts]
    guide_rels = set("reference/" + g["name"] for g in guides or ())
    digests = {}
    for rel in list(artifacts) + carried + features:
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        data = (docs / rel).read_bytes()
        if rel in guide_rels:
            data = sdlc_core.frontmatter_with_keys(data, {"applies": None})
        dst.write_bytes(data)
        digests[rel] = hashlib.sha256(data).hexdigest()
    version = KB_BUNDLE_FEATURES if features else (KB_BUNDLE_GUIDES if guides else 1)
    if sealed:                    # an importer that knows no seal must refuse it (FS35)
        version = KB_BUNDLE_SEALED
    lines = ["---", "kb_bundle: %d" % version,
             "source_project: %s" % project,
             "topics: [%s]" % ", ".join(sorted(selected)),
             "artifacts: %d" % len(artifacts)]
    if guides:
        lines.append("guides: [%s]" % ", ".join(g["name"] for g in guides))
    if needed:
        lines.append("guides_required: [%s]" % ", ".join(sorted(needed)))
    if features:
        lines.append("features: [%s]" % ", ".join(features))
    if module:
        lines += ["module: %s" % module[0], "module_version: %s" % module[1]]
    if sealed:
        lines.append("sealed: true")
    lines += ["---",
             "# KB bundle", "",
             "Import with `sdlc_check.py import <this directory>`. Additive: it "
             "never overwrites a node and never deletes anything.", ""]
    for rel in list(artifacts) + carried + features:
        lines.append("- `%s` sha256:%s" % (rel, digests[rel]))
    for name in sorted(needed):
        lines.append("- needed `%s`: %s" % (name, ", ".join(needed[name])))
    (out / BUNDLE_MANIFEST).write_text(
        "\n".join(lines) + "\n" + ("\n" + guide if guide else ""), encoding="utf-8")
    return dropped


def _kb_replace_cells(line, updates):
    """One claim-table row with the cells at the given column indexes replaced;
    everything else -- indentation, outer pipes, a CRLF tail -- verbatim."""
    end = "\r" if line.endswith("\r") else ""
    body = line[:-1] if end else line
    lead = body[:len(body) - len(body.lstrip())]
    s = body.strip()
    opens, closes = s.startswith("|"), len(s) > 1 and s.endswith("|")
    cells = s[1 if opens else 0:len(s) - 1 if closes else len(s)].split("|")
    for i, v in updates.items():
        cells[i] = " %s " % v
    return "%s%s%s%s%s" % (lead, "|" if opens else "", "|".join(cells),
                           "|" if closes else "", end)


def _kb_states(state):
    """'CONTESTED a, b' / 'SUPERSEDED a' / 'DIVERGES a' -> (kind, [ids]);
    OK/other -> (None, []). The one parser of the full state grammar."""
    m = re.match(r"^(CONTESTED|SUPERSEDED|DIVERGES) ([0-9a-f, ]+)$", (state or "").strip())
    if not m:
        return None, []
    return m.group(1), [t.strip() for t in m.group(2).split(",") if t.strip()]


def _kb_bom_text(data):
    """(bom, text): a UTF-8 BOM (Windows authoring) is kept apart and given back
    on write, as sdlc_core.read_text reads past it. The handling lives in the
    core (sdlc_core.bom_text), shared with its frontmatter writer (F-101)."""
    return sdlc_core.bom_text(data)


def _kb_foreign_note(data, project, rel):
    """F-083: the bytes of a ruling note as it lands in another project, and the
    number of lines inserted. Lines go right after the opening '---' with the
    note's own line ending; an existing origin line is rewritten in place, so it
    moves nothing. None when the note opens no frontmatter. BOM, line ending and
    block bounds: sdlc_core.frontmatter_lines (F-101, P7: same bytes)."""
    try:
        bom, nl, lines, end = sdlc_core.frontmatter_lines(data)
    except sdlc_core.UnterminatedFrontmatter:
        return None
    if end is None:
        return None
    inserted = ["imported_from: %s — %s" % (project, rel)]
    origin = [i for i in range(1, end) if re.match(r"^origin:", lines[i], re.I)]
    for i in origin:
        lines[i] = "origin: imported"
    if not origin:
        inserted.append("origin: imported")
    lines[1:1] = inserted
    return sdlc_core.frontmatter_bytes(bom, nl, lines), len(inserted)


def _kb_shift_loc(loc, k):
    a, b = (int(x) for x in LOC_LINE_RE.match(loc).groups())
    if a >= 2:
        return "L%d-%d" % (a + k, b + k)
    return "L1-%d" % (b + k if b >= 2 else 1)


def _kb_span(data, loc):
    """The lines a line locator addresses, minus the two lines an import may
    insert or rewrite -- what a moved locator must still cite."""
    a, b = (int(x) for x in LOC_LINE_RE.match(loc).groups())
    return [x for x in _kb_bom_text(data)[1].splitlines()[a - 1:b]
            if not re.match(r"^(imported_from|origin):", x, re.I)]


def _kb_rewrite_derived_from(data, renames):
    """A note whose derived_from names a renamed ruling note names the copy. The
    edit stays on the derived_from line, so no line moves."""
    bom, text = _kb_bom_text(data)
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    if not lines or lines[0].strip() != "---":
        return data
    for i in range(1, min(len(lines), 60)):
        if lines[i].strip() == "---":
            break
        m = re.match(r"^(derived_from:\s*)(.*)$", lines[i], re.I)
        if not m:
            continue
        val = m.group(2).strip()
        listed = val.startswith("[") and val.endswith("]")
        toks = val[1:-1].split(",") if listed else [val]
        out = []
        for tok in toks:
            e = kb_unquote(tok)
            hit = next((new for old, new in renames.items()
                        if e in (old, old[len("corpus/notes/"):])), None)
            out.append((" " if listed and out else "") + hit if hit else tok)
        new = ("[%s]" % ",".join(out)) if listed else out[0]
        lines[i] = m.group(1) + new
    return bom + nl.join(lines).encode("utf-8")


def kb_import_foreign_rulings(bundle, docs, topic_rels, written, project, lenient=False):
    """F-083 -- knowledge crosses a project boundary, authority does not
    (portability.md §4, owner rulings 2026-08-03 and R3 of F-083).

    -> (content, drop, report, errors). content: {rel: bytes} to write instead of
    the bundle's bytes; drop: rels never to write (a ruling note under its own
    name); report: {"converted": n, "notes": [renamed notes of skipped topics]}.

    A RULING row arrives IMPORTED, resting on a renamed copy of its note that
    names the origin; the rows it superseded and the ruling form one CONTESTED
    set again. The note is never edited in place: a line inserted into it moves
    the line every locator cites, and check verifies line bounds, not text."""
    errors, content, drop = [], {}, set()
    report = {"converted": 0, "notes": []}
    slug = re.sub(r"[^a-z0-9]", "-", (project or "unknown").lower())
    parsed = {}
    for rel in topic_rels:
        text = (bundle / rel).read_bytes().decode("utf-8")
        parsed[rel] = (text, kb_parse_claims(text)[0])
    rulings = [(rel, r) for rel in topic_rels for r in parsed[rel][1]
               if r["prov"].strip().upper() == "RULING"]
    # Which notes land foreign. A note cited by a RULING row is a ruling note;
    # so is any bundle note declaring a basis: (reconciliation.md) -- one can
    # travel without its row, cited by another row, and land first under its
    # own name, ready to carry a local-looking RULING later (closure review B1).
    users = {}                        # note -> [(topic rel, row)] RULING rows on it
    for rel, r in rulings:
        src = r["source"].split(";")[0].strip()
        path, _, loc = src.rpartition("#")
        if not (re.match(r"^corpus/notes/[^/]+\.md$", path) and LOC_LINE_RE.match(loc)
                and (bundle / path).is_file()):
            if rel in written:
                errors.append("claim %s in %s is a RULING resting on %r, not on a "
                              "note in corpus/notes/ cited by line (a ruling is a "
                              "note, reconciliation.md) -- carry it by hand"
                              % (r["id"] or "(no id)", rel, src))
            continue
        users.setdefault(path, []).append((rel, r))
    ndir = bundle / "corpus" / "notes"
    for p in (sorted(ndir.glob("*.md")) if ndir.is_dir() else []):
        meta = sdlc_core.load_frontmatter(_kb_bom_text(p.read_bytes())[1].splitlines()) or {}
        if meta.get("basis") and not meta.get("imported_from"):
            users.setdefault("corpus/notes/" + p.name, [])
    renames = {}                      # original note -> (copy, bytes, k)
    for path in sorted(users):
        data = (bundle / path).read_bytes()
        meta = sdlc_core.load_frontmatter(_kb_bom_text(data)[1].splitlines()) or {}
        ruled = [(rel, r) for rel, r in users[path] if rel in written]
        where = ("claim %s in %s" % (ruled[0][1]["id"] or "(no id)", ruled[0][0])
                 if ruled else path)
        if meta.get("imported_from"):
            if ruled:
                errors.append("%s is a RULING on %s, which already names a foreign "
                              "origin -- the source project relabelled an imported "
                              "decision; fix it there" % (where, path))
            continue                  # already foreign: it travels as it is
        home = docs / path
        if not ruled and home.is_file() and                 kb_sha256_bytes(home) == hashlib.sha256(data).hexdigest():
            continue                  # this project holds the note, no topic here rules on it
        foreign = _kb_foreign_note(data, project, path)
        if foreign is None:
            if ruled:
                errors.append("%s rests on %s, which opens no frontmatter"
                              % (where, path))
            continue
        copy = "corpus/notes/imported_%s_%s" % (slug, path[len("corpus/notes/"):])
        if sdlc_core.confine_under(docs, copy) is None:
            errors.append("renamed note %r escapes the docs root" % copy)
            continue
        renames[path] = (copy, foreign[0], foreign[1])
    if errors:
        return content, drop, report, errors
    for old, (copy, data, _k) in renames.items():
        drop.add(old)
        content[copy] = data
    for p in sorted((bundle / "corpus" / "notes").glob("*.md")) \
            if (bundle / "corpus" / "notes").is_dir() else []:
        rel = "corpus/notes/" + p.name
        if rel in drop:
            continue
        new = _kb_rewrite_derived_from(p.read_bytes(),
                                       dict((o, c) for o, (c, _d, _k) in renames.items()))
        if new != p.read_bytes():
            content[rel] = new
    for copy in [c for c in list(content) if c in [v[0] for v in renames.values()]]:
        content[copy] = _kb_rewrite_derived_from(
            content[copy], dict((o, c) for o, (c, _d, _k) in renames.items()))

    # rows of the topics this import writes: move sources, re-mint ids
    ren, rows_w, prov_of = {}, [], {}
    for rel in topic_rels:
        if rel not in written:
            continue
        for r in parsed[rel][1]:
            rows_w.append((rel, r))
    for rel, r in rows_w:
        cells = [s.strip() for s in r["source"].split(";") if s.strip()]
        moved = []
        for n, s in enumerate(cells):
            path, _, loc = s.rpartition("#")
            if path in renames and LOC_LINE_RE.match(loc):
                copy, data, k = renames[path]
                nloc = _kb_shift_loc(loc, k)
                if _kb_span((bundle / path).read_bytes(), loc) != _kb_span(data, nloc):
                    errors.append("claim %s in %s: %s#%s would not cite the same text "
                                  "in %s#%s -- nothing was converted"
                                  % (r["id"], rel, path, loc, copy, nloc))
                cells[n] = "%s#%s" % (copy, nloc)
                moved.append(n)
            elif path in renames:
                errors.append("claim %s in %s cites %s by %r, not by line: the "
                              "renamed copy would move it" % (r["id"], rel, path, loc))
        r["_source"] = "; ".join(cells) if moved else r["source"]
        r["_id"] = r["id"]
        if 0 in moved and r["id"]:
            path, _, loc = cells[0].rpartition("#")
            try:
                r["_id"] = kb_claim_id(path, loc, kb_qty_key(r["qty"]))
            except ValueError:
                pass
            ren[r["id"]] = r["_id"]
        conv = r["prov"].strip().upper() == "RULING" and \
            r["source"].split(";")[0].strip().rpartition("#")[0] in renames
        r["_prov"] = "IMPORTED" if conv else r["prov"]
        r["_conv"] = conv
    if errors:
        return content, drop, report, errors
    converted = set(r["id"] for _rel, r in rows_w if r["_conv"])
    report["converted"] = len(converted)
    members = {}
    for rel, r in rows_w:
        kind, targets = _kb_states(r["state"])
        hit = [t for t in targets if t in converted]
        if kind != "SUPERSEDED" or not hit:
            continue
        if len(hit) != len(targets):
            errors.append("claim %s in %s is SUPERSEDED by the ruling %s and by %s, "
                          "which is not a ruling: its set cannot reopen without "
                          "deciding which successor stands -- re-rule it in the "
                          "source project" % (r["id"], rel, ", ".join(hit),
                                              ", ".join(t for t in targets if t not in hit)))
            continue
        for t in hit:
            members.setdefault(t, set()).add(r["id"])
    partners = {}
    for rel, r in rows_w:
        if r["_conv"] and members.get(r["id"]):
            kind, targets = _kb_states(r["state"])
            if kind == "SUPERSEDED" and any(t not in converted for t in targets):
                errors.append("ruling %s in %s settled rows but was itself superseded "
                              "by %s, which is not a ruling: its set cannot reopen "
                              "cleanly -- re-rule it in the source project"
                              % (r["id"], rel, ", ".join(targets)))
            group = members[r["id"]] | {r["id"]}
            for x in group:
                partners.setdefault(x, set()).update(group - {x})
    if errors:
        return content, drop, report, errors
    for rel, r in rows_w:
        kind, targets = _kb_states(r["state"])
        if r["id"] in partners:
            own = set(targets) if kind == "CONTESTED" else set()
            r["_state"] = "CONTESTED " + ", ".join(
                sorted(ren.get(t, t) for t in own | partners[r["id"]]))
        elif kind:
            r["_state"] = "%s %s" % (kind, ", ".join(ren.get(t, t) for t in targets))
        else:
            r["_state"] = r["state"]
        prov_of[r["_id"]] = r["_prov"].strip().upper()

    # boundary: every pointer must resolve after the import, never onto a foreign row
    held = {}
    for _slug, (_p, _t, trows) in kb_collect_topics(docs).items():
        for t in trows:
            if t["id"]:
                held[t["id"]] = (t["prov"].strip().upper(), t["state"])
    for rel, r in rows_w:
        kind, targets = _kb_states(r["_state"])
        for t in targets:
            prov = prov_of.get(t) or (held.get(t) or (None,))[0]
            if t not in prov_of and t in held and kind == "CONTESTED":
                hkind, hts = _kb_states(held[t][1])
                if hkind != "CONTESTED" or r["_id"] not in hts:
                    if lenient:       # F-109 FS30: left out and named when it lands
                        continue
                    errors.append("claim %s in %s is CONTESTED with %s, which this "
                                  "project holds without naming it back: the import "
                                  "never edits an existing topic -- add the pointer "
                                  "there first, or carry the row by hand"
                                  % (r["_id"], rel, t))
                    continue
            if prov is None:
                errors.append("claim %s in %s points at %s, which this import does not "
                              "write and this project does not hold: its set would "
                              "arrive incomplete -- import the topics together"
                              % (r["_id"], rel, t))
            elif kind == "SUPERSEDED" and prov == "IMPORTED":
                errors.append("claim %s in %s is SUPERSEDED by %s, which is IMPORTED "
                              "here: a foreign decision cannot settle it -- import the "
                              "topics together, or reopen the set by hand"
                              % (r["_id"], rel, t))
    if errors:
        return content, drop, report, errors

    for rel in topic_rels:
        if rel not in written:
            continue
        text, rows = parsed[rel]
        lines = text.split("\n")
        for r in rows:
            up = {}
            for col, key in (("id", "_id"), ("source", "_source"), ("prov", "_prov"),
                             ("state", "_state")):
                if r[key] != r[col]:
                    up[CLAIM_COLUMNS.index(col)] = r[key]
            if up:
                lines[r["_line"] - 1] = _kb_replace_cells(lines[r["_line"] - 1], up)
        new = "\n".join(lines).encode("utf-8")
        if new != (bundle / rel).read_bytes():
            content[rel] = new
    for rel, r in rulings:
        path = r["source"].split(";")[0].strip().rpartition("#")[0]
        if rel not in written and path in renames:
            note = renames[path][0]
            if note not in report["notes"]:
                report["notes"].append(note)
    return content, drop, report, errors


# F-102: what a bundle may carry. Only knowledge travels (portability.md):
# topics and corpus files, flat -- the layout every corpus reader assumes. The
# paths match EXACTLY; case-folding and trailing dots/spaces are used only to
# refuse, so no variant reaches a reader that matches exactly.
_KB_NOT_KNOWLEDGE = ("is not knowledge -- only knowledge travels; visions, guides, "
                     "decisions and workstreams stay in the project that wrote them")
_KB_NOT_FLAT = ("is not a flat topic or corpus file -- topics and corpus are flat, "
                "and indexes are regenerated, never imported")
_KB_CLUTTER_NAMES = (".ds_store", "thumbs.db", "desktop.ini")
_KB_NOT_FLAT_GUIDE = ("is not a flat guide or snapshot -- a module carries exactly "
                      "reference/GUIDE_<name>.md and reference/.sources/<name>")


def _kb_flat_name(rel, prefix):
    """The file name when `rel` sits directly in `prefix`, written exactly."""
    if not rel.startswith(prefix):
        return None
    name = rel[len(prefix):]
    if not name or "/" in name or name != name.rstrip(". ") \
            or name.lower() == "index.md":
        return None
    return name


def kb_corpus_file(rel):
    """True when `rel` is exactly corpus/given/<name> or corpus/notes/<name>.md."""
    if _kb_flat_name(rel, "corpus/given/"):
        return True
    name = _kb_flat_name(rel, "corpus/notes/")
    return bool(name) and name.endswith(".md")


def kb_knowledge_path(rel, version=1):
    """True when `rel` is a corpus file or exactly topics/<name>.md; never an index.
    From bundle version 2 (F-101) also exactly reference/GUIDE_<name>.md and
    reference/.sources/<name> -- which an import sets aside, never in force."""
    if kb_corpus_file(rel):
        return True
    name = _kb_flat_name(rel, "topics/")
    if bool(name) and name.endswith(".md"):
        return True
    return version >= KB_BUNDLE_GUIDES and bool(kb_bundle_guide(rel) or kb_bundle_snapshot(rel))


_KB_FEATURE_KINDS = (("solutions/", "ANALYSIS_", "analysis"), ("solutions/", "SPIKE_", "spike"),
                     ("vision/features/", "VISION_", "vision"), ("architecture/", "", "adr"))
_KB_FEATURE_NAME_RE = re.compile(r"[A-Za-z0-9_-]+\.md")


def kb_feature_path(rel):
    """The kind (analysis | spike | vision | adr) when `rel` is exactly a
    feature document's path -- flat in its folder, a name of letters, digits,
    `_` and `-` -- else None (F-109 FS2)."""
    for prefix, lead, kind in _KB_FEATURE_KINDS:
        name = _kb_flat_name(rel, prefix)
        if name and name.startswith(lead) and _KB_FEATURE_NAME_RE.fullmatch(name):
            return kind
    return None


def kb_bundle_guide(rel):
    """The guide file name when `rel` is exactly reference/GUIDE_<name>.md."""
    name = _kb_flat_name(rel, "reference/")
    return name if name and sdlc_core.SET_ASIDE_NAME_RE.fullmatch(name) else None


def kb_bundle_snapshot(rel):
    """The snapshot file name when `rel` is exactly reference/.sources/<name>."""
    return _kb_flat_name(rel, "reference/.sources/")


def kb_bundle_clutter(rel):
    """Operating-system files a folder picks up in transit: skipped, never refused."""
    parts = rel.split("/")
    name = parts[-1]
    return ("__MACOSX" in parts[:-1] or name.lower() in _KB_CLUTTER_NAMES
            or name.startswith("._"))


def kb_bundle_refusal(rel, version=1):
    """None for a knowledge path, else the reason the bundle is refused."""
    if kb_knowledge_path(rel, version):
        return None
    if version >= KB_BUNDLE_FEATURES and kb_feature_path(rel):
        return None                 # F-109: set aside, never in force (FS4, FS13)
    top = rel.split("/", 1)[0].rstrip(". ").lower()
    if top == "reference" and version >= KB_BUNDLE_GUIDES:
        return _KB_NOT_FLAT_GUIDE
    return _KB_NOT_FLAT if top in ("topics", "corpus") else _KB_NOT_KNOWLEDGE


def kb_import_plan(bundle, docs, report=None, sealed_ok=False):
    """(writes, skipped_topics, dedup, errors) -- computed BEFORE anything is
    written, because an import that half-applies leaves a tree whose checks fail
    and whose owner cannot tell what landed. Each write is (rel, bytes, dst):
    the bytes are the bundle's, except where F-083 makes a foreign ruling land
    foreign (kb_import_foreign_rulings). `report`, when a dict, receives what
    that conversion did, and the operating-system files skipped (F-102)."""
    errors, writes, skipped, dedup = [], [], [], []
    man = bundle / BUNDLE_MANIFEST
    if not man.is_file():
        return [], [], [], ["not a kb bundle: no %s in %s" % (BUNDLE_MANIFEST, bundle)]
    meta = sdlc_core.load_frontmatter(sdlc_core.read_text(man).splitlines()) or {}
    version = str(meta.get("kb_bundle", "")).strip()
    if re.fullmatch(r"[0-9]+", version) and int(version) > KB_BUNDLE_SEALED:
        return [], [], [], ["%s declares 'kb_bundle: %s': written by a newer version "
                            "of the skill -- update the skill, then import again"
                            % (BUNDLE_MANIFEST, version)]
    if version not in ("1", str(KB_BUNDLE_GUIDES), str(KB_BUNDLE_FEATURES),
                       str(KB_BUNDLE_SEALED)):
        return [], [], [], ["%s carries no 'kb_bundle: 1'" % BUNDLE_MANIFEST]
    ver = int(version)
    project = str(meta.get("source_project", "")).strip()
    module, update = kb_manifest_module(meta), None
    if module:
        # F-109 FS27: a module registered here is not imported over itself
        module = module + (kb_safe_folder(project),)
        rpath = docs / KB_MODULES_ASIDE / module[2] / module[0] / KB_REGISTER
        if rpath.exists():
            reg = kb_register_load(docs, rpath)
            if reg is None:
                on_disk = [p.name for p in rpath.parent.parent.iterdir()
                           if p.name.lower() == module[0].lower() and p.name != module[0]]
                if on_disk and kb_module_name(on_disk[0]):
                    return [], [], [], ["a module named %s from %s is registered here, and "
                                        "this one is %s: names that differ only by letter "
                                        "case cannot both be kept on this disk"
                                        % (on_disk[0], module[2], module[0])]
                return [], [], [], ["%s/%s/%s/%s is not a register this validator wrote: "
                                    "restore it from version control"
                                    % (KB_MODULES_ASIDE, module[2], module[0], KB_REGISTER)]
            if reg["version"] == module[1]:
                if report is not None:
                    report["module_same"] = module
                return [], [], [], []
            if kb_version_key(module[1]) < kb_version_key(reg["version"]):
                return [], [], [], ["module %s %s from %s is here and this bundle is version "
                                    "%s, an earlier one: a module is not taken back"
                                    % (module[0], reg["version"], module[2], module[1])]
            still = sorted(_kb_show_slug(s) for s, e in reg["topics"].items()
                           if not (isinstance(e, dict) and e.get("here")))
            if still:
                return [], [], [], ["module %s %s from %s has topics that still wait to be "
                                    "placed (%s): place them (`imported place`), then import "
                                    "version %s" % (module[0], reg["version"], module[2],
                                                    ", ".join(still), module[1])]
            update = reg
    sealed = kb_unquote(meta.get("sealed")).strip().lower() == "true"
    if sealed and not module:
        return [], [], [], ["%s says the bundle is sealed and names no module: a seal is a "
                            "module's" % BUNDLE_MANIFEST]
    if sealed and not sealed_ok:
        # F-109 FS35: another project's choice binds this one only on the person's yes
        return [], [], [], [
            "module %s %s from %s is sealed: for each row it adds, the claim, validity, "
            "quantity and provenance cannot change here and the sources it gives must stay "
            "-- `check` fails when one does. You may still contest such a row, add a source "
            "of your own, move it. No command unseals a module; removing it (`imported "
            "remove`) is the way out. Ask the person, then import with --sealed-ok" % module]

    known_ids = set()
    target = kb_collect_topics(docs)
    for _slug, (_p, _t, rows) in target.items():
        for r in rows:
            if r["id"]:
                known_ids.add(r["id"])

    entries, topic_rels, written, clutter = [], [], set(), []
    guide_files, snapshot_files, feature_files = {}, {}, {}
    listed_features = set(_kb_manifest_list(meta.get("features")))
    for p in sorted(bundle.rglob("*")):
        if not p.is_file() or p.name == BUNDLE_MANIFEST:
            continue
        rel = p.relative_to(bundle).as_posix()
        dst = sdlc_core.confine_under(docs, rel)
        if dst is None:
            errors.append("bundle entry %r escapes the docs root — refusing the "
                          "whole import, not just this file" % rel)
            continue
        if kb_bundle_clutter(rel):
            clutter.append(rel)
            continue
        refusal = kb_bundle_refusal(rel, ver)
        if refusal:
            errors.append("bundle entry %r %s" % (rel, refusal))
            continue
        if ver >= KB_BUNDLE_FEATURES and kb_feature_path(rel):
            # F-109 FS13: only a document the manifest lists is set aside
            if rel not in listed_features:
                errors.append("bundle entry %r is a feature document the manifest does "
                              "not list -- %s" % (rel, _KB_NOT_KNOWLEDGE[len("is not knowledge -- "):]))
            elif p.name.lower() in set(q.name.lower() for q in feature_files.values()):
                errors.append("bundle entry %r: two feature documents share the name %s"
                              % (rel, p.name))
            elif p.stem.lower() in _KB_RESERVED_NAMES:
                errors.append("bundle entry %r: %s is a name the operating system reserves"
                              % (rel, p.name))
            else:
                feature_files[rel] = p
            continue
        if kb_bundle_guide(rel):
            guide_files[kb_bundle_guide(rel)] = p
            continue
        if kb_bundle_snapshot(rel):
            snapshot_files[kb_bundle_snapshot(rel)] = p
            continue
        if rel.startswith("topics/"):
            topic_rels.append(rel)
            if dst.is_file() and not module:
                skipped.append(rel)
                continue
            written.add(rel)             # a module's topics all turn foreign (FS27)
        entries.append((rel, p, dst))
    if report is not None:
        report["clutter"] = clutter
    for rel, p, _dst in entries:
        if rel.startswith("topics/"):
            for r in kb_parse_claims(sdlc_core.read_text(p))[0]:
                for src in kb_claim_sources(r):
                    spelled = posixpath.normpath(src.replace("\\", "/"))
                    if (spelled.lower() == KB_SET_ASIDE
                            or spelled.lower().startswith(KB_SET_ASIDE + "/")):
                        errors.append("%s: claim %s cites %s, a file of the set-aside "
                                      "place -- a claim's source is a corpus file"
                                      % (rel, r["id"] or "(no id)", src))
                    if spelled in feature_files:
                        errors.append("%s: claim %s cites %s, a feature document -- a "
                                      "claim's source is a corpus file, never a document "
                                      "set aside (distillation.md §1)"
                                      % (rel, r["id"] or "(no id)", src))
                if _kb_is_declared(r):
                    errors.append("%s: claim %s is DECLARED -- a declaration stays in "
                                  "the project that made it; export never ships one, "
                                  "so this bundle was edited by hand"
                                  % (rel, r["id"] or "(no id)"))
    if errors:
        return [], skipped, [], errors

    content, drop, rep, errors = kb_import_foreign_rulings(
        bundle, docs, topic_rels, written, project, lenient=bool(module))
    if report is not None:
        report.update(rep)
    if errors:
        return [], skipped, [], errors
    planned = [(rel, p, dst) for rel, p, dst in entries if rel not in drop]
    for rel in sorted(set(content) - set(rel for rel, _p, _d in entries)):
        planned.append((rel, None, sdlc_core.confine_under(docs, rel)))
    for rel, p, dst in planned:
        data = content[rel] if rel in content else p.read_bytes()
        if dst.is_file() and not rel.startswith("topics/"):
            if kb_sha256_bytes(dst) != hashlib.sha256(data).hexdigest():
                errors.append("%s exists with different bytes (target %s… vs "
                              "bundle %s…): content-addressed names must mean "
                              "equal content" % (rel, kb_sha256_bytes(dst)[:8],
                                                 hashlib.sha256(data).hexdigest()[:8]))
            continue
        writes.append((rel, data, dst))

    if errors:
        return [], skipped, [], errors
    needed = _kb_manifest_needed(sdlc_core.read_text(man), meta, guide_files)
    aside, guide_report = kb_set_aside_plan(docs, guide_files, snapshot_files, project,
                                            needed=needed)
    g_aside = list(aside)
    # FS37: an update may replace what the earlier version set aside, when it is
    # as it landed and no other module here holds the same file
    replace = None
    if update and isinstance(update.get("files"), dict):
        shared = set()
        for _pl, other in kb_registers(docs):
            if (other["module"], other["project"]) != (update["module"], update["project"]) \
                    and isinstance(other.get("files"), dict):
                shared |= set(other["files"])
        replace = dict((rel, d) for rel, d in update["files"].items() if rel not in shared)
    f_aside, f_report = kb_feature_aside_plan(docs, feature_files, project, replace=replace)
    aside += f_aside
    guide_report.update(f_report)
    m_aside, m_report = kb_module_aside_plan(docs, sdlc_core.read_text(man), meta, project,
                                             replace=replace)
    aside += m_aside
    guide_report.update(m_report)
    # F-109 FS27-FS31: what the topics become here -- links resolved, a module's
    # rows registered, a topic whose name exists here left waiting
    # FS27: the register names everything the module brought, with its hash as it
    # landed -- its set-aside files, the artifacts it wrote, its guides and snapshots
    def sha(data):
        return hashlib.sha256(data).hexdigest()
    files = dict((rel, sha(data)) for rel, data, _d in f_aside + m_aside)
    files.update(f_report.get("features_files") or {})
    if m_report.get("module_guide_state") == "already":
        files[m_report["module_guide"]] = kb_sha256_bytes(docs / m_report["module_guide"])
    g_written = dict((rel, sha(data)) for rel, data, _d in g_aside)
    extra = {"origin": project or "unknown",
             "artifacts": dict((rel, sha(data)) for rel, data, _d in writes
                               if rel.startswith("corpus/")),
             "guides": dict((n, g_written.get("%s/%s" % (KB_SET_ASIDE, n)))
                            for n in sorted(guide_files)),
             "snapshots": dict((rel, d) for rel, d in sorted(g_written.items())
                               if "/.sources/" in rel)}
    topic_w = [w for w in writes if w[0].startswith("topics/")]
    if update:
        landed, l_aside, landing, errors = kb_update_plan(docs, topic_w, module, update,
                                                          sealed, files, extra)
        guide_report["update"] = True
    else:
        landed, l_aside, landing, errors = kb_land_plan(docs, topic_w, module, files, extra,
                                                        sealed=sealed)
    guide_report["module_sealed"] = sealed or bool(update and update.get("sealed") is True)
    if errors:
        return [], skipped, [], errors
    writes = [w for w in writes if not w[0].startswith("topics/")] + landed
    aside += l_aside
    guide_report["landing"] = landing
    escaping = [rel for rel, _data, dst in aside
                if sdlc_core.confine_under(docs, rel) is None
                or not sdlc_core.confined_no_links(docs, dst)]
    if escaping:
        return [], skipped, [], ["set-aside destination %r reaches outside the docs root "
                                 "(a link or junction on the way) -- refusing the whole "
                                 "import, not just this file" % rel for rel in escaping]
    writes += aside
    if report is not None:
        report.update(guide_report)

    for rel, data, _dst in writes:
        if not rel.startswith("topics/") or module:
            continue                # a module reports its own rows (FS27)
        rows, _ = kb_parse_claims(data.decode("utf-8"))
        for r in rows:
            if r["id"] and r["id"] in known_ids:
                dedup.append(r["id"])
    return writes, skipped, dedup, errors


# ------------------------------------------------------- modules (F-101 B)
# A module is a bundle that also carries the project's guides -- every one not
# marked `personal: true`, code guides included -- each with the snapshot or the
# corpus artifact it rests on. Knowledge crosses, authority does not
# (portability.md par.4): a carried guide lands SET ASIDE in reference/.imported/
# with its origin recorded, and governs nothing until the person says yes to it
# and the agent runs `imported promote`.
KB_BUNDLE_GUIDES = 2                       # the bundle version that carries guides
KB_BUNDLE_FEATURES = 3                     # ...and the one that carries feature documents
KB_BUNDLE_SEALED = 4                       # ...and the one a seal makes (F-109 FS34)
KB_SET_ASIDE = "/".join(sdlc_core.SET_ASIDE_PARTS)
KB_DISCARDED = "DISCARDED.md"
_KB_DISCARDED_RE = re.compile(r"^- `(GUIDE_[A-Za-z0-9_-]+\.md)` from (.+?)\s*$")
KB_CODE_NOT_HERE = "the code this guide describes is not in this project"


def _kb_guide_source(docs, meta):
    """(kind, [docs-relative files]) of what a guide rests on: ("snapshot",
    [reference/.sources/x]), ("corpus", [artifact, its sidecar if any]), or
    (None, []) when its `distilled_from:` is neither."""
    df = kb_unquote(meta.get("distilled_from"))
    target = sdlc_core.confine_under(docs.parent, df) if df else None
    try:
        if target is None or not target.is_file() or not _memory_safe(docs, target):
            return None, []
        rel = target.resolve().relative_to(docs.resolve()).as_posix()
    except (OSError, ValueError):
        return None, []
    if kb_bundle_snapshot(rel):
        return "snapshot", [rel]
    if kb_corpus_file(rel) and not rel.endswith(".meta.md"):
        side = rel + ".meta.md"
        return "corpus", [rel] + ([side] if (docs / side).is_file() else [])
    return None, []


def kb_guide_selection(docs):
    """(carried, skipped) for an export (F-101 FS7): every guide of the project's
    router, flat reference/GUIDE_*.md, that is not `personal: true`. carried:
    [{"name", "kind" (code|document), "source" (snapshot|corpus|None),
    "files"}]; skipped: [(name, reason)]."""
    carried, skipped = [], []
    ref = docs / "reference"
    if not ref.is_dir() or not _memory_safe(docs, ref):
        return carried, skipped
    for p in sorted(ref.glob("GUIDE_*.md")):
        if not p.is_file() or not _memory_safe(docs, p):
            continue
        meta = sdlc_core.load_frontmatter(sdlc_core.read_text(p).splitlines()) or {}
        if kb_unquote(meta.get("personal")).lower() == "true":
            skipped.append((p.name, "marked personal"))
            continue
        source, files = _kb_guide_source(docs, meta)
        kind = "code" if kb_unquote(meta.get("source_kind")).lower() == "code" else "document"
        carried.append({"name": p.name, "kind": kind, "source": source, "files": files})
    return carried, skipped


def kb_discarded(docs):
    """[(name, project)] recorded in reference/.imported/DISCARDED.md -- exact
    names and projects, compared for equality, never joined as paths (T12)."""
    p = docs / KB_SET_ASIDE / KB_DISCARDED
    if not p.is_file() or p.is_symlink():
        return []
    out = []
    for line in sdlc_core.read_text(p).splitlines():
        m = _KB_DISCARDED_RE.match(line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def _kb_snapshot_of(meta):
    """The snapshot file name a guide's `distilled_from:` names under
    reference/.sources/, or None."""
    df = kb_unquote(meta.get("distilled_from")).replace("\\", "/")
    head, _, name = df.rpartition("/")
    return name if name and head.endswith("reference/.sources") else None


def kb_set_aside_plan(docs, guide_files, snapshot_files, project, needed=None):
    """(writes, report) for the guides of a version-2 bundle (F-101 FS8). Each
    lands in reference/.imported/ with `imported_from:` (and, for a code guide,
    that its code is not here); its snapshot in reference/.imported/.sources/.
    A guide already in force, already set aside, or discarded before from the
    same project is skipped and named, never overwritten; so is its snapshot."""
    aside = docs / KB_SET_ASIDE
    discarded = set(kb_discarded(docs))
    origin = project or "unknown"
    needed = dict(needed or {})
    writes, report = [], {"guides": [], "guides_skipped": [], "guides_needed": [],
                          "guides_reasons": needed}
    skip_snaps = set()
    for name in sorted(guide_files):
        data = guide_files[name].read_bytes()
        meta = sdlc_core.load_frontmatter(sdlc_core.bom_text(data)[1].splitlines()) or {}
        why = None
        if (docs / "reference" / name).exists():
            why = "a guide of that name is in force here"
        elif (aside / name).exists():
            why = "a guide of that name is already set aside"
        elif (name, origin) in discarded:
            why = "discarded before (imported undiscard %s to take it again)" % name
        if why:
            if name in needed:
                why += " (needed by this module)"
            report["guides_skipped"].append((name, why))
            skip_snaps.add(_kb_snapshot_of(meta))
            continue
        # F-109 FS21: a scope is the sending project's own judgement, never ours
        keys = {"imported_from": origin, "applies": None,
                "imported_needed": (", ".join(needed[name]) or "true") if name in needed
                else None}
        if kb_unquote(meta.get("source_kind")).lower() == "code":
            keys["imported_note"] = KB_CODE_NOT_HERE
        try:
            data = sdlc_core.frontmatter_with_keys(data, keys)
        except ValueError as exc:
            report["guides_skipped"].append((name, "unreadable frontmatter: %s" % exc))
            skip_snaps.add(_kb_snapshot_of(meta))
            continue
        writes.append(("%s/%s" % (KB_SET_ASIDE, name), data, aside / name))
        report["guides"].append(name)
        if name in needed:
            report["guides_needed"].append(name)
    for name in sorted(snapshot_files):
        if name in skip_snaps:
            continue
        data = snapshot_files[name].read_bytes()
        dst = aside / ".sources" / name
        if dst.exists():
            if not dst.is_file() or kb_sha256_bytes(dst) != hashlib.sha256(data).hexdigest():
                report["guides_skipped"].append(
                    (".sources/" + name, "a set-aside snapshot of that name differs"))
            continue
        writes.append(("%s/.sources/%s" % (KB_SET_ASIDE, name), data, dst))
    return writes, report


KB_FEATURES_ASIDE = KB_SET_ASIDE + "/features"
KB_LINK_WORDS = sdlc_core.LINK_WORDS       # the importer's own words for a code
_KB_LINK_CODES = tuple(code for code, _w in KB_LINK_WORDS)
_KB_NEEDED_LINE_RE = re.compile(r"^- needed `(GUIDE_[A-Za-z0-9_-]+\.md)`: ([a-z, -]+)$")
_KB_RESERVED_NAMES = set(["con", "prn", "aux", "nul"] + ["com%d" % i for i in range(1, 10)]
                         + ["lpt%d" % i for i in range(1, 10)])


# F-109 B: a module has a name and a version (FS26) and may carry a guide for
# importing or updating it (FS14-FS16) -- the exporter's account, in the
# manifest after its header and body. It is another project's prose: judged by
# one function on both sides, set aside in the module's own folder, printed by
# no command, never promoted.
KB_MODULES_ASIDE = KB_SET_ASIDE + "/modules"
KB_MODULE_GUIDE = "GUIDE.md"
KB_MODULE_GUIDE_MAX = 8000                 # characters: an account, not a manual
KB_MODULE_GUIDE_SECTIONS = ("What this module is for", "What is left out on purpose",
                            "What to expect after import",
                            "What changed since the earlier version")


def kb_version_key(version):
    """A version -- whole numbers joined by dots -- as a tuple compared number
    by number (FS26), or None when it is not one."""
    if not isinstance(version, str) or not sdlc_core.MODULE_VERSION_RE.fullmatch(version):
        return None
    return tuple(int(x) for x in version.split("."))


def kb_module_name(name):
    """`name` when it can name a module -- letters, digits, `_`, `-`, not a
    name the operating system reserves -- else None (T3)."""
    if (isinstance(name, str) and sdlc_core.MODULE_NAME_RE.fullmatch(name)
            and name.lower() not in _KB_RESERVED_NAMES):
        return name
    return None


def _kb_guide_split(text):
    """(header lines, body) of a module guide; (None, text) with no closed header."""
    lines = sdlc_core.bom_text(text.encode("utf-8"))[1].replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1:])
    return None, text


def kb_module_guide(text):
    """(name, version, {section: text}, errors) for a module guide (F-109 FS14,
    FS15). The same judgement on export and on import. An error names the rule
    broken and a section's fixed title, never a word of the guide: on import
    the guide is external input (T8)."""
    errors, name, version, sections = [], None, None, {}
    header, body = _kb_guide_split(text)
    if header is None:
        errors.append("no header: a guide opens with `---`, `module: <name>`, "
                      "`version: <version>`, `---`")
    else:
        keys = {}
        for line in header:
            m = re.match(r"^(module|version):[ \t]*(.*?)[ \t]*$", line)
            if m:
                keys.setdefault(m.group(1), m.group(2))
        name, version = kb_module_name(keys.get("module")), keys.get("version")
        if not keys.get("module"):
            errors.append("no `module:` name in its header")
        elif name is None:
            errors.append("its `module:` name holds something other than letters, digits, "
                          "`_` and `-`, or is a name the operating system reserves")
        if not version:
            errors.append("no `version:` in its header")
        elif kb_version_key(version) is None:
            errors.append("its `version:` is not whole numbers joined by dots")
        if kb_version_key(version or "") is None:
            version = None
    current, seen = None, []
    for line in body.split("\n"):
        title = line[3:].strip() if line.startswith("## ") else None
        if title in KB_MODULE_GUIDE_SECTIONS:
            current = title
            seen.append(title)
            sections.setdefault(title, "")
        elif current is not None:
            sections[current] += line + "\n"
    for title in KB_MODULE_GUIDE_SECTIONS:
        if title not in sections:
            errors.append("section missing: `## %s`" % title)
        elif seen.count(title) > 1:
            errors.append("section given twice: `## %s`" % title)
        elif not sections[title].strip():
            errors.append("section empty: `## %s`" % title)
    for n, line in enumerate(text.split("\n"), 1):
        kind = kb_credential_line_kind(line)
        if kind:
            errors.append("line %d holds a credential-shaped value (%s)" % (n, kind))
    if len(text) > KB_MODULE_GUIDE_MAX:
        errors.append("longer than %d characters" % KB_MODULE_GUIDE_MAX)
    return name, version, sections, errors


def kb_module_guide_text(name, version, text, origin=None):
    """The guide as it travels and as it lands: its header rebuilt from the
    judged name and version -- no other key of the writer's header crosses --
    and, on landing, the project it came from."""
    _header, body = _kb_guide_split(text)
    head = ["---", "module: %s" % name, "version: %s" % version]
    if origin is not None:
        head.append("imported_from: %s" % origin)
    return "\n".join(head + ["---"]) + "\n" + body.rstrip("\n") + "\n"


def _kb_manifest_split(text):
    """(the manifest's own lines, the guide after them or None). A manifest's
    own body holds no `---` line: the first one after its header opens the
    guide (FS15)."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return lines, None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return lines, None
    start = next((i for i in range(end + 1, len(lines)) if lines[i] == "---"), None)
    if start is None:
        return lines, None
    return lines[:start], "\n".join(lines[start:])


def kb_manifest_guide(manifest_text):
    """The module guide a manifest carries, or None."""
    return _kb_manifest_split(manifest_text)[1]


def kb_module_aside_plan(docs, manifest_text, meta, project, replace=None):
    """(writes, report) for a module's name and guide (F-109 FS16, FS26). The
    guide is judged again by the export's rule and lands in
    reference/.imported/modules/<project>/<module>/GUIDE.md; one that fails is
    skipped, with a reason from this importer's own words. A copy already there
    is kept: equal, nothing to do; different, skipped and named."""
    report = {"module": None, "module_guide": None, "module_guide_state": None,
              "module_guide_why": None}
    name = kb_module_name(kb_unquote(meta.get("module")).strip())
    version = kb_unquote(meta.get("module_version")).strip()
    guide = kb_manifest_guide(manifest_text)
    if name is None or kb_version_key(version) is None:
        if guide is not None:
            report["module_guide_state"] = "skipped"
            report["module_guide_why"] = ("the manifest gives its module no usable name "
                                          "and version")
        return [], report
    folder = kb_safe_folder(project)
    report["module"] = (name, version, folder)
    if guide is None:
        return [], report
    gname, gversion, _sections, errors = kb_module_guide(guide)
    if not errors and (gname, gversion) != (name, version):
        errors = ["its name or version is not the manifest's"]
    if errors:
        report["module_guide_state"] = "skipped"
        report["module_guide_why"] = ("it does not pass the check an export applies (%s)"
                                      % "; ".join(errors))
        return [], report
    rel = "%s/%s/%s/%s" % (KB_MODULES_ASIDE, folder, name, KB_MODULE_GUIDE)
    data = kb_module_guide_text(name, version, guide, project or "unknown").encode("utf-8")
    dst = docs / KB_MODULES_ASIDE / folder / name / KB_MODULE_GUIDE
    report["module_guide"] = rel
    if dst.exists():
        if dst.is_file() and kb_sha256_bytes(dst) == hashlib.sha256(data).hexdigest():
            report["module_guide_state"] = "already"
        elif replace is not None and dst.is_file() and replace.get(rel) == kb_sha256_bytes(dst):
            # FS37: the copy the earlier version set aside, untouched since
            report["module_guide_state"] = "set aside"
            return [(rel, data, dst)], report
        else:
            report["module_guide_state"] = "skipped"
            report["module_guide_why"] = ("a set-aside guide of this module differs -- "
                                          "delete it and import again to take this one")
        return [], report
    report["module_guide_state"] = "set aside"
    return [(rel, data, dst)], report


def _kb_manifest_list(value):
    """The items of a manifest's `[a, b]` value."""
    v = kb_unquote(value).strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip() for x in v.split(",") if x.strip()]


def _kb_manifest_needed(text, meta, guide_files):
    """{guide: [codes]} a manifest marks as needed (F-109 FS8). The manifest
    is external input: a mark counts only for a guide the bundle carries, by
    exact name, and a reason only as a code of this importer's own list --
    nothing of the manifest's text is ever printed (T5)."""
    out = dict((n, []) for n in _kb_manifest_list(meta.get("guides_required"))
               if n in guide_files)
    for line in _kb_manifest_split(text)[0]:
        m = _KB_NEEDED_LINE_RE.match(line.rstrip())
        if m and m.group(1) in out:
            out[m.group(1)] = [c.strip() for c in m.group(2).split(",")
                               if c.strip() in _KB_LINK_CODES]
    return out


def kb_safe_folder(name):
    """A project's name as a folder of the set-aside place: letters, digits,
    `_` and `-` only; `unknown` when nothing is left or the name is one the
    operating system reserves (F-109 T3)."""
    s = re.sub(r"[^A-Za-z0-9_-]", "", name or "")[:64]
    return "unknown" if not s or s.lower() in _KB_RESERVED_NAMES else s


def kb_feature_aside_plan(docs, feature_files, project, replace=None):
    """(writes, report) for the feature documents of a version-3 bundle (F-109
    FS4): each lands in reference/.imported/features/<project>/ with
    `imported_from:`, where no reader of this project's documents looks, and is
    never promoted. A file of that name from that project is kept when equal
    and skipped and named when it differs."""
    folder = kb_safe_folder(project)
    origin = project or "unknown"
    writes, report = [], {"features": [], "features_skipped": [], "features_folder": folder,
                          "features_files": {}}
    for rel in sorted(feature_files):
        name = feature_files[rel].name
        data = feature_files[rel].read_bytes()
        try:
            data = sdlc_core.frontmatter_with_keys(data, {"imported_from": origin})
        except ValueError as exc:
            report["features_skipped"].append((name, "unreadable frontmatter: %s" % exc))
            continue
        dst = docs / KB_FEATURES_ASIDE / folder / name
        if dst.exists():
            if dst.is_file() and kb_sha256_bytes(dst) == hashlib.sha256(data).hexdigest():
                report["features_files"]["%s/%s/%s" % (KB_FEATURES_ASIDE, folder, name)] = \
                    hashlib.sha256(data).hexdigest()
            frel = "%s/%s/%s" % (KB_FEATURES_ASIDE, folder, name)
            if replace and dst.is_file() and replace.get(frel) == kb_sha256_bytes(dst) \
                    and kb_sha256_bytes(dst) != hashlib.sha256(data).hexdigest():
                # FS37: the copy the earlier version set aside, untouched since
                writes.append((frel, data, dst))
                report["features"].append(name)
                continue
            if not dst.is_file() or kb_sha256_bytes(dst) != hashlib.sha256(data).hexdigest():
                report["features_skipped"].append(
                    (name, "a set-aside copy of that name differs -- delete it and import "
                           "again to take this one"))
            continue
        writes.append(("%s/%s/%s" % (KB_FEATURES_ASIDE, folder, name), data, dst))
        report["features"].append(name)
    return writes, report


def kb_feature_docs(docs):
    """{rel: {"text", "kind", "stem", "uid"}} for every feature document of the
    project, and [(rel, why)] for the ones whose name cannot travel."""
    found, bad = {}, []
    for prefix, lead, kind in _KB_FEATURE_KINDS:
        folder = docs / prefix.rstrip("/")
        if not folder.is_dir() or not _memory_safe(docs, folder):
            continue
        for p in sorted(folder.glob(lead + "*.md")):
            rel = prefix + p.name
            if rel in found or not p.is_file() or not _memory_safe(docs, p) \
                    or p.name.lower() == "index.md":
                continue
            if kb_feature_path(rel) != kind:
                if kind != "adr" or not any(p.name.startswith(l) for _p, l, _k in
                                            _KB_FEATURE_KINDS if l):
                    bad.append((rel, "its name holds a character other than letters, "
                                     "digits, `_` and `-`"))
                continue
            text = sdlc_core.read_text(p)
            uid = ""
            if kind == "analysis":
                meta = sdlc_core.load_frontmatter(text.splitlines()) or {}
                uid = kb_unquote(meta.get("id")).strip()
            found[rel] = {"text": text, "kind": kind, "stem": p.name[:-3], "uid": uid}
    return found, bad


def _kb_names(text, *tokens):
    """True when `text` holds one of the tokens as a whole word."""
    return any(t and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(t), text) for t in tokens)


def kb_feature_closure(docs, names, with_names=()):
    """(carried, staying, errors) for the named features (F-109 FS1, FS2).
    carried: {rel: reason}, the selected analyses, the feature documents they
    name by file name or unit id, the ADRs and feature Visions that name them,
    and whatever `with_names` asks for. staying: [(rel, reason)], what
    surrounds the selection a step further, which the agent shows the person
    and which travels only when named."""
    found, bad = kb_feature_docs(docs)
    errors, carried, around = [], {}, {}

    def links(a, b):
        return _kb_names(found[a]["text"], found[b]["stem"], found[b]["uid"])

    selected = []
    for raw in names:
        n = raw[:-3] if raw.endswith(".md") else raw
        hits = [rel for rel, d in found.items() if d["kind"] == "analysis"
                and n in (d["stem"], d["stem"][len("ANALYSIS_"):], d["uid"])]
        if len(hits) != 1:
            errors.append("%s feature %r%s" % (
                "no such" if not hits else "more than one", raw,
                "" if not hits else ": " + ", ".join(sorted(hits))))
            continue
        selected.append(hits[0])
        carried[hits[0]] = "selected"
    if errors:
        return {}, [], errors
    for s in selected:
        for b in sorted(found):
            if b in carried:
                continue
            kind = found[b]["kind"]
            if links(s, b):
                carried.setdefault(b, "named by %s" % s)
            elif links(b, s) and kind in ("adr", "vision"):
                carried.setdefault(b, "names %s" % s)
            elif links(b, s) and kind == "spike":
                around.setdefault(b, "names %s" % s)
    for one in [r for r in sorted(carried) if r not in selected]:
        for b in sorted(found):
            if b in carried or b in around:
                continue
            if links(one, b):
                around[b] = "named by %s" % one
            elif links(b, one) and found[b]["kind"] == "adr":
                around[b] = "names %s" % one
    for raw in with_names:
        n = raw[:-3] if raw.endswith(".md") else raw
        hits = [rel for rel, d in found.items() if n in (d["stem"], rel[:-3])]
        if len(hits) != 1:
            errors.append("--with %r names %s" % (
                raw, "no feature document" if not hits else "more than one: "
                + ", ".join(sorted(hits))))
            continue
        carried.setdefault(hits[0], "named with --with")
        around.pop(hits[0], None)
    if errors:
        return {}, [], errors
    staying = sorted(around.items()) + [(rel, why + " -- rename it to carry it")
                                        for rel, why in bad
                                        if _kb_names(" ".join(found[s]["text"] for s in selected),
                                                     Path(rel).stem)]
    return carried, staying, []


def kb_guide_scope(meta):
    """A guide's recorded scope (F-109 FS21): ("here",), ("any-module",),
    ("names", [..]) or None when none is recorded."""
    v = kb_unquote(meta.get("applies")).strip()
    if not v:
        return None
    if v in ("here", "any-module"):
        return (v,)
    return ("names", _kb_manifest_list(v))


def kb_document_links(docs, guides, slugs, selected, artifacts, features):
    """{guide name: [codes]} -- the mechanical links that tie a guide to what
    a module carries, in either direction (F-109 FS6). Pure; no judgement."""
    found, _bad = kb_feature_docs(docs)
    carried_ids = set(r["id"] for _s, (_p, _t, rows) in selected.items() for r in rows if r["id"])
    carried_text = [t for _s, (_p, t, _r) in selected.items()]
    carried_text += [found[rel]["text"] for rel in features if rel in found]
    tokens = []
    for rel in features:
        if rel in found:
            tokens += [found[rel]["stem"], found[rel]["uid"]]
    arts = [a for a in artifacts if not a.endswith(".meta.md")]
    out, texts = {}, {}
    for g in guides:
        p = docs / "reference" / g["name"]
        text = sdlc_core.read_text(p)
        meta = sdlc_core.load_frontmatter(text.splitlines()) or {}
        texts[g["name"]] = text
        codes = []
        if set(_kb_manifest_list(meta.get("topics"))) & set(slugs):
            codes.append("topic")
        body = text.split("\n---", 1)[-1] if text.startswith("---") else text
        if any(len(s) >= 3 and _kb_names(body, s) for s in slugs):
            codes.append("slug")
        if set(re.findall(r"\b[0-9a-f]{12}\b", body)) & carried_ids:
            codes.append("claim")
        if any(a in body for a in arts):
            codes.append("artifact")
        if _kb_names(body, *tokens):
            codes.append("feature")
        if any(f in arts for f in g.get("files", ())):
            codes.append("source")
        if any(g["name"] in t or _kb_names(t, g["name"][:-3]) for t in carried_text):
            codes.append("named-by")
        out[g["name"]] = codes
    changed = True
    while changed:
        changed = False
        for name in out:
            if "guide" in out[name] or out[name]:
                continue
            if any(out[other] and name in texts[other] for other in out if other != name):
                out[name].append("guide")
                changed = True
    return out


def kb_module_guides(docs, carried, skipped, slugs, selected, artifacts, features,
                     require=(), partial=False):
    """Which guides a module carries, which it needs and which stay (F-109
    FS6-FS9, FS22). Returns (travel, needed, stay, personal_needed, errors):
    travel is the carried list of kb_guide_selection it keeps; needed maps a
    travelling guide to its codes; stay is [(name, reason)]; personal_needed is
    [(name, codes)] for a guide the module needs that is marked personal."""
    found, _bad = kb_feature_docs(docs)
    names = set(slugs)
    for rel in features:
        if rel in found:
            d = found[rel]
            names |= set([d["stem"], d["uid"]]) - set([""])
            if d["stem"].startswith("ANALYSIS_"):
                names.add(d["stem"][len("ANALYSIS_"):])
    personal = [dict(name=n, kind="document", source=None, files=[]) for n, _why in skipped]
    links = kb_document_links(docs, list(carried) + personal, slugs, selected, artifacts,
                              features)
    known = set(g["name"] for g in carried) | set(n for n, _w in skipped)
    errors = ["--require %r is not a guide of this project" % r for r in require
              if r not in known]
    errors += ["--require %r is marked personal: it cannot leave -- record "
               "personal=false on the person's answer first" % r
               for r in require if r in set(n for n, _w in skipped)]
    if errors:
        return [], {}, [], [], errors
    travel, needed, stay = [], {}, []
    for g in carried:
        meta = sdlc_core.load_frontmatter(
            sdlc_core.read_text(docs / "reference" / g["name"]).splitlines()) or {}
        scope = kb_guide_scope(meta)
        codes = list(links.get(g["name"], ()))
        if scope == ("any-module",):
            codes.append("any-module")
        elif scope and scope[0] == "names" and set(scope[1]) & names:
            codes.append("scope")
        if g["name"] in require:
            codes.append("agent")
        if codes:
            travel.append(g)
            needed[g["name"]] = codes
        elif not partial or scope is None:
            travel.append(g)
        elif scope == ("here",):
            stay.append((g["name"], "it applies to this project only (applies: here)"))
        else:
            stay.append((g["name"], "it applies to %s, none of which is carried"
                         % ", ".join(scope[1])))
    personal_needed = [(n, links[n]) for n, _w in skipped if links.get(n)]
    return travel, needed, stay, personal_needed, []


def kb_export_left_behind(docs, slugs, selected):
    """[line] naming what a partial export leaves (F-109 FS24): every topic
    below a chosen one, at any depth, and every relation whose topic stays."""
    tdir = docs / "topics"
    parents = {}
    if tdir.is_dir():
        for p in sorted(tdir.glob("*.md")):
            if p.name == "INDEX.md":
                continue
            meta = sdlc_core.load_frontmatter(sdlc_core.read_text(p).splitlines()) or {}
            parents[(kb_unquote(meta.get("topic")) or p.stem).strip()] = _as_list(
                meta.get("parents"))
    lines = []
    for chosen in slugs:
        below, frontier = [], [chosen]
        while frontier:
            nxt = [s for s in sorted(parents) if s not in below and s != chosen
                   and set(parents[s]) & set(frontier)]
            below += nxt
            frontier = nxt
        for s in below:
            if s not in selected:
                lines.append("topic %s: below %s, stays here" % (s, chosen))
    for slug in sorted(selected):
        for r in selected[slug][2]:
            for part in (r.get("about") or "").split(";"):
                pred, sep, target = part.partition("->")
                pred, target = pred.strip(), target.strip()
                # the reserved mark points at an analysis, never at a topic: the
                # topic test alone leaves it out, and nothing here reads the mark
                if sep and target in parents and target not in selected:
                    lines.append("claim %s: %s -> %s, a topic that stays here"
                                 % (r["id"] or "(no id)", pred, target))
    return lines


def kb_cmd_imported(root, docs, action, name):
    """`imported promote|discard|undiscard <GUIDE_x.md>` (F-101 FS8), run by the
    agent on the person's answer for that guide. `name` is matched against the
    set-aside listing (or DISCARDED.md), never joined as a path. Exit 2 with the
    reason, nothing changed, on a name not there or, for promote, in force."""
    aside = docs / KB_SET_ASIDE

    def refuse(msg):
        print("[ERROR] imported %s: %s -- nothing changed." % (action, msg))
        return 2
    record = aside / KB_DISCARDED
    if action == "undiscard":
        if name not in {n for n, _p in kb_discarded(docs)}:
            return refuse("%r is not in %s/%s" % (name, KB_SET_ASIDE, KB_DISCARDED))
        if not sdlc_core.confined_no_links(docs, record):
            return refuse("%s/%s reaches outside the docs root (a link or junction on "
                          "the way)" % (KB_SET_ASIDE, KB_DISCARDED))
        bom, text = sdlc_core.bom_text(record.read_bytes())
        nl = "\r\n" if "\r\n" in text else "\n"
        kept = [ln for ln in text.split(nl)
                if not (_KB_DISCARDED_RE.match(ln)
                        and _KB_DISCARDED_RE.match(ln).group(1) == name)]
        record.write_bytes(bom + nl.join(kept).encode("utf-8"))
        print("[ok] %s removed from %s/%s: the next import sets it aside again"
              % (name, KB_SET_ASIDE, KB_DISCARDED))
        return 0
    listing = sdlc_core.set_aside_guides(root, docs.name)
    if name not in listing:
        return refuse("%r is not a set-aside guide (set aside: %s)"
                      % (name, ", ".join(listing) or "none"))
    src = aside / name
    if not sdlc_core.confined_no_links(docs, src):
        return refuse("%s/%s reaches outside the docs root (a link or junction on the way)"
                      % (KB_SET_ASIDE, name))
    meta = sdlc_core.load_frontmatter(sdlc_core.read_text(src).splitlines()) or {}
    snap = _kb_snapshot_of(meta)
    snap_src = aside / ".sources" / snap if snap else None
    if snap_src is not None and not (snap_src.is_file() and not snap_src.is_symlink()):
        snap_src = None
    if snap_src is not None and not sdlc_core.confined_no_links(docs, snap_src):
        return refuse("%s/.sources/%s reaches outside the docs root (a link or junction on "
                      "the way)" % (KB_SET_ASIDE, snap))
    if action == "promote":
        dst = docs / "reference" / name
        targets = [dst] + ([docs / "reference" / ".sources" / snap] if snap_src else [])
        for target in targets:
            if not sdlc_core.confined_no_links(docs, target):
                return refuse("%s reaches outside the docs root (a link or junction on "
                              "the way)" % target.relative_to(docs).as_posix())
        if dst.exists():
            return refuse("%s is already in force in reference/: it is never overwritten"
                          % name)
        sdst = docs / "reference" / ".sources" / snap if snap_src else None
        if sdst is not None and sdst.exists() and (
                not sdst.is_file() or kb_sha256_bytes(sdst) != kb_sha256_bytes(snap_src)):
            return refuse("reference/.sources/%s exists with different bytes" % snap)
        dst.write_bytes(src.read_bytes())
        src.unlink()
        if sdst is not None:
            if not sdst.exists():
                sdst.parent.mkdir(parents=True, exist_ok=True)
                sdst.write_bytes(snap_src.read_bytes())
            snap_src.unlink()
        with sdlc_core._docs_dir_as(docs.name):
            (docs / "reference" / "INDEX.md").write_text(
                sdlc_core.build_guide_index(root), encoding="utf-8")
        print("[ok] reference/%s is in force%s; the guide router is regenerated. "
              "Once committed it governs everyone on the project." %
              (name, " (snapshot in reference/.sources/%s)" % snap if sdst is not None else ""))
        return 0
    origin = kb_unquote(meta.get("imported_from")) or "unknown"
    if not sdlc_core.confined_no_links(docs, record):
        return refuse("%s/%s reaches outside the docs root (a link or junction on the way)"
                      % (KB_SET_ASIDE, KB_DISCARDED))
    src.unlink()
    if snap_src is not None:
        snap_src.unlink()
    line = "- `%s` from %s" % (name, origin)
    if record.is_file():
        bom, text = sdlc_core.bom_text(record.read_bytes())
        nl = "\r\n" if "\r\n" in text else "\n"
        record.write_bytes(bom + (text.rstrip("\r\n") + nl + line + nl).encode("utf-8"))
    else:
        record.write_text("# Discarded imported guides\n\nWritten by `imported discard`: "
                          "a later import of the same guide from the same project skips "
                          "it. `imported undiscard <name>` removes a line.\n\n%s\n" % line,
                          encoding="utf-8")
    print("[ok] %s and its snapshot deleted (the bundle still holds them); recorded in "
          "%s/%s as discarded from %s" % (name, KB_SET_ASIDE, KB_DISCARDED, origin))
    return 0


# ------------------------------------------- a module lands (F-109 FS27-FS33)
# A bundle that names itself a module registers what it brought: the register
# is generated, kept in the module's folder of the set-aside place, and is the
# one answer to "whose row is this". A topic whose name exists here is never
# merged by the import: it waits in the module's folder until the agent places
# it. A row this project already held stays this project's own.
KB_REGISTER = "REGISTER.json"
KB_WAITING = "waiting"


def _kb_show_id(rid):
    """An id as it may be printed: a bundle's cell is external input."""
    return rid if re.fullmatch(r"[0-9a-f]{12}", rid or "") else "(an id of another form)"


def _kb_show_slug(slug):
    return slug if SLUG_RE.match(slug or "") else "(a name that is no topic name)"


def _kb_topic_gone(meta):
    """A topic's tombstone: superseded, its readers sent on by `redirect_to`."""
    return ((meta or {}).get("status") or "").strip() == "SUPERSEDED"


def _kb_topic_slug(text, rel):
    """(slug, meta) of a topic's text, as kb_load_topics names it."""
    meta = sdlc_core.load_frontmatter(text.splitlines()) or {}
    return (meta.get("topic") or posixpath.basename(rel)[:-3]).strip(), meta


def kb_manifest_module(meta):
    """(name, version) when a manifest names its module usably, else None."""
    name = kb_module_name(kb_unquote(meta.get("module")).strip())
    version = kb_unquote(meta.get("module_version")).strip()
    if name is None or kb_version_key(version) is None:
        return None
    return name, version


def kb_register_load(docs, path):
    """A module's register, or None when it is absent or not one this
    validator wrote: its names are checked again before any is printed."""
    try:
        if not path.is_file() or path.is_symlink() \
                or not sdlc_core.confined_no_links(docs, path):
            return None
        reg = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not (isinstance(reg, dict) and reg.get("module") == path.parent.name
            and kb_module_name(reg.get("module")) is not None
            and reg.get("project") == path.parent.parent.name
            and kb_version_key(reg.get("version")) is not None
            and isinstance(reg.get("rows"), dict) and isinstance(reg.get("topics"), dict)
            and isinstance(reg.get("held"), list) and isinstance(reg.get("pending"), list)
            and all(isinstance(s, str) and isinstance(e, dict)
                    and (e.get("here") is None or isinstance(e.get("here"), str))
                    for s, e in reg["topics"].items())
            and all(isinstance(i, str) for i in reg["rows"])):
        return None
    return reg


def kb_register_bytes(reg):
    return (json.dumps(reg, indent=1, sort_keys=True) + "\n").encode("utf-8")


def kb_registers(docs):
    """[(module folder, register)] for every module registered here."""
    base = docs / KB_MODULES_ASIDE
    out = []
    if not base.is_dir() or not _memory_safe(docs, base):
        return out
    for p in sorted(base.glob("*/*/" + KB_REGISTER)):
        reg = kb_register_load(docs, p)
        if reg is not None:
            out.append((p.parent, reg))
    return out


def _kb_register_row(row, state, slug):
    """What the register keeps of a row a module added (FS27): where it went,
    its state as it landed, and the fingerprint of what the module said."""
    return {"topic": slug, "state": state, "fp": _kb_row_fp(row),
            "sources": sorted(_kb_row_sources(row))}


def _kb_row_fp(row):
    """The cells a seal fixes (FS34): claim, validity, quantity, provenance."""
    return hashlib.sha256("\x1f".join(
        [row["claim"], row["valid"], row["qty"], row["prov"]]).encode("utf-8")).hexdigest()


def _kb_row_sources(row):
    return [s.strip() for s in row["source"].split(";") if s.strip()]


def _kb_held_rows(docs):
    """{id: row} of every claim this project holds."""
    held = {}
    for _slug, (_p, _t, rows) in kb_collect_topics(docs).items():
        for r in rows:
            if r["id"]:
                held.setdefault(r["id"], r)
    return held


def _kb_owned(here):
    owned = {}
    for slug, n in here.items():
        if not _kb_topic_gone(n["meta"]):
            for c in _as_list(n["meta"].get("owns")):
                owned.setdefault(c, slug)
    return owned


def kb_land_rows(text, held, taken=()):
    """A module topic's rows against the rows held here (FS30, FS31).
    -> (text without the rows already here, [(row, state, line)] added,
    [ids already here], [of those, the ids whose claim reads differently],
    [(added id, held id)] contests left out, [ids this import already landed
    from another topic of the module -- kept once]).

    A row whose id is here is not added: the one here stands, untouched. A
    contest between an added row and a row held here is left out unless the
    held row already names it back -- the import never edits a row here."""
    rows = kb_parse_claims(text)[0]
    lines = text.split("\n")
    added, here, differs, pairs, gone, twice, seen = [], [], [], [], set(), [], set(taken)
    for r in rows:
        rid, i = r["id"], r["_line"] - 1
        if rid and rid in seen:
            twice.append(rid)
            gone.add(i)
            continue
        seen.add(rid)
        if rid and rid in held:
            here.append(rid)
            if " ".join(r["claim"].split()) != " ".join(held[rid]["claim"].split()):
                differs.append(rid)
            gone.add(i)
            continue
        kind, targets = _kb_states(r["state"])
        state = r["state"]
        if kind == "CONTESTED":
            keep = []
            for t in targets:
                hkind, hts = _kb_states(held[t]["state"]) if t in held else (None, [])
                if t in held and not (hkind == "CONTESTED" and rid in hts):
                    pairs.append((rid, t))
                else:
                    keep.append(t)
            if keep != targets:
                state = ("CONTESTED " + ", ".join(keep)) if keep else "OK"
                lines[i] = _kb_replace_cells(lines[i], {CLAIM_COLUMNS.index("state"): state})
        added.append((r, state, lines[i]))
    return ("\n".join(ln for i, ln in enumerate(lines) if i not in gone),
            added, here, differs, pairs, twice)


def _kb_row_notes(here, differs, pairs, twice=()):
    out = []
    for rid in twice:
        out.append("[note] row %s is in the module twice: kept once" % _kb_show_id(rid))
    for rid in differs:
        out.append("[note] row %s is already here and its text differs from the module's: "
                   "the one here stands, untouched" % _kb_show_id(rid))
    for a, b in pairs:
        out.append("[note] pair %s / %s: the module contests a row this project held -- "
                   "the contest is left out, decide it here"
                   % (_kb_show_id(a), _kb_show_id(b)))
    return out


def kb_resolve_links(data, slug, meta, exists, moved, waiting, owned, shown=None):
    """The header links of a topic as they hold in this project (FS28).
    -> (bytes, lines to print, pending links). A link to a topic that lands
    with it follows where that topic went; to a module topic that waits, it is
    left out and kept as pending; to any other topic it is kept when a topic of
    that name exists here, dropped otherwise -- and named either way. An `owns`
    entry another topic here holds is dropped and named. `owned` gains what
    this topic keeps."""
    shown = shown or slug
    keys, said, pending = {}, [], []

    def one(target, key):
        if target in moved:
            return moved[target]
        if target in waiting:
            said.append("link %s -> %s: waits with %s, written when it is placed"
                        % (_kb_show_slug(shown), _kb_show_slug(target), _kb_show_slug(target)))
            pending.append({"from": slug, "key": key, "to": target})
            return None
        if target in exists and SLUG_RE.match(target):
            said.append("link %s -> %s: kept, a topic of that name exists here"
                        % (_kb_show_slug(shown), target))
            return target
        said.append("link %s -> %s: dropped, no such topic here"
                    % (_kb_show_slug(shown), _kb_show_slug(target)))
        return None

    if _kb_topic_gone(meta):
        target = (meta.get("redirect_to") or "").strip()
        to = one(target, "redirect_to")
        if to is None:
            return None, said, []
        if to != target:
            keys["redirect_to"] = to
    else:
        parents, new = _as_list(meta.get("parents")), []
        for p in parents:
            to = one(p, "parents")
            if to and to not in new:
                new.append(to)
        if new != parents:
            keys["parents"] = "[%s]" % ", ".join(new)
        related = (meta.get("related") or "").strip()
        if related:
            to = one(related, "related")
            if to != related:
                keys["related"] = to
        owns, kept = _as_list(meta.get("owns")), []
        for c in owns:
            if c in owned:
                said.append("owns %s of %s: dropped, another topic here holds it"
                            % (c if OWNS_RE.match(c) else "(an entry of another form)",
                               _kb_show_slug(shown)))
            else:
                kept.append(c)
                owned[c] = shown
        if kept != owns:
            keys["owns"] = ("[%s]" % ", ".join(kept)) if kept else None
    if keys:
        data = _kb_header_keys(data, keys)
    return data, said, pending


def _kb_header_keys(data, keys):
    """A topic's header with the named keys written, replaced or (None)
    removed. Lines are taken as `load_frontmatter` takes them -- split on the
    line feed, whatever ending each carries -- so a file of mixed endings is
    edited where it is read (the core's writer splits on the file's one
    ending, and misses the header of such a file)."""
    bom, text = sdlc_core.bom_text(data)
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("opens a header it never closes")
    end = next((i for i in range(1, min(len(lines), 60)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("opens a header it never closes")
    if any(len(ln.rstrip("\r").splitlines()) > 1 for ln in lines[:end]):
        raise ValueError("holds a line separator inside a header line")
    cr = "\r" if lines[0].endswith("\r") else ""
    for key, value in keys.items():
        pat = re.compile(r"^" + re.escape(key) + r"\s*:", re.I)
        hits = [i for i in range(1, end) if pat.match(lines[i])]
        for i in reversed(hits if value is None else hits[1:]):
            del lines[i]
            end -= 1
        if value is None:
            continue
        if hits:
            lines[hits[0]] = "%s: %s%s" % (key, value, cr)
        else:
            lines.insert(end, "%s: %s%s" % (key, value, cr))
            end += 1
    return bom + "\n".join(lines).encode("utf-8")


def kb_ledger_errors(docs):
    """Everything `graph` fails on: the topic graph, the claim ledger, the seals."""
    return kb_graph_check(docs)[0] + kb_check_claims(docs)[0] + kb_seal_errors(docs)


def kb_land_plan(docs, topic_w, module=None, files=None, extra=None, sealed=False):
    """What the topics of an import become here (FS27-FS31).
    `topic_w`: [(rel, bytes, dst)] of the bundle's topics, rulings already
    foreign. `module`: (name, version, project folder) when the bundle names
    itself a module; `files` and `extra` are what else it brought, for the
    register. -> (topic writes, set-aside writes, lines to print, errors).

    Any bundle: the header links of a topic that lands are resolved (FS28).
    A module: a topic whose name exists here waits, with every topic whose
    rows point at its rows and every tombstone that redirects to it; the rows
    of a topic that lands are added unless their id is here; the register
    records all of it."""
    here = kb_load_topics(docs)
    exists, owned, held = set(here), _kb_owned(here), _kb_held_rows(docs)
    writes, aside, said, errors, topics = [], [], [], [], []
    for rel, data, dst in sorted(topic_w):
        bom, text = sdlc_core.bom_text(data)
        slug, meta = _kb_topic_slug(text, rel)
        if module and not SLUG_RE.match(slug):
            errors.append("%s: its name is no topic name (lowercase letters, digits and "
                          "`-`): a module's topic is placed and asked about by name" % rel)
        elif module and slug in [t[0] for t in topics]:
            errors.append("%s: the module holds two topics of one name" % rel)
        else:
            topics.append((slug, meta, rel, bom, text, dst))
    if errors:
        return [], [], [], errors
    waiting = {}                      # slug -> (why, the topic it waits with)
    if module:
        ids = {}
        for slug, _meta, _rel, _bom, text, dst in topics:
            ids[slug] = [(r, [t for t in _kb_states(r["state"])[1] if t not in held])
                         for r in kb_parse_claims(text)[0] if not (r["id"] and r["id"] in held)]
            if slug in exists or dst.exists():
                waiting[slug] = ("name", None)
        grew = True
        while grew:
            grew = False
            for slug, meta, _rel, _bom, _text, _dst in topics:
                if slug in waiting:
                    continue
                to = (meta.get("redirect_to") or "").strip()
                if _kb_topic_gone(meta) and to in waiting:
                    waiting[slug] = ("redirect", to)     # FS28, FS29: it follows its target
                    grew = True
                    continue
                for _r, targets in ids[slug]:
                    with_ = next((w for w in waiting
                                  if any(t in [x["id"] for x, _ts in ids[w]] for t in targets)),
                                 None)
                    if with_ is not None:
                        waiting[slug] = ("rows", with_)
                        grew = True
                        break
    landing = [t for t in topics if t[0] not in waiting]
    # a tombstone whose redirect leads to no topic here would land broken
    dead = set()
    while True:
        alive = set(t[0] for t in landing) - dead
        more = set(t[0] for t in landing if t[0] not in dead and _kb_topic_gone(t[1])
                   and (t[1].get("redirect_to") or "").strip() not in alive | exists)
        if not more:
            break
        dead |= more
    moved = dict((t[0], t[0]) for t in landing if t[0] not in dead)
    reg, taken = None, set()
    if module:
        name, version, folder = module
        reg = {"module": name, "version": version, "project": folder, "sealed": bool(sealed),
               "date": time.strftime("%Y-%m-%d"), "rows": {}, "held": [], "topics": {},
               "pending": [], "files": dict(files or {}), "waiting": {}}
        reg.update(extra or {})
    for slug, meta, rel, bom, text, dst in landing:
        if slug in dead:
            said.append("topic %s: a tombstone whose redirect leads to no topic here -- "
                        "not imported" % _kb_show_slug(slug))
            continue
        if module:
            text, added, here_ids, differs, pairs, twice = kb_land_rows(text, held, taken)
            for r, state, _line in added:
                if r["id"]:
                    reg["rows"][r["id"]] = _kb_register_row(r, state, slug)
                    taken.add(r["id"])
            reg["held"] += [i for i in here_ids if i not in reg["held"]]
            reg["topics"][slug] = {"here": slug, "created": True}
            said.append("topic %s: landed" % _kb_show_slug(slug))
            if here_ids:
                said.append("topic %s: %d already here by id, left as this project's own; "
                            "%d added" % (_kb_show_slug(slug), len(here_ids), len(added)))
            said += _kb_row_notes(here_ids, differs, pairs, twice)
        data = bom + text.encode("utf-8")
        try:
            out, lines, pending = kb_resolve_links(data, slug, meta, exists, moved, waiting,
                                                   owned)
        except ValueError as exc:
            if module:
                errors.append("%s %s" % (rel, exc))
                continue
            out, lines, pending = data, ["[note] %s %s: written as it is, its links not "
                                         "resolved" % (rel, exc)], []
        said += lines
        if module:
            reg["pending"] += pending
        writes.append((rel, out, dst))
    if module:
        base = "%s/%s/%s" % (KB_MODULES_ASIDE, folder, name)
        for slug, _meta, rel, bom, text, _dst in topics:
            if slug not in waiting:
                continue
            why, with_ = waiting[slug]
            reg["topics"][slug] = {"here": None, "created": False}
            data = bom + text.encode("utf-8")
            reg["waiting"][posixpath.basename(rel)] = hashlib.sha256(data).hexdigest()
            wrel = "%s/%s/%s" % (base, KB_WAITING, posixpath.basename(rel))
            aside.append((wrel, data, docs.joinpath(*wrel.split("/"))))
            if why == "name":
                said.append("topic %s: a topic of that name exists here -- waiting (imported "
                            "place %s/%s --into <topic> | --as <name>)" % (slug, name, slug))
            elif why == "redirect":
                said.append("topic %s: a tombstone that redirects to %s, which waits -- it "
                            "lands when %s is placed" % (slug, with_, with_))
            else:
                said.append("topic %s: waiting with %s, a row of one points at a row of the "
                            "other -- place them in one command" % (slug, with_))
        rrel = "%s/%s" % (base, KB_REGISTER)
        aside.append((rrel, kb_register_bytes(reg), docs.joinpath(*rrel.split("/"))))
    if errors:
        return [], [], [], errors
    return writes, aside, said, errors


def _kb_table_end(lines):
    """The index after the last line of the claims table, or None with no table."""
    start = next((i for i, ln in enumerate(lines) if ln.strip() == CLAIM_HEADING), None)
    if start is None:
        return None
    last = None
    for i in range(start + 1, len(lines)):
        ln = lines[i].strip()
        if ln.startswith("## "):
            break
        if ln.startswith("|"):
            last = i
    return None if last is None else last + 1


def kb_cmd_place(root, docs, steps):
    """`imported place <module>/<topic> --into <topic> | --as <name> [...]`
    (F-109 FS30), run by the agent: a waiting topic's rows go to the end of a
    topic here, or the topic lands under a new name. A row whose id is here is
    not added. The result is checked as `graph` checks it; when it is not
    clean, every file is put back as it was. Exit 2 with the reason."""
    def refuse(msg):
        print("[ERROR] imported place: %s -- nothing was written." % msg)
        return 2
    regs = kb_registers(docs)
    place = reg = module = None
    todo = []
    for addr, how, target in steps:
        parts = addr.split("/")
        if len(parts) not in (2, 3) or not all(parts):
            return refuse("%r is not <module>/<topic> (or <project>/<module>/<topic>)" % addr)
        project = parts[0] if len(parts) == 3 else None
        hits = [(pl, rg) for pl, rg in regs
                if rg["module"] == parts[-2] and project in (None, rg["project"])]
        if not hits:
            return refuse("no imported module %r is registered here" % parts[-2])
        if len(hits) > 1:
            return refuse("module %r came from more than one project (%s): write "
                          "<project>/<module>/<topic>"
                          % (parts[-2], ", ".join(rg["project"] for _pl, rg in hits)))
        if place is not None and hits[0][0] != place:
            return refuse("one command places the topics of one module")
        place, reg = hits[0]
        module = parts[-2]
        entry = reg["topics"].get(parts[-1])
        if not isinstance(entry, dict):
            return refuse("module %s brought no topic %r" % (module, parts[-1]))
        if entry.get("here"):
            print("[note] %s is already placed (in %s): nothing changed"
                  % (addr, _kb_show_slug(entry["here"])))
            continue
        if parts[-1] in [s for s, _h, _t in todo]:
            return refuse("%s is given twice" % addr)
        todo.append((parts[-1], how, target))
    if not todo:
        return 0
    before = kb_ledger_errors(docs)
    if before:                       # W12: never blamed on the placement
        for e in before:
            print("[ERROR] %s" % e)
        return refuse("the ledger does not pass `graph` as it is (the errors above are not "
                      "this placement's): fix them, then place")
    wdir, wfiles = place / KB_WAITING, {}
    if wdir.is_dir() and sdlc_core.confined_no_links(docs, wdir):
        for p in sorted(wdir.glob("*.md")):
            if p.is_file() and not p.is_symlink():
                bom, text = sdlc_core.bom_text(p.read_bytes())
                wfiles[_kb_topic_slug(text, p.name)[0]] = (p, bom, text)
    here = kb_load_topics(docs)
    held, created, plan = _kb_held_rows(docs), {}, []
    for slug, how, target in todo:
        if slug not in wfiles:
            return refuse("the waiting copy of %s/%s is gone from %s/"
                          % (module, slug, place.relative_to(docs).as_posix()))
        if how == "into":
            seen, to = set(), target
            while to in here and to not in seen and _kb_topic_gone(here[to]["meta"]):
                seen.add(to)
                to = (here[to]["meta"].get("redirect_to") or "").strip()
            if to not in here or _kb_topic_gone(here[to]["meta"]):
                return refuse("no topic %r here to place into" % target)
            plan.append((slug, how, to))
            continue
        if not SLUG_RE.match(target):
            return refuse("%r cannot name a topic (lowercase letters, digits and `-`)" % target)
        path = docs / "topics" / (target + ".md")
        if target in here or target in created or path.exists():
            return refuse("a topic named %r exists here: place --into it, or choose "
                          "another name" % target)
        created[target] = path
        plan.append((slug, how, target))
    moved = dict((s, e["here"]) for s, e in reg["topics"].items()
                 if isinstance(e, dict) and e.get("here"))
    moved.update((slug, to) for slug, _how, to in plan)
    # FS28, FS29: a tombstone that waited for its redirect lands with it, under
    # its own name, when that name is still free here
    tombs, grew = {}, True
    while grew:
        grew = False
        for s in sorted(reg["topics"]):
            if s in moved or s not in wfiles or not SLUG_RE.match(s):
                continue
            meta = _kb_topic_slug(wfiles[s][2], s + ".md")[1]
            path = docs / "topics" / (s + ".md")
            if _kb_topic_gone(meta) and (meta.get("redirect_to") or "").strip() in moved \
                    and s not in here and s not in created and not path.exists():
                created[s], moved[s], tombs[s] = path, s, meta
                grew = True
    stuck = [s for s in sorted(reg["topics"]) if s not in moved and s in wfiles
             and _kb_topic_gone(_kb_topic_slug(wfiles[s][2], s + ".md")[1])
             and (_kb_topic_slug(wfiles[s][2], s + ".md")[1].get("redirect_to") or "").strip()
             in moved]
    still = dict((s, [r["id"] for r in kb_parse_claims(wfiles[s][2])[0]])
                 for s in reg["topics"] if s not in moved and s in wfiles)
    waiting = set(s for s in reg["topics"] if s not in moved)
    already = set(reg["rows"])
    landed, taken = {}, set(already)
    for slug, _how, _to in plan:      # an id two waiting topics carry is added once
        landed[slug] = kb_land_rows(wfiles[slug][2], held, taken)
        taken |= set(r["id"] for r, _s, _l in landed[slug][1] if r["id"])
    adding = set(r["id"] for res in landed.values() for r, _s, _l in res[1])
    for slug, _how, _to in plan:
        for _r, state, _line in landed[slug][1]:
            for t in _kb_states(state)[1]:
                with_ = next((w for w in still if t in still[w]), None)
                if t not in held and t not in adding and with_ is not None:
                    return refuse("%s waits with %s, a row of one points at a row of the "
                                  "other: place them in one command"
                                  % (_kb_show_slug(slug), _kb_show_slug(with_)))
    new, said, pending = {}, [], []
    exists, owned = set(here) | set(created), _kb_owned(here)
    for s, meta in sorted(tombs.items()):
        to = moved[(meta.get("redirect_to") or "").strip()]
        try:
            new[created[s]] = _kb_header_keys(
                wfiles[s][1] + wfiles[s][2].encode("utf-8"), {"redirect_to": to})
        except ValueError:
            return refuse("the waiting copy of %s has no header to write its redirect in" % s)
        said.append("topic %s: a tombstone, landed -- it redirects to %s" % (s, to))
    for slug, how, to in plan:
        text, added, here_ids, differs, pairs, twice = landed[slug]
        _p, bom, _text = wfiles[slug]
        if how == "into":
            path = docs / here[to]["file"]
            if not sdlc_core.confined_no_links(docs, path):
                return refuse("%s reaches outside the docs root (a link or junction on "
                              "the way)" % here[to]["file"])
            tbom, ttext = sdlc_core.bom_text(new[path] if path in new else path.read_bytes())
            nl = "\r\n" if "\r\n" in ttext else "\n"
            lines = ttext.split(nl)
            end = _kb_table_end(lines)
            if end is None or kb_parse_claims(ttext.replace("\r\n", "\n"))[1]:
                return refuse("topic %s has no claims table to add to (or one whose header "
                              "is not the ledger's): give it one, or place --as a new name"
                              % to)
            lines[end:end] = [line.rstrip("\r") for _r, _s, line in added]
            new[path] = tbom + nl.join(lines).encode("utf-8")
        else:
            meta = _kb_topic_slug(text, slug + ".md")[1]
            try:
                data, lines, more = kb_resolve_links(bom + text.encode("utf-8"), slug, meta,
                                                     exists, moved, waiting, owned, shown=to)
                if data is not None and meta.get("topic"):
                    data = _kb_header_keys(data, {"topic": to})
            except ValueError:
                return refuse("the waiting copy of %s opens a header it never closes" % slug)
            if data is None:
                return refuse("%s is a tombstone whose redirect leads to no topic here" % slug)
            said += lines
            pending += more
            new[created[to]] = data
    kept = []
    for e in reg["pending"] + pending:
        if not (isinstance(e, dict)
                and all(isinstance(e.get(k), str) for k in ("from", "key", "to"))):
            continue
        frm, to = moved.get(e["from"]), moved.get(e["to"])
        if not (frm and to):
            kept.append(e)
            continue
        path = created.get(frm) or (docs / here[frm]["file"] if frm in here else None)
        if path is None or frm == to:
            continue
        data = was = new[path] if path in new else path.read_bytes()
        meta = sdlc_core.load_frontmatter(sdlc_core.bom_text(data)[1].splitlines()) or {}
        try:
            if e["key"] == "parents" and to not in _as_list(meta.get("parents")):
                data = _kb_header_keys(
                    data, {"parents": "[%s]" % ", ".join(_as_list(meta.get("parents")) + [to])})
            elif e["key"] == "related" and not (meta.get("related") or "").strip():
                data = _kb_header_keys(data, {"related": to})
        except ValueError:
            return refuse("topic %s has no header to write the link in" % frm)
        new[path] = data
        said.append("link %s -> %s: %s"
                    % (_kb_show_slug(frm), _kb_show_slug(to),
                       "written" if data != was else "not written, the topic here already "
                       "has that link or another in its place"))
    rpath = place / KB_REGISTER
    if not sdlc_core.confined_no_links(docs, rpath):
        return refuse("the module's register reaches outside the docs root")
    backup = dict((p, p.read_bytes() if p.exists() else None) for p in new)

    def put_back():
        for p, data in backup.items():
            if data is None:
                if p.exists():
                    p.unlink()
            else:
                p.write_bytes(data)
    try:
        for p, data in new.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        errors = kb_ledger_errors(docs)
    except BaseException:
        put_back()
        raise
    if errors:
        put_back()
        for e in errors:
            print("[ERROR] %s" % e)
        return refuse("with this placement the ledger would not pass `graph` (the errors "
                      "above); every file is as it was")
    gone_waiting = reg.get("waiting") if isinstance(reg.get("waiting"), dict) else {}
    for s in sorted(tombs):
        reg["topics"][s] = {"here": s, "created": True}
        gone_waiting.pop(wfiles[s][0].name, None)
        wfiles[s][0].unlink()
    for slug, how, to in plan:
        _text, added, here_ids, differs, pairs, twice = landed[slug]
        for r, state, _line in added:
            if r["id"]:
                reg["rows"][r["id"]] = _kb_register_row(r, state, to)
        reg["held"] += [i for i in here_ids if i not in reg["held"]]
        reg["topics"][slug] = {"here": to, "created": how == "as"}
        gone_waiting.pop(wfiles[slug][0].name, None)
        wfiles[slug][0].unlink()
        print("[ok] %s/%s placed %s %s: %d already here by id, %d added: reconcile them"
              % (module, _kb_show_slug(slug), "into" if how == "into" else "as", to,
                 len(here_ids), len(added)))
        for line in _kb_row_notes(here_ids, differs, pairs,
                                  [i for i in twice if i not in already]):
            print(line)
        for i in twice:
            if i in already:
                print("[note] row %s: this module added it already -- not added again"
                      % _kb_show_id(i))
    reg["waiting"] = gone_waiting
    for s in stuck:
        print("[note] topic %s: a tombstone that waited for the topic placed now; its own "
              "name is taken here -- it still waits (imported place %s/%s --as <name>)"
              % (_kb_show_slug(s), module, _kb_show_slug(s)))
    reg["pending"] = kept
    rpath.write_bytes(kb_register_bytes(reg))
    try:
        wdir.rmdir()
    except OSError:
        pass
    for line in said:
        print("     " + line)
    print("[note] run 'sdlc_check.py index', then 'check': the topic index names what "
          "is here now.")
    return 0


def kb_cmd_origin(docs, rid, topic):
    """`imported origin <id>` / `--topic <slug>` (F-109 FS32): for each row,
    the module that added it -- name, version, project, sealed or free -- or
    `this project's own`. Read from the registers, never from a row's text."""
    topics = kb_collect_topics(docs)
    if topic:
        if topic not in topics:
            print("[ERROR] imported origin: no topic %r here." % topic)
            return 2
        ids = [r["id"] for r in topics[topic][2] if r["id"]]
    else:
        if not rid or not any(r["id"] == rid for _p, _t, rows in topics.values()
                              for r in rows):
            print("[ERROR] imported origin: no row %r in a topic here (an id, or "
                  "--topic <slug>)." % (rid or ""))
            return 2
        ids = [rid]
    regs = kb_registers(docs)
    for i in ids:
        owner = next((rg for _pl, rg in regs if i in rg["rows"]), None)
        if owner is not None:
            print("%s: %s %s from %s, %s" % (_kb_show_id(i), owner["module"], owner["version"],
                                             owner["project"],
                                             "sealed" if owner.get("sealed") is True else "free"))
            continue
        also = ["%s %s from %s" % (rg["module"], rg["version"], rg["project"])
                for _pl, rg in regs if i in rg["held"]]
        print("%s: this project's own%s"
              % (_kb_show_id(i), " (%s carries it too)" % ", ".join(also) if also else ""))
    if not ids:
        print("[ok] topic %s holds no row" % topic)
    return 0


def _kb_place_main(rest):
    """`imported place` reads its own arguments: each <module>/<topic> is
    followed by its own --into or --as, and the order is the meaning."""
    steps, opts, cur, bad, i = [], {"--root": None, "--docs-dir": None}, None, None, 0
    usage = "imported place <module>/<topic> --into <topic> | --as <name> [...]"
    while i < len(rest) and bad is None:
        a = rest[i]
        if a in ("--root", "--docs-dir", "--into", "--as"):
            if i + 1 >= len(rest):
                bad = "%s needs a value" % a
            elif a in opts:
                opts[a] = rest[i + 1]
            elif cur is None:
                bad = "%s comes after the <module>/<topic> it places" % a
            else:
                steps.append((cur, a[2:], rest[i + 1]))
                cur = None
            i += 2
        elif a.startswith("--"):
            bad = "unknown option %s" % a
        elif cur is not None:
            bad = "%s has no --into <topic> or --as <name>" % cur
        else:
            cur = a
            i += 1
    if bad is None and cur is not None:
        bad = "%s has no --into <topic> or --as <name>" % cur
    if bad is None and not steps:
        bad = "nothing to place"
    if bad:
        print("[ERROR] imported place: %s (%s) -- nothing was written." % (bad, usage))
        return 2
    args = argparse.Namespace(root=opts["--root"], docs_dir=opts["--docs-dir"])
    try:
        root, docs = _kb_root(args)
    except sdlc_core.AmbiguousDocsRoot as e:
        print("[ERROR] %s" % e)
        return 1
    return kb_cmd_place(root, docs, steps)


# ---------------------------------- seal, update, removal (F-109 FS34-FS38)
def kb_seal_errors(docs):
    """What a sealed module fixes here (FS34): for each row it added, the
    claim, validity, quantity and provenance are the module's and the sources
    it gave are still among the row's; its set-aside files are as they landed.
    The state, the `about`, the topic a row sits in and a source appended here
    are the receiver's. A row this project held before is never among them."""
    errors = []
    base = docs / KB_MODULES_ASIDE
    if not base.is_dir() or not _memory_safe(docs, base):
        return errors
    rows = None
    for path in sorted(base.glob("*/*/" + KB_REGISTER)):
        reg = kb_register_load(docs, path)
        if reg is None:
            strict = all(sdlc_core.MODULE_NAME_RE.fullmatch(x)
                         for x in (path.parent.name, path.parent.parent.name))
            errors.append("%s is not a register this validator wrote: restore it from "
                          "version control -- a module's seal and origin are read from it"
                          % ("%s/%s/%s/%s" % (KB_MODULES_ASIDE, path.parent.parent.name,
                                              path.parent.name, KB_REGISTER)
                             if strict else "a module register"))
            continue
        if reg.get("sealed") is not True:
            continue
        who = "module %s %s from %s" % (reg["module"], reg["version"], reg["project"])
        if rows is None:
            rows = _kb_held_rows(docs)
        for rid in sorted(reg["rows"]):
            entry = reg["rows"][rid]
            if not isinstance(entry, dict):
                continue
            cur = rows.get(rid)
            if cur is None:
                errors.append("sealed row %s of %s is missing: the rows of a sealed module "
                              "stay -- put it back, or remove the module"
                              % (_kb_show_id(rid), who))
            elif _kb_row_fp(cur) != entry.get("fp"):
                errors.append("sealed row %s of %s: its claim, validity, quantity or "
                              "provenance is not what the module said -- put it back; to "
                              "disagree, contest the row, its state is yours"
                              % (_kb_show_id(rid), who))
            elif not set(entry.get("sources") or []) <= set(_kb_row_sources(cur)):
                errors.append("sealed row %s of %s lost a source the module gave: add your "
                              "own beside it, never in its place" % (_kb_show_id(rid), who))
        files = reg.get("files") if isinstance(reg.get("files"), dict) else {}
        for rel in sorted(files):
            if not (isinstance(rel, str) and rel.startswith(KB_SET_ASIDE + "/")
                    and re.fullmatch(r"[A-Za-z0-9_./-]+", rel)):
                continue
            target = sdlc_core.confine_under(docs, rel)
            if target is None:
                continue
            if not target.is_file():
                errors.append("sealed file %s of %s is missing" % (rel, who))
            elif kb_sha256_bytes(target) != files[rel]:
                errors.append("sealed file %s of %s is not as it landed" % (rel, who))
    return errors


def kb_update_plan(docs, topic_w, module, old, sealed, files, extra):
    """A newer version of a module registered here (FS37).
    -> (topic writes, set-aside writes, lines to print, errors).

    Per row, by id as landed. A row this module added, as the module left it:
    it takes the new cells, and the new state unless the receiver wrote one.
    Changed here: a sealed module refuses the whole update, a free one leaves
    the row and names it. A row held here before: not touched. A new row: at
    the end of the topic its module topic went to. A row the new version no
    longer carries: kept and named."""
    name, version, folder = module
    seal = sealed or old.get("sealed") is True
    here = kb_load_topics(docs)
    exists, owned = set(here), _kb_owned(here)
    mine = dict((i, e) for i, e in old["rows"].items() if isinstance(e, dict))
    files_here, where = {}, {}
    for slug, n in here.items():
        path = docs / n["file"]
        bom, text = sdlc_core.bom_text(path.read_bytes())
        rows = dict((r["id"], r) for r in kb_parse_claims(text)[0] if r["id"])
        files_here[slug] = [path, bom, text.split("\n"), rows, False]
        for i in rows:
            where.setdefault(i, slug)

    def current(rid):
        slug = where.get(rid)
        return (slug, files_here[slug][3][rid]) if slug else (None, None)

    def alive(slug):
        seen = set()
        while slug in here and slug not in seen and _kb_topic_gone(here[slug]["meta"]):
            seen.add(slug)
            slug = (here[slug]["meta"].get("redirect_to") or "").strip()
        return slug if slug in here and not _kb_topic_gone(here[slug]["meta"]) else None

    def landed_state(r):
        """The state a module row takes here: a contest with a row that is the
        receiver's, or whose state the receiver wrote, is left out unless that
        row names it back (FS37, as FS30)."""
        kind, targets = _kb_states(r["state"])
        if kind != "CONTESTED":
            return r["state"], []
        keep, pairs = [], []
        for t in targets:
            cur = current(t)[1]
            theirs = t in mine and cur is not None and cur["state"] == mine[t].get("state")
            back = cur is not None and _kb_states(cur["state"])[0] == "CONTESTED" \
                and r["id"] in _kb_states(cur["state"])[1]
            if cur is not None and not theirs and not back:
                pairs.append((r["id"], t))
            else:
                keep.append(t)
        if keep == targets:
            return r["state"], []
        return ("CONTESTED " + ", ".join(keep)) if keep else "OK", pairs

    errors, said, pairs_all, topics, differs = [], [], [], [], []
    for rel, data, dst in sorted(topic_w):
        bom, text = sdlc_core.bom_text(data)
        slug, meta = _kb_topic_slug(text, rel)
        if slug in [t[0] for t in topics]:
            errors.append("%s: the bundle holds two topics of one name" % rel)
            continue
        topics.append((slug, meta, rel, bom, text, dst, kb_parse_claims(text)[0]))
    if errors:
        return [], [], [], errors
    reg = json.loads(json.dumps(old))
    reg.update({"version": version, "sealed": seal, "date": time.strftime("%Y-%m-%d")})
    for key in ("files", "artifacts"):
        reg[key] = dict(reg.get(key) if isinstance(reg.get(key), dict) else {})
    reg["files"].update(files)
    reg["artifacts"].update(extra.get("artifacts") or {})
    for key in ("guides", "snapshots", "waiting"):
        reg[key] = dict(reg.get(key) if isinstance(reg.get(key), dict) else {})
        reg[key].update((n, d) for n, d in (extra.get(key) or {}).items()
                        if d is not None or n not in reg[key])
    reg["origin"] = extra.get("origin")
    counts = dict.fromkeys(("updated", "added", "unchanged", "withdrawn", "left", "kept"), 0)
    moved, waiting, fresh = {}, {}, set()
    for slug, entry in old["topics"].items():
        to = alive(entry.get("here")) if isinstance(entry, dict) and entry.get("here") else None
        if to:
            moved[slug] = to
    for slug, _meta, _rel, _bom, _text, dst, _rows in topics:
        if slug in old["topics"]:
            if slug not in moved:
                waiting[slug] = "gone"
        elif slug in exists or dst.exists():
            waiting[slug] = "namesake"
        else:
            fresh.add(slug)
            moved[slug] = slug
    carried = set(r["id"] for t in topics for r in t[6] if r["id"])
    writes, aside = [], []
    base = "%s/%s/%s" % (KB_MODULES_ASIDE, folder, name)
    state_col = CLAIM_COLUMNS.index("state")
    for slug, meta, rel, bom, text, dst, rows in topics:
        adds = []
        for r in rows:
            rid = r["id"]
            if not rid:
                continue
            slug_here, cur = current(rid)
            if rid in mine:
                entry = mine[rid]
                if cur is None or _kb_row_fp(cur) != entry.get("fp") \
                        or not set(entry.get("sources") or []) <= set(_kb_row_sources(cur)):
                    if seal:
                        errors.append("%s %s of module %s %s from %s was %s here%s: the "
                                      "update is refused -- put the row back as the module "
                                      "said it, or remove the module"
                                      % ("sealed row" if old.get("sealed") is True else "row",
                                         _kb_show_id(rid), name, old["version"], folder,
                                         "deleted" if cur is None else "changed",
                                         "" if old.get("sealed") is True
                                         else " and this version is sealed"))
                    else:
                        counts["left"] += 1
                        said.append("row %s: %s here -- left as it is"
                                    % (_kb_show_id(rid),
                                       "deleted" if cur is None else "changed"))
                    continue
                state, pairs = landed_state(r)
                own = [s for s in _kb_row_sources(cur) if s not in (entry.get("sources") or [])]
                up = dict((col, r[col]) for col in ("claim", "valid", "qty", "prov")
                          if r[col] != cur[col])
                if _kb_row_sources(r) + own != _kb_row_sources(cur):
                    up["source"] = "; ".join(_kb_row_sources(r) + own)
                if cur["state"] == entry.get("state"):
                    if state != cur["state"]:
                        up["state"] = state
                    pairs_all += pairs
                elif state != cur["state"]:
                    counts["kept"] += 1
                    said.append("row %s: its state was written here -- kept" % _kb_show_id(rid))
                if r["about"] != cur["about"]:
                    said.append("row %s: the module's `about` differs from the one here -- "
                                "the one here stands" % _kb_show_id(rid))
                if up:
                    f = files_here[slug_here]
                    i = cur["_line"] - 1
                    f[2][i] = _kb_replace_cells(
                        f[2][i], dict((CLAIM_COLUMNS.index(c), v) for c, v in up.items()))
                    f[4] = True
                    counts["updated"] += 1
                else:
                    counts["unchanged"] += 1
                if "claim" in up:
                    for other in files_here.values():
                        for i2, r2 in sorted(other[3].items()):
                            if i2 not in mine and rid in _kb_states(r2["state"])[1]:
                                said.append("row %s of this project points at %s, whose text "
                                            "changed" % (_kb_show_id(i2), _kb_show_id(rid)))
                reg["rows"][rid] = _kb_register_row(r, state, slug_here)
            elif cur is not None:
                if rid not in reg["held"]:
                    reg["held"].append(rid)
                if r["claim"] != cur["claim"] and rid not in differs:
                    differs.append(rid)
            else:
                adds.append(r)
        lines = text.split("\n")
        if slug in waiting:
            reg["topics"][slug] = {"here": None, "created": False}
            wrel = "%s/%s/%s" % (base, KB_WAITING, posixpath.basename(rel))
            aside.append((wrel, bom + text.encode("utf-8"), docs.joinpath(*wrel.split("/"))))
            reg["waiting"][posixpath.basename(rel)] = hashlib.sha256(
                bom + text.encode("utf-8")).hexdigest()
            said.append("topic %s: %s -- waiting (imported place %s/%s --into <topic> | "
                        "--as <name>)"
                        % (_kb_show_slug(slug),
                           "the topic it went to is gone here" if waiting[slug] == "gone"
                           else "a topic of that name exists here", name, _kb_show_slug(slug)))
            continue
        target = moved[slug]
        new_lines = []
        for r in adds:
            state, pairs = landed_state(r)
            pairs_all += pairs
            line = lines[r["_line"] - 1]
            if state != r["state"]:
                line = _kb_replace_cells(line, {state_col: state})
                lines[r["_line"] - 1] = line
            new_lines.append(line.rstrip("\r"))
            reg["rows"][r["id"]] = _kb_register_row(r, state, target)
            counts["added"] += 1
            said.append("row %s: added to %s" % (_kb_show_id(r["id"]), _kb_show_slug(target)))
        if slug in fresh:
            keep = set(r["_line"] - 1 for r in adds)
            body = "\n".join(ln for i, ln in enumerate(lines)
                             if i in keep or i not in set(x["_line"] - 1 for x in rows))
            try:
                out, more, pending = kb_resolve_links(bom + body.encode("utf-8"), slug, meta,
                                                      exists, moved, waiting, owned)
            except ValueError as exc:
                errors.append("%s %s" % (rel, exc))
                continue
            if out is None:
                said += more
                continue
            said.append("topic %s: landed" % _kb_show_slug(slug))
            said += more
            reg["pending"] += pending
            reg["topics"][slug] = {"here": slug, "created": True}
            writes.append((rel, out, dst))
        elif new_lines:
            f = files_here[target]
            end = _kb_table_end(f[2])
            if end is None:
                errors.append("topic %s has no claims table for the rows this version adds: "
                              "give it one, then import again" % _kb_show_slug(target))
                continue
            cr = "\r" if any(ln.endswith("\r") for ln in f[2][:end]) else ""
            f[2][end:end] = [ln + cr for ln in new_lines]
            f[4] = True
    for rid in sorted(mine):
        if rid not in carried and current(rid)[1] is not None \
                and not mine[rid].get("withdrawn"):
            counts["withdrawn"] += 1
            reg["rows"][rid]["withdrawn"] = version
            said.append("row %s: no longer in the module -- kept here, as version %s left it"
                        % (_kb_show_id(rid), old["version"]))
    if errors:
        return [], [], [], errors
    for slug, (path, bom, lines, _rows, dirty) in sorted(files_here.items()):
        if dirty:
            writes.append((here[slug]["file"], bom + "\n".join(lines).encode("utf-8"), path))
    rrel = "%s/%s" % (base, KB_REGISTER)
    aside.append((rrel, kb_register_bytes(reg), docs.joinpath(*rrel.split("/"))))
    head = ("%s: %s -> %s -- %d updated, %d added, %d unchanged, %d withdrawn and kept, "
            "%d left as changed here, %d state(s) kept as written here"
            % (name, old["version"], version, counts["updated"], counts["added"],
               counts["unchanged"], counts["withdrawn"], counts["left"], counts["kept"]))
    return writes, aside, [head] + said + _kb_row_notes([], differs, pairs_all), []


def kb_cmd_remove(root, docs, name, plan=False):
    """`imported remove <module> [--plan]` (F-109 FS38), run by the agent on
    the person's yes: the rows the module added, its set-aside files, its
    register and the artifacts it brought that no row here cites -- never a row
    this project held before. Refuses while a row that stays points at one of
    its rows. A topic it created goes when nothing of this project is in it or
    names it. Checked as `graph` checks the ledger; when not clean, every file
    is put back."""
    def refuse(msg):
        print("[ERROR] imported remove: %s -- nothing was written." % msg)
        return 2
    parts = (name or "").split("/")
    if not name or len(parts) > 2 or not all(parts):
        return refuse("name the module: imported remove <module> (or <project>/<module>) "
                      "[--plan]")
    regs = kb_registers(docs)
    hits = [(pl, rg) for pl, rg in regs
            if rg["module"] == parts[-1] and (len(parts) == 1 or rg["project"] == parts[0])]
    if not hits:
        return refuse("no imported module %r is registered here" % name)
    if len(hits) > 1:
        return refuse("module %r came from more than one project (%s): write "
                      "<project>/<module>" % (name, ", ".join(rg["project"] for _p, rg in hits)))
    place, reg = hits[0]
    who = "%s %s from %s" % (reg["module"], reg["version"], reg["project"])
    mine = set(reg["rows"])
    here = kb_load_topics(docs)
    files = {}
    for slug, n in sorted(here.items()):
        path = docs / n["file"]
        if not sdlc_core.confined_no_links(docs, path):
            return refuse("%s reaches outside the docs root" % n["file"])
        bom, text = sdlc_core.bom_text(path.read_bytes())
        files[slug] = (path, bom, text.split("\n"), kb_parse_claims(text)[0])
    present = set(r["id"] for f in files.values() for r in f[3] if r["id"] in mine)
    blockers = []
    for slug, f in sorted(files.items()):
        for r in f[3]:
            if r["id"] in mine:
                continue
            for t in _kb_states(r["state"])[1]:
                if t in present:
                    blockers.append("row %s in topic %s points at %s, a row of module %s: "
                                    "undo that pointer first -- a row it had superseded must "
                                    "be judged again" % (_kb_show_id(r["id"]), _kb_show_slug(slug),
                                                         _kb_show_id(t), who))
    if blockers:
        for b in blockers:
            print("[ERROR] %s" % b)
        return refuse("%d pointer(s) from rows that stay" % len(blockers))
    new, gone, said, left = {}, [], [], {}
    for slug, (path, bom, lines, rows) in files.items():
        drop = set(r["_line"] - 1 for r in rows if r["id"] in mine)
        left[slug] = len(rows) - len(drop)
        if drop:
            new[path] = bom + "\n".join(
                ln for i, ln in enumerate(lines) if i not in drop).encode("utf-8")
    created = set(e["here"] for e in reg["topics"].values()
                  if isinstance(e, dict) and e.get("created") and e.get("here") in here)

    def names(meta):
        return set(_as_list(meta.get("parents"))) | set(
            [(meta.get("related") or "").strip(), (meta.get("redirect_to") or "").strip()])
    removable = set(t for t in created if left[t] == 0)
    while True:
        named = set(t for t in removable
                    if any(t in names(n["meta"]) for s, n in here.items() if s not in removable))
        if not named:
            break
        removable -= named
    for t in sorted(created):
        if t in removable:
            gone.append(files[t][0])
            new.pop(files[t][0], None)
            said.append("topic %s: removed" % _kb_show_slug(t))
        else:
            said.append("topic %s: stays, without the module's rows -- %s"
                        % (_kb_show_slug(t), "rows of this project are in it" if left[t]
                           else "another topic here names it"))
    others = [rg for pl, rg in regs if pl != place]
    for rel in sorted(reg.get("files") if isinstance(reg.get("files"), dict) else {}):
        target = sdlc_core.confine_under(docs, rel) if isinstance(rel, str) else None
        if target is not None and rel.startswith(KB_SET_ASIDE + "/") and target.is_file() \
                and sdlc_core.confined_no_links(docs, target):
            if any(rel in (o.get("files") if isinstance(o.get("files"), dict) else {})
                   for o in others):
                said.append("file %s: another module here brought it too -- stays"
                            % (rel if re.fullmatch(r"[A-Za-z0-9_./-]+", rel)
                               else "(a name of another form)"))
                continue
            gone.append(target)
    aside = docs / KB_SET_ASIDE
    for g in sorted(reg.get("guides") if isinstance(reg.get("guides"), dict) else {}):
        if not (isinstance(g, str) and sdlc_core.SET_ASIDE_NAME_RE.fullmatch(g)):
            continue
        if (docs / "reference" / g).is_file():
            said.append("guide %s: in force here -- stays" % g)
            continue
        target = aside / g
        if any(g in (o.get("guides") if isinstance(o.get("guides"), dict) else {})
               for o in others) or not target.is_file() \
                or target.is_symlink() or not sdlc_core.confined_no_links(docs, target):
            continue
        meta = sdlc_core.load_frontmatter(sdlc_core.read_text(target).splitlines()) or {}
        if kb_unquote(meta.get("imported_from")) != reg.get("origin"):
            continue
        if reg["guides"][g] != kb_sha256_bytes(target):
            said.append("guide %s: the set-aside copy is not the one this module wrote -- "
                        "stays" % g)
            continue
        gone.append(target)
        said.append("guide %s: set aside by this module -- removed" % g)
        snap = _kb_snapshot_of(meta)
        snap_path = aside / ".sources" / snap if snap else None
        if snap_path is not None and snap_path.is_file() and not snap_path.is_symlink() \
                and sdlc_core.confined_no_links(docs, snap_path):
            gone.append(snap_path)
    # the artifacts this module brought: one a row that stays cites is kept
    arts = dict((rel, d) for rel, d in (reg.get("artifacts") or {}).items()
                if isinstance(rel, str) and kb_corpus_file(rel)) \
        if isinstance(reg.get("artifacts"), dict) else {}
    cited = set()
    for slug, (path, _bom, _lines, rows) in files.items():
        if path in gone:
            continue
        for r in rows:
            if r["id"] not in mine:
                cited.update(posixpath.normpath(s.replace("\\", "/"))
                             for s in kb_claim_sources(r))
    primary = set(rel for rel in arts
                  if not (rel.endswith(".meta.md") and rel[:-len(".meta.md")] in arts))
    kept = set(rel for rel in primary
               if rel in cited or not (docs / rel).is_file()
               or kb_sha256_bytes(docs / rel) != arts[rel])
    while True:
        going = primary - kept
        going_all = going | set(rel + ".meta.md" for rel in going)
        texts = []
        for folder in ("corpus/given", "corpus/notes"):
            d = docs / folder
            for p in (sorted(d.glob("*.md")) if d.is_dir() else []):
                if "%s/%s" % (folder, p.name) not in going_all:
                    texts.append(p.read_bytes().decode("utf-8", errors="replace"))
        more = set(rel for rel in going
                   if any(posixpath.basename(rel) in t for t in texts))
        if not more:
            break
        kept |= more
    for rel in sorted(primary - kept):
        gone.append(docs / rel)
        if rel + ".meta.md" in arts and (docs / (rel + ".meta.md")).is_file():
            gone.append(docs / (rel + ".meta.md"))
    said.append("artifacts the module brought: %d removed%s, %d kept (cited or named by "
                "what stays, or changed here)"
                % (len(primary - kept),
                   " (%s)" % ", ".join(rel if re.fullmatch(r"[A-Za-z0-9_./-]+", rel)
                                        else "(a name of another form)"
                                        for rel in sorted(primary - kept))
                   if primary - kept else "", len(kept)))
    said.insert(0, "rows: %s" % (", ".join(_kb_show_id(i) for i in sorted(present))
                                 or "none"))
    for p in [place / KB_REGISTER] + (sorted((place / KB_WAITING).glob("*"))
                                      if (place / KB_WAITING).is_dir() else []):
        if p.is_file() and sdlc_core.confined_no_links(docs, p) and p not in gone:
            gone.append(p)
    if plan:
        print("[plan] module %s: %d row(s) it added would be removed; what follows is what "
              "the removal would do" % (who, len(present)))
        for line in said:
            print("     " + line)
        print("[plan] nothing was written; the ledger is checked when the removal is "
              "carried out.")
        return 0
    backup = dict((p, p.read_bytes()) for p in list(new) + gone if p.is_file())

    def put_back():
        for p, data in backup.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    try:
        for p, data in new.items():
            p.write_bytes(data)
        for p in gone:
            if p.is_file():
                p.unlink()
        errors = kb_ledger_errors(docs)
    except BaseException:
        put_back()
        raise
    if errors:
        put_back()
        for e in errors:
            print("[ERROR] %s" % e)
        return refuse("without the module the ledger would not pass `graph` (the errors "
                      "above); every file is as it was")
    for d in (place / KB_WAITING, place, place.parent):
        try:
            d.rmdir()
        except OSError:
            pass
    print("[ok] module %s: %d row(s) it added removed" % (who, len(present)))
    for line in said:
        print("     " + line)
    print("[note] run 'sdlc_check.py index', then 'check'.")
    return 0


# ------------------------------------------------------------------ commands

MEMORY_DIRS = ("vision", "reference", "architecture", "functional", "strategic",
               "solutions", "research", "strategy", "tactics", "deliverables",
               "spikes", "topics", "corpus/notes")


def memory_records(docs):
    """Live metadata, not claims or work states. Never traverse raw corpus or logs."""
    paths = []
    readme = docs / "README.md"
    default = "code"
    if readme.is_file() and _memory_safe(docs, readme):
        paths.append(readme)
        meta = sdlc_core.load_frontmatter(sdlc_core.read_text(readme).splitlines())
        default = kb_unquote(meta.get("default_domain")) or default
    for dirname in MEMORY_DIRS:
        folder = docs / dirname
        if not folder.is_dir() or not _memory_safe(docs, folder):
            continue
        for base, dirs, files in os.walk(folder, followlinks=False):
            dirs[:] = sorted(d for d in dirs if not d.startswith((".", "harness_"))
                             and _memory_safe(docs, Path(base) / d))
            for name in files:
                p = Path(base) / name
                if (p.suffix.lower() == ".md" and name not in ("INDEX.md", "features_history.md")
                        and _memory_safe(docs, p)):
                    paths.append(p)
    records = []
    for p in sorted(set(paths), key=lambda p: p.relative_to(docs).as_posix()):
        text = p.read_bytes().decode("utf-8", errors="replace")
        meta = sdlc_core.load_frontmatter(text.splitlines())
        title = next((line[2:].strip() for line in text.splitlines()
                      if line.startswith("# ")), p.stem)
        # LF-normalized like the guides' source_hash: an autocrlf checkout must
        # regenerate the same catalog as an LF one.
        records.append((p.relative_to(docs).as_posix(),
                        kb_unquote(meta.get("domain")) or default,
                        ", ".join(_as_list(meta.get("topics", ""))),
                        kb_unquote(meta.get("description")) or title,
                        sdlc_core.sha256_file(p)))
    return records


def _memory_table(records):
    def cell(value):
        return " ".join(value.split()).replace("|", "&#124;").replace("<", "&lt;")
    lines = ["| Path | Domain | Topics | Description | SHA256 |", "|---|---|---|---|---|"]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in records]
    return "\n".join(lines) + "\n"


def memory_build_index(docs):
    return ("# Project memory (generated discovery catalog)\n\n"
            "Regenerate with the installed validator's index command. Paths are relative "
            "to the docs root. Read each source for authority, validity and status; "
            "a catalog entry is not a verified fact.\n\n" + _memory_table(memory_records(docs)))


def memory_index(docs):
    out = docs / "memory" / "INDEX.md"
    if not _memory_safe(docs, out):
        print("[ERROR] unsafe memory/INDEX.md output path; nothing written there")
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(memory_build_index(docs))
    print("[ok] project memory regenerated: %s" % out)
    return 0


def memory_validate(docs):
    out = docs / "memory" / "INDEX.md"
    if not _memory_safe(docs, out):
        print("[ERROR] unsafe memory/INDEX.md path")
        return 1
    if out.is_file() and sdlc_core.norm_text(sdlc_core.read_text(out)) != \
            sdlc_core.norm_text(memory_build_index(docs)):
        print("[ERROR] memory/INDEX.md not aligned: run the validator's index command")
        return 1
    return 0


def memory_recall(docs, query):
    words = query.casefold().split()
    rows = [r for r in memory_records(docs)
            if all(w in " ".join(r[:4]).casefold() for w in words)]
    print("# Project memory: live metadata lookup (read sources before deciding)")
    print(_memory_table(rows) if rows else "No metadata match; this is not proof of no knowledge.")
    return 0


def kb_refresh_indexes(docs):
    """Derived indexes without invoking any domain's main index command."""
    for dirname, builder in (("topics", kb_build_topic_index), ("corpus", kb_build_corpus_index)):
        out = docs / dirname / "INDEX.md"
        if not _memory_safe(docs, out):
            print("[ERROR] unsafe %s/INDEX.md output path" % dirname)
            return 1
        if (docs / dirname).is_dir():
            out.write_text(builder(docs), encoding="utf-8")
            print("[ok] %s index regenerated: %s" % (dirname, out))
    return memory_index(docs)


def kb_validate_surface(docs, full=False):
    """Additive seam for marketing: preserve its own validator and report.
    `full` is marketing's check: the credential scan (F-077) runs there outside
    the topics/corpus guard, since document-guide snapshots need no corpus."""
    rc = max(memory_validate(docs), _kb_extra_validate(docs))
    if full:
        rc = max(rc, _kb_print_credentials(docs.parent, docs))
    if full and ((docs / "topics").is_dir() or (docs / "corpus").is_dir()):
        cycle = kb_time_cycle(docs)
        rc = max(rc, kb_cmd_graph(docs, cycle), kb_cmd_corpus(docs, cycle))
    return rc

INTERCEPTED = {"index", "validate", "check", "graph", "corpus", "claim-id",
               "anchor", "export", "import", "stale", "recall", "adopt",
               "inventory", "imported"}


def _kb_root(args):
    """Resolve the PROJECT root exactly as the spine's main does, so --docs-dir,
    the env seam and the two-roots-refuse behaviour hold on intercepted commands.
    Same call, same order: resolve_docs_dir(args, root) -> (discovered, name).
    Spine cmd_* take the project root; kb helpers take the docs root under it."""
    discovered, name = sdlc_core.resolve_docs_dir(args, getattr(args, "root", None))
    sdlc_core.set_docs_dir(name)
    root = (Path(args.root).resolve() if args.root
            else (discovered or sdlc_core.find_project_root()))
    return root, root / name


def kb_cmd_graph(docs, cycle=None):
    errors, warnings = kb_graph_check(docs)
    ce, cw, cn = kb_check_claims(docs)
    if cycle is None:
        cycle = kb_time_cycle(docs)
    tc_cited, _tc_chain, _tc_dang = kb_time_cycle_warns(cycle)
    total_w = len(warnings) + len(cw) + len(tc_cited)
    for w in warnings + cw + tc_cited:
        print("[warn]  %s" % w)
    for n in cn:
        print("[note]  %s" % n)
    ce = ce + kb_seal_errors(docs)       # F-109 FS34
    for e in errors + ce:
        print("[ERROR] %s" % e)
    total_e = len(errors) + len(ce)
    if total_e:
        print("Graph: %d errors, %d warnings." % (total_e, total_w))
        return 1
    if not (docs / "topics").is_dir():
        print("[ok] no topics/ - nothing to check")
    else:
        print("[ok] topic graph and claim ledger consistent "
              "(%d warnings)" % total_w)
    return 0


def kb_cmd_corpus(docs, cycle=None, extra_errors=()):
    errors, warnings = kb_corpus_check(docs)
    errors = list(extra_errors) + errors
    if cycle is None:
        cycle = kb_time_cycle(docs)
    _tc_cited, tc_chain, tc_dang = kb_time_cycle_warns(cycle)
    warnings = warnings + tc_chain + tc_dang
    for w in warnings:
        print("[warn]  %s" % w)
    for e in errors:
        print("[ERROR] %s" % e)
    if errors:
        print("Corpus: %d errors, %d warnings." % (len(errors), len(warnings)))
        return 1
    if not (docs / "corpus").is_dir():
        print("[ok] no corpus/ - nothing to check")
    else:
        print("[ok] corpus consistent (%d warnings)" % len(warnings))
    return 0


def kb_cmd_index(root, docs):
    rc = sdlc_core.cmd_index(root)
    return max(rc, kb_refresh_indexes(docs)) if rc == 0 else rc


def _kb_extra_validate(docs):
    """The kb additions to validate: generated-index freshness for the overlay's
    two indexes. Prints nothing on a tree without them (TS-K7)."""
    rc = 0
    for e in kb_exclusions(docs)[1]:
        print("[ERROR] %s" % e)
        rc = 1
    checks = (("topics", kb_build_topic_index), ("corpus", kb_build_corpus_index))
    for dirname, builder in checks:
        idx = docs / dirname / "INDEX.md"
        if (docs / dirname).is_dir() and idx.is_file():
            if sdlc_core.norm_text(sdlc_core.read_text(idx)) != \
               sdlc_core.norm_text(builder(docs)):
                print("[ERROR] %s/INDEX.md not aligned: run 'sdlc_check.py index'"
                      % dirname)
                rc = 1
    return rc


def kb_cmd_validate(root, docs, strict=False, hybrid=False):
    rc = sdlc_core.cmd_validate(root, strict=strict, hybrid=hybrid)
    return max(rc, kb_validate_surface(docs))


def kb_cmd_check(root, docs, strict=False, hybrid=False):
    # The spine's check owns its banners and summary line: reuse it whole, so a
    # tree with no kb surface gets byte-identical output. The kb checks ride its
    # hooks -- index freshness in the validate stage, graph/corpus as sections
    # only when the surface exists -- so the summary is printed after all of them.
    sections = ()
    if (docs / "topics").is_dir() or (docs / "corpus").is_dir():
        cycle = kb_time_cycle(docs)
        sections = (("graph", lambda: kb_cmd_graph(docs, cycle)),
                    ("corpus", lambda: kb_cmd_corpus(docs, cycle)))
    return sdlc_core.cmd_check(
        root, strict=strict, hybrid=hybrid,
        extra_validate=lambda: max(_kb_extra_validate(docs), memory_validate(docs),
                                   _kb_print_credentials(root, docs)),
        extra_sections=sections)


def kb_cmd_adopt(root, docs):
    """F-077: the dry-run plan of adopting kb-agentic on an existing docs root --
    which document guides rest on a snapshot, and what moving each into
    corpus/given/ involves. Reads only; there is no --apply (portability.md
    par.6: the choice of source and the redaction are judgements)."""
    if not docs.is_dir():
        print("[ERROR] no docs root at %s" % docs)
        return 1
    given = docs / "corpus" / "given"
    twins = {}
    if given.is_dir():
        for g in sorted(given.iterdir()):
            if g.is_file() and not g.name.endswith(".meta.md"):
                try:
                    twins.setdefault(sdlc_core.sha256_file(g), g.name)
                except OSError:
                    pass
    print("=== adopt: document guides -> corpus/given/ (dry run) ===")
    code_n = 0
    for rel, _p, meta, _t in sdlc_core.list_guides(root):
        if (meta.get("source_kind") or "document").strip() != "document":
            code_n += 1
            continue
        df = (meta.get("distilled_from") or "").strip()
        print("%s" % rel)
        print("  distilled_from: %s" % (df or "(none)"))
        src = sdlc_core.confine_under(root, df) if df else None
        if df and src is None:
            print("  source: outside the project root -- not read")
            continue
        if src is None or not src.is_file():
            print("  source: missing")
            continue
        try:
            where = "/" + src.relative_to(root.resolve()).as_posix()
        except ValueError:
            where = ""
        if "/corpus/given/" in where:
            print("  source: already in corpus/given/")
            continue
        print("  source: %s" % (".sources/ snapshot" if "/reference/.sources/" in where
                                 else "elsewhere"))
        try:
            twin = twins.get(sdlc_core.sha256_file(src))
        except OSError:
            twin = None
        if twin:
            print("  same text already in corpus/given/%s" % twin)
        found = kb_credential_findings(src)
        if found:
            print("  " + _kb_cred_message("credential-shaped", found,
                                         "redact before storing (distillation.md par.1)")
                  .split(": ", 1)[1])
    print("%d code guide(s) stay on .sources/." % code_n)
    print("Nothing was written. Procedure: portability.md par.6 (kb-agentic).")
    return 0


# --------------------------------------------------------------------------
# F-084: the corpus's reach over the project that holds it. A file left out on
# purpose and a file nobody opened used to look the same; these classify every
# project file against the sidecars, by content, and name the residue.

KB_REGISTRY = "audit/INVENTORY_exclusions.md"
KB_REACH_DEADLINE = 1.0          # orient's walk; inventory has none (on demand)
_kb_clock = time.monotonic       # injectable for the deadline test
_KB_DATE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})\b")
# Windows: FILE_ATTRIBUTE_OFFLINE, RECALL_ON_OPEN, RECALL_ON_DATA_ACCESS;
# macOS: SF_DATALESS. A file whose bytes are not on the disk is never read --
# reading it would download it.
_KB_CLOUD_ATTRS = 0x1000 | 0x40000 | 0x400000
_KB_SF_DATALESS = 0x40000000
_KB_REPARSE_POINT = 0x400


class _KbDeadline(Exception):
    pass


def _kb_glob_regex(pattern):
    """FS2's gitignore subset -> (compiled regex, dir_only)."""
    dir_only = pattern.endswith("/")
    pat = pattern.rstrip("/")
    out, i = [], 0
    while i < len(pat):
        c = pat[i]
        if pat.startswith("**/", i):
            out.append("(?:[^/]+/)*")
            i += 3
        elif pat.startswith("**", i):
            out.append(".*")
            i += 2
        elif c == "*":
            out.append("[^/]*")
            i += 1
        elif c == "?":
            out.append("[^/]")
            i += 1
        elif c == "[":
            j = pat.find("]", i + 1)
            if j < 0:
                out.append(re.escape(c))
                i += 1
            else:
                body = pat[i + 1:j]
                if body.startswith("!"):
                    body = "^" + body[1:]
                out.append("[%s]" % body.replace("\\", "\\\\"))
                i = j + 1
        else:
            out.append(re.escape(c))
            i += 1
    rx = "".join(out)
    rx = ("^" + rx + "$") if "/" in pat else ("^(?:.*/)?" + rx + "$")
    return re.compile(rx, re.IGNORECASE if os.name == "nt" else 0), dir_only


def kb_exclusions(docs):
    """(rows, errors) of the exclusion registry. rows: (pattern, regex,
    dir_only). An absent registry excludes nothing and is silent."""
    p = docs / KB_REGISTRY
    rows, errors = [], []
    if not p.is_file():
        return rows, errors
    import datetime as _dt
    for n, line in enumerate(sdlc_core.read_text(p).splitlines(), 1):
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        joined = "".join(cells)
        if "-" in joined and set(joined) <= set("-: "):
            continue  # separator
        if cells and cells[0].lower() == "pattern":
            continue  # header
        where = "%s:%d" % (KB_REGISTRY, n)
        if len(cells) != 3:
            errors.append("%s: a row has three cells: pattern | reason | approved" % where)
            continue
        pattern, reason, approved = cells
        bad = []
        if not pattern:
            bad.append("empty pattern")
        elif pattern.startswith("/") or ".." in pattern.split("/"):
            bad.append("pattern %r leaves the project root" % pattern)
        if not reason:
            bad.append("empty reason -- say why it never enters the corpus")
        m = _KB_DATE_RE.match(approved)
        ok_date = False
        if m:
            try:
                _dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
                ok_date = True
            except ValueError:
                pass
        if not ok_date:
            bad.append("approved %r is not the day of the practitioner's approval "
                       "(YYYY-MM-DD)" % approved)
        rx = dir_only = None
        if not bad:
            try:
                rx, dir_only = _kb_glob_regex(pattern)
            except re.error as e:
                bad.append("pattern %r is not a valid glob (%s)" % (pattern, e))
        if bad:
            errors.append("%s: %s" % (where, "; ".join(bad)))
            continue
        rows.append((pattern, rx, dir_only))
    return rows, errors


def kb_excluded(rel, is_dir, rows):
    """The registry pattern matching project-relative `rel`, or None."""
    for pattern, rx, dir_only in rows:
        if dir_only and not is_dir:
            continue
        if rx.match(rel):
            return pattern
    return None


def kb_unreadable(entry):
    """'link' / 'cloud-only' for a DirEntry whose bytes are never read; None
    otherwise. Links include Windows junctions (the `_memory_safe` idiom)."""
    try:
        if entry.is_symlink():
            return "link"
        is_junction = getattr(entry, "is_junction", None)
        if is_junction is not None and is_junction():
            return "link"
        st = entry.stat(follow_symlinks=False)
    except OSError:
        return "unreadable"
    attrs = getattr(st, "st_file_attributes", 0) or 0
    if attrs & _KB_REPARSE_POINT and entry.is_dir(follow_symlinks=False):
        return "link"  # a junction on a runtime without is_junction
    if attrs & _KB_CLOUD_ATTRS or (getattr(st, "st_flags", 0) or 0) & _KB_SF_DATALESS:
        return "cloud-only"
    return None


def _kb_path_key(p):
    return os.path.normcase(os.path.abspath(str(p)))


def _kb_reach_index(docs):
    """What the sidecars say about originals: digest -> sidecar, named path ->
    (sidecar, original_sha256 or None), the artifacts' sizes. Tombstones count
    for nothing, their `original_path:` included."""
    by_digest, by_path, sizes = {}, {}, set()
    given = docs / "corpus" / "given"
    if not given.is_dir():
        return by_digest, by_path, sizes
    for meta_p in sorted(given.glob("*.meta.md")):
        meta = sdlc_core.load_frontmatter(sdlc_core.read_text(meta_p).splitlines()) or {}
        if kb_is_tombstone(meta):
            continue
        rel = "corpus/given/" + meta_p.name
        try:
            sizes.add((given / meta_p.name[:-len(".meta.md")]).stat().st_size)
        except OSError:
            pass
        for k in ("sha256", "original_sha256"):
            v = (meta.get(k) or "").strip().lower()
            if v:
                by_digest.setdefault(v, rel)
        op = kb_unquote(meta.get("original_path"))
        if op:
            osha = (meta.get("original_sha256") or "").strip().lower() or None
            for c in _kb_original_candidates(op, docs):
                try:
                    present = c.is_symlink() or c.exists()
                except OSError:
                    present = False
                if present:
                    by_path.setdefault(_kb_path_key(c), (rel, osha))
                    break
    return by_digest, by_path, sizes


def kb_corpus_reach(docs, rel=".", exact=True, deadline=None):
    """FS1/FS3: classify the project files under `rel` (project-relative).

    exact=True (inventory): every candidate is hashed -- comparison by content,
    wherever the file now lives. exact=False (orient's bound): only files whose
    size equals some given/ artifact's are hashed, and every file an
    original_path names counts as examined, so the NOT_EXAMINED count never
    undercounts. Returns {"entries": [(rel, STATE, basis)], "not_examined": n}.
    Raises _KbDeadline when `deadline` seconds of walking pass.
    """
    project = docs.parent
    rows, _errors = kb_exclusions(docs)
    by_digest, by_path, sizes = _kb_reach_index(docs)
    docs_key = _kb_path_key(docs)
    entries, counter = [], [0]
    start = _kb_clock()

    def add(r, state, basis=""):
        entries.append((r, state, basis))
        if state == "NOT_EXAMINED":
            counter[0] += 1

    def visit(e, erel):
        if deadline is not None and _kb_clock() - start > deadline:
            raise _KbDeadline()
        kind = kb_unreadable(e)
        try:
            # A link's target is never looked up (a dead network target would
            # stall orient): a link is matched by its NAME, as if it were a
            # directory, for the skip rule and dir-only exclusions.
            dir_like = kind == "link" or e.is_dir(follow_symlinks=False)
        except OSError:
            dir_like = False
        if dir_like and _kb_path_key(e.path) == docs_key:
            return
        if dir_like and sdlc_core.skip_dir(e.name):
            add(erel + "/", "SKIPPED", "built-in rule")
            return
        pat = kb_excluded(erel, dir_like, rows)
        if pat:
            add(erel + "/" if dir_like else erel, "EXCLUDED", pat)
            return
        if kind is None and dir_like:
            walk(e.path, erel)
            return
        if kind == "link":
            dir_like = False
        named = by_path.get(_kb_path_key(e.path))
        if kind:
            if named:
                add(erel, "INGESTED", "%s, by path — not read" % named[0])
            else:
                add(erel, "NOT_EXAMINED", {"link": "link — not followed",
                                           "cloud-only": "cloud-only — not read"}
                    .get(kind, "unreadable — not read"))
            return
        if not e.is_file(follow_symlinks=False):
            return
        digest = None
        try:
            if exact or e.stat(follow_symlinks=False).st_size in sizes:
                digest = kb_sha256_bytes(Path(e.path))
        except OSError:
            digest = None
        if digest and digest in by_digest:
            add(erel, "INGESTED", by_digest[digest])
        elif named:
            srel, osha = named
            if osha is None:
                add(erel, "INGESTED", "%s, by path — digest not kept" % srel)
            elif not exact:
                add(erel, "INGESTED", srel)       # examined; exactness is inventory's
            else:
                add(erel, "INGESTED_EARLIER", "%s, original changed since ingest" % srel)
        else:
            add(erel, "NOT_EXAMINED")

    def walk(d, drel):
        try:
            with os.scandir(d) as it:
                items = sorted(it, key=lambda x: x.name)
        except OSError:
            add((drel + "/") if drel else "./", "NOT_EXAMINED", "unreadable — not read")
            return
        for e in items:
            visit(e, (drel + "/" + e.name) if drel else e.name)

    rel = (rel or ".").replace("\\", "/").strip("/")
    if rel in ("", "."):
        walk(str(project), "")
    else:
        target = project / rel
        with os.scandir(str(target.parent)) as it:
            for e in it:
                if os.path.normcase(e.name) == os.path.normcase(target.name):
                    visit(e, rel)
    entries.sort(key=lambda t: t[0])
    return {"entries": entries, "not_examined": counter[0]}


def kb_cmd_inventory(root, docs, path):
    """FS3: one line per project file under `path`, in path order, with its
    state. No totals, no filter, no sort by state (r37). Writes nothing."""
    if not docs.is_dir():
        print("[ERROR] no docs root")
        return 1
    project = docs.parent
    rel = (path or "").replace("\\", "/").strip()
    parts = [x for x in rel.split("/") if x not in ("", ".")]
    if rel.startswith("/") or ntpath.isabs(rel) or ".." in parts:
        print("[ERROR] %s is outside the project root" % path)
        return 2
    # Lexical, never resolved: a link on the way is not followed (FS1). Each
    # component is matched to the name on disk, case-insensitively where the
    # filesystem is, so a differently-cased path is never an empty listing.
    real = []
    for name in parts:
        here = project.joinpath(*real)
        try:
            with os.scandir(str(here)) as it:
                found = [e.name for e in it
                         if os.path.normcase(e.name) == os.path.normcase(name)]
        except OSError:
            found = []
        if not found:
            print("[ERROR] %s does not exist" % path)
            return 2
        real.append(name if name in found else found[0])
        if len(real) < len(parts) and (
                os.path.islink(project.joinpath(*real))
                or getattr(os.path, "isjunction", lambda _p: False)(project.joinpath(*real))):
            print("[ERROR] %s lies behind %s, a link the inventory never follows"
                  % (path, "/".join(real)))
            return 2
    parts = real
    rows, _e = kb_exclusions(docs)
    for i, name in enumerate(parts):
        prefix = "/".join(parts[:i + 1])
        here = project.joinpath(*parts[:i + 1])
        if _kb_path_key(here) == _kb_path_key(docs):
            print("[ERROR] %s is the docs root: the corpus is not a project-file area" % path)
            return 2
        dir_like = os.path.islink(here) or os.path.isdir(here)
        if dir_like and sdlc_core.skip_dir(name):
            print("[ERROR] %s lies in %s/, which the validator never treats as "
                  "project files (built-in rule)" % (path, prefix))
            return 2
        if dir_like and kb_excluded(prefix, True, rows):
            print("[ERROR] %s lies in %s/, excluded by %s" % (path, prefix, KB_REGISTRY))
            return 2
    reach = kb_corpus_reach(docs, "/".join(parts) or ".", exact=True)
    for r, state, basis in reach["entries"]:
        print(("%-16s  %s  %s" % (state, r, basis)).rstrip())
    print("Nothing was written.")
    return 0


def kb_changed_originals(docs):
    """FS5: [(artifact rel, original_path, n citing claims)] for every live,
    non-superseded sidecar whose local original's bytes differ from the
    `original_sha256:` it recorded at ingest."""
    given = docs / "corpus" / "given"
    if not given.is_dir():
        return []
    metas = []
    superseded = set()
    for meta_p in sorted(given.glob("*.meta.md")):
        meta = sdlc_core.load_frontmatter(sdlc_core.read_text(meta_p).splitlines()) or {}
        metas.append((meta_p, meta))
        sup = kb_unquote(meta.get("supersedes"))
        if sup:
            superseded.add(sup)
    cites = {}
    for _slug, (_p, _t, rows) in kb_collect_topics(docs).items():
        for r in rows:
            for src in set(kb_claim_sources(r)):
                cites[src] = cites.get(src, 0) + 1
    out = []
    for meta_p, meta in metas:
        art = meta_p.name[:-len(".meta.md")]
        if kb_is_tombstone(meta) or art in superseded:
            continue
        op = kb_unquote(meta.get("original_path"))
        osha = (meta.get("original_sha256") or "").strip().lower()
        if not (op and osha):
            continue
        for c in _kb_original_candidates(op, docs):
            try:
                if c.is_symlink() or not c.is_file():
                    continue
                st = os.lstat(str(c))  # attributes without opening the file
                if (getattr(st, "st_file_attributes", 0) or 0) & _KB_CLOUD_ATTRS or \
                        (getattr(st, "st_flags", 0) or 0) & _KB_SF_DATALESS:
                    break
                if kb_sha256_bytes(c) != osha:
                    rel = "corpus/given/" + art
                    out.append((rel, op, cites.get(rel, 0)))
            except OSError:
                pass
            break
    return out


def kb_cmd_stale(root, docs, hybrid=False):
    """F-044: the consolidation view. The spine's output and exit semantics
    come first (--hybrid passed through untouched), then the `## claims`
    section -- superseded-cited docs, expired windows, superseded chains.
    Nothing is appended on a clean corpus, and the section NEVER moves the
    spine's rc: the time cycle reports, the spine rules."""
    rc = sdlc_core.cmd_stale(root, hybrid=hybrid)
    cycle = kb_time_cycle(docs)
    cited_w, chain_w, _dang = kb_time_cycle_warns(cycle)
    lines = list(cited_w)
    for topic_rel, rid, until, by in cycle["expired"]:
        lines.append("%s: %s expired %s (%s)"
                     % (topic_rel, rid, until,
                        ("cited by: " + ", ".join(by)) if by else "uncited"))
    lines += chain_w
    for rel, op, n in kb_changed_originals(docs):
        lines.append("%s: original %s changed since ingest -- %d claim(s) cite it; "
                     "ingest the new version as a successor (supersedes:)"
                     % (rel, op, n))
    if lines:
        print("")
        print("## claims")
        for ln in lines:
            print(ln)
    return rc


def kb_cmd_claim_id(args):
    if args.fill:
        p = Path(args.path)
        if not p.is_file():
            print("[ERROR] no such file: %s" % p)
            return 2
        before = sdlc_core.read_text(p)
        after = kb_fill_ids(before)
        if after != before:
            p.write_text(after, encoding="utf-8")
            print("[ok] ids filled in %s" % p)
        else:
            print("[ok] nothing to fill in %s" % p)
        return 0
    if not args.locator:
        print("[ERROR] claim-id needs <path> <locator>, or --fill <file>")
        return 2
    print(kb_claim_id(args.path, args.locator, kb_qty_key(args.qty or "-")))
    return 0


def kb_cmd_anchor(args):
    """Prose citation -> a verified span. The half `claim-id` never had.

    The path may be given as it appears in a claim's `source` cell
    (`corpus/given/x-ab12cd34.txt`): when it does not resolve from the current
    directory it is retried under the docs root, so the command works from
    anywhere in the project instead of only from inside `ai_docs/`. Reported
    from the field as an asymmetry with `graph`/`corpus`/`check`, which take
    `--root`; those scan a tree, this one takes a path, and the fix is to make
    the path resolve rather than to document where to stand."""
    p = Path(args.path)
    if not p.is_file():
        try:
            _, docs = _kb_root(args)
            if (docs / args.path).is_file():
                p = docs / args.path
        except sdlc_core.AmbiguousDocsRoot:
            pass
    if not p.is_file():
        print("[ERROR] no such file: %s" % args.path)
        print("        looked from the current directory and under the docs "
              "root; give the path as the claim's `source` cell carries it.")
        return 2
    hits = kb_resolve_anchor(p, args.phrase, ignore_case=args.ignore_case,
                             page=args.page)
    if not hits:
        print("[ERROR] phrase not found in the stored bytes of %s" % p)
        print("        nothing written: a locator you cannot verify is worse "
              "than no locator.")
        return 2
    if len(hits) > 1 and not args.all:
        print("[ERROR] %d matches -- ambiguous, so nothing is emitted. Narrow "
              "the phrase, add --page, or pass --all to see them:" % len(hits))
        for loc, ctx in hits:
            print("        %s" % loc)
        return 2
    for loc, ctx in hits:
        print(loc)
        print("    ...%s..." % " ".join(ctx.split()))
    return 0


def kb_cmd_export(args):
    root, docs = _kb_root(args)
    no_guides = getattr(args, "no_guides", False)
    plan = getattr(args, "plan", False)
    split = lambda v: [s.strip() for s in (v or "").split(",") if s.strip()]
    feature_names, with_names = split(getattr(args, "features", None)), split(
        getattr(args, "with_docs", None))
    require = split(getattr(args, "require", None))
    # F-109: an export that names topics or features is partial -- it carries
    # what pertains to them and names what it leaves (FS22, FS24).
    partial = bool(args.topics or feature_names)
    if not plan and not args.out:
        print("[ERROR] export needs --out <dir> (or --plan to print the selection "
              "without writing it)")
        return 2
    if with_names and not feature_names:
        print("[ERROR] --with adds documents around a feature: name the feature with "
              "--features -- nothing was written")
        return 2
    if no_guides and require:
        print("[ERROR] --require names a guide the module needs and --no-guides carries "
              "none -- nothing was written")
        return 2
    # F-109 FS15, FS26: the module's name, version and guide, judged before anything
    guide_path, module = getattr(args, "guide", None), None
    m_name, m_version = getattr(args, "module", None), getattr(args, "module_version", None)
    guide_text = None
    if getattr(args, "sealed", False) and not (m_name and m_version):
        print("[ERROR] a seal is a module's: give --module <name> and --module-version <v> "
              "with --sealed -- nothing was written")
        return 2
    if guide_path and not (m_name and m_version):
        print("[ERROR] a module guide needs the module's name and version "
              "(--module <name> --module-version <v>) -- nothing was written")
        return 2
    if bool(m_name) != bool(m_version):
        print("[ERROR] a module has a name and a version: give both --module and "
              "--module-version -- nothing was written")
        return 2
    if m_name:
        if kb_module_name(m_name) is None:
            print("[ERROR] --module: a name of letters, digits, `_` and `-`, not one the "
                  "operating system reserves -- nothing was written")
            return 2
        if kb_version_key(m_version) is None:
            print("[ERROR] --module-version: whole numbers joined by dots (1, 1.2) -- "
                  "nothing was written")
            return 2
        module = (m_name, m_version)
    if guide_path:
        try:
            raw_guide = sdlc_core.read_text(Path(guide_path))
        except (OSError, UnicodeDecodeError):
            print("[ERROR] --guide: no readable file at %s -- nothing was written" % guide_path)
            return 2
        g_name, g_version, _sections, g_errors = kb_module_guide(raw_guide)
        if not g_errors and (g_name, g_version) != module:
            g_errors = ["its `module:` and `version:` are not the ones given to the export"]
        for e in g_errors:
            print("[ERROR] module guide: %s" % e)
        if not g_errors:
            # judged as it travels -- the text the import will judge again
            guide_text = kb_module_guide_text(g_name, g_version, raw_guide)
            g_errors = kb_module_guide(guide_text)[3]
            for e in g_errors:
                print("[ERROR] module guide: %s" % e)
        if g_errors:
            print("[ERROR] the module guide is refused -- nothing was written")
            return 2
    if no_guides and (feature_names or with_names):
        print("[ERROR] --no-guides writes the oldest bundle version, for receivers not "
              "yet updated; feature documents need the newest -- nothing was written")
        return 2
    if no_guides and getattr(args, "sealed", False):
        print("[ERROR] --no-guides writes the oldest bundle version, for receivers not "
              "yet updated; a seal needs the newest -- nothing was written")
        return 2
    slugs = (split(args.topics) if args.topics else
             [] if feature_names else sorted(kb_collect_topics(docs)))
    features, staying = {}, []
    if feature_names or with_names:
        features, staying, ferrors = kb_feature_closure(docs, feature_names, with_names)
        for e in ferrors:
            print("[ERROR] %s" % e)
        if ferrors:
            return 2
    # F-101: a module may carry guides alone (R6, R11); with no topics, no
    # feature and no guide to carry, export still refuses as before.
    if not slugs and not features and (no_guides or not kb_guide_selection(docs)[0]):
        print("[ERROR] no topics to export")
        return 2
    selected, artifacts, added, errors = kb_export_closure(docs, slugs)
    for e in errors:
        print("[ERROR] %s" % e)
    if errors:
        return 1
    carried, not_carried = kb_guide_selection(docs)
    needed, stay, personal_needed = {}, [], []
    if no_guides:
        not_carried = [(g["name"], "--no-guides: today's bundle version, for receivers "
                                   "not yet updated") for g in carried] + not_carried
        carried = []
    else:
        carried, needed, stay, personal_needed, gerrors = kb_module_guides(
            docs, carried, not_carried, list(selected), selected, artifacts,
            sorted(features), require=require, partial=partial)
        for e in gerrors:
            print("[ERROR] %s" % e)
        if gerrors:
            return 2
    for g in carried:
        # a scope never leaves the project (FS21): a guide whose header cannot be
        # rewritten cannot be shown to carry none
        try:
            sdlc_core.frontmatter_with_keys(
                (docs / "reference" / g["name"]).read_bytes(), {"applies": None})
        except ValueError as exc:
            print("[ERROR] guide %s: unreadable frontmatter (%s) -- nothing was written"
                  % (g["name"], exc))
            return 2
    out = Path(args.out) if args.out else None
    if not plan and out.exists() and (not out.is_dir()
                                      or any(p.is_file() for p in out.rglob("*"))):
        # F-109 FS20: what an earlier export left there would travel with this one
        print("[ERROR] %s is not empty: a bundle is written into a new or empty folder -- "
              "a file left by an earlier export would travel with this one. Nothing was "
              "written." % out)
        return 2
    dropped = False
    if plan:
        print("[plan] nothing written -- this is what the export would carry and leave")
    else:
        dropped = kb_bundle_write(docs, out, selected, artifacts, root.name, guides=carried,
                                  features=sorted(features), needed=needed,
                                  module=module, guide=guide_text,
                                  sealed=bool(getattr(args, "sealed", False)))
        print("[ok] bundle written: %s" % out)
    print("     topics: %d, artifacts: %d" % (len(selected), len(artifacts)))
    if module:
        print("     module %s %s: %s"
              % (module + ("sealed" if getattr(args, "sealed", False) else "free",)))
    if guide_text:
        print("     module guide: carried")
    # F-109 FS3: every feature document that leaves, and every cited one that stays.
    for rel in sorted(features):
        print("     feature document %s: carried -- %s" % (rel, features[rel]))
    for rel, why in staying:
        hint = "" if kb_feature_path(rel) is None else " (--with %s carries it)" % Path(rel).stem
        print("     feature document %s: %s, stays here%s" % (rel, why, hint))
    # F-101 FS7: the exporter sees every guide that leaves, and every one that stays.
    words = dict(KB_LINK_WORDS)
    personal_codes = dict(personal_needed)
    for g in [g for g in carried if g["name"] in needed] + [
            g for g in carried if g["name"] not in needed]:
        how = {"snapshot": "with its snapshot",
               "corpus": "with the corpus artifact it was distilled from"}.get(
            g["source"], "-- travels alone: its source is neither a snapshot nor a "
                         "corpus artifact")
        code = " -- the code it describes stays here" if g["kind"] == "code" else ""
        mark = (" -- needed: " + "; ".join(words[c] for c in needed[g["name"]])
                if g["name"] in needed else " -- not needed by this module")
        print("     guide %s: carried %s%s%s" % (g["name"], how, code, mark))
    for name, why in stay:
        print("     guide %s: stays here -- %s" % (name, why))
    for name, why in not_carried:
        if name in personal_codes:
            print("     guide %s: needed (%s) but marked personal -- not carried"
                  % (name, "; ".join(words[c] for c in personal_codes[name])))
        else:
            print("     guide %s: not carried -- %s" % (name, why))
    if carried or not_carried or stay:
        version = (KB_BUNDLE_SEALED if getattr(args, "sealed", False) else
                   KB_BUNDLE_FEATURES if features else KB_BUNDLE_GUIDES if carried else 1)
        print("     guides: %d (bundle version %d)%s"
              % (len(carried), version,
                 "; the receiver's agent sets them aside and asks before any is in force"
                 if carried else ""))
    # F-109 FS3: a carried guide that names a feature document left behind
    found, _bad = kb_feature_docs(docs)
    for g in carried:
        text = sdlc_core.read_text(docs / "reference" / g["name"])
        for rel in sorted(found):
            d = found[rel]
            if rel in features or not (_kb_names(text, d["stem"]) or rel in text):
                continue
            option = ("--features %s" % d["stem"] if d["kind"] == "analysis"
                      else "--with %s, beside the feature it belongs to," % d["stem"])
            print("[note] guide %s names %s, which stays here (%s carries it)"
                  % (g["name"], rel, option))
    if not guide_text:
        # F-109 FS15 (R10): an export without a guide proceeds, and says so
        print("[note] no module guide: the receiver gets no account of what this module is")
    # F-109 FS24: what a partial export leaves behind, named.
    if partial and args.topics:
        for line in kb_export_left_behind(docs, split(args.topics), selected):
            print("     " + line)
    if dropped:
        print("     not-yet-honored markers dropped: they describe this "
              "project's code")
    if kb_has_declarations(selected):
        print("     declarations stay in this project: not exported")
    if added:
        # never silent: a set that grew is a fact about the export, and the
        # alternative -- dropping the partner rows -- ships a broken tree.
        print("     +%d topic(s) added to keep conflict sets whole: %s"
              % (len(added), ", ".join(sorted(added))))
    # F-102: every shipped file an importer of this version refuses, named
    # where it can be fixed, before it travels. Spelled as the import sees it.
    def _as_imported(rel):
        return posixpath.normpath(rel.replace("\\", "/"))
    cited = set(_as_imported(rel) for _slug, (_p, _t, rows) in selected.items()
                for r in rows if not _kb_is_declared(r)
                for rel in kb_claim_sources(r))
    refused = sorted(a for a in set(map(_as_imported, artifacts))
                     if not kb_knowledge_path(a))
    for rel in refused:
        if rel in cited:
            print("[note] %s is cited but is not a topic or corpus file: an importer "
                  "of this version refuses the whole bundle -- bring it into "
                  "corpus/given/ and re-cite it (distillation.md §1)" % rel)
        elif not (rel.endswith(".meta.md") and rel[:-len(".meta.md")] in refused):
            print("[note] %s travels with a cited file but is not a topic or corpus "
                  "file: an importer of this version refuses the whole bundle -- "
                  "move or remove it" % rel)
    return 0


def kb_cmd_import(args):
    _root, docs = _kb_root(args)
    bundle = Path(args.bundle)
    if not bundle.is_dir():
        print("[ERROR] no such bundle directory: %s" % bundle)
        return 2
    report = {}
    writes, skipped, dedup, errors = kb_import_plan(
        bundle, docs, report, sealed_ok=bool(getattr(args, "sealed_ok", False)))
    for e in errors:
        print("[ERROR] %s" % e)
    if errors:
        print("[ERROR] nothing was written: an import that half-applies leaves a "
              "tree whose checks fail and whose owner cannot tell what landed.")
        return 1
    if report.get("module_same"):
        print("[ok] module %s %s from %s is already here: nothing changed"
              % report["module_same"])
        return 0
    if report.get("clutter"):
        print("[note] %d operating-system file(s) skipped, never written: %s"
              % (len(report["clutter"]), ", ".join(report["clutter"])))
    if args.dry_run:
        print("[ok] dry run: %d file(s) would be written" % len(writes))
    elif report.get("update"):
        # F-109 FS37: an update is judged whole, in place, and put back when not clean
        before = kb_ledger_errors(docs)
        if before:
            for e in before:
                print("[ERROR] %s" % e)
            print("[ERROR] nothing was written: the ledger does not pass `graph` as it is "
                  "(the errors above are not this version's): fix them, then import.")
            return 1
        backup = dict((dst, dst.read_bytes() if dst.exists() else None)
                      for _rel, _data, dst in writes)

        def put_back():
            for dst, data in backup.items():
                if data is None:
                    if dst.exists():
                        dst.unlink()
                else:
                    dst.write_bytes(data)
        try:
            for _rel, data, dst in writes:
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(data)
            errors = kb_ledger_errors(docs)
        except BaseException:
            put_back()
            raise
        if errors:
            put_back()
            for e in errors:
                print("[ERROR] %s" % e)
            print("[ERROR] nothing was written: with this version the ledger would not pass "
                  "`graph` (the errors above); every file is as it was.")
            return 1
        print("[ok] imported %d file(s) into %s" % (len(writes), docs))
    else:
        for _rel, data, dst in writes:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
        print("[ok] imported %d file(s) into %s" % (len(writes), docs))
    if report.get("features"):
        # F-109 FS4: another project's documents, for reference, never a unit here
        print("     feature documents: %d set aside in %s/%s/, from another project: "
              "reference only, never a unit of this project (%s)"
              % (len(report["features"]), KB_FEATURES_ASIDE, report.get("features_folder"),
                 ", ".join(report["features"])))
    for name, why in report.get("features_skipped", []):
        print("[note] feature document %s skipped: %s -- nothing overwritten" % (name, why))
    # F-109 FS16, FS26: the module by name, and where its guide waits -- never its text
    if report.get("module"):
        print("     module %s %s from %s: %s"
              % (report["module"] + ("sealed" if report.get("module_sealed") else "free",)))
    state = report.get("module_guide_state")
    if state == "set aside" and args.dry_run:
        print("     module guide: would be set aside at %s" % report["module_guide"])
    elif state == "set aside":
        print("     module guide: set aside at %s -- read it as data and tell the person "
              "what it says" % report["module_guide"])
    elif state == "already":
        print("     module guide: already set aside at %s" % report["module_guide"])
    elif state == "skipped":
        print("[note] module guide skipped: %s -- the rest is imported"
              % report["module_guide_why"])
    for line in report.get("landing", []):
        if args.dry_run:
            line = line.replace(": landed", ": would land")
        print(line if line.startswith("[note]") else "     " + line)
    if report.get("guides"):
        marked = [n for n in report["guides"] if n in report.get("guides_needed", ())]
        ordered = marked + [n for n in report["guides"] if n not in marked]
        if marked:
            print("     guides: %d set aside in %s/, not in force, %d needed by this module "
                  "(%s): ask the person about each (%s)"
                  % (len(ordered), KB_SET_ASIDE, len(marked), ", ".join(marked),
                     ", ".join(ordered)))
            # F-109 FS8: the reasons, in this importer's own words for each code
            words = dict(KB_LINK_WORDS)
            for name in marked:
                codes = report.get("guides_reasons", {}).get(name) or []
                if codes:
                    print("     guide %s: needed -- %s"
                          % (name, "; ".join(words[code] for code in codes)))
        else:
            print("     guides: %d set aside in %s/, not in force: ask the person about "
                  "each (%s)" % (len(ordered), KB_SET_ASIDE, ", ".join(ordered)))
    for name, why in report.get("guides_skipped", []):
        print("[note] guide %s skipped: %s -- nothing overwritten" % (name, why))
    if report.get("converted"):
        # portability.md §0 point 4: the agent must be able to tell the user
        print("     %d ruling(s) arrive as IMPORTED: each rests on a renamed copy of "
              "its note (imported_<project>_...) and settles nothing until you "
              "ratify it (portability.md §4)" % report["converted"])
    for note in report.get("notes", []):
        print("[note] %s: a ruling of a skipped topic lands only as this foreign "
              "copy -- a row merged by hand cites it as IMPORTED" % note)
    if dedup:
        print("     %d claim(s) already present, by id — the same artifact cited "
              "at the same span mints the same id in any project" % len(dedup))
    for rel in skipped:
        print("[note] %s already exists: NOT overwritten. Run the placement pass "
              "(taxonomy.md) and merge by hand — an import never decides that."
              % rel)
    print("[note] re-run 'sdlc_check.py check' now: the import is additive, and "
          "an imported ruling stays IMPORTED until you ratify it with a note of "
          "your own.")
    return 0


def kb_cmd_orient(argv):
    """Forward `orient` to the spine untouched, then append the topic router.

    The recall reflex (SKILL.md section "Topic Recall") needs the graph in
    sight at session start -- by construction, not exhortation (F-039). The
    spine's orient is never re-implemented here: the raw argv goes through
    (the --help pattern below), and orient's flags are never mirrored into an
    overlay argparse -- the drift class the forward-by-default comment warns
    about. parse_known_args reads ONLY the two root flags the overlay itself
    needs to locate topics/, and ignores everything else.

    The append fails open: a broken graph read must never break orient itself.
    It is also bounded (F-075): the spine leaves ORIENT_APPEND_RESERVE of the
    client's hook cap free, and the append is cut to it -- the topic router
    first, since it is the part that grows -- so the whole output stays under
    the cap.
    """
    try:
        rc = sdlc_core.main(argv)
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else 1
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            _kb_orient_append(argv)
    except (Exception, SystemExit):
        pass
    text = buf.getvalue()
    if text:
        print(_fit_orient_append(text, sdlc_core.ORIENT_APPEND_RESERVE), end="")
    return rc


def _fit_orient_append(text, budget):
    """`text` within `budget` characters: shrink the topic-router block first,
    then, if the rest alone is too wide, cut the whole append. Never raises."""
    if len(text) <= budget:
        return text
    lines = text.rstrip("\n").split("\n")
    try:
        i = lines.index("## Topic router")
        j = next((k for k in range(i + 1, len(lines)) if not lines[k].strip()), len(lines))
        block, others = lines[i + 1:j], lines[:i + 1] + lines[j:]
        room = budget - len("\n".join(others)) - 2
        if room > 0:
            fitted = sdlc_core.orient_fit(block, room, "topics/INDEX.md")
            out = "\n".join(lines[:i + 1] + fitted + lines[j:]) + "\n"
            if len(out) <= budget:
                return out
    except ValueError:
        pass
    return "\n".join(sdlc_core.orient_fit(lines, budget - 1, "the knowledge layer's files")) + "\n"


def _kb_orient_append(argv):
    """The lines kb_cmd_orient appends after the spine's orientation."""
    # Pre-bind so a throw INSIDE the router print (after root was validly
    # bound) does not erase it -- the recency block below must survive a
    # router failure with the bound root intact (closure R2 finding).
    root = name = None
    try:
        probe = argparse.ArgumentParser(add_help=False)
        probe.add_argument("--root")
        probe.add_argument("--docs-dir")
        known, _ = probe.parse_known_args(argv[1:])
        try:
            discovered, name = sdlc_core.resolve_docs_dir(known, known.root)
        except sdlc_core.AmbiguousDocsRoot:
            # Mirror the spine's degraded orient: fall back to the default
            # docs dir rather than losing the router on a half-migrated tree.
            discovered, name = None, sdlc_core.DEFAULT_DOCS_DIR
        root = (Path(known.root).resolve() if known.root
                else (discovered or sdlc_core.find_project_root()))
        topics = root / name / "topics"
        if (root / name).is_dir():
            print("\nProject memory: memory/INDEX.md; use recall QUERY for live metadata. "
                  "Read sources for authority and status.")
        index = topics / "INDEX.md"
        if index.is_file():
            lines = sdlc_core.read_text(index).splitlines()
            print("\n## Topic router")
            cap = 30
            for line in lines[:cap]:
                print(line)
            if len(lines) > cap:
                print("(+%d more lines -- read topics/INDEX.md)" % (len(lines) - cap))
        elif topics.is_dir():
            nodes = [p for p in topics.glob("*.md") if p.name != "INDEX.md"]
            if nodes:
                print("\n## Topic router")
                print("index absent (%d node files) -- regenerate: sdlc_check.py index"
                      % len(nodes))
        # no topics/ at all: the project has no graph; print nothing.
    except (Exception, SystemExit):
        # SystemExit included: the probe parser raises it on a dangling flag
        # value -- the spine already reported that usage error; the append must
        # never turn it into an escape. root/name keep whatever binding they
        # reached: pre-binding throws leave them None (recency skips), a throw
        # inside the router print leaves them valid (recency still runs).
        pass
    try:
        # Notes recency (F-040) -- its OWN try, genuinely independent of the
        # router: a router throw must not kill this line. It measures NOTES
        # recency, not full ledger freshness (an ingest feeding claims from
        # given/ leaves it unmoved). Date source: frontmatter `date:` first;
        # per-note mtime as fallback -- mtime LIES after clone/worktree (the
        # skill's own worktree hygiene makes that routine), which is why the
        # frontmatter date is primary.
        if root is None:
            return
        notes_dir = root / name / "corpus" / "notes"
        if notes_dir.is_dir():
            import datetime as _dt
            newest = None
            newest_mtime = False
            for p in notes_dir.glob("*.md"):
                stamp = None
                from_mtime = False
                try:
                    # Field datum 7 (on 1.11.0): the old 600-byte head window
                    # silently skipped the WHOLE probe when a real frontmatter
                    # (edge lists, basis lines) pushed the closing fence past
                    # it -- the file was already fully read, so the cap bought
                    # only failure. load_frontmatter is the authoritative
                    # reader (fence-bounded, so a column-0 date: in the body
                    # still cannot misdate the note); frontmatter_date covers
                    # quoted dates and tolerates a datetime suffix.
                    meta = sdlc_core.load_frontmatter(
                        sdlc_core.read_text(p).splitlines()) or {}
                    day = frontmatter_date(meta)
                    if day:
                        stamp = _dt.date.fromisoformat(day)
                except Exception:
                    pass
                if stamp is None:
                    try:
                        stamp = _dt.date.fromtimestamp(p.stat().st_mtime)
                        from_mtime = True
                    except Exception:
                        continue
                # Strict newer wins; on a tie a DATED stamp beats an mtime one,
                # so the disclosure below never fires beside a validated date
                # proving the same day.
                if (newest is None or stamp > newest
                        or (stamp == newest and newest_mtime
                            and not from_mtime)):
                    newest = stamp
                    newest_mtime = from_mtime
            if newest is None:
                print("\nno notes yet (corpus/notes)")
            else:
                days = (_dt.date.today() - newest).days
                # The basis is disclosed when mtime decided the winner: the
                # field-reported lie was a rewritten note reading "0 days old"
                # against SKILL.md's date-first promise -- degraded, and mute.
                basis = "; mtime -- date: not parsed" if newest_mtime else ""
                print("\nnewest note: %d days old (corpus/notes%s)"
                      % (max(days, 0), basis))
    except (Exception, SystemExit):
        # Fail-open: nothing in the recency append may break orient. (The
        # probe parser lives in the router try above; this guard covers the
        # date/mtime walk and the print itself.)
        pass
    try:
        # F-044: the time-cycle count line -- once per session at orient,
        # fail-open, SILENT when clean (noise is failure one). It runs the
        # shared collector, never a leaner walk: the counts must match what
        # `stale` lists, or the line under-counts its way to false calm.
        if root is not None:
            docs = root / name
            if (docs / "topics").is_dir() or (docs / "corpus").is_dir():
                cycle = kb_time_cycle(docs)
                n_docs = len({c[0] for c in cycle["cited"]})
                m_exp = len(cycle["expired"])
                k_chain = len(cycle["chain"])
                if n_docs or m_exp or k_chain:
                    print("\nkb time: %d docs cite superseded claims; "
                          "%d claims expired; %d derivations on superseded "
                          "sources -- run sdlc_check.py stale"
                          % (n_docs, m_exp, k_chain))
    except (Exception, SystemExit):
        pass
    try:
        # F-084: the corpus's reach, an upper bound of the project files never
        # examined (R5). Its own try: a failing walk prints nothing and takes
        # nothing else with it.
        if root is not None and (root / name / "corpus").is_dir():
            try:
                n = kb_corpus_reach(root / name, ".", exact=False,
                                    deadline=KB_REACH_DEADLINE)["not_examined"]
            except _KbDeadline:
                print("\nCorpus reach: not counted within 1s -- "
                      "sdlc_check.py inventory <path>")
            else:
                if n:
                    print("\nCorpus reach: <= %d project files not examined -- "
                          "exact: sdlc_check.py inventory <path>" % n)
    except (Exception, SystemExit):
        pass


def kb_cmd_help():
    """The spine's usage, then the overlay's own commands.

    Forward-by-default sends everything the overlay does not intercept to the
    spine -- including `--help`, whose usage line then lists the spine's nine
    commands and nothing else. A reader concludes the knowledge overlay is not
    installed; it is, and every command below works. Only `-h/--help` AT argv[0]
    lands here, so dispatch is otherwise untouched and a future spine command
    still reaches the spine."""
    try:
        sdlc_core.main(["--help"])
    except SystemExit:
        pass
    print("""
shared project memory -- also available:
  recall QUERY                live cross-domain document metadata lookup
  graph                       topic-graph integrity: placement, edges, cycles
  corpus                      corpus integrity: digests, supersession, notes
  stale                       spine staleness PLUS `## claims`: superseded-cited
                              docs, expired windows, superseded chains
  claim-id <path> <locator>   compute a claim id (--fill to fill a whole table)
  anchor <path> <phrase>      resolve a phrase to a verified locator span
  export --out <dir>          bundle a subgraph WITH the bytes its claims cite,
                              and every guide not marked personal (--no-guides:
                              knowledge only, for receivers not yet updated);
                              --topics a,b / --features x (an analysis and the
                              documents around it) make it partial: only the
                              guides that pertain travel; --plan prints the
                              selection and writes nothing
  import <dir>                merge a bundle in additively (never overwrites);
                              its guides land set aside, not in force
  imported promote|discard|undiscard <GUIDE_x.md>
                              on the person's answer: put a set-aside guide in
                              force, drop it, or forget that it was dropped
  imported place <module>/<topic> --into <topic> | --as <name> [...]
                              a module's topic that waits (its name exists here):
                              add its rows to a topic here, or land it under a
                              new name; checked whole, written only if clean
  imported origin <id> | --topic <slug>
                              whose row it is: the module that added it, or
                              this project's own
  imported remove <module> [--plan]
                              on the person's yes: the rows a module added, its
                              set-aside files and its register go -- never a row
                              held before; --plan prints it and writes nothing
  adopt                       dry run: document guides resting on .sources/
                              snapshots, and what moving them into corpus/given/
                              involves (writes nothing; portability.md par.6)
  inventory <path>            the project files under <path> (. = all), each with
                              its state against the corpus: INGESTED,
                              INGESTED_EARLIER, EXCLUDED, NOT_EXAMINED (or
                              SKIPPED); no totals, writes nothing
  remind                      one-line per-turn reminder (UserPromptSubmit hook,
                              opt-in -- ENFORCEMENT par.4; constant, zero-read)

  index / validate / check    the spine's behaviour PLUS the claim ledger and
                              the topic graph""")
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    # `--help` is the one flag the overlay must answer for itself: forwarded, it
    # renders the spine's usage and hides every command above (field report,
    # 2026-08-02). Intercepted at argv[0] ONLY.
    if argv and argv[0] in ("-h", "--help"):
        return kb_cmd_help()
    # `orient` is special-cased BEFORE the overlay argparse, like --help: the
    # spine runs it on the raw argv, the overlay only appends the topic router.
    if argv and argv[0] == "orient":
        return kb_cmd_orient(argv)
    if argv[:2] == ["imported", "place"]:
        return _kb_place_main(argv[2:])
    # Forward-by-default: anything not intercepted goes to the spine untouched.
    # Never a hand-copied command tuple - that is how a spine command gets
    # silently dropped (mkt_check.py ships that exact defect with `migrate`).
    if not argv or argv[0] not in INTERCEPTED:
        return sdlc_core.main(argv)
    ap = argparse.ArgumentParser(prog="sdlc_check.py (kb overlay)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("index", "graph", "corpus"):
        p = sub.add_parser(name)
        p.add_argument("--root")
        p.add_argument("--docs-dir")
    for name in ("validate", "check"):
        p = sub.add_parser(name)
        p.add_argument("--root")
        p.add_argument("--docs-dir")
        p.add_argument("--strict", action="store_true")
        p.add_argument("--hybrid", action="store_true")
    p = sub.add_parser("stale")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p.add_argument("--hybrid", action="store_true")
    p = sub.add_parser("recall")
    p.add_argument("query")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p = sub.add_parser("claim-id")
    p.add_argument("path")
    p.add_argument("locator", nargs="?")
    p.add_argument("--qty")
    p.add_argument("--fill", action="store_true")
    p = sub.add_parser("anchor")
    p.add_argument("path")
    p.add_argument("phrase")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p.add_argument("--page", type=int)
    p.add_argument("--ignore-case", action="store_true")
    p.add_argument("--all", action="store_true")
    p = sub.add_parser("export")
    p.add_argument("--out")
    p.add_argument("--topics")
    p.add_argument("--features")
    p.add_argument("--with", dest="with_docs")
    p.add_argument("--require")
    p.add_argument("--plan", action="store_true")
    p.add_argument("--guide")
    p.add_argument("--module")
    p.add_argument("--module-version", dest="module_version")
    p.add_argument("--sealed", action="store_true")
    p.add_argument("--no-guides", dest="no_guides", action="store_true")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p = sub.add_parser("import")
    p.add_argument("bundle")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--sealed-ok", dest="sealed_ok", action="store_true")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p = sub.add_parser("adopt")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p = sub.add_parser("inventory")
    p.add_argument("path")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    p = sub.add_parser("imported")
    p.add_argument("action", choices=("promote", "discard", "undiscard", "origin", "remove"))
    p.add_argument("name", nargs="?")
    p.add_argument("--topic")
    p.add_argument("--plan", action="store_true")
    p.add_argument("--root")
    p.add_argument("--docs-dir")
    args = ap.parse_args(argv)
    if args.cmd == "claim-id":
        return kb_cmd_claim_id(args)
    if args.cmd == "anchor":
        return kb_cmd_anchor(args)
    if args.cmd == "export":
        return kb_cmd_export(args)
    if args.cmd == "import":
        return kb_cmd_import(args)
    try:
        root, docs = _kb_root(args)
    except sdlc_core.AmbiguousDocsRoot as e:
        # same behaviour as the spine for non-exempt commands
        print("[ERROR] %s" % e)
        return 1
    if args.cmd == "index":
        return kb_cmd_index(root, docs)
    if args.cmd == "recall":
        return memory_recall(docs, args.query)
    if args.cmd == "stale":
        return kb_cmd_stale(root, docs, hybrid=args.hybrid)
    if args.cmd == "graph":
        return kb_cmd_graph(docs)
    if args.cmd == "corpus":
        return kb_cmd_corpus(docs, extra_errors=kb_credential_errors(root, docs))
    if args.cmd == "adopt":
        return kb_cmd_adopt(root, docs)
    if args.cmd == "inventory":
        return kb_cmd_inventory(root, docs, args.path)
    if args.cmd == "imported":
        if args.action == "origin":
            return kb_cmd_origin(docs, args.name, args.topic)
        if args.action == "remove":
            return kb_cmd_remove(root, docs, args.name, plan=args.plan)
        if not args.name:
            print("[ERROR] imported %s: name the guide (GUIDE_x.md) -- nothing changed."
                  % args.action)
            return 2
        return kb_cmd_imported(root, docs, args.action, args.name)
    if args.cmd == "validate":
        return kb_cmd_validate(root, docs, strict=args.strict, hybrid=args.hybrid)
    return kb_cmd_check(root, docs, strict=args.strict, hybrid=args.hybrid)


if __name__ == "__main__":
    sys.exit(main())
