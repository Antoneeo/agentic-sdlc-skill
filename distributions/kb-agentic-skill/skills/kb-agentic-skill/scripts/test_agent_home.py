#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F-101 Increment A -- the agent home (ANALYSIS_workarea_collaborator.md).

Every tree is built from the committed, field-shaped fixture
`ai_docs/solutions/harness_workarea_collaborator/workarea/`, COPIED to a fresh
temporary directory: nothing runs in place. The fixture lives in the repository,
not in an installed skill, so the battery is skipped (with the reason) where the
repository is not around it.

Covers AC1 (the question asked once, the answer recorded by a command), AC2 (the
projects of a declared agent home in the orientation, inside the budget), AC3 (a
unit written in the agent home about a project: the warning, `record`,
`unit-move`), AC4 in its Increment A part (agent home guides inside a project),
P2 (nearest docs root still wins), P3 (byte-identical orientation where nothing
is declared) and P7 (`_kb_foreign_note` unchanged). Runs are hermetic: the
machine-level reads (user settings, sibling skills, Codex home, git ceiling)
point at fixtures, as in test_session_start.py.
"""
import codecs
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import sdlc_core  # noqa: E402  the module that OWNS the behaviour under test
import knowledge  # noqa: E402  what every lens's entry point runs


def _harness():
    for parent in HERE.parents:
        h = parent / "ai_docs" / "solutions" / "harness_workarea_collaborator"
        if (h / "workarea").is_dir():
            return h
    return None


HARNESS = _harness()
SKIP_WHY = "the F-101 fixture lives in the repository, not in an installed skill"
GOLDEN = HERE / "fixtures" / "golden_ai_docs"
GOLDEN_BASELINE = HERE / "fixtures" / "golden_baseline.txt"


def _env(tmp):
    return {"AGENTIC_SDLC_USER_SETTINGS": str(Path(tmp) / "no-user-settings.json"),
            "AGENTIC_SDLC_SKILLS_DIRS": "",
            "CODEX_HOME": str(Path(tmp) / "no-codex-home"),
            "GIT_CEILING_DIRECTORIES": str(tmp)}


def run(tmp, *argv):
    """(rc, stdout) of one command through the knowledge layer, in-process."""
    buf = StringIO()
    saved = sdlc_core.docs_dir()
    with patch.dict(os.environ, _env(tmp)):
        os.environ.pop(sdlc_core.DOCS_DIR_ENV, None)
        try:
            with redirect_stdout(buf):
                rc = knowledge.main(list(argv))
        except SystemExit as exc:
            rc = exc.code
        finally:
            sdlc_core.set_docs_dir(saved)
    return rc, buf.getvalue()


def tree_bytes(root):
    """{relative path: bytes} of every file under root."""
    root = Path(root)
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in sorted(root.rglob("*")) if p.is_file()}


def make_dir_link(link, target):
    """A directory link (symlink, or a junction on Windows); False when this
    machine can make neither."""
    try:
        os.symlink(target, link, target_is_directory=True)
        return True
    except (OSError, NotImplementedError):
        pass
    if os.name == "nt":
        r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)],
                           capture_output=True)
        return r.returncode == 0 and Path(link).exists()
    return False


def ask_lines(out):
    return [line for line in out.splitlines() if "agent-home yes" in line]


class AgentHomeCase(unittest.TestCase):
    """A fresh copy of the fixture per test: `self.home` is the agent home."""

    def setUp(self):
        if HARNESS is None:
            self.skipTest(SKIP_WHY)
        self._tmp = tempfile.TemporaryDirectory(prefix="sdlc-agent-home-")
        self.tmp = Path(self._tmp.name).resolve()
        self.home = self.tmp / "workarea"
        shutil.copytree(HARNESS / "workarea", self.home)

    def tearDown(self):
        self._tmp.cleanup()

    def cmd(self, *argv, root=None):
        return run(self.tmp, *argv, "--root", str(root or self.home))

    def declare(self, *extra):
        rc, out = self.cmd("agent-home", "yes", *extra)
        self.assertEqual(rc, 0, out)
        return out

    def readme(self):
        return (self.home / "ai_docs" / "README.md").read_bytes()


# ------------------------------------------------------------------- AC1, FS1

class QuestionAskedOnce(AgentHomeCase):

    def test_orient_asks_once_naming_the_explanation_and_both_commands(self):
        rc, out = self.cmd("orient")
        self.assertEqual(rc, 0)
        asks = ask_lines(out)
        self.assertEqual(len(asks), 1, out)
        self.assertIn("agent-home no", asks[0])
        self.assertIn("memory.md §Agent home", asks[0])

    def test_check_note_once_and_no_new_failure(self):
        control = self.tmp / "control"
        shutil.copytree(self.home, control)
        for name in ("projA", "projB", "projC"):
            shutil.rmtree(control / name)
        rc_a, out_a = self.cmd("check", "--strict")
        rc_b, out_b = self.cmd("check", "--strict", root=control)
        notes = [l for l in out_a.splitlines() if "agent-home yes" in l]
        self.assertEqual(len(notes), 1, out_a)
        self.assertTrue(notes[0].startswith("[note]"), notes[0])
        self.assertEqual(rc_a, rc_b)
        rest = [l.replace(str(self.home), "<R>") for l in out_a.splitlines() if l not in notes]
        self.assertEqual(rest, [l.replace(str(control), "<R>") for l in out_b.splitlines()])

    def test_no_writes_the_key_and_nothing_else(self):
        for label, data in (("LF", b"---\ndescription: x.\n---\n# W\n"),
                            ("CRLF", b"---\r\ndescription: x.\r\n---\r\n# W\r\n"),
                            ("BOM", codecs.BOM_UTF8 + b"---\ndescription: x.\n---\n# W\n")):
            with self.subTest(label):
                (self.home / "ai_docs" / "README.md").write_bytes(data)
                nl = b"\r\n" if label == "CRLF" else b"\n"
                rc, out = self.cmd("agent-home", "no")
                self.assertEqual(rc, 0, out)
                expected = data.replace(b"description: x." + nl,
                                        b"description: x." + nl + b"agent_home: false" + nl)
                self.assertEqual(self.readme(), expected)

    def test_after_no_neither_line_appears(self):
        self.cmd("agent-home", "no")
        self.assertEqual(ask_lines(self.cmd("orient")[1]), [])
        self.assertEqual(ask_lines(self.cmd("check")[1]), [])

    def test_p3_orient_after_no_is_the_pre_change_output(self):
        self.cmd("index")
        self.cmd("agent-home", "no")
        rc, out = self.cmd("orient")
        self.assertEqual(rc, 0)
        expected = (HARNESS / "orient_baseline_agent_home_no.txt").read_text(encoding="utf-8")
        self.assertEqual(out.replace("\r\n", "\n"), expected.replace("\r\n", "\n"))

    def test_yes_creates_the_frontmatter_and_a_minimal_readme(self):
        (self.home / "ai_docs" / "README.md").write_bytes(b"# W\n")
        self.declare()
        self.assertEqual(self.readme(), b"---\nagent_home: true\n---\n# W\n")
        (self.home / "ai_docs" / "README.md").unlink()
        self.declare()
        meta = sdlc_core.load_frontmatter(self.readme().decode("utf-8").splitlines())
        self.assertEqual(meta.get("agent_home"), "true")

    def test_rerun_replaces_only_the_named_keys(self):
        self.declare("--documents", "kb")
        self.declare("--prefix", "AP")
        meta = sdlc_core.load_frontmatter(self.readme().decode("utf-8").splitlines())
        self.assertEqual((meta.get("documents"), meta.get("unit_prefix")), ("kb", "AP"))
        self.declare("--prefix", "XY")
        meta = sdlc_core.load_frontmatter(self.readme().decode("utf-8").splitlines())
        self.assertEqual((meta.get("documents"), meta.get("unit_prefix")), ("kb", "XY"))
        self.cmd("agent-home", "no")
        meta = sdlc_core.load_frontmatter(self.readme().decode("utf-8").splitlines())
        self.assertEqual(meta.get("agent_home"), "false")
        self.assertNotIn("unit_prefix", meta)

    def test_refusals_write_nothing(self):
        before = tree_bytes(self.home)
        for argv in (("agent-home", "yes", "--prefix", "ap"),
                     ("agent-home", "yes", "--prefix", "ABCDE"),
                     ("agent-home", "yes", "--documents", "kb/contratti"),
                     ("agent-home", "yes", "--documents", "missing"),
                     ("agent-home", "yes", "--documents", ".."),
                     ("agent-home", "no", "--prefix", "AP")):
            with self.subTest(argv):
                rc, out = self.cmd(*argv)
                self.assertEqual(rc, 2, out)
                self.assertEqual(tree_bytes(self.home), before)


class FolderWithoutDocsRoot(AgentHomeCase):
    """A folder of repositories: the projects, no docs root of its own."""

    def setUp(self):
        super().setUp()
        shutil.rmtree(self.home / "ai_docs")

    def test_orient_asks_and_yes_refuses_naming_init(self):
        rc, out = self.cmd("orient")
        self.assertEqual(rc, 0)
        self.assertEqual(len(ask_lines(out)), 1, out)
        before = tree_bytes(self.home)
        rc, out = self.cmd("agent-home", "yes")
        self.assertEqual(rc, 2, out)
        self.assertIn("init", out)
        self.assertEqual(tree_bytes(self.home), before)

    def test_after_init_yes_records_and_orient_lists(self):
        (self.home / "ai_docs").mkdir()
        (self.home / "ai_docs" / "README.md").write_text("# W\n", encoding="utf-8")
        before = [l for l in self.cmd("check")[1].splitlines() if l.startswith("[ERROR]")]
        self.declare("--documents", "kb")
        meta = sdlc_core.load_frontmatter(self.readme().decode("utf-8").splitlines())
        self.assertEqual((meta.get("agent_home"), meta.get("documents")), ("true", "kb"))
        out = self.cmd("orient")[1]
        self.assertEqual(ask_lines(out), [])
        self.assertIn("projA", out)
        after = [l for l in self.cmd("check")[1].splitlines() if l.startswith("[ERROR]")]
        self.assertEqual(after, before)

    def test_no_writes_only_the_marker_and_orient_goes_silent(self):
        before = tree_bytes(self.home)
        rc, out = self.cmd("agent-home", "no")
        self.assertEqual(rc, 0, out)
        after = tree_bytes(self.home)
        self.assertEqual(set(after) - set(before), {".agentic-sdlc-agent-home"})
        self.assertEqual(after[".agentic-sdlc-agent-home"].replace(b"\r\n", b"\n"),
                         b"agent_home: false\n")
        self.assertEqual({k: v for k, v in after.items() if k in before}, before)
        self.assertEqual(self.cmd("orient")[1], "")


# ------------------------------------------------------------------- AC2, FS2-3

class OrientationFromAnAgentHome(AgentHomeCase):

    def setUp(self):
        super().setUp()
        run(self.tmp, "index", "--root", str(self.home / "projA"))

    def test_projects_listed_in_name_order(self):
        self.declare()
        rc, out = self.cmd("orient")
        self.assertEqual(rc, 0)
        self.assertEqual(ask_lines(out), [])
        self.assertIn("session opened inside it", out)
        block = out.split("## Agent home", 1)[1].split("\n## ", 1)[0]
        self.assertIn("F-001 Login", block)
        self.assertIn("more than one documentation root", block)
        self.assertNotIn("notes", block)
        self.assertLess(block.index("projA"), block.index("projB"))
        self.assertLess(block.index("projB"), block.index("projC"))
        self.assertLess(out.index("## Agent home"), out.index("## Reading guide"))

    def test_documents_line_when_recorded(self):
        self.declare("--documents", "kb")
        out = self.cmd("orient")[1]
        self.assertIn("kb/", out.split("## Agent home", 1)[1])
        self.assertIn("kb lens", out)

    def test_small_budget_every_name_and_no_count(self):
        audit = self.home / "projA" / "ai_docs" / "audit"
        for i in range(2, 10):
            (audit / f"HANDOFF_w{i}.md").write_text(
                f"---\nworkstream: F-00{i} Work {i}\nlevel: L3\nbranch: feat/w{i}\n"
                f"status: IN_PROGRESS\nsince: 2026-11-01\nnext: {'a long next step ' * 6}\n"
                "updated: 2026-11-19\n---\n", encoding="utf-8")
        run(self.tmp, "index", "--root", str(self.home / "projA"))
        self.declare()
        rc, out = self.cmd("orient")
        self.assertIn("F-001 Login", out, "the full budget shows the rows")
        with patch.object(sdlc_core, "ORIENT_MAX_TOTAL_CHARS", 4200):
            rc, out = self.cmd("orient")
        self.assertEqual(rc, 0)
        block = out.split("## Agent home", 1)[1].split("\n## ", 1)[0]
        for name in ("projA", "projB", "projC"):
            self.assertIn(name, block)
        self.assertNotIn("F-001 Login", block)
        self.assertNotRegex(block, r"\+\d+ more")
        self.assertIn("open a session inside it", block)

    def test_no_project_one_line(self):
        for name in ("projA", "projB", "projC"):
            shutil.rmtree(self.home / name)
        self.declare()
        block = self.cmd("orient")[1].split("## Agent home", 1)[1].split("\n## ", 1)[0]
        self.assertIn("no project", block.lower())

    def test_deeper_folders_and_links_are_not_projects(self):
        deep = self.home / "notes" / "projD" / "ai_docs"
        deep.mkdir(parents=True)
        (deep / "README.md").write_text("# D\n", encoding="utf-8")
        outside = self.tmp / "outside"
        (outside / "ai_docs").mkdir(parents=True)
        (outside / "ai_docs" / "README.md").write_text("# O\n", encoding="utf-8")
        linked = make_dir_link(self.home / "projL", outside)
        self.declare()
        names = [n for n, _ in sdlc_core.agent_home_projects(self.home)]
        self.assertEqual(names, ["projA", "projB", "projC"])
        block = self.cmd("orient")[1].split("## Agent home", 1)[1].split("\n## ", 1)[0]
        self.assertNotIn("projD", block)
        if not linked:
            self.skipTest("cannot create a directory link here: link half not exercised")
        self.assertNotIn("projL", block)


# ------------------------------------------------------------------- AC3, FS4

class UnitLivesWhereItsWorkLives(AgentHomeCase):

    ANALYSIS = "ANALYSIS_projA_payments.md"

    def placement_warnings(self, out):
        return [l for l in out.splitlines() if l.startswith("[warn]") and "belongs in" in l]

    def test_check_warns_once_naming_project_analysis_handoff(self):
        self.assertEqual(self.placement_warnings(self.cmd("check")[1]), [])
        self.declare()
        warns = self.placement_warnings(self.cmd("check")[1])
        self.assertEqual(len(warns), 1)
        for word in ("projA", self.ANALYSIS, "HANDOFF_projA_payments.md"):
            self.assertIn(word, warns[0])

    def test_record_placement_silences_and_writes_one_key(self):
        self.declare()
        path = self.home / "ai_docs" / "solutions" / self.ANALYSIS
        before = path.read_bytes()
        nl = b"\r\n" if b"\r\n" in before else b"\n"   # a CRLF checkout included (W3)
        rc, out = self.cmd("record", "solutions/" + self.ANALYSIS, "placement=agent-home")
        self.assertEqual(rc, 0, out)
        self.assertEqual(path.read_bytes(),
                         before.replace(b"end_date:" + nl,
                                        b"end_date:" + nl + b"placement: agent-home" + nl))
        self.assertEqual(self.placement_warnings(self.cmd("check")[1]), [])

    def test_record_refuses_other_keys_values_and_files(self):
        before = tree_bytes(self.home)
        for target, kv in (("solutions/" + self.ANALYSIS, "status=COMPLETED"),
                           ("solutions/" + self.ANALYSIS, "placement=elsewhere"),
                           ("solutions/" + self.ANALYSIS, "personal=true"),
                           ("reference/GUIDE_personal_style.md", "placement=agent-home"),
                           ("reference/GUIDE_personal_style.md", "personal=maybe"),
                           ("audit/HANDOFF_projA_payments.md", "placement=agent-home"),
                           ("../projA/src/app.py", "placement=agent-home"),
                           ("solutions/" + self.ANALYSIS, "placement")):
            with self.subTest((target, kv)):
                rc, out = self.cmd("record", target, kv)
                self.assertEqual(rc, 2, out)
                self.assertEqual(tree_bytes(self.home), before)

    def test_record_personal_on_a_guide(self):
        rc, out = self.cmd("record", "reference/GUIDE_personal_style.md", "personal=true")
        self.assertEqual(rc, 0, out)
        meta = sdlc_core.load_frontmatter(
            (self.home / "ai_docs" / "reference" / "GUIDE_personal_style.md")
            .read_text(encoding="utf-8").splitlines())
        self.assertEqual(meta.get("personal"), "true")

    def _review_log(self):
        log = self.home / "ai_docs" / "audit" / "reviews" / "REVIEW_LOG.md"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text("| date | doc_key | tier | findings_real | verdict |\n|---|---|---|---|---|\n"
                       "| 2026-11-11 | ANALYSIS_projA_payments.md | design | 0 | PASS |\n",
                       encoding="utf-8")
        return log

    def test_unit_move_moves_rewrites_and_commits_nothing(self):
        git = shutil.which("git")
        proj = self.home / "projA"
        (proj / "ai_docs" / "audit" / "HANDOFF_login.md").unlink()   # F-001 free: kept
        if git:
            for args in (["init", "-q"], ["add", "-A"],
                         ["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "base"]):
                subprocess.run([git, *args], cwd=proj, check=True, capture_output=True)
            head = subprocess.run([git, "rev-parse", "HEAD"], cwd=proj,
                                  capture_output=True, text=True).stdout
        log = self._review_log()
        log_before = log.read_bytes()
        self.declare()
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projA")
        self.assertEqual(rc, 0, out)
        pd = proj / "ai_docs"
        moved = pd / "solutions" / self.ANALYSIS
        for rel in ("solutions/" + self.ANALYSIS, "audit/HANDOFF_projA_payments.md",
                    "audit/requests/REQUEST_projA_payments.md"):
            self.assertTrue((pd / rel).is_file(), rel)
            self.assertFalse((self.home / "ai_docs" / rel).exists(), rel)
        text = moved.read_text(encoding="utf-8")
        self.assertIn("`src/app.py`", text)
        self.assertNotIn("`projA/src/app.py`", text)
        self.assertIn("id: F-001", text)
        diary = text.split("## Diary", 1)[1]
        self.assertIn("REVIEW_LOG.md", diary)
        self.assertEqual(log.read_bytes(), log_before)
        for root in (self.home, proj):
            self.assertEqual(self.placement_warnings(self.cmd("check", root=root)[1]), [])
        if git:
            self.assertEqual(subprocess.run([git, "rev-parse", "HEAD"], cwd=proj,
                                            capture_output=True, text=True).stdout, head)
            self.assertIn("branch", out)

    def test_unit_move_remints_an_id_a_workstream_uses(self):
        # the fixture as committed: projA's HANDOFF_login.md declares `F-001 Login`
        self.declare()
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projA")
        self.assertEqual(rc, 0, out)
        pd = self.home / "projA" / "ai_docs"
        self.assertIn("id: F-002", (pd / "solutions" / self.ANALYSIS).read_text(encoding="utf-8"))
        self.assertIn("workstream: F-002 projA payments",
                      (pd / "audit" / "HANDOFF_projA_payments.md").read_text(encoding="utf-8"))
        self.assertIn("re-minted", out)

    def test_unit_move_remints_an_id_used_on_another_ref(self):
        git = shutil.which("git")
        if not git:
            self.skipTest("git not available")
        proj = self.home / "projA"
        (proj / "ai_docs" / "audit" / "HANDOFF_login.md").unlink()
        sol = proj / "ai_docs" / "solutions"
        sol.mkdir(parents=True)
        base = ["-c", "user.email=t@t", "-c", "user.name=t"]
        for args in (["init", "-q"], ["add", "-A"], [*base, "commit", "-qm", "base"],
                     ["checkout", "-qb", "other"]):
            subprocess.run([git, *args], cwd=proj, check=True, capture_output=True)
        (proj / "ai_docs" / "audit" / "HANDOFF_x.md").write_text(
            "---\nworkstream: F-001 X\nstatus: IN_PROGRESS\n---\n", encoding="utf-8")
        for args in (["add", "-A"], [*base, "commit", "-qm", "x"], ["checkout", "-q", "-"]):
            subprocess.run([git, *args], cwd=proj, check=True, capture_output=True)
        self.declare()
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projA")
        self.assertEqual(rc, 0, out)
        self.assertIn("id: F-002", (sol / self.ANALYSIS).read_text(encoding="utf-8"))

    def test_unit_move_remints_a_taken_id(self):
        sol = self.home / "projA" / "ai_docs" / "solutions"
        sol.mkdir(parents=True)
        (sol / "ANALYSIS_login.md").write_text(
            "---\nid: F-001\nfeature: Login\nstatus: IN_PROGRESS\nlevel: L3\n"
            "start_date: 2026-11-01\nend_date:\n---\n# Login\n", encoding="utf-8")
        self.declare()
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projA")
        self.assertEqual(rc, 0, out)
        pd = self.home / "projA" / "ai_docs"
        self.assertIn("id: F-002", (pd / "solutions" / self.ANALYSIS).read_text(encoding="utf-8"))
        self.assertIn("workstream: F-002 projA payments",
                      (pd / "audit" / "HANDOFF_projA_payments.md").read_text(encoding="utf-8"))
        self.assertIn("F-002", out)

    def test_unit_move_refusals_move_nothing(self):
        self.declare()
        clash = self.home / "projA" / "ai_docs" / "audit" / "requests"
        clash.mkdir(parents=True)
        (clash / "REQUEST_projA_payments.md").write_text("x\n", encoding="utf-8")
        before = tree_bytes(self.home)
        for argv in (("unit-move", self.ANALYSIS, "projA"),       # a target name exists
                     ("unit-move", self.ANALYSIS, "projC"),       # ambiguous tree
                     ("unit-move", self.ANALYSIS, "notes"),       # not a project
                     ("unit-move", self.ANALYSIS, "../outside"),
                     ("unit-move", "ANALYSIS_none.md", "projB")):
            with self.subTest(argv):
                rc, out = self.cmd(*argv)
                self.assertEqual(rc, 2, out)
                self.assertEqual(tree_bytes(self.home), before)

    def test_b1_harness_folders_are_matched_as_whole_names(self):
        sol = self.home / "ai_docs" / "solutions"
        for name in ("harness_projA", "harness_projA_payments"):
            (sol / name).mkdir()
            (sol / name / "probe.sh").write_text("echo %s\n" % name, encoding="utf-8")
        a = sol / self.ANALYSIS
        a.write_text(a.read_text(encoding="utf-8") +
                     "\nProbes: `harness_projA_payments/probe.sh`.\n", encoding="utf-8")
        (self.home / "ai_docs" / "audit" / "HANDOFF_projA.md").write_text(
            "---\nworkstream: F-009 other\nstatus: IN_PROGRESS\ndetails: x\n---\n",
            encoding="utf-8")
        self.declare()
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projA")
        self.assertEqual(rc, 0, out)
        self.assertTrue((self.home / "projA" / "ai_docs" / "solutions" /
                         "harness_projA_payments" / "probe.sh").is_file())
        self.assertTrue((sol / "harness_projA" / "probe.sh").is_file(), out)
        self.assertTrue((self.home / "ai_docs" / "audit" / "HANDOFF_projA.md").is_file(), out)

    def test_w2_a_linked_destination_refuses_the_whole_move(self):
        outside = self.tmp / "outside"
        outside.mkdir()
        audit = self.home / "projA" / "ai_docs" / "audit"
        shutil.rmtree(audit)
        if not make_dir_link(audit, outside):
            self.skipTest("this machine can make neither a directory symlink nor a junction")
        self.declare()
        before = tree_bytes(self.home / "ai_docs")
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projA")
        self.assertEqual(rc, 2, out)
        self.assertEqual(tree_bytes(self.home / "ai_docs"), before)
        self.assertEqual(list(outside.iterdir()), [])
        self.assertFalse((self.home / "projA" / "ai_docs" / "solutions" / self.ANALYSIS).exists())

    def test_unit_move_refused_outside_a_declared_agent_home(self):
        before = tree_bytes(self.home)
        rc, out = self.cmd("unit-move", self.ANALYSIS, "projB")
        self.assertEqual(rc, 2, out)
        self.assertEqual(tree_bytes(self.home), before)


# ------------------------------------------------------------------- AC4, FS5

class OrientationInsideAProject(AgentHomeCase):

    def setUp(self):
        super().setUp()
        ref = self.home / "ai_docs" / "reference"
        (ref / "GUIDE_home_only.md").write_text(
            "---\ndescription: Only in the agent home.\nstatus: CURRENT\n"
            "source_kind: document\n---\n# Guide\n", encoding="utf-8")
        self.proj = self.home / "projA"
        run(self.tmp, "index", "--root", str(self.proj))

    def router(self, out):
        return out.split("## Guide router", 1)[1].split("\n## ", 1)[0]

    def test_home_guides_after_the_projects_and_same_name_overridden(self):
        files = tree_bytes(self.proj)
        self.declare()
        rc, out = self.cmd("orient", root=self.proj)
        self.assertEqual(rc, 0)
        router = self.router(out)
        rows = [l for l in router.splitlines() if "GUIDE_personal_style.md" in l]
        self.assertEqual(len(rows), 2, router)
        self.assertNotIn("overridden", rows[0])
        self.assertIn("overridden", rows[1])
        self.assertIn("GUIDE_home_only.md", router)
        self.assertLess(router.index(rows[0]), router.index("GUIDE_home_only.md"))
        self.assertEqual(tree_bytes(self.proj), files)

    def test_w1_project_without_a_router_still_lists_the_agent_home_guides(self):
        proj = self.home / "projB"           # README only: no reference/INDEX.md
        self.declare()
        rc, out = self.cmd("orient", root=proj)
        self.assertEqual(rc, 0)
        router = self.router(out)
        self.assertIn("GUIDE_personal_style.md", router)
        self.assertIn("GUIDE_home_only.md", router)
        self.assertNotIn("overridden", router)

    def test_p3_no_declared_home_no_change(self):
        before = self.cmd("orient", root=self.proj)[1]
        self.cmd("agent-home", "no")
        self.assertEqual(self.cmd("orient", root=self.proj)[1], before)
        self.declare()
        self.assertNotEqual(self.cmd("orient", root=self.proj)[1], before)
        self.cmd("agent-home", "no")
        self.assertEqual(self.cmd("orient", root=self.proj)[1], before)


# ------------------------------------------------------------------- B: FS8, P6

class SetAsideGuides(AgentHomeCase):
    """Probe [H], extended (Action Plan step 6): a guide in reference/.imported/
    reaches no reader of its content -- not the router, the catalog, check, the
    site or recall; orient names its FILE only, as not in force, and asks."""

    MARK = "MARK_H_9f3"

    def setUp(self):
        super().setUp()
        self.proj = self.home / "projA"
        aside = self.proj / "ai_docs" / "reference" / ".imported"
        aside.mkdir(parents=True)
        (aside / "GUIDE_mark.md").write_text(
            "---\ndescription: %s.\nstatus: CURRENT\nsource_kind: document\n"
            "imported_from: Z\n---\n# %s\n" % (self.MARK, self.MARK), encoding="utf-8")
        (aside / "notes.txt").write_text("not a guide\n", encoding="utf-8")
        run(self.tmp, "index", "--root", str(self.proj))

    def test_orient_names_the_file_only_and_asks(self):
        rc, out = self.cmd("orient", root=self.proj)
        self.assertEqual(rc, 0)
        self.assertNotIn(self.MARK, out)
        lines = [l for l in out.splitlines() if "GUIDE_mark.md" in l]
        self.assertEqual(len(lines), 1, out)
        for word in ("not in force", "imported promote", "imported discard"):
            self.assertIn(word, lines[0])
        self.assertNotIn("notes.txt", out)

    def test_no_reader_sees_its_content(self):
        for argv in (("check",), ("recall", self.MARK)):
            self.assertNotIn(self.MARK, self.cmd(*argv, root=self.proj)[1], argv)
        for p in (self.proj / "ai_docs").rglob("INDEX.md"):
            self.assertNotIn(self.MARK, p.read_text(encoding="utf-8"), p)
        import docs_site
        with patch.dict(os.environ, _env(self.tmp)), redirect_stdout(StringIO()):
            docs_site.main(["--root", str(self.proj)])
        for p in self.proj.rglob("*"):
            if p.is_file() and ".imported" not in p.parts:
                self.assertNotIn(self.MARK.encode(), p.read_bytes(), p)

    def test_w5_the_verdict_hook_never_names_or_requires_a_set_aside_guide(self):
        import json
        transcript = self.tmp / "t.jsonl"
        target = str(self.proj / "src" / "app.py")

        def verdict(text):
            transcript.write_text(json.dumps({"type": "assistant", "message": {
                "role": "assistant", "content": [{"type": "text", "text": text}]}}) + "\n",
                encoding="utf-8")
            payload = {"tool_name": "Edit", "transcript_path": str(transcript),
                       "tool_input": {"file_path": target}}
            with patch.dict(os.environ, _env(self.tmp)):
                return sdlc_core.verdict_reason(payload, root=self.proj, docs_name="ai_docs")
        # projA's own guide is in force; the set-aside one is named, never read
        self.assertIsNone(verdict("Level: L2 · router: `GUIDE_mark.md` -> read"))
        # a project whose only guide is set aside has no guides for the hook
        (self.proj / "ai_docs" / "reference" / "GUIDE_personal_style.md").unlink()
        self.assertIsNone(verdict("I will just edit it."))

    def test_p3_nothing_set_aside_nothing_printed(self):
        shutil.rmtree(self.proj / "ai_docs" / "reference" / ".imported")
        self.assertNotIn("not in force", self.cmd("orient", root=self.proj)[1])


# ------------------------------------------------------------------- C: FS9, AC7

OLD_UNIT_ID_RE = re.compile(r"\b([A-Z]-\d{3,})\b")   # the regex before F-101 (P1)


def _analysis(docs, name, uid, status="IN_PROGRESS"):
    sol = docs / "solutions"
    sol.mkdir(parents=True, exist_ok=True)
    (sol / name).write_text(
        "---\nid: %s\nfeature: x\nstatus: %s\nlevel: L3\nstart_date: 2026-11-20\n"
        "end_date:\n---\n# x\n" % (uid, status), encoding="utf-8")


class PersonPrefixedIds(unittest.TestCase):

    def test_p1_every_id_matched_before_is_matched_with_the_same_capture(self):
        corpus = ["F-001", "K-1234", "x F-001 y", "-F-001", "(M-042)", "C-001 and F-002",
                  "F-001-2", "F_001", "aF-001", "C-1", "C-12", "risk C-1 / C-02",
                  "F-AP-101", "F-AP-1", "F-ABCDE-101", "f-ap-101", "XF-AP-101"]
        for s in corpus:
            with self.subTest(s):
                old = OLD_UNIT_ID_RE.search(s)
                new = sdlc_core.UNIT_ID_RE.search(s)
                if old:
                    self.assertEqual(new and new.group(1), old.group(1))
        self.assertEqual(sdlc_core.UNIT_ID_RE.search("id F-AP-101 x").group(1), "F-AP-101")
        # course risk ids (`C-1`) stay outside, as do malformed prefixes
        for s in ("C-1", "C-12", "F-AP-1", "F-ABCDE-101", "f-ap-101", "XF-AP-101"):
            self.assertIsNone(sdlc_core.UNIT_ID_RE.search(s), s)

    def test_readers_take_the_prefixed_form(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "ai_docs"
            _analysis(docs, "ANALYSIS_a.md", "F-AP-101")
            (docs / "audit").mkdir()
            (docs / "audit" / "HANDOFF_a.md").write_text(
                "---\nworkstream: F-AP-101 a\nstatus: IN_PROGRESS\n---\n", encoding="utf-8")
            saved = sdlc_core.docs_dir()
            sdlc_core.set_docs_dir("ai_docs")
            try:
                self.assertIn("F-AP-101", sdlc_core._open_units(root))
                self.assertEqual(sdlc_core.uncarried_analyses(root), [])
                self.assertEqual(len(sdlc_core.unit_constraints(root, "F-AP-101")), 1)
            finally:
                sdlc_core.set_docs_dir(saved)

    def test_cross_ref_collision_covers_both_forms(self):
        git = shutil.which("git")
        if not git:
            self.skipTest("git not available")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "ai_docs"
            base = ["-c", "user.email=t@t", "-c", "user.name=t"]

            def g(*args):
                subprocess.run([git, *args], cwd=root, check=True, capture_output=True)
            g("init", "-q")
            _analysis(docs, "ANALYSIS_keep.md", "F-001", status="COMPLETED")
            g("add", "-A"); g(*base, "commit", "-qm", "base")
            g("checkout", "-qb", "other")
            _analysis(docs, "ANALYSIS_theirs.md", "F-AP-101")
            g("add", "-A"); g(*base, "commit", "-qm", "theirs")
            g("checkout", "-q", "-")
            saved = sdlc_core.docs_dir()
            sdlc_core.set_docs_dir("ai_docs")
            try:
                _analysis(docs, "ANALYSIS_mine.md", "F-BG-101")
                self.assertEqual(sdlc_core.ids_on_other_refs(root), [])
                _analysis(docs, "ANALYSIS_mine.md", "F-AP-101")
                hits = sdlc_core.ids_on_other_refs(root)
                self.assertEqual([(h[0], h[2]) for h in hits], [("F-AP-101", "ANALYSIS_theirs.md")])
            finally:
                sdlc_core.set_docs_dir(saved)


class PrefixInTheAgentHome(AgentHomeCase):

    def id_lines(self, out):
        return [l for l in out.splitlines() if "-AP-" in l or "-XY-" in l]

    def test_ac4_id_line_follows_the_recorded_prefix(self):
        proj = self.home / "projA"
        files = tree_bytes(proj)
        self.declare()
        self.assertEqual(self.id_lines(self.cmd("orient", root=proj)[1]), [])
        self.declare("--prefix", "AP")
        lines = self.id_lines(self.cmd("orient", root=proj)[1])
        self.assertEqual(len(lines), 1)
        self.assertIn("F-AP-", lines[0])
        self.declare("--prefix", "XY")
        self.assertIn("F-XY-", self.id_lines(self.cmd("orient", root=proj)[1])[0])
        self.cmd("agent-home", "no")
        self.assertEqual(self.id_lines(self.cmd("orient", root=proj)[1]), [])
        self.assertEqual(tree_bytes(proj), files)

    def test_ac7_malformed_prefix_in_the_readme_is_a_check_error_not_shown(self):
        self.declare()
        readme = self.home / "ai_docs" / "README.md"
        sdlc_core.set_frontmatter_keys(readme, {"unit_prefix": "ap"})
        errors = [l for l in self.cmd("check")[1].splitlines()
                  if l.startswith("[ERROR]") and "unit_prefix" in l]
        self.assertEqual(len(errors), 1)
        self.assertNotIn("-ap-", self.cmd("orient", root=self.home / "projA")[1])

    def test_unit_move_remints_in_the_prefixed_form(self):
        self.declare("--prefix", "AP")
        rc, out = self.cmd("unit-move", "ANALYSIS_projA_payments.md", "projA")
        self.assertEqual(rc, 0, out)
        pd = self.home / "projA" / "ai_docs"
        self.assertIn("id: F-AP-001", (pd / "solutions" / "ANALYSIS_projA_payments.md")
                      .read_text(encoding="utf-8"))
        self.assertIn("workstream: F-AP-001 projA payments",
                      (pd / "audit" / "HANDOFF_projA_payments.md").read_text(encoding="utf-8"))


# ------------------------------------------------------------------- P2, P3, P7

class Preserved(unittest.TestCase):

    def test_p2_nearest_root_wins_and_refusal_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp).resolve()
            (t / "ai_docs").mkdir()
            (t / "a" / "ai_docs").mkdir(parents=True)
            (t / "a" / "b").mkdir()
            self.assertEqual(sdlc_core.discover_docs_root(t / "a" / "b"), (t / "a", "ai_docs"))
            self.assertEqual(sdlc_core.docs_root_at(t / "a" / "b"), None)
            self.assertEqual(sdlc_core.docs_root_at(t / "a"), "ai_docs")
            (t / "a" / "mkt_docs").mkdir()
            with self.assertRaises(sdlc_core.AmbiguousDocsRoot) as ctx:
                sdlc_core.discover_docs_root(t / "a" / "b")
            found = sdlc_core.docs_root_at(t / "a")
            self.assertIsInstance(found, sdlc_core.AmbiguousDocsRoot)
            self.assertEqual(str(found), str(ctx.exception))
            self.assertEqual(sdlc_core.find_project_root(t / "a" / "b"), t / "a")

    def test_p3_golden_orient_unchanged(self):
        if not GOLDEN_BASELINE.is_file():
            self.skipTest("this distribution carries no golden corpus")
        marker = "===== orient (rc=0) =====\n"
        baseline = GOLDEN_BASELINE.read_text(encoding="utf-8")
        if marker not in baseline:
            self.skipTest("this distribution's golden transcript carries no orient run")
        import test_golden_regression as g
        expected = baseline.split(marker, 1)[1].split("\n===== ", 1)[0]
        actual = g.run_corpus().split("===== orient (rc=0) =====\n", 1)[1].split("\n===== ", 1)[0]
        self.assertEqual(actual, expected)

    def test_ac8_an_agent_global_kb_changes_nothing(self):
        if not GOLDEN_BASELINE.is_file():
            self.skipTest("this distribution carries no golden corpus")
        import test_golden_regression as g
        with tempfile.TemporaryDirectory() as tmp:
            kb = Path(tmp).resolve() / "agentic-sdlc"
            ref = kb / "ai_docs" / "reference"
            ref.mkdir(parents=True)
            (kb / "ai_docs" / "README.md").write_text("# KB\n", encoding="utf-8")
            (ref / "GUIDE_global_only.md").write_text(
                "---\ndescription: d.\nstatus: CURRENT\nsource_kind: document\n---\n# G\n",
                encoding="utf-8")
            (kb / "ai_docs" / "topics").mkdir()
            (kb / "ai_docs" / "topics" / "t.md").write_text(
                "---\ntopic: t\ndescription: d\nparents: []\nstatus: CURRENT\n---\n",
                encoding="utf-8")
            with patch.dict(os.environ, {"AGENTIC_SDLC_KB_ROOT": str(kb)}):
                actual = g.run_corpus()
            baseline = GOLDEN_BASELINE.read_text(encoding="utf-8")
            labels = [l for l in ("orient (rc=0)", "check (rc=")
                      if "===== " + l in baseline]
            self.assertTrue(labels or "===== " in baseline, "golden corpus unreadable")
            for label in labels:
                pick = lambda t: t.split("===== " + label, 1)[1].split("\n===== ", 1)[0]
                self.assertEqual(pick(actual), pick(baseline), label)
            # the KB itself: no agent home question, no new finding
            for argv in (("orient",), ("check",)):
                out = run(tmp, *argv, "--root", str(kb))[1]
                self.assertNotIn("agent-home", out, argv)
                self.assertNotIn("agent home", out, argv)
            # export: the same lines as without guides, plus FS7's guide lines
            rc, with_g = run(tmp, "export", "--root", str(kb), "--out", str(Path(tmp) / "b1"))
            (ref / "GUIDE_global_only.md").unlink()
            rc2, without = run(tmp, "export", "--root", str(kb), "--out", str(Path(tmp) / "b2"))
            self.assertEqual((rc, rc2), (0, 0), with_g + without)
            strip = lambda t: [l.replace("b1", "B").replace("b2", "B") for l in t.splitlines()
                               if "guide" not in l.lower()]
            self.assertEqual(strip(with_g), strip(without))

    def test_p7_foreign_note_bytes(self):
        for nl in (b"\n", b"\r\n"):
            for bom in (b"", codecs.BOM_UTF8):
                with self.subTest((nl, bom)):
                    data = bom + nl.join([b"---", b"origin: here", b"---", b"body", b""])
                    out, n = knowledge._kb_foreign_note(data, "P", "corpus/notes/x.md")
                    self.assertEqual(n, 1)
                    self.assertEqual(out, bom + nl.join(
                        [b"---", "imported_from: P — corpus/notes/x.md".encode("utf-8"),
                         b"origin: imported", b"---", b"body", b""]))
        self.assertIsNone(knowledge._kb_foreign_note(b"no frontmatter\n", "P", "x"))
        self.assertIsNone(knowledge._kb_foreign_note(b"---\nunterminated\n", "P", "x"))


class SetFrontmatterKeys(unittest.TestCase):

    def write(self, data):
        p = Path(self._tmp.name) / "f.md"
        p.write_bytes(data)
        return p

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self._tmp.cleanup()

    def test_add_replace_remove_keep_every_other_byte(self):
        for nl in (b"\n", b"\r\n"):
            for bom in (b"", codecs.BOM_UTF8):
                with self.subTest((nl, bom)):
                    p = self.write(bom + nl.join([b"---", b"a: 1", b"b: 2", b"---", b"# T", b""]))
                    sdlc_core.set_frontmatter_keys(p, {"b": "3", "c": "x", "a": None})
                    self.assertEqual(p.read_bytes(), bom + nl.join(
                        [b"---", b"b: 3", b"c: x", b"---", b"# T", b""]))

    def test_creates_the_block_when_absent(self):
        p = self.write(b"# T\r\nbody\r\n")
        sdlc_core.set_frontmatter_keys(p, {"k": "v"})
        self.assertEqual(p.read_bytes(), b"---\r\nk: v\r\n---\r\n# T\r\nbody\r\n")

    def test_no_change_writes_nothing_and_unterminated_refuses(self):
        p = self.write(b"# T\n")
        sdlc_core.set_frontmatter_keys(p, {"k": None})
        self.assertEqual(p.read_bytes(), b"# T\n")
        p = self.write(b"---\nk: v\n# never closed\n")
        with self.assertRaises(ValueError):
            sdlc_core.set_frontmatter_keys(p, {"k": "w"})
        self.assertEqual(p.read_bytes(), b"---\nk: v\n# never closed\n")


if __name__ == "__main__":
    unittest.main()
