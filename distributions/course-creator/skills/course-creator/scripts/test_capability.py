#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F-110 increment 2 -- guides and the map say what they cover.

FS7 capability ids in the Component Map; FS8 `capabilities:`/`covers:` and
`## Contents` in a guide, the router's `Capabilities` column; FS9 `capability`;
FS10 the validator's checks on that metadata; FS11 the read note in the recall
hook; FS14 `status`, the declared state of every worktree and branch. The ids,
the column and the index select guides; a guide selected is read whole.

Standard library only.
"""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sdlc_core  # noqa: E402

MAP = """\
---
description: Architecture.
status: CURRENT
---
# Project Architecture

## Component Map

| Component | Id | Capability it owns | Contract | Where |
|---|---|---|---|---|
| Profiler | document-summary | summarize a document | one summary per document | `src/files.py#summarize` |
| Intake | file-intake | accept an upload | stores the bytes once | `src/intake.py#accept` |

## Architectural Patterns
"""

GUIDE = """\
---
description: Consult before touching file handling.
status: CURRENT
source_kind: code
source: files
distilled_from: ai_docs/reference/.sources/files-00000000.md
source_hash: x
capabilities: [document-summary, file-intake]
covers: [src/files.py, src/intake.py]
---
# Guide: files

## How it works
[source: files-00000000.md#a]
Text.
"""

PLAIN_GUIDE = """\
---
description: Consult before a release.
status: CURRENT
source_kind: document
source: runbook
distilled_from: ai_docs/reference/.sources/rel-00000000.md
source_hash: x
---
# Guide: release

## How to do it
[source: rel-00000000.md#a]
Text.
"""


def write(root, rel, text):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def run(*argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            code = sdlc_core.main(list(argv))
        except SystemExit as e:  # pragma: no cover - argparse
            code = e.code
    return code, buf.getvalue()


class Project(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name).resolve()
        write(self.root, "ai_docs/README.md", "# r\n")
        write(self.root, "ai_docs/strategic/architecture.md", MAP)
        write(self.root, "src/files.py", "def summarize(doc):\n    return doc[:10]\n")
        write(self.root, "src/intake.py", "def accept(b):\n    return b\n")
        write(self.root, "src/use.py", "from files import summarize\nsummarize('x')\n")

    def tearDown(self):
        self._tmp.cleanup()

    def guide(self, text=GUIDE, name="GUIDE_files.md"):
        return write(self.root, "ai_docs/reference/" + name, text)

    def validate(self):
        return run("validate", "--root", str(self.root))


# --- FS7: the map's ids -------------------------------------------------------
class MapIds(unittest.TestCase):
    def test_rows_keyed_by_header_with_id(self):
        rows = sdlc_core.capability_rows(MAP)
        self.assertEqual([r["id"] for r in rows], ["document-summary", "file-intake"])
        self.assertEqual(rows[0]["component"], "Profiler")
        self.assertEqual(rows[0]["capability"], "summarize a document")
        self.assertEqual(rows[0]["where"], "`src/files.py#summarize`")

    def test_map_without_id_column_has_no_vocabulary(self):
        legacy = MAP.replace("| Id ", "").replace("|---|---|---|---|---|", "|---|---|---|---|")
        legacy = legacy.replace("| document-summary ", "").replace("| file-intake ", "")
        self.assertIsNone(sdlc_core.capability_rows(legacy))
        self.assertEqual(sdlc_core.map_where_refs(legacy), ["src/files.py", "src/intake.py"])

    def test_no_map_at_all(self):
        self.assertIsNone(sdlc_core.capability_rows("# nothing\n"))
        self.assertIsNone(sdlc_core.map_where_refs("# nothing\n"))

    def test_where_refs_unchanged_with_id_column(self):
        self.assertEqual(sdlc_core.map_where_refs(MAP), ["src/files.py", "src/intake.py"])

    def test_duplicate_id_is_an_advisory(self):
        dup = MAP.replace("| file-intake |", "| document-summary |")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "src/files.py", "def summarize(): pass\n")
            write(root, "src/intake.py", "def accept(): pass\n")
            adv = []
            sdlc_core.check_component_map(root, dup, adv)
        self.assertTrue(any("duplicate Id 'document-summary'" in a for a in adv), adv)

    def test_placeholder_row_is_not_a_capability(self):
        tpl = ("## Component Map\n\n| Component | Id | Capability it owns | Contract | Where |\n"
               "|---|---|---|---|---|\n| ... | ... | ... | ... | ... |\n")
        self.assertEqual(sdlc_core.capability_rows(tpl), [])


# --- FS8: the router column ---------------------------------------------------
class Router(Project):
    def test_no_column_while_no_guide_is_tagged(self):
        self.guide(PLAIN_GUIDE, "GUIDE_release.md")
        text = sdlc_core.build_guide_index(self.root)
        self.assertNotIn("Capabilities", text)
        self.assertIn("| Guide | Status | When to consult | Source | Source version |", text)

    def test_column_once_a_guide_is_tagged(self):
        self.guide()
        self.guide(PLAIN_GUIDE, "GUIDE_release.md")
        text = sdlc_core.build_guide_index(self.root)
        self.assertIn("| Guide | Status | When to consult | Capabilities | Source | Source version |",
                      text)
        self.assertIn("| document-summary, file-intake |", text)
        self.assertRegex(text, r"GUIDE_release\.md` \| CURRENT \| [^|]+ \| - \|")

    def test_orientation_shows_a_tagged_guides_ids(self):
        self.guide()
        self.guide(PLAIN_GUIDE, "GUIDE_release.md")
        lines = sdlc_core._orient_router_lines(sdlc_core.build_guide_index(self.root))
        self.assertIn("- `GUIDE_files.md` (CURRENT) [document-summary, file-intake] -- "
                      "Consult before touching file handling.", lines)
        self.assertIn("- `GUIDE_release.md` (CURRENT) -- Consult before a release.", lines)


# --- FS10: the validator --------------------------------------------------------
class Validator(Project):
    def test_clean_metadata_has_no_finding(self):
        self.guide()
        run("index", "--root", str(self.root))
        code, out = self.validate()
        for word in ("capabilit", "covers", "Contents"):
            self.assertNotRegex(out, r"\[(warn|ERROR)\].*" + word, out)

    def test_unknown_id_is_a_warning(self):
        self.guide(GUIDE.replace("file-intake]", "file-intake, ghost]"))
        _, out = self.validate()
        self.assertRegex(out, r"\[warn\].*GUIDE_files\.md.*capability 'ghost'")

    def test_unknown_id_unchecked_when_the_map_has_no_ids(self):
        legacy = ("---\ndescription: a\nstatus: CURRENT\n---\n# A\n## Component Map\n\n"
                  "| Component | Capability it owns | Contract | Where |\n|---|---|---|---|\n"
                  "| P | s | c | `src/files.py#summarize` |\n")
        write(self.root, "ai_docs/strategic/architecture.md", legacy)
        self.guide(GUIDE.replace("file-intake]", "ghost]"))
        _, out = self.validate()
        self.assertNotIn("'ghost'", out)

    def test_covers_matching_nothing_is_a_warning(self):
        self.guide(GUIDE.replace("src/intake.py]", "src/gone/*.py]"))
        _, out = self.validate()
        self.assertRegex(out, r"\[warn\].*covers 'src/gone/\*\.py' matches nothing")

    def test_covers_leaving_the_root_is_an_error_and_never_globbed(self):
        for bad in ("../outside/*.py", "/etc/*"):
            with mock.patch.object(Path, "glob", side_effect=AssertionError("globbed")):
                self.assertIsNone(sdlc_core.covers_matches(self.root, bad))
            self.guide(GUIDE.replace("src/intake.py]", bad + "]"))
            code, out = self.validate()
            self.assertRegex(out, r"\[ERROR\].*covers '" + re.escape(bad) + "'", bad)
            self.assertEqual(code, 1)

    def test_glob_match_through_a_link_out_of_the_root_is_dropped(self):
        with tempfile.TemporaryDirectory() as outside:
            write(outside, "x.py", "x\n")
            try:
                os.symlink(outside, self.root / "src" / "link", target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("no symlink permission")
            self.guide(GUIDE.replace("src/intake.py]", "src/link/*.py]"))
            _, out = self.validate()
        self.assertRegex(out, r"\[warn\].*covers 'src/link/\*\.py' matches nothing")

    def test_glob_stops_at_its_cap(self):
        with mock.patch.object(sdlc_core, "COVERS_GLOB_CAP", 2):
            for i in range(5):
                write(self.root, f"src/many/m{i}.py", "x\n")
            self.assertEqual(len(sdlc_core.covers_matches(self.root, "src/many/*.py")), 2)

    def test_contents_line_naming_no_section_is_an_advisory(self):
        body = GUIDE.replace("# Guide: files\n", "# Guide: files\n\n## Contents\n"
                             "- How it works — the flow [document-summary]\n"
                             "- Where it breaks — failures [file-intake]\n")
        self.guide(body)
        _, out = self.validate()
        self.assertRegex(out, r"\[note\].*GUIDE_files\.md.*Contents names 'Where it breaks'")
        self.assertNotRegex(out, r"section\(s\) without .*Contents")

    def test_long_tagged_guide_without_contents_is_an_advisory(self):
        self.guide(GUIDE + "".join("line %d\n" % i for i in range(160)))
        code, out = self.validate()
        self.assertRegex(out, r"\[note\].*GUIDE_files\.md.*no ## Contents")

    def test_block_list_form_is_an_advisory(self):
        self.guide(GUIDE.replace("capabilities: [document-summary, file-intake]\n",
                                 "capabilities:\n  - document-summary\n"))
        _, out = self.validate()
        self.assertRegex(out, r"\[note\].*GUIDE_files\.md.*'capabilities:' is empty")

    def test_untagged_guide_with_its_own_contents_is_untouched(self):
        own = PLAIN_GUIDE.replace("# Guide: release\n", "# Guide: release\n\n## Contents\n"
                                  "free text\n") + "".join("l%d\n" % i for i in range(160))
        self.guide(own, "GUIDE_release.md")
        run("index", "--root", str(self.root))
        code, out = run("validate", "--strict", "--root", str(self.root))
        self.assertRegex(out, r"\[warn\].*without \[source.*Contents")  # marker duty kept
        self.assertNotRegex(out, r"no ## Contents|Contents names")


# --- FS9: capability ------------------------------------------------------------
class Capability(Project):
    def test_vocabulary_without_an_id(self):
        code, out = run("capability", "--root", str(self.root))
        self.assertEqual(code, 0)
        self.assertIn("document-summary — summarize a document", out)
        self.assertIn("file-intake — accept an upload", out)

    def test_known_id_prints_row_users_and_guides(self):
        self.guide()
        code, out = run("capability", "document-summary", "--root", str(self.root))
        self.assertEqual(code, 0, out)
        self.assertIn("Profiler", out)
        self.assertIn("one summary per document", out)
        self.assertIn("text search", out)
        self.assertRegex(out, r"src/use\.py:1")
        self.assertRegex(out, r"src/use\.py:2")
        self.assertIn("GUIDE_files.md", out)

    def test_unknown_id_prints_the_vocabulary_and_fails(self):
        code, out = run("capability", "ghost", "--root", str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("document-summary — summarize a document", out)
        self.assertIn("add the row with its id", out)

    def test_map_without_ids_says_so(self):
        legacy = ("## Component Map\n\n| Component | Capability it owns | Contract | Where |\n"
                  "|---|---|---|---|\n| P | s | c | `src/files.py#summarize` |\n")
        write(self.root, "ai_docs/strategic/architecture.md", legacy)
        code, out = run("capability", "--root", str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("no Id column", out)

    def test_no_tagged_guide_says_how_to_tag_on_the_spot(self):
        self.guide(PLAIN_GUIDE, "GUIDE_release.md")
        code, out = run("capability", "document-summary", "--root", str(self.root))
        self.assertEqual(code, 0)
        self.assertIn("No guide carries this id yet", out)
        self.assertIn("architect.md §2", out)
        self.assertIn("router lines", out)

    def test_contents_lines_carrying_the_id(self):
        self.guide(GUIDE.replace("# Guide: files\n", "# Guide: files\n\n## Contents\n"
                                 "- How it works — the flow [document-summary]\n"))
        _, out = run("capability", "document-summary", "--root", str(self.root))
        self.assertIn("How it works — the flow [document-summary]", out)

    def test_symbol_with_regex_characters_matched_literally(self):
        hits = sdlc_core.text_uses(self.root, "a.b", limit=50)
        self.assertEqual(hits, [])
        write(self.root, "src/dots.py", "x = a.b\ny = axb\n")
        hits = sdlc_core.text_uses(self.root, "a.b", limit=50)
        self.assertEqual([h for h in hits if h.startswith("src/dots.py")], ["src/dots.py:1"])

    def test_output_stops_at_the_limit(self):
        write(self.root, "src/many.py", "summarize()\n" * 30)
        hits = sdlc_core.text_uses(self.root, "summarize", limit=5)
        self.assertEqual(len(hits), 5)

    def test_walk_without_git_skips_links_large_and_binary_files(self):
        write(self.root, "src/big.py", "summarize\n" + "x" * (1024 * 1024 + 10))
        (self.root / "src" / "bin.py").write_bytes(b"summarize\0\x01")
        write(self.root, "node_modules/m.py", "summarize\n")
        with tempfile.TemporaryDirectory() as outside:
            write(outside, "o.py", "summarize\n")
            try:
                os.symlink(outside, self.root / "src" / "out", target_is_directory=True)
            except (OSError, NotImplementedError):
                pass
            hits = sdlc_core._walk_uses(self.root, "summarize", limit=100)
        names = {h.split(":")[0] for h in hits}
        self.assertIn("src/use.py", names)
        for skipped in ("src/big.py", "src/bin.py", "node_modules/m.py", "src/out/o.py"):
            self.assertNotIn(skipped, names)

    def test_walk_stops_at_its_file_cap(self):
        with mock.patch.object(sdlc_core, "WALK_FILE_CAP", 1):
            hits = sdlc_core._walk_uses(self.root, "summarize", limit=100)
        self.assertLessEqual(len({h.split(":")[0] for h in hits}), 1)


# --- FS14: status ---------------------------------------------------------------
def handoff(ws, status, nxt, updated="2026-12-01", level="L3", branch="b"):
    return (f"---\nworkstream: {ws}\nlevel: {level}\nbranch: {branch}\nstatus: {status}\n"
            f"since: 2026-11-30\nnext: {nxt}\ndetails: x\nupdated: {updated}\n---\n# h\n")


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=str(cwd),
                   check=True, capture_output=True)


@unittest.skipUnless(shutil.which("git"), "git required")
class Status(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        base = Path(self._tmp.name).resolve()
        self.root = base / "repo"
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        write(self.root, "ai_docs/README.md", "# r\n")
        write(self.root, "ai_docs/audit/HANDOFF_a.md",
              handoff("F-001 Alpha", "IN_PROGRESS", "write the code", "2026-12-01"))
        write(self.root, "ai_docs/solutions/ANALYSIS_a.md",
              "---\nid: F-001\nstatus: IN_PROGRESS\n---\n# a\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "a")
        # a branch nobody has checked out
        git(self.root, "checkout", "-q", "-b", "side")
        write(self.root, "ai_docs/audit/HANDOFF_b.md",
              handoff("F-002 Beta", "BLOCKED", "design approval", "2026-12-02"))
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "b")
        git(self.root, "checkout", "-q", "main")
        # a worktree whose HANDOFF is on disk only
        self.wt = base / "wt"
        git(self.root, "worktree", "add", "-q", "-b", "wtb", str(self.wt))
        write(self.wt, "ai_docs/audit/HANDOFF_c.md",
              handoff("F-003 Gamma", "PLANNED", "start \x1b[31mred\x1b[0m", "2026-12-03"))
        write(self.wt, "ai_docs/audit/HANDOFF_d.md",
              "---\nworkstream: F-004 Delta\nstato: PAUSED\nlevel: L2\nbranch: x\n"
              "since: 2026-11-01\nnext: wait\nupdated: yesterday\n---\n")

    def tearDown(self):
        try:
            git(self.root, "worktree", "remove", "--force", str(self.wt))
        except Exception:
            pass
        self._tmp.cleanup()

    def status(self):
        code, out = run("status", "--root", str(self.root))
        self.assertEqual(code, 0, out)
        return out

    def test_groups_blocked_first_then_lifecycle(self):
        out = self.status()
        order = [m.group(1) for m in re.finditer(r"^- (F-\d{3})", out, re.M)]
        self.assertEqual(order, ["F-002", "F-003", "F-001", "F-004"])
        heads = re.findall(r"^## (.+)$", out, re.M)
        self.assertEqual(heads, ["BLOCKED", "PLANNED", "IN_PROGRESS", "PAUSED"])

    def test_declared_data_line_first(self):
        first = self.status().strip().splitlines()[0]
        self.assertIn("declare", first)
        self.assertIn("not verified", first)

    def test_identical_rows_merge_with_their_locations(self):
        out = self.status()
        block = out[out.index("- F-001"):].split("\n- ")[0]
        self.assertEqual(out.count("- F-001"), 1)
        self.assertIn("this checkout", block)
        self.assertIn("branch side", block)
        self.assertIn("analysis: IN_PROGRESS", block)

    def test_next_step_verbatim_without_control_characters(self):
        out = self.status()
        self.assertNotIn("\x1b", out)
        self.assertIn("start [31mred[0m", out)
        self.assertIn("design approval", out)

    def test_legacy_key_and_bad_date_finding(self):
        out = self.status()
        block = out[out.index("- F-004"):]
        self.assertIn("PAUSED", block)
        self.assertIn("updated 'yesterday' is not a date", block)

    def test_no_count_anywhere(self):
        out = self.status()
        self.assertNotRegex(out, r"\b\d+\s+(units?|workstreams?|rows?|locations?|handoffs?|open)\b")
        self.assertNotRegex(out, r"(?i)\b(days? old|total|count)\b")

    def test_same_document_reads_the_same_on_disk_and_on_a_branch(self):
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-q", "-m", "c")
        git(self.root, "branch", "-q", "copy", "wtb")
        out = self.status()
        self.assertEqual(out.count("- F-004"), 1, out)
        self.assertIn("branch copy", out[out.index("- F-004"):])

    def test_closed_word_shown_in_its_group_with_its_finding(self):
        write(self.root, "ai_docs/audit/HANDOFF_e.md",
              handoff("F-005 Eps", "COMPLETED", "nothing", "2026-12-04"))
        out = self.status()
        self.assertIn("## COMPLETED", out)
        block = out[out.index("- F-005"):]
        self.assertIn("should have been deleted", block.split("\n- ")[0])

    def test_updated_order_inside_a_group(self):
        write(self.root, "ai_docs/audit/HANDOFF_e.md",
              handoff("F-005 Eps", "IN_PROGRESS", "x", "2026-12-04"))
        write(self.root, "ai_docs/audit/HANDOFF_f.md", "---\nworkstream: F-006 Phi\n"
              "status: IN_PROGRESS\nnext: y\n---\n")
        out = self.status()
        block = out[out.index("## IN_PROGRESS"):].split("\n## ")[0]
        order = re.findall(r"^- (F-\d{3})", block, re.M)
        self.assertEqual(order, ["F-005", "F-001", "F-006"])
        f6 = block[block.index("- F-006"):]
        self.assertIn("missing registry key 'level'", f6)

    def test_same_workstream_twice_in_one_location(self):
        write(self.root, "ai_docs/audit/HANDOFF_z.md",
              handoff("F-001 Alpha", "IN_PROGRESS", "other", "2026-11-01"))
        out = self.status()
        self.assertIn("the same workstream is declared by HANDOFF_a.md here too", out)

    def test_branches_not_read_are_said(self):
        with mock.patch.object(sdlc_core, "_ref_unit_frontmatter", return_value=None):
            out = self.status()
        self.assertIn("[note] branches not read", out)

    def test_other_status_in_one_group(self):
        write(self.root, "ai_docs/audit/HANDOFF_e.md", handoff("F-005 Eps", "READY", "x"))
        write(self.root, "ai_docs/audit/HANDOFF_f.md", handoff("F-006 Phi", "Doing it", "x"))
        out = self.status()
        self.assertEqual(re.findall(r"^## (other status)$", out, re.M), ["other status"])
        self.assertNotIn("## READY", out)


# --- FS11: the read note ---------------------------------------------------------
def assistant(block):
    return json.dumps({"type": "assistant",
                       "message": {"role": "assistant", "content": [block]}})


def say(text):
    return assistant({"type": "text", "text": text})


def call(name, **inp):
    return assistant({"type": "tool_use", "id": "toolu_x", "name": name, "input": inp})


class Note(Project):
    def setUp(self):
        super().setUp()
        self.g = self.guide()
        self.transcript = self.root / "t.jsonl"

    def hook(self, lines, target="src/files.py", **extra):
        self.transcript.write_text("\n".join(lines) + "\n", encoding="utf-8")
        payload = {"session_id": "s", "transcript_path": str(self.transcript),
                   "cwd": str(self.root), "hook_event_name": "PreToolUse",
                   "tool_name": "Edit",
                   "tool_input": {"file_path": str(self.root / target),
                                  "old_string": "a", "new_string": "b"}}
        payload.update(extra)
        stdin = io.TextIOWrapper(io.BytesIO(json.dumps(payload).encode("utf-8")),
                                 encoding="utf-8")
        out = io.StringIO()
        with mock.patch.object(sys, "stdin", stdin), contextlib.redirect_stdout(out):
            code = sdlc_core.main(["constraints", "--hook"])
        self.assertEqual(code, 0)
        if not out.getvalue().strip():
            return None
        hso = json.loads(out.getvalue())["hookSpecificOutput"]
        self.assertEqual(set(hso), {"hookEventName", "additionalContext"})
        return hso["additionalContext"]

    def read_whole(self):
        return call("Read", file_path=str(self.g))

    def test_note_at_l2_when_the_covering_guide_is_unread(self):
        ctx = self.hook([say("Level: L2 · router: no match")])
        self.assertIsNotNone(ctx)
        self.assertIn("[sdlc note] GUIDE_files.md covers src/files.py and was not read whole here.",
                      ctx)

    def test_note_at_l3(self):
        self.assertIsNotNone(self.hook([say("Level: L3 · router: no match")]))

    def test_silent_once_read_whole(self):
        self.assertIsNone(self.hook([say("Level: L2 · router: GUIDE_files.md → read"),
                                     self.read_whole()]))

    def test_partial_read_still_noted(self):
        ctx = self.hook([say("Level: L2 · router: no match"),
                         call("Read", file_path=str(self.g), limit=3)])
        self.assertIn("[sdlc note]", ctx or "")

    def test_silent_at_l1_and_with_no_level(self):
        self.assertIsNone(self.hook([say("Level: L1")]))
        self.assertIsNone(self.hook([say("editing now")]))

    def test_silent_on_an_uncovered_file(self):
        self.assertIsNone(self.hook([say("Level: L2 · router: no match")], target="src/use.py"))

    def test_a_user_record_never_reads(self):
        user = json.dumps({"type": "user", "message": {"role": "user", "content": [
            {"type": "tool_use", "name": "Read", "input": {"file_path": str(self.g)}}]}})
        ctx = self.hook([say("Level: L2 · router: no match"), user])
        self.assertIn("[sdlc note]", ctx or "")

    def test_claude_code_subagent_reads_its_own_transcript(self):
        session = self.root / "sess.jsonl"
        session.write_text(say("Level: L2 · router: no match") + "\n", encoding="utf-8")
        sub = self.root / "sess" / "subagents" / "agent-a1.jsonl"
        sub.parent.mkdir(parents=True)
        sub.write_text(self.read_whole() + "\n", encoding="utf-8")
        payload_extra = {"agent_id": "a1"}
        self.transcript = session
        # the subagent read the guide whole: silent
        ctx = self._hook_keep(session, **payload_extra)
        self.assertIsNone(ctx)
        sub.write_text(say("editing") + "\n", encoding="utf-8")
        self.assertIn("[sdlc note]", self._hook_keep(session, **payload_extra) or "")

    def _hook_keep(self, transcript, **extra):
        payload = {"session_id": "s", "transcript_path": str(transcript),
                   "cwd": str(self.root), "hook_event_name": "PreToolUse",
                   "tool_name": "Edit", "agent_id": extra.get("agent_id"),
                   "tool_input": {"file_path": str(self.root / "src/files.py"),
                                  "old_string": "a", "new_string": "b"}}
        stdin = io.TextIOWrapper(io.BytesIO(json.dumps(payload).encode("utf-8")),
                                 encoding="utf-8")
        out = io.StringIO()
        with mock.patch.object(sys, "stdin", stdin), contextlib.redirect_stdout(out):
            sdlc_core.main(["constraints", "--hook"])
        if not out.getvalue().strip():
            return None
        return json.loads(out.getvalue())["hookSpecificOutput"]["additionalContext"]

    def test_silent_for_a_codex_subagent(self):
        ctx = self.hook([say("Level: L2 · router: no match")], tool_name="apply_patch",
                        agent_id="a1", tool_input={"command": (
                            "*** Begin Patch\n*** Update File: src/files.py\n@@\n-a\n+b\n"
                            "*** End Patch\n")})
        self.assertIsNone(ctx)

    def test_note_comes_first_and_never_trims_the_constraints(self):
        notes = sdlc_core.join_hook_context(["[sdlc note] a", "[sdlc note] b"],
                                            "\n".join(["c%d" % i for i in range(20)]
                                                      + ["closing"]))
        lines = notes.splitlines()
        self.assertEqual(lines[:2], ["[sdlc note] a", "[sdlc note] b"])
        self.assertEqual(lines[2:], ["c%d" % i for i in range(20)] + ["closing"],
                         "the constraints keep their own budget: a note never trims them")

    def test_uppercase_covered_path(self):
        write(self.root, "src/Components/Card.py", "x\n")
        self.guide(GUIDE.replace("covers: [src/files.py, src/intake.py]",
                                 "covers: [src/Components/]"), "GUIDE_ui.md")
        ctx = self.hook([say("Level: L2 · router: no match")], target="src/Components/Card.py")
        self.assertIn("GUIDE_ui.md covers", ctx or "")

    def test_one_glob_meaning_for_note_and_validator(self):
        write(self.root, "src/a/b.py", "x\n")
        self.assertFalse(sdlc_core._covers_path(self.root, "src/*.py", "src/a/b.py"))
        self.assertTrue(sdlc_core._covers_path(self.root, "src/*.py", "src/files.py"))
        self.assertTrue(sdlc_core._covers_path(self.root, "src/**/*.py", "src/a/b.py"))
        self.assertTrue(sdlc_core._covers_path(self.root, "src/**/*.py", "src/files.py"))
        self.assertFalse(sdlc_core._covers_path(self.root, "src/[!f]*.py", "src/files.py"))
        self.assertTrue(sdlc_core._covers_path(self.root, "src/[!f]*.py", "src/use.py"))
        self.assertEqual({m.name for m in sdlc_core.covers_matches(self.root, "src/[!f]*.py")},
                         {"intake.py", "use.py"})
        self.assertEqual({m.relative_to(self.root).as_posix()
                          for m in sdlc_core.covers_matches(self.root, "src/**/*.py")}
                         >= {"src/a/b.py", "src/files.py"}, True)

    def test_unreadable_reads_transcript_is_silent(self):
        with mock.patch.object(sdlc_core, "transcript_facts", return_value=None):
            self.assertIsNone(self.hook([say("Level: L2 · router: no match")]))

    def test_apply_patch_in_the_session_is_noted(self):
        ctx = self.hook([say("Level: L2 · router: no match")], tool_name="apply_patch",
                        tool_input={"command": (
                            "*** Begin Patch\n*** Update File: src/files.py\n@@\n-a\n+b\n"
                            "*** End Patch\n")})
        self.assertIn("[sdlc note] GUIDE_files.md covers src/files.py", ctx or "")

    def test_at_most_three_notes(self):
        many = GUIDE.replace("covers: [src/files.py, src/intake.py]", "covers: [src/files.py]")
        for n in range(5):
            self.guide(many, f"GUIDE_g{n}.md")
        ctx = self.hook([say("Level: L2 · router: no match")])
        self.assertEqual(sum(1 for ln in ctx.splitlines() if ln.startswith("[sdlc note]")), 3)


if __name__ == "__main__":
    unittest.main()
