#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test battery for the `orient` subcommand (M4 Unit 1, SessionStart hook) in
sdlc_check.py.

Standard library only (unittest). Windows and POSIX compatible. Every fixture
is written to a fresh temp dir per test -- no shared mutable state, no real
filesystem side effects outside tempfile.TemporaryDirectory().

Covers the P-TM consolidation Unit-1 [MILESTONE] requirements:
  T1 zero-execution  -> test_zero_execution_side_effect
  T2 size bound      -> test_total_size_cap
  T3 confinement     -> test_path_confinement_applied
  T8 fail-open       -> test_missing_ai_docs_offer_then_silent_exit0 / test_unreadable_doc_skipped
  no-dup (M-VISION)  -> test_hybrid_pointer_no_dup

F-075 (what reaches the session): the whole output fits under the client's hook
cap with the triage line, the guide router and the workstream registry first --
OrientReachTests. Every run is hermetic: the user-settings and skills-directory
seams point at fixtures, so the developer's own machine never decides a verdict.
"""
import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sdlc_core as sc  # noqa: E402  the SHARED core: these assert spine behaviour,
# not whichever overlay is installed -- an overlay may replace part of the document model
import sdlc_core  # noqa: E402  the module that OWNS the behaviour under test


def orient_args(root=None, hybrid=False):
    return SimpleNamespace(root=str(root) if root else None, hybrid=hybrid)


def _hermetic(root, user_settings=None, skills_dirs=()):
    """The two machine-level reads orient makes, pointed at fixtures."""
    return {"AGENTIC_SDLC_USER_SETTINGS": str(
                user_settings if user_settings is not None
                else Path(root) / "no-user-settings.json"),
            "AGENTIC_SDLC_SKILLS_DIRS": os.pathsep.join(str(s) for s in skills_dirs)}


def _with_env(env, fn):
    saved = {k: os.environ.get(k) for k in env}
    os.environ.update(env)
    try:
        return fn()
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def run_orient(root=None, hybrid=False, user_settings=None, skills_dirs=()):
    """Run cmd_orient capturing stdout. Returns (rc, stdout)."""
    buf = StringIO()

    def go():
        with redirect_stdout(buf):
            return sc.cmd_orient(orient_args(root=root, hybrid=hybrid))
    rc = _with_env(_hermetic(root or ".", user_settings, skills_dirs), go)
    return rc, buf.getvalue()


def run_entry_orient(root, extra=(), user_settings=None, skills_dirs=()):
    """Run orient through the knowledge layer (what every lens's hook runs), so
    the overlay's append is inside what is measured."""
    import knowledge
    buf = StringIO()

    def go():
        with redirect_stdout(buf):
            return knowledge.main(["orient", "--root", str(root), *extra])
    rc = _with_env(_hermetic(root, user_settings, skills_dirs), go)
    return rc, buf.getvalue()


def router_file(rows):
    """A generated guide router (the `index` format) for (name, status, when) rows."""
    lines = [sc.guide_index_header(), "# Operative guides (generated router)", "",
             "| Guide | Status | When to consult | Source | Source version |",
             "|---|---|---|---|---|"]
    lines += ["| `%s` | %s | %s | some source | - |" % r for r in rows]
    return "\n".join(lines) + "\n"


def seed_registry(d, rows):
    """Write HANDOFF_*.md sources for (id, level, branch, status, next) rows and
    generate the registry with the real generator."""
    for wid, level, branch, status, nxt in rows:
        seed(d, "ai_docs/audit/HANDOFF_%s.md" % wid.split()[0].lower().replace("-", "_"),
             "---\nworkstream: %s\nlevel: %s\nbranch: %s\nstatus: %s\nsince: 2026-10-01\n"
             "next: %s\nupdated: 2026-10-02\n---\n" % (wid, level, branch, status, nxt))
    seed(d, "ai_docs/audit/handoff.md", sc.build_registry(Path(d)))


def seed(root, rel, text):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def setUpModule():
    """Pin the docs root for this battery's fixtures.

    The marketing overlay defaults to `mkt_docs`, so a shared battery that builds
    `ai_docs` fixtures must say which root it means instead of inheriting whichever
    distribution happens to be installed."""
    global _SAVED_DOCS_DIR, _CODEX_TEST_HOME, _CODEX_ENV
    _SAVED_DOCS_DIR = sdlc_core.docs_dir()
    sdlc_core.set_docs_dir("ai_docs")
    # F-091: machine-level Codex discovery must not make fixture expectations
    # depend on whether the person running the battery installed the skill.
    _CODEX_TEST_HOME = tempfile.TemporaryDirectory(prefix="sdlc-orient-client-")
    _CODEX_ENV = patch.dict(os.environ, {"CODEX_HOME": _CODEX_TEST_HOME.name})
    _CODEX_ENV.start()


def tearDownModule():
    _CODEX_ENV.stop()
    _CODEX_TEST_HOME.cleanup()
    sdlc_core.set_docs_dir(_SAVED_DOCS_DIR)


class OrientTests(unittest.TestCase):

    def test_missing_ai_docs_offer_then_silent_exit0(self):
        # Fresh folder, no ai_docs/ at all -> the F-104 offer, exit 0; after a
        # recorded "no" -> emit nothing, exit 0 (fail-open T8 both times). The
        # home directory and the git ceiling are pinned: hermetic.
        with tempfile.TemporaryDirectory() as d:
            base = Path(d).resolve()
            root = base / "fresh"
            root.mkdir()
            with patch.object(Path, "home", return_value=base / "home"), \
                    patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(base)}):
                rc, out = run_orient(root=root)
                self.assertEqual(rc, 0)
                self.assertIn("[what I can become]", out)
                with redirect_stdout(StringIO()):
                    self.assertEqual(sc.cmd_agent_home(root, "no"), 0)
                rc, out = run_orient(root=root)
                self.assertEqual(rc, 0)
                self.assertEqual(out.strip(), "")

    def test_all_sections_emitted(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            seed(d, "ai_docs/INDEX.md", "INDEX-BODY")
            seed(d, "ai_docs/reference/INDEX.md", "ROUTER-BODY")
            seed(d, "ai_docs/audit/handoff.md", "HANDOFF-BODY")
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            for label in ("## Reading guide (README)", "## Guide router",
                          "## Workstream registry", "## Read on demand"):
                self.assertIn(label, out)
            # hand-written router and registry are shown as written (FS6)
            for body in ("README-BODY", "ROUTER-BODY", "HANDOFF-BODY"):
                self.assertIn(body, out)
            self.assertNotIn("INDEX-BODY", out)   # the manifest is a pointer (FS2)
            self.assertIn("ai_docs/INDEX.md", out)
            self.assertIn("Rule Zero", out)

    def test_partial_present_skips_missing(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/audit/handoff.md", "ONLY-HANDOFF")
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertIn("ONLY-HANDOFF", out)
            self.assertNotIn("README-BODY", out)
            self.assertIn("## Workstream registry", out)
            self.assertNotIn("Reading guide (README)", out)

    def test_total_size_cap(self):
        # T2, now on the WHOLE output (F-075): four oversized docs -- including
        # one 20,000-character line, which no line boundary can cut -- leave the
        # spine inside its share, and say where the rest is.
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "4" * 20000)
            seed(d, "ai_docs/INDEX.md", "5\n" * 10000)
            seed(d, "ai_docs/reference/INDEX.md", "6\n" * 10000)
            seed(d, "ai_docs/audit/handoff.md", "7\n" * 10000)
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertLessEqual(len(out), sc.ORIENT_MAX_TOTAL_CHARS - sc.ORIENT_APPEND_RESERVE)
            self.assertIn("more lines -- read", out)
            self.assertIn("## Read on demand", out)

    def test_unreadable_doc_skipped(self):
        # A directory where a file path is expected -> read/stat path is not a
        # file -> skipped, no traceback, exit 0.
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "ai_docs").mkdir()
            (Path(d) / "ai_docs" / "README.md").mkdir()  # dir, not a file
            seed(d, "ai_docs/audit/handoff.md", "HANDOFF-OK")
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertIn("HANDOFF-OK", out)
            self.assertNotIn("Reading guide (README)", out)

    def test_zero_execution_side_effect(self):
        # A doc containing shell-like payloads must be emitted as inert TEXT,
        # never executed (P-TM T1). Assert the sentinel file is not created.
        with tempfile.TemporaryDirectory() as d:
            sentinel = Path(d) / "PWNED"
            payload = "$(touch '%s'); `touch '%s'`; rm -rf /" % (sentinel, sentinel)
            seed(d, "ai_docs/README.md", payload)
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertFalse(sentinel.exists(), "orient executed doc content -- T1 violated")
            self.assertIn("touch", out)  # payload surfaced as literal text

    def test_hybrid_pointer_no_dup(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            rc, out = run_orient(root=d, hybrid=True)
            self.assertEqual(rc, 0)
            self.assertIn("devpnt_mcp_get_bootstrap", out)
            self.assertIn("devPNT active", out)
            # Must not attempt to replicate plan/KL content itself.
            self.assertNotIn("Master Plan\n", out)

    def test_no_hybrid_pointer_when_flag_off(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            rc, out = run_orient(root=d, hybrid=False)
            self.assertEqual(rc, 0)
            self.assertNotIn("devpnt_mcp_get_bootstrap", out)

    def test_path_confinement_applied(self):
        # Every doc path must be routed through confine_under (T3). Monkeypatch
        # it to record the calls, then restore.
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            calls = []
            # Patched on the CORE, not on the entry point: cmd_orient resolves
            # confine_under in the module that defines it, so patching the thin
            # re-export would spy on nothing and the test would pass on broken code.
            real = sdlc_core.confine_under

            def spy(base, rel):
                calls.append(rel)
                return real(base, rel)

            sdlc_core.confine_under = spy
            try:
                rc, _ = run_orient(root=d)
            finally:
                sdlc_core.confine_under = real
            self.assertEqual(rc, 0)
            # F-098: with a README and no `## Team`, the team check looks for a
            # request record -- one more read, confined like the fixed doc set.
            self.assertEqual(calls, [rel for _, rel in sc.orient_docs()]
                             + [f"{sc.docs_dir()}/audit/requests"])


FAMILY = ("agentic-sdlc", "kb-agentic", "mkt-agentic-sdlc", "course-creator")


def sibling_name():
    own = sc.profile()["skill_name"]
    return next(n for n in FAMILY if n != own)


def skills_dir_with(d, *names):
    root = Path(d) / "skillsworld"
    root.mkdir(exist_ok=True)
    for n in names:
        seed(root, "%s/SKILL.md" % n, "---\nname: %s\ndescription: x\n---\n# %s\n" % (n, n))
    return root


def live_cmd(d, tag="a"):
    vp = Path(d) / ("hookbin_" + tag) / "sdlc_check.py"
    vp.parent.mkdir(parents=True, exist_ok=True)
    vp.write_text("# validator stub", encoding="utf-8")
    return 'python "%s" orient' % vp


class OrientReachTests(unittest.TestCase):
    """F-075: what a session receives under Claude Code's 10,000-character hook
    cap (2,000-character preview beyond it)."""

    def _full(self, d, readme="README-BODY\n"):
        seed(d, "ai_docs/README.md", readme)
        seed(d, "ai_docs/INDEX.md", "INDEX-BODY\n")
        seed(d, "ai_docs/reference/INDEX.md", router_file([
            ("GUIDE_alpha.md", "CURRENT", "when touching alpha"),
            ("GUIDE_beta.md", "DRAFT", "when releasing; pipes \\| escaped")]))
        seed_registry(d, [("F-001 Alpha", "L3", "feat/alpha", "IN_PROGRESS", "write tests"),
                          ("F-002 Beta", "L2", "main", "PLANNED", "mini-analysis")])

    def test_fs2_order_and_formats(self):
        with tempfile.TemporaryDirectory() as d:
            self._full(d)
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            marks = ["Triage every request (Rule Zero)",
                     "## Guide router (reference/INDEX.md)",
                     "- `GUIDE_alpha.md` (CURRENT) -- when touching alpha",
                     "## Workstream registry (audit/handoff.md)",
                     "- F-001 Alpha \u00b7 L3 \u00b7 feat/alpha \u00b7 IN_PROGRESS -- write tests",
                     "## Reading guide (README)", "README-BODY",
                     "## Read on demand"]
            pos = [out.find(m) for m in marks]
            self.assertNotIn(-1, pos, list(zip(marks, pos)))
            self.assertEqual(pos, sorted(pos), list(zip(marks, pos)))
            self.assertIn("- `GUIDE_beta.md` (DRAFT) -- when releasing; pipes | escaped", out)
            self.assertIn("declare the level with the guide-router verdict", out.lower())
            self.assertNotIn("INDEX-BODY", out)
            self.assertNotIn("some source", out)   # provenance stays in the file

    def test_router_and_registry_inside_the_preview(self):
        # The fallback that matters when a client truncates anyway: the first
        # guide and the registry heading sit in the first 2,000 characters even
        # behind a long README.
        with tempfile.TemporaryDirectory() as d:
            self._full(d, readme="must-read line\n" * 300)
            _, out = run_orient(root=d)
            self.assertGreaterEqual(out.find("`GUIDE_alpha.md`"), 0)
            self.assertLess(out.find("`GUIDE_alpha.md`"), 2000)
            self.assertGreaterEqual(out.find("## Workstream registry"), 0)
            self.assertLess(out.find("## Workstream registry"), 2000)

    def test_fs1_worst_case_through_the_knowledge_layer(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "must-read line\n" * 2000)
            seed(d, "ai_docs/INDEX.md", "manifest line\n" * 2000)
            seed(d, "ai_docs/reference/INDEX.md", router_file(
                [("GUIDE_g%02d.md" % i, "CURRENT", "when " + "w" * 150) for i in range(60)]))
            seed_registry(d, [("F-%03d Work" % i, "L3", "feat/w%d" % i, "PLANNED", "n" * 150)
                              for i in range(60)])
            seed(d, "ai_docs/topics/INDEX.md", ("| topic | " + "t" * 200 + " |\n") * 40)
            seed(d, ".claude/settings.json", json.dumps(grouped_hook(live_cmd(d, "p"))))
            us = seed(d, "userworld/settings.json", json.dumps(grouped_hook(live_cmd(d, "u"))))
            seed(d, ".codex/hooks.json", json.dumps({"SessionStart": [
                {"type": "command", "command": live_cmd(d, "c1")},
                {"type": "command", "command": live_cmd(d, "c2")}]}))
            rc, out = run_entry_orient(d, extra=("--hybrid",), user_settings=us,
                                       skills_dirs=[skills_dir_with(d, sibling_name())])
            self.assertEqual(rc, 0)
            self.assertLessEqual(sc.ORIENT_MAX_TOTAL_CHARS, 9500)
            self.assertLessEqual(len(out), sc.ORIENT_MAX_TOTAL_CHARS)
            for must in ("more lines -- read", "## read on demand", "devpnt active",
                         "routing.md", "keep one", "## topic router"):
                self.assertIn(must, out.lower())
            self.assertEqual(out.lower().count("keep one"), 2, "one note per client (AC2)")

    def test_router_stub_says_no_match(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/reference/INDEX.md", sc.guide_index_header()
                 + "\n# Operative guides (generated router)\n\nNo guides in this project yet.\n")
            _, out = run_orient(root=d)
            self.assertIn('no guides yet -- the router verdict is "no match"', out)

    def test_wired_twice_for_one_client_notes_it(self):
        with tempfile.TemporaryDirectory() as d:
            self._full(d)
            seed(d, ".claude/settings.json", json.dumps(grouped_hook(live_cmd(d, "p"))))
            us = seed(d, "userworld/settings.json", json.dumps(grouped_hook(live_cmd(d, "u"))))
            _, out = run_orient(root=d, user_settings=us)
            note = [l for l in out.splitlines() if l.startswith("[note]") and "keep one" in l.lower()]
            self.assertEqual(len(note), 1, out)
            self.assertIn("2", note[0])
            self.assertIn(".claude/settings.json", note[0])
            self.assertIn("user settings", note[0])

    def test_wired_once_or_identical_or_across_clients_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            self._full(d)
            cmd = live_cmd(d, "p")
            seed(d, ".claude/settings.json", json.dumps(grouped_hook(cmd)))
            _, once = run_orient(root=d)
            seed(d, ".claude/settings.local.json", json.dumps(direct_hook(cmd)))
            _, identical = run_orient(root=d)
            os.remove(Path(d) / ".claude" / "settings.local.json")
            seed(d, ".codex/hooks.json", json.dumps(
                {"SessionStart": [{"type": "command", "command": live_cmd(d, "c")}]}))
            _, clients = run_orient(root=d)
            missing = str(Path(d) / "gone" / "sdlc_check.py")
            seed(d, ".claude/settings.local.json",
                 json.dumps(grouped_hook('python "%s" orient' % missing)))
            _, dead = run_orient(root=d)
            for label, out in (("once", once), ("identical", identical),
                               ("clients", clients), ("dead", dead)):
                self.assertNotIn("keep one", out.lower(), label)

    def test_cannot_tell_entry_counts_as_a_copy(self):
        # FS3: an entry whose tokens name no validator cannot be judged dead,
        # so it is a copy the session may receive.
        with tempfile.TemporaryDirectory() as d:
            self._full(d)
            seed(d, ".claude/settings.json", json.dumps(grouped_hook(live_cmd(d, "p"))))
            seed(d, ".claude/settings.local.json",
                 json.dumps(grouped_hook("run --mode=sdlc_check.py:legacy orient")))
            _, out = run_orient(root=d)
            self.assertIn("keep one", out.lower())

    def test_lens_table_reads_routing_and_fails_open(self):
        # FS4: the family list comes from routing.md par.0 (as lib.js reads it);
        # an unreadable or absent routing.md yields no table, hence no line.
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(sc.lens_table(d), {})
            seed(d, "routing.md", "| Lens | Skill name | Faithful to |\n|---|---|---|\n"
                                  "| code | `agentic-sdlc` | code |\n| knowledge | `kb-agentic` | docs |\n")
            self.assertEqual(sc.lens_table(d), {"agentic-sdlc": "code", "kb-agentic": "knowledge"})
            real = sdlc_core.lens_table
            sdlc_core.lens_table = lambda skill_dir=None: {}
            try:
                self._full(d)
                _, out = run_orient(root=d, skills_dirs=[skills_dir_with(d, sibling_name())])
            finally:
                sdlc_core.lens_table = real
            self.assertNotIn("routing.md", out)

    def test_lens_line_when_a_sibling_is_installed(self):
        with tempfile.TemporaryDirectory() as d:
            self._full(d)
            sib = sibling_name()
            _, with_sib = run_orient(root=d, skills_dirs=[skills_dir_with(d, sib)])
            line = [l for l in with_sib.splitlines() if "routing.md" in l]
            self.assertEqual(len(line), 1, with_sib)
            self.assertIn(sib, line[0])
            self.assertIn("above L1", line[0])
            self.assertLess(with_sib.find("routing.md"), with_sib.find("## Guide router"))

    def test_no_lens_line_without_a_sibling(self):
        with tempfile.TemporaryDirectory() as d:
            self._full(d)
            own = sc.profile()["skill_name"]
            _, alone = run_orient(root=d, skills_dirs=[skills_dir_with(d, own)])
            _, none = run_orient(root=d)
            _, gone = run_orient(root=d, skills_dirs=[Path(d) / "no-such-dir"])
            for label, out in (("own only", alone), ("no dirs", none), ("missing", gone)):
                self.assertNotIn("routing.md", out, label)


def run_check(root, user_settings=None, config_dir=None):
    """Run cmd_check capturing stdout. Returns (rc, stdout).

    Hermetic by default: the user-level detection (F-042) is pointed through
    the AGENTIC_SDLC_USER_SETTINGS seam at a nonexistent fixture path, so a
    real global hook on the developer's machine can never decide a verdict.
    Pass user_settings to exercise the global states, or config_dir to pin the
    real CLAUDE_CONFIG_DIR derivation (the seam is then left unset)."""
    buf = StringIO()
    saved = {k: os.environ.pop(k, None)
             for k in ("AGENTIC_SDLC_USER_SETTINGS", "CLAUDE_CONFIG_DIR")}
    if config_dir is not None:
        os.environ["CLAUDE_CONFIG_DIR"] = str(config_dir)
    else:
        os.environ["AGENTIC_SDLC_USER_SETTINGS"] = str(
            user_settings if user_settings is not None
            else Path(root) / "no-user-settings.json")
    try:
        with redirect_stdout(buf):
            rc = sc.cmd_check(Path(root))
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    return rc, buf.getvalue()


def grouped_hook(cmd):
    # The documented shape: SessionStart groups carrying a hooks: [] array.
    return {"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": cmd}]}]}}


def direct_hook(cmd):
    # The in-the-wild shape: hook objects placed directly in the SessionStart array.
    return {"hooks": {"SessionStart": [{"type": "command", "command": cmd}]}}


# Output fragments of the two notes (F-041 mechanics, F-042 wording).
# Fragments, not full lines: the goldens freeze the exact wording; these tests
# pin the behavioral contract. The two fragments are disjoint by design.
UNWIRED_NOTE = "without automatic orientation"
DEAD_NOTE = "validator that no longer exists"


class HookDetectionTests(unittest.TestCase):
    """F-041 FS-A: `check` notes the unwired and the dead orientation-hook
    states. The notes never move the exit code and never leak into validate."""

    def _docs(self, d):
        seed(d, "ai_docs/README.md", "x")  # a docs root, so check has a tree to walk

    def _live_cmd(self, d, name="sdlc_check.py"):
        vp = Path(d) / "hookbin" / name
        vp.parent.mkdir(parents=True, exist_ok=True)
        vp.write_text("# validator stub", encoding="utf-8")
        return 'python "%s" orient' % vp

    def _wire(self, d, rel, payload):
        seed(d, rel, payload if isinstance(payload, str) else json.dumps(payload))

    def test_no_config_notes_unwired_and_rc_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            rc_bare, out_bare = run_check(d)
            self.assertIn(UNWIRED_NOTE, out_bare)
            self.assertNotIn(DEAD_NOTE, out_bare)
            self._wire(d, ".claude/settings.json", grouped_hook(self._live_cmd(d)))
            rc_wired, out_wired = run_check(d)
            self.assertNotIn(UNWIRED_NOTE, out_wired)
            self.assertEqual(rc_bare, rc_wired)  # the note is informational only

    def test_wired_direct_shape_in_local_settings_silent(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            self._wire(d, ".claude/settings.local.json", direct_hook(self._live_cmd(d)))
            _, out = run_check(d)
            self.assertNotIn(UNWIRED_NOTE, out)
            self.assertNotIn(DEAD_NOTE, out)

    def test_wired_codex_hooks_silent(self):
        # .codex/hooks.json documents SessionStart at top level (ENFORCEMENT par.4).
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            self._wire(d, ".codex/hooks.json",
                       {"SessionStart": [{"type": "command", "command": self._live_cmd(d)}]})
            _, out = run_check(d)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_wired_bom_settings_silent(self):
        # PowerShell/Notepad write BOM'd JSON: a wired project must not read as
        # unwired (utf-8-sig; declared divergence from Node's JSON.parse).
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            body = "\ufeff" + json.dumps(grouped_hook(self._live_cmd(d)))
            self._wire(d, ".claude/settings.json", body)
            _, out = run_check(d)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_dead_hook_notes_distinctly(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            rc_bare, _ = run_check(d)
            missing = str(Path(d) / "gone" / "sdlc_check.py")
            self._wire(d, ".claude/settings.json",
                       grouped_hook('python "%s" orient' % missing))
            rc, out = run_check(d)
            self.assertIn(DEAD_NOTE, out)
            self.assertNotIn(UNWIRED_NOTE, out)
            self.assertEqual(rc, rc_bare)  # the dead note never moves rc

    def test_dead_beside_live_is_silent(self):
        # Any-resolves aggregation: the client runs ALL SessionStart hooks, so a
        # live entry beside a dead one means sessions ARE oriented.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            missing = str(Path(d) / "gone" / "sdlc_check.py")
            self._wire(d, ".claude/settings.json",
                       grouped_hook('python "%s" orient' % missing))
            self._wire(d, ".claude/settings.local.json", direct_hook(self._live_cmd(d)))
            _, out = run_check(d)
            self.assertNotIn(DEAD_NOTE, out)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_cannot_tell_is_silent_never_dead(self):
        # Matching command whose tokens name no validator: the lib.js contract --
        # say nothing, never "broken".
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            self._wire(d, ".claude/settings.json",
                       grouped_hook("run --mode=sdlc_check.py:legacy orient"))
            _, out = run_check(d)
            self.assertNotIn(DEAD_NOTE, out)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_session_start_without_orient_notes_unwired(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            self._wire(d, ".claude/settings.json", grouped_hook("python other.py lint"))
            _, out = run_check(d)
            self.assertIn(UNWIRED_NOTE, out)

    def test_malformed_settings_notes_unwired_no_crash(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            self._wire(d, ".claude/settings.json", "{not json")
            rc, out = run_check(d)
            self.assertIn(UNWIRED_NOTE, out)

    def test_settings_path_is_directory_no_crash(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            (Path(d) / ".claude" / "settings.json").mkdir(parents=True)
            rc, out = run_check(d)
            self.assertIn(UNWIRED_NOTE, out)

    def test_oversized_settings_counts_as_unwired(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            pad = json.dumps(grouped_hook(self._live_cmd(d)))
            self._wire(d, ".claude/settings.json",
                       pad + " " * (2 * 1024 * 1024))  # past the read cap
            _, out = run_check(d)
            self.assertIn(UNWIRED_NOTE, out)

    def test_vendored_relative_command_silent(self):
        # ENFORCEMENT par.2/par.4: a vendored validator is named root-relative.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            seed(d, "tools/sdlc_check.py", "# vendored stub")
            self._wire(d, ".claude/settings.json",
                       grouped_hook('python "tools/sdlc_check.py" orient'))
            _, out = run_check(d)
            self.assertNotIn(UNWIRED_NOTE, out)
            self.assertNotIn(DEAD_NOTE, out)

    def test_mkt_entry_point_name_matches(self):
        # Family predicate: the marketing lens ships mkt_check.py.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            self._wire(d, ".claude/settings.json",
                       grouped_hook(self._live_cmd(d, name="mkt_check.py")))
            _, out = run_check(d)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_global_hook_silences_the_note(self):
        # F-042: the machine-global user settings are part of the detection --
        # without this, every project on a fixed machine reads unwired forever.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            us = Path(d) / "userworld" / "settings.json"
            us.parent.mkdir(parents=True)
            us.write_text(json.dumps(grouped_hook(self._live_cmd(d))),
                          encoding="utf-8")
            _, out = run_check(d, user_settings=us)
            self.assertNotIn(UNWIRED_NOTE, out)
            self.assertNotIn(DEAD_NOTE, out)

    def test_global_dead_alone_notes_dead(self):
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            us = Path(d) / "userworld" / "settings.json"
            us.parent.mkdir(parents=True)
            missing = str(Path(d) / "gone" / "sdlc_check.py")
            us.write_text(json.dumps(grouped_hook('python "%s" orient' % missing)),
                          encoding="utf-8")
            _, out = run_check(d, user_settings=us)
            self.assertIn(DEAD_NOTE, out)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_global_dead_beside_live_project_silent(self):
        # Any-resolves aggregation ACROSS levels: project + user hooks merge.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            us = Path(d) / "userworld" / "settings.json"
            us.parent.mkdir(parents=True)
            missing = str(Path(d) / "gone" / "sdlc_check.py")
            us.write_text(json.dumps(grouped_hook('python "%s" orient' % missing)),
                          encoding="utf-8")
            self._wire(d, ".claude/settings.json", grouped_hook(self._live_cmd(d)))
            _, out = run_check(d, user_settings=us)
            self.assertNotIn(DEAD_NOTE, out)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_user_level_relative_token_is_cannot_tell(self):
        # No cwd exists at user level: a relative token can never be judged
        # dead (the lib.js contract, re-instantiated across the level split).
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            us = Path(d) / "userworld" / "settings.json"
            us.parent.mkdir(parents=True)
            us.write_text(json.dumps(
                grouped_hook('python "tools/sdlc_check.py" orient')),
                encoding="utf-8")
            _, out = run_check(d, user_settings=us)
            self.assertNotIn(DEAD_NOTE, out)
            self.assertNotIn(UNWIRED_NOTE, out)

    def test_claude_config_dir_derivation(self):
        # With the seam unset, the production path rule must apply:
        # CLAUDE_CONFIG_DIR when set, else ~/.claude.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            cfg = Path(d) / "cfgworld"
            cfg.mkdir(parents=True)
            (cfg / "settings.json").write_text(
                json.dumps(grouped_hook(self._live_cmd(d))), encoding="utf-8")
            _, out = run_check(d, config_dir=cfg)
            self.assertNotIn(UNWIRED_NOTE, out)
            self.assertNotIn(DEAD_NOTE, out)

    def test_validate_never_prints_the_notes(self):
        # The CI path (validate, incl. --strict) must stay silent on wiring.
        with tempfile.TemporaryDirectory() as d:
            self._docs(d)
            buf = StringIO()
            with redirect_stdout(buf):
                sc.cmd_validate(Path(d), strict=True)
            out = buf.getvalue()
            self.assertNotIn(UNWIRED_NOTE, out)
            self.assertNotIn(DEAD_NOTE, out)


class CodexGlobalOrientation(unittest.TestCase):
    def test_codex_user_hook_is_attributed_to_codex(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); home=root/"codex"; home.mkdir()
            validator=root/"sdlc_check.py";validator.write_text("# stub",encoding="utf-8")
            (home/"hooks.json").write_text(json.dumps({"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":'python "'+str(validator)+'" orient'}]}]}}),encoding="utf-8")
            with patch.dict(os.environ,{"CODEX_HOME":str(home),"AGENTIC_SDLC_USER_SETTINGS":str(root/"absent")}):
                self.assertEqual(sc.orient_hook_state(root),"wired")
                self.assertIn("codex",sc.orient_wiring(root))

    def test_codex_policy_applies_across_sources_and_disabled_entries_are_omitted(self):
        from unittest.mock import patch
        for variant in ("policy", "group", "handler", "malformed"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);home=root/"codex";home.mkdir()
                validator=root/"sdlc_check.py";validator.write_text("# stub",encoding="utf-8")
                handler={"type":"command","command":'python "'+str(validator)+'" orient'}
                group={"hooks":[handler]}
                if variant=="group":group["enabled"]=False
                if variant=="handler":handler["enabled"]=False
                (home/"hooks.json").write_text(json.dumps({"hooks":{"SessionStart":[group]}}),encoding="utf-8")
                if variant in ("policy","malformed"):
                    (home/"config.toml").write_text('[features]\nhooks=false\n' if variant=="policy" else '[broken',encoding="utf-8")
                with patch.dict(os.environ,{"CODEX_HOME":str(home),"AGENTIC_SDLC_USER_SETTINGS":str(root/"absent")}):
                    self.assertNotIn("codex",sc.orient_wiring(root))
                    out=StringIO()
                    with redirect_stdout(out):sc.print_orient_hook_note(root)
                    self.assertIn("Codex",out.getvalue())
                    self.assertIn("unverified" if variant=="malformed" else "disabled",out.getvalue())



class ScopeAndResumeTests(unittest.TestCase):
    """F-096 -- FS3: the check verdict states what it covers. FS7: every
    orientation carries the resume rule, as a constant, reading no hook event."""

    def test_check_states_its_scope_after_the_verdict(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            _, out = run_check(d)
            lines = out.splitlines()
            verdict = [i for i, ln in enumerate(lines) if ln.startswith("check: ")]
            scope = [i for i, ln in enumerate(lines) if ln.startswith("[scope]")]
            self.assertEqual(len(scope), 1, out)
            self.assertGreater(scope[0], verdict[0])
            self.assertIn("does not read", lines[scope[0]])
            self.assertIn("re-read", lines[scope[0]])

    def test_the_scope_line_is_printed_on_either_verdict(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            _, clean = run_check(d)
            seed(d, "ai_docs/audit/HANDOFF_a.md",
                 "---\nworkstream: F-001 a\nlevel: L3\nbranch: main\nstatus: PROGRESS\n"
                 "since: 2026-10-01\nnext: go\nupdated: 2026-10-02\n---\n")
            rc, dirty = run_check(d)   # sources with no generated registry: an error
            self.assertNotEqual(rc, 0, dirty)
            for out in (clean, dirty):
                self.assertEqual(sum(ln.startswith("[scope]") for ln in out.splitlines()), 1)

    def test_the_scope_line_never_changes_the_exit_code(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            rc_with, _ = run_check(d)
            with patch.object(sc, "print_check_notes", lambda root: None):
                rc_without, _ = run_check(d)
            self.assertEqual(rc_with, rc_without)

    def test_orient_carries_the_resume_rule(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertIn(sc.ORIENT_RESUME_LINE, out)
            self.assertIn("work from a summary", sc.ORIENT_RESUME_LINE.lower())
            self.assertIn("request record", sc.ORIENT_RESUME_LINE)
            self.assertIn("vision", sc.ORIENT_RESUME_LINE.lower())
            self.assertLess(out.index(sc.ORIENT_TRIAGE_LINE), out.index(sc.ORIENT_RESUME_LINE))

    def test_orient_reads_nothing_from_stdin(self):
        """T1, by construction: no hook event is read, so nothing can block."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "README-BODY")
            with patch.object(sys, "stdin") as fake:
                rc, _ = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertEqual(fake.mock_calls, [])

    def test_orient_stays_within_its_bound_with_a_full_registry(self):
        """T5: the line sits in the fixed head the budget already subtracts."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "R" * 6000)
            seed(d, "ai_docs/INDEX.md", "I" * 6000)
            seed(d, "ai_docs/reference/INDEX.md",
                 router_file([("GUIDE_%02d.md" % i, "CURRENT", "when " + "w" * 150)
                              for i in range(40)]))
            seed_registry(d, [("F-%03d unit" % i, "L3", "main", "PROGRESS", "n" * 200)
                              for i in range(40)])
            _, out = run_orient(root=d)
            self.assertIn(sc.ORIENT_RESUME_LINE, out)
            self.assertLessEqual(len(out), sc.ORIENT_MAX_TOTAL_CHARS - sc.ORIENT_APPEND_RESERVE)


TEAM_SECTION = ("## Team\n<!-- source: audit/requests/REQUEST_x.md#R2 (2026-11-10) -->\n"
                "- Members: the owner; one agent.\n- Reserved to the owner: the approvals.\n"
                "- Without asking: every other choice.\n- Work and reports: the conversation.\n")
REQUEST_RECORD = "---\nunit: F-001\n---\n# Request record: x (F-001)\n"


class TeamLineTests(unittest.TestCase):
    """F-098 -- FS7: the orientation says the team is not defined when the
    reading guide has no `## Team` and the project has opened a top-level unit
    (a request record exists). Constant text; r4 growth ruled by the owner
    (REQUEST_team_definition.md R5)."""

    def test_no_section_and_a_request_record_prints_the_line(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "# reading guide\n\nMust-reads.\n")
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertIn(sc.ORIENT_TEAM_LINE, out)
            self.assertLess(out.index(sc.ORIENT_RESUME_LINE), out.index(sc.ORIENT_TEAM_LINE))
            self.assertLess(out.index(sc.ORIENT_TEAM_LINE), out.index("## Reading guide"))

    def test_a_section_silences_the_line_and_is_itself_printed(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "# reading guide\n\n" + TEAM_SECTION + "\nMust-reads.\n")
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            _, out = run_orient(root=d)
            self.assertNotIn(sc.ORIENT_TEAM_LINE, out)
            for line in TEAM_SECTION.splitlines():
                self.assertIn(line, out)

    def test_no_request_record_no_line(self):
        """A project that has only done trivial and small work pays nothing."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "# reading guide\n\nMust-reads.\n")
            _, bare = run_orient(root=d)
            os.makedirs(os.path.join(d, "ai_docs", "audit", "requests"))
            _, empty_dir = run_orient(root=d)
            seed(d, "ai_docs/audit/requests/notes.md", "not a request record")
            _, other_file = run_orient(root=d)
            for out in (bare, empty_dir, other_file):
                self.assertNotIn(sc.ORIENT_TEAM_LINE, out)

    def test_a_heading_that_only_starts_like_it_is_not_the_section(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "# reading guide\n\n## Teams and tools\n\n### ## Team\n")
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            _, out = run_orient(root=d)
            self.assertIn(sc.ORIENT_TEAM_LINE, out)

    def test_a_section_only_quoted_is_not_the_section(self):
        """A README that shows the template in a fenced block or an HTML comment
        has not defined a team."""
        for quoted in ("```markdown\n## Team\n- Members: ...\n```\n",
                       "~~~\n## Team\n~~~\n",
                       "<!--\n## Team\n-->\n",
                       # the team.md template quoted whole: a longer fence around a fence
                       "````markdown\n```markdown\n## Team\n```\n````\n",
                       "  ```\n## Team\n  ```\n",          # a fence indented in a list
                       "```\n## Team\n"):                  # a fence never closed
            self.assertFalse(sc.has_team_section("# reading guide\n\n" + quoted), quoted)
            with tempfile.TemporaryDirectory() as d:
                seed(d, "ai_docs/README.md", "# reading guide\n\n" + quoted)
                seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
                _, out = run_orient(root=d)
                self.assertIn(sc.ORIENT_TEAM_LINE, out, quoted)
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md",
                 "# reading guide\n\n```markdown\n## Team\n```\n\n" + TEAM_SECTION)
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            _, out = run_orient(root=d)
            self.assertNotIn(sc.ORIENT_TEAM_LINE, out)

    def test_a_real_section_is_never_hidden_by_what_surrounds_it(self):
        """The opposite error: prose that mentions `<!--`, a comment on the
        section's own source line, CRLF and trailing blanks hide nothing."""
        for readme in ("Write a comment as `<!--` and close it later.\n\n" + TEAM_SECTION
                       + "\nThe closing mark is `-->`.\n",
                       "```\ncode\n```\n\n" + TEAM_SECTION,
                       TEAM_SECTION.replace("\n", "\r\n"),
                       "## Team  \t\n- Members: the owner; one agent.\n",
                       "<!-- a note -->\n" + TEAM_SECTION):
            self.assertTrue(sc.has_team_section(readme), readme)
        for readme in ("## Teams\n", "## Team: x\n", "### Team\n", "    ## Team\n", "## team\n"):
            self.assertFalse(sc.has_team_section(readme), readme)

    def test_an_unreadable_readme_gives_no_line(self):
        """T7: a README that exists and cannot be read is skipped like any other
        doc -- nothing is claimed about a file that was not read."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/INDEX.md", "INDEX-BODY")
            os.makedirs(os.path.join(d, "ai_docs", "README.md"))   # a directory: unreadable
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertNotIn(sc.ORIENT_TEAM_LINE, out)

    def test_both_reads_of_the_team_check_are_confined(self):
        """T7: on another docs root the check also reads ai_docs/README.md --
        through confine_under, like every other read of the orientation."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "mkt_docs/README.md", "# marketing reading guide\n")
            seed(d, "ai_docs/README.md", "# reading guide\n")
            seed(d, "mkt_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            calls = []
            real = sdlc_core.confine_under

            def spy(base, rel):
                calls.append(rel)
                return real(base, rel)

            sdlc_core.confine_under = spy
            try:
                with patch.object(sc, "docs_dir", lambda: "mkt_docs"):
                    run_orient(root=d)
            finally:
                sdlc_core.confine_under = real
            self.assertIn("ai_docs/README.md", calls)
            self.assertIn("mkt_docs/audit/requests", calls)

    def test_no_readme_no_line(self):
        """Fail-open: with no reading guide to look in, nothing is claimed."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/INDEX.md", "INDEX-BODY")
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)
            self.assertNotIn(sc.ORIENT_TEAM_LINE, out)

    def test_on_another_docs_root_the_section_in_ai_docs_silences_the_line(self):
        """FS1: one section per project, in ai_docs/README.md when that root exists."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "mkt_docs/README.md", "# marketing reading guide\n")
            seed(d, "mkt_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            with patch.object(sc, "docs_dir", lambda: "mkt_docs"):
                _, without = run_orient(root=d)
                seed(d, "ai_docs/README.md", "# reading guide\n\n" + TEAM_SECTION)
                _, with_section = run_orient(root=d)
            self.assertIn(sc.ORIENT_TEAM_LINE, without)
            self.assertNotIn(sc.ORIENT_TEAM_LINE, with_section)

    def test_the_line_keeps_the_orientation_within_its_bound(self):
        """T7: the line sits in the fixed head the budget already subtracts."""
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "R" * 6000)
            seed(d, "ai_docs/INDEX.md", "I" * 6000)
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            seed(d, "ai_docs/reference/INDEX.md",
                 router_file([("GUIDE_%02d.md" % i, "CURRENT", "when " + "w" * 150)
                              for i in range(40)]))
            seed_registry(d, [("F-%03d unit" % i, "L3", "main", "PROGRESS", "n" * 200)
                              for i in range(40)])
            _, out = run_orient(root=d)
            self.assertIn(sc.ORIENT_TEAM_LINE, out)
            self.assertLessEqual(len(out), sc.ORIENT_MAX_TOTAL_CHARS - sc.ORIENT_APPEND_RESERVE)

    def test_the_team_check_reads_nothing_from_stdin_and_never_raises(self):
        with tempfile.TemporaryDirectory() as d:
            seed(d, "ai_docs/README.md", "# reading guide\n")
            seed(d, "ai_docs/audit/requests/REQUEST_x.md", REQUEST_RECORD)
            with patch.object(sys, "stdin") as fake:
                rc, _ = run_orient(root=d)
            self.assertEqual((rc, fake.mock_calls), (0, []))
            with patch.object(sc, "team_not_defined", side_effect=OSError("boom")):
                rc, out = run_orient(root=d)
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
