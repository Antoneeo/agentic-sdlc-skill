#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static skill-invariant battery (M4 Unit 4) -- the deterministic release gate.

Asserts the skill's OWN doctrine invariants: every M4 unit output is present and
wired, support-file pointers resolve, and the generated indexes are idempotent.
Stdlib only, zero-LLM, zero-network, zero-subprocess -- a failing eval is always
a real regression, never flakiness (P-TM T9). Runs as part of
`python -m unittest discover -s scripts -p "test_*.py"`.
"""
import contextlib
import hashlib
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sdlc_core as sc  # noqa: E402  spine behaviour comes from the core
import entry_point  # noqa: E402
entry_point.load()  # importing the overlay is what REGISTERS this distribution's profile
dist = sc            # ...which the core then answers for: one place, whatever the overlay is called

# file sits at skills/agentic-sdlc-skill/scripts/ -> parents[1] = skill dir,
# parents[3] = repo root where ai_docs/ lives (matches test_plan.py:229).
SKILL_DIR = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]


def read(rel):
    return sc.read_text(SKILL_DIR / rel)


def setUpModule():
    """Pin the docs root for this battery's fixtures.

    The marketing overlay defaults to `mkt_docs`, so a shared battery that builds
    `ai_docs` fixtures must say which root it means instead of inheriting whichever
    distribution happens to be installed."""
    global _SAVED_DOCS_DIR
    _SAVED_DOCS_DIR = sc.docs_dir()
    sc.set_docs_dir("ai_docs")


def tearDownModule():
    sc.set_docs_dir(_SAVED_DOCS_DIR)


def requires(capability):
    """Guard a PROFILE-specific assertion.

    Only OPTIONAL capabilities can be skipped: `test_profile_declares_every_spine_
    capability` refuses a profile that drops a spine one, so editing your own profile
    is never a way out of the doctrine -- only a way to declare an overlay this
    distribution genuinely does not have. A skip here is a declared decision, visible
    in one line of the entry point, not a silently absent test.
    """
    def decorate(fn):
        return unittest.skipUnless(
            dist.has_capability(capability),
            f"{dist.profile()['skill_name']} does not claim the '{capability}' overlay",
        )(fn)
    return decorate


class SharedProfileInvariants(unittest.TestCase):
    """Run identically in every distribution: the profile itself is the subject."""

    def test_profile_declares_every_spine_capability(self):
        missing = dist.REQUIRED_CAPABILITIES - dist.profile()["capabilities"]
        self.assertEqual(missing, set(),
                         "a distribution may not drop spine doctrine by editing its own "
                         f"profile; missing: {sorted(missing)}")

    def test_profile_claims_no_unknown_capability(self):
        known = dist.REQUIRED_CAPABILITIES | dist.OPTIONAL_CAPABILITIES
        unknown = dist.profile()["capabilities"] - known
        self.assertEqual(unknown, set(),
                         f"unknown capability claimed: {sorted(unknown)} -- add it to "
                         "OPTIONAL_CAPABILITIES in the core, so every distribution sees it")

    def test_every_declared_support_file_exists(self):
        for rel in dist.profile()["support_files"]:
            self.assertTrue((SKILL_DIR / rel).is_file(),
                            f"profile declares {rel}, which is not on disk")

    def test_every_support_file_on_disk_is_declared(self):
        """The other direction: an undeclared file is doctrine nothing points at."""
        declared = set(dist.profile()["support_files"]) | {"SKILL.md"}
        on_disk = {p.name for p in SKILL_DIR.glob("*.md")}
        self.assertEqual(on_disk - declared, set(),
                         "support files exist but are not in the profile: either wire them "
                         "or delete them")

    def test_the_skill_name_matches_the_manifest(self):
        head = read("SKILL.md").split("---")[1]
        self.assertIn(f"name: {dist.profile()['skill_name']}", head,
                      "the profile and SKILL.md disagree about which skill this is")


ATTRIBUTION_RE = re.compile(r"<!-- attribution:begin -->\n(.*?)\n<!-- attribution:end -->", re.S)


def attribution(text):
    """The statement between the attribution bounds, whitespace-normalized, or None."""
    m = ATTRIBUTION_RE.search(text.replace("\r\n", "\n"))
    return " ".join(m.group(1).split()) if m else None


class AuthorAttribution(unittest.TestCase):
    """F-103: the family credits its author from one source, ABOUT.md (shared).

    The agent states it only when asked (the SKILL.md line), the install step prints it
    (postinstall.js, tested in test_clients.js) and the package README carries it; every
    copy is checked against the source here, so a reword cannot leave one behind."""

    def test_the_source_carries_the_statement(self):
        statement = attribution(read("ABOUT.md"))
        self.assertIsNotNone(statement, "ABOUT.md has no attribution:begin/end region")
        for fact in ("created by Antonio Pinto", "free-time project", "open source",
                     "Apache-2.0", "downloaded over 50,000 times on npm (as of November 2026)"):
            self.assertIn(fact, statement, f"the attribution statement lost: {fact}")

    def test_skill_md_sends_the_agent_to_the_source_only_when_asked(self):
        line = [ln for ln in read("SKILL.md").splitlines() if ln.startswith("**Author.**")]
        self.assertEqual(len(line), 1, "SKILL.md must carry exactly one **Author.** line")
        for part in ("`ABOUT.md`", "who made", "user's language", "date", "never"):
            self.assertIn(part, line[0], f"the **Author.** line lost: {part}")

    def test_the_package_readme_and_files_carry_it(self):
        import json
        pkg = SKILL_DIR.parents[1] / "package.json"
        if not pkg.is_file():
            self.skipTest("no package.json beside this skill (installed copy)")
        self.assertEqual(attribution(sc.read_text(pkg.parent / "README.md")),
                         attribution(read("ABOUT.md")),
                         "the README attribution differs from ABOUT.md (copy it from there)")
        listed = set(json.loads(sc.read_text(pkg)).get("files", []))
        self.assertIn("skills/%s/ABOUT.md" % SKILL_DIR.name, listed,
                      "ABOUT.md is not in package.json `files`: the package would not ship it")


class ShippedLicense(unittest.TestCase):
    """F-055: the package says Apache-2.0 and carries the terms that say it.

    The skill folder is what travels -- postinstall copies it into every client and
    a fork copies it whole -- so the terms sit beside SKILL.md; the package root
    carries them too, where scanners and the repository page look. Skipped where no
    package.json sits beside the skill (an installed copy)."""

    def setUp(self):
        import json
        pkg = SKILL_DIR.parents[1] / "package.json"
        if not pkg.is_file():
            self.skipTest("no package.json beside this skill (installed copy)")
        self.root = pkg.parent
        self.manifest = json.loads(sc.read_text(pkg))

    def test_readme_states_the_users_responsibility(self):
        """The license's sections 7-8 in plain words, where people read: the README."""
        readme = sc.read_text(SKILL_DIR.parents[1] / "README.md")
        line = [ln for ln in readme.splitlines() if ln.startswith("**Your responsibility.**")]
        self.assertEqual(len(line), 1, "README must carry one **Your responsibility.** line")
        for part in ("does not guarantee the result", "You are responsible for", '"as is"',
                     "without warranty", "not liable", "to the extent the law allows",
                     "sections 7 and 8"):
            self.assertIn(part, line[0], f"the responsibility notice lost: {part}")

    def test_the_package_states_one_license(self):
        m = re.search(r"^license:\s*(\S+)\s*$", read("SKILL.md"), re.M)
        self.assertIsNotNone(m, "SKILL.md frontmatter must carry `license:` -- an installed "
                                "skill has no package.json to say which terms it ships under")
        self.assertEqual((self.manifest.get("license"), m.group(1)), ("Apache-2.0", "Apache-2.0"),
                         "package.json and SKILL.md must both say Apache-2.0")

    def test_the_license_text_is_the_canonical_apache_2(self):
        # SHA-256 of https://www.apache.org/licenses/LICENSE-2.0.txt, LF line endings.
        canonical = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
        for where in (self.root, SKILL_DIR):
            path = where / "LICENSE"
            self.assertTrue(path.is_file(), f"no LICENSE in {where}")
            text = path.read_bytes().replace(b"\r\n", b"\n")
            self.assertEqual(hashlib.sha256(text).hexdigest(), canonical,
                             f"{path} is not the canonical Apache-2.0 text")

    def test_the_package_root_and_the_skill_folder_carry_one_notice(self):
        notices = []
        for where in (self.root, SKILL_DIR):
            path = where / "NOTICE"
            self.assertTrue(path.is_file(), f"no NOTICE in {where}")
            notices.append(path.read_bytes().replace(b"\r\n", b"\n"))
        self.assertEqual(notices[0], notices[1],
                         "the package root and the skill folder carry different NOTICEs")

    def test_the_tarball_carries_the_terms(self):
        # `files` is an allowlist: npm packs a root LICENSE unasked, and nothing else.
        listed = set(self.manifest.get("files", []))
        folder = "skills/%s/" % SKILL_DIR.name
        for rel in ("NOTICE", folder + "LICENSE", folder + "NOTICE"):
            self.assertIn(rel, listed, f"'{rel}' is not in package.json `files`: "
                                       "the published package would ship without it")

    def test_the_readme_keeps_the_permission_for_use_in_your_own_project(self):
        # The grant that keeps the Vision's user guarantee whole is published in the README,
        # the package's npm page. Whitespace-normalized, so a rewrap cannot hide it.
        readme = " ".join(sc.read_text(self.root / "README.md").split())
        self.assertTrue("Using the skill in your own project carries no obligation" in readme,
                        "the README lost the permission for use inside a user's own project")


class SkillInvariants(unittest.TestCase):

    def test_orient_registered(self):
        self.assertTrue(hasattr(sc, "cmd_orient"))
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(sc.main(["orient", "--root", d]), 0)

    def test_enforcement_sections_present(self):
        t = read("ENFORCEMENT.md")
        self.assertIn("## 4. SessionStart hook", t)
        self.assertIn("## 5. Skill eval battery", t)

    def test_the_installer_actually_wires_the_orient_hook(self):
        """F-036. The assertion above checks PROSE. Until 2026-08-25 nothing
        checked that any installer PERFORMED the wiring ENFORCEMENT 4 mandates --
        and nothing did: `grep -rn "settings.json|SessionStart|hooks" scripts/*.js`
        came back empty in all three distributions. A governed project therefore
        ran with no orientation at all, which is the field defect that opened
        F-036. This is the companion assertion that closes the hole."""
        init_js = REPO / "scripts" / "init.js"
        lib_js = REPO / "scripts" / "lib.js"
        self.assertTrue(init_js.is_file(), "no installer at %s" % init_js)
        # The CALL, on a LIVE line. Asserting the bare name passes on a file
        # that only imports the writer; asserting the call text passes on one
        # where the call is commented out. Both were caught by review, so the
        # comment lines come off before the match.
        live = [ln for ln in sc.read_text(init_js).splitlines()
                if not ln.strip().startswith("//")]
        self.assertTrue(any("wireOrientHook({" in ln for ln in live),
                        "init.js does not CALL the SessionStart hook writer that "
                        "ENFORCEMENT 4 mandates: the manual-step regression")
        lib_live = [ln for ln in sc.read_text(lib_js).splitlines()
                    if not ln.strip().startswith("//")]
        self.assertTrue(any("function wireOrientHook" in ln for ln in lib_live))
        # The DECISION, not the word: `settings.local.json` also appears in the
        # helper's own comments, so the earlier assertion passed against an
        # implementation with the portability split removed.
        self.assertTrue(
            any("vendored ? 'settings.json' : 'settings.local.json'" in ln
                for ln in lib_live),
            "the portability split is gone: a machine-specific hook path would "
            "be committed for every teammate to inherit")

    def test_enforcement_hook_examples_name_this_lens(self):
        """F-036 round 2. Every worked hook example in ENFORCEMENT names a skill
        directory and a validator, and a reader COPIES it. Both kb and mkt shipped
        `.claude/skills/agentic-sdlc/scripts/...` -- a directory neither of them
        installs -- so anyone following the doctrine got a hook that runs, prints
        `can't open file`, and emits nothing: the wired-and-dead defect F-036
        exists to detect, sitting in the instructions themselves. Everything is
        DERIVED from what this distribution actually ships; a literal here is what
        let three copies assert one lens's identity."""
        entry = None
        for name in ("sdlc_check.py", "mkt_check.py"):
            if (SKILL_DIR / "scripts" / name).is_file():
                entry = name
                break
        self.assertIsNotNone(entry, "no validator entry point beside this battery")
        # The examples are JSON inside markdown, so each path separator is written
        # as TWO backslash characters. Split on it rather than escaping a regex.
        sep = chr(92) * 2
        text = read("ENFORCEMENT.md")
        chunks = text.split("skills" + sep)[1:]
        self.assertTrue(chunks, "ENFORCEMENT shows no worked hook example to check")
        for chunk in chunks:
            named_dir = chunk.split(sep)[0]
            # rstrip the backslash of the escaped quote that closes the JSON string
            named_script = (chunk.split(sep)[2].split('"')[0].rstrip(chr(92))
                            if chunk.count(sep) >= 2 else "")
            self.assertEqual(named_script, entry,
                             "ENFORCEMENT names %r; this distribution ships %r"
                             % (named_script, entry))
            self.assertTrue(SKILL_DIR.name.startswith(named_dir),
                            "ENFORCEMENT names skills/%s, but this lens lives in "
                            "%s -- a reader copying that snippet gets a hook that "
                            "cannot run" % (named_dir, SKILL_DIR.name))

    def test_the_ladder_names_the_gated_rung(self):
        """F-038. A rung that exists behind a standing permission policy had no
        truthful word: F-035's log row wrote 'unavailable' for a facility that
        was present, and rung 3's reason string hard-coded 'no subagent
        facility'. The ladder must carry the gated state, its definition, the
        rung-2 precedence, the unattended bound and the no-memory rule -- and
        THIS lens's templates.md must define the reason words (per-lens file:
        the drift guard cannot check it)."""
        ladder = read("review.md")
        start = ladder.index("Independence, best realization")
        end = ladder.index("Rounds are capped")
        # Whitespace-normalized: prose reflows, and an anchor that depends on
        # where a line happens to wrap is a test of the formatter, not the rule.
        section = " ".join(ladder[start:end].split())
        for anchor in ("permission-gated", 'rung 2 is not "usable"',
                       "Unattended", "asks again", "gated, declined",
                       "gated, unattended", "gated, pre-empted",
                       "forbidding its use absent a user request",
                       "approval prompt is NOT this",
                       "wherever a higher rung is usable",
                       "DECLINED is not usable"):
            self.assertIn(anchor, section,
                          "the ladder lost its gated-rung clause: %r" % anchor)
        # The retired reason string must not return: 'no subagent facility' as a
        # parenthesised reason claims absence where the truthful word may be
        # gated -- the exact F-035 defect this vocabulary exists to end.
        self.assertNotIn("(declared; no subagent facility", section,
                         "the retired reason string is back in the ladder")
        tpl = read("templates.md")
        for word in ("gated, declined", "gated, unattended", "gated, pre-empted"):
            self.assertIn(word, tpl,
                          "templates.md does not define reason word %r" % word)

    def test_skill_consult_trigger(self):
        t = read("SKILL.md")
        self.assertIn("consult the guide router", t)
        self.assertIn("Consult (before acting)", t)

    def test_every_support_file_is_in_the_package(self):
        """F-030: a support file the profile declares but `package.json` omits is
        doctrine the installed skill does not have. It ships a SKILL.md pointing
        at a file the user cannot open -- the same doctrine-vs-machinery class
        F-029 spent a release closing, and it nearly shipped again with
        `portability.md`. Skipped where no package.json sits beside the skill
        (an installed copy), because there the question does not arise."""
        import json
        pkg = SKILL_DIR.parents[1] / "package.json"
        if not pkg.is_file():
            self.skipTest("no package.json beside this skill (installed copy)")
        listed = set(json.loads(sc.read_text(pkg)).get("files", []))
        for name in dist.profile()["support_files"]:
            rel = "%s/%s" % (SKILL_DIR.name, name)
            self.assertIn(
                "skills/" + rel, listed,
                f"'{name}' is a declared support file and is NOT packaged: the "
                f"published skill would cite doctrine its user cannot open")

    def test_the_installed_skill_says_which_version_it_is(self):
        """F-033: an installed skill carries NO package.json and NO
        gemini-extension.json — only doctrine and scripts. Without a version in
        SKILL.md's frontmatter, neither the user nor the agent reading it can
        tell which build is installed, and diagnosing "is that fix in your copy?"
        needs `npm view` plus a shasum comparison. That happened, in the field.

        The string alone would rot, so this asserts the SYNC: every bump point
        must move together. The third bump point (gemini-extension.json) was
        already skipped for two whole releases with nothing to catch it, which is
        precisely why the fourth arrives with a test attached."""
        import json
        skill = read("SKILL.md")
        m = re.search(r"^version:\s*(\S+)\s*$", skill, re.M)
        self.assertIsNotNone(
            m, "SKILL.md frontmatter must carry `version:` — an installed skill "
               "has no other file that says which build it is")
        declared = m.group(1)
        pkg = SKILL_DIR.parents[1] / "package.json"
        if not pkg.is_file():
            self.skipTest("no package.json beside this skill (installed copy)")
        for rel in ("package.json", "gemini-extension.json"):
            p = SKILL_DIR.parents[1] / rel
            if not p.is_file():
                continue
            self.assertEqual(
                json.loads(sc.read_text(p))["version"], declared,
                f"SKILL.md says {declared} and {rel} disagrees: a version the "
                f"reader cannot trust is worse than no version at all")

    def test_scenarios_only_cite_support_files_this_lens_ships(self):
        """F-029 G: a scenario may not test a construct this distribution lacks.

        kb shipped two scenarios copied byte-for-byte from the code lens, both
        exercising `architect.md` — which kb does not have. The battery therefore
        reported coverage of a pass that is not here, while kb's OWN method
        (extraction, placement, reconciliation, the corpus letter, locators) had
        none at all. Local by design: a cross-distribution diff cannot run in an
        installed skill, but an absent support file can always be seen from here."""
        scen = SKILL_DIR / "evals" / "scenarios"
        if not scen.is_dir():
            self.skipTest("this distribution ships no scenarios")
        known = {p.name for p in SKILL_DIR.glob("*.md")}
        for p in sorted(scen.glob("*.md")):
            for ref in set(re.findall(r"`([A-Za-z_]+\.md)`", sc.read_text(p))):
                if ref in known or ref.startswith(("GUIDE_", "ANALYSIS_", "SPIKE_")):
                    continue
                self.fail(f"evals/scenarios/{p.name} cites `{ref}`, which this "
                          f"distribution does not ship: the scenario tests a "
                          f"construct that is not here, so a green battery "
                          f"reports coverage it does not have")

    def test_triage_levels_are_distinguishable(self):
        """F-029: no two levels may state the same criteria.

        kb shipped L1 and L2 both bounded at 'at most 1-2 files', so no change
        could be classified L2 and anything touching three files fell to L3 by
        'when in doubt, go higher'. A field user hit it with a five-file
        propagation of one already-settled fact, deviated, and declared the
        deviation -- the best available behaviour against an undecidable rule.

        Lens-agnostic on purpose, in the level NAMES as much as in the units:
        each domain states the boundaries in its own (`L1..L3` here, `E1..E3` in
        marketing), and the Vision requires exactly that of every sibling. So
        this asserts the graded levels are DISTINGUISHABLE, never what they say."""
        rows = {}
        for line in read("SKILL.md").splitlines():
            m = re.match(r"^\|\s*\*\*([A-Z]\d)\s*-[^|]*\*\*\s*\|([^|]*)\|", line)
            if m:
                rows[m.group(1)] = " ".join(m.group(2).split()).strip().lower()
        self.assertGreaterEqual(
            len(rows), 3,
            "Rule Zero must offer at least three graded levels to classify by; "
            f"found {sorted(rows)}")
        seen = {}
        for lvl in sorted(rows):
            crit = rows[lvl]
            if crit in seen:
                self.fail(f"{seen[crit]} and {lvl} state the SAME criteria "
                          f"({crit!r}): no request can be classified between "
                          f"them, so the level is decided by the tie-break "
                          f"rule instead of by the request")
            seen[crit] = lvl

    def test_rule_zero_declares_router_verdict(self):
        """F-016 move A: the consult lives on the ALWAYS-executed path. Rule Zero
        makes the router lookup a DECLARED output, so 'did not look' is
        distinguishable from 'looked, no match'. L1 stays exempt."""
        t = read("SKILL.md")
        self.assertIn("router verdict", t)
        self.assertIn("router: no match", t)
        head = t.split("## Write Triggers")[0]
        self.assertIn("router verdict", head,
                      "the router verdict must be declared in Rule Zero, "
                      "not only later in the workflow")

    def test_phase1_reads_guide_router(self):
        """F-016 move B: Phase 1 (the only always-run read step) reads the guide
        router, not just README + INDEX."""
        t = read("SKILL.md")
        self.assertIn("reference/INDEX.md` (the guide router", t,
                      "Phase 1 must read the guide router under the docs "
                      "root (ai_docs/ or this lens's own root)")
        self.assertIn("reference/INDEX.md", read("templates.md"),
                      "the README template must seed the router as a must-read")

    @requires("comprehension_guides")
    def test_code_guide_trigger_has_a_phase(self):
        """F-016 move D: the source_kind: code Write-Triggers row must name a real
        phase. Phase 'any' is nobody's phase -- the duty then never fires."""
        t = read("SKILL.md")
        row = [ln for ln in t.splitlines()
               if "`source_kind: code`" in ln and ln.lstrip().startswith("|")]
        self.assertTrue(row, "Write-Triggers row for source_kind: code missing")
        self.assertNotIn("| any |", row[0])
        self.assertIn("Comprehension checkpoint", t)

    def test_enforcement_hook_is_recommended_default(self):
        """F-016 move C: the orient hook is the only non-prompt backstop -- it is
        a recommended default, no longer merely optional."""
        t = read("ENFORCEMENT.md")
        self.assertIn("recommended default", t)
        self.assertNotIn("## 4. SessionStart hook (orientation, optional)", t)

    def test_parallel_handoff_wired(self):
        """F-019 + F-028: the handoff is a workstream REGISTRY, and since F-028 a
        GENERATED one — one authored source file per open workstream, so two
        writers touch two files. Durable narrative stays in the ANALYSIS Diary
        (DRY); the source file carries the row plus the resume logistics and is
        deleted at closure, which is what removes the row."""
        unit = dist.profile()["unit_noun"]
        skill = read("SKILL.md")
        self.assertIn(f"HANDOFF_[{unit}].md", skill)
        self.assertIn("workstream registry", skill)
        tpl = read("templates.md")
        self.assertIn(f"HANDOFF_[{unit}].md", tpl)
        self.assertIn("resume logistics", tpl,
                      "the Diary/logistics boundary must be stated in the template")
        # F-028. The registry is generated: saying so in one file and not the
        # other is how an agent ends up hand-editing a file the validator then
        # rejects -- the doctrine-vs-machinery defect class, in the document
        # that describes the machinery.
        for name, text in (("SKILL.md", skill), ("templates.md", tpl)):
            self.assertIn("GENERATED" if name == "templates.md" else "generated", text,
                          f"{name} must say the registry is generated")
            self.assertIn("index", text)
        self.assertIn("all at once", tpl.lower(),
                      "converting one row at a time is the state that loses the "
                      "others: the template owes the whole-project clause")
        self.assertIn("workstream:", tpl,
                      "the frontmatter key that makes a file a source must be shown")
        # A shipped format change without a migration clause strands existing projects
        # -- but only a distribution that HAS shipped one owes the clause.
        if dist.has_capability("legacy_narrative_handoff"):
            self.assertIn("pre-1.17", skill)
            self.assertIn("pre-1.17", tpl)

    def test_vision_discipline_wired(self):
        """F-018: a Vision is a gate, and the discipline that makes it verifiable
        by a cold reader is single-sourced in vision.md and reachable from the
        Vision Gate phase, the Write-Triggers row and the template."""
        v = read("vision.md")
        for anchor in ("## What a Vision IS", "deletion test",
                       "## 1. The nine properties", "## 4. Minimum operable sections",
                       "## 6. The blind check"):
            self.assertIn(anchor, v, f"vision.md missing {anchor}")
        self.assertIn("benefit", read("elicitation.md"),
                      "elicitation must ask for the benefit, not accept a mechanism")
        skill = read("SKILL.md")
        self.assertIn("blind check", skill,
                      "the Vision Gate must route promotion through the blind check")
        self.assertIn("vision.md", skill)
        self.assertIn("vision.md", read("templates.md"),
                      "the Vision template must point at the drafting discipline")

    def test_vision_born_from_owner_interview(self):
        """F-074: every Vision -- every lens, the M-VISION included -- is born from
        the owner interview, its north star approved before any text. The blind
        check cannot see a Vision the author wrote alone, so the gate sits before
        it; and elicitation's skip path, the shortcut of the field case (one
        sentence plus a spike), must not reach a Vision."""
        sec = read("vision.md").split("## The owner interview", 1)
        self.assertEqual(len(sec), 2, "vision.md missing ## The owner interview")
        for anchor in ("Gate 1", "Gate 2", "no skip path", "Non-Goal bounds scope"):
            self.assertIn(anchor, sec[1], f"owner interview missing {anchor!r}")
        for rel in ("elicitation.md", "SKILL.md", "templates.md"):
            self.assertIn("§The owner interview", read(rel),
                          f"{rel} must route Vision writing through the interview")
        # What bootstrap actually writes: the installers seed the Vision from the
        # FIRST fenced block of its template section (scripts/lib.js templateFor),
        # or from a literal in init.js. Either way it must be the stub -- a full
        # template seeded before the interview is a Vision with no owner behind it.
        tpl = read("templates.md")
        seeded = re.findall(r"^## \S*(?:project_vision|MKT_VISION)\.md[^\n]*\n(.*?)```markdown\n(.*?)```",
                            tpl, re.S | re.M)
        for _, block in seeded:
            self.assertIn("awaiting the owner interview", block,
                          "the first Vision block in templates.md is what bootstrap "
                          "seeds: it must be the stub")
        init = SKILL_DIR.parents[1] / "scripts" / "init.js"
        if init.is_file():
            js = sc.read_text(init)
            if "vision/project_vision.md'" in js and "templateFor(sections, 'project_vision.md')" not in js:
                self.assertIn("awaiting the owner interview", js,
                              "init.js seeds a literal project Vision: it must be the stub")
            else:
                self.assertTrue(seeded, "init.js seeds the Vision from templates.md, "
                                        "which has no Vision section to seed")

    @requires("question_discipline")
    def test_question_discipline_wired(self):
        """F-026: a real doubt is asked when it emerges, before its answer is
        written; a question is legal only if searched-first (search named) and it
        names the blocked decision. Wired in the file that owns it AND on the
        always-read path -- a rule only L3-phase-3 readers see never reaches the
        L1/L2 question."""
        e = read("elicitation.md")
        for anchor in ("## The question discipline", "### When a doubt emerges",
                       "### Ask before the write", "### The form of a question",
                       "Searched first", "names what is blocked",
                       "Generic confirmation", "Preference-fishing",
                       "fake the search", "the alternative it excludes",
                       "That list is closed", "why no assumption survives",
                       "legal by mandate", "Unattended path"):
            self.assertIn(anchor, e, f"elicitation.md missing {anchor}")
        # The 2026-09-25 revision removed the default that sent a doubt to the
        # deliverable; it must not come back.
        self.assertNotIn("Default non-blocking", e,
                         "the non-blocking default hands doubts to the deliverable")
        for anchor in ("never settled by a weighing",
                       "each with its pros and cons", "I take X over Z",
                       "at its strongest", "serve different needs",
                       "none good enough at both"):
            self.assertIn(anchor, e, f"elicitation.md missing {anchor}")
        # review.md is shared: the section it cites must exist in this lens.
        rv = read("review.md")
        self.assertIn("`elicitation.md` §The form of a question", rv)
        self.assertIn("An unasked doubt is a finding", rv)
        self.assertIn("return it in your final output", read("dispatch.md"),
                      "a spawned subagent must be told to return its doubts")
        skill = read("SKILL.md")
        head = skill.split("## Write Triggers")[0]
        self.assertIn("question discipline", head,
                      "the legality test must be reachable from Rule Zero, "
                      "not only from the phase-3 round")
        self.assertIn("elicitation.md", head,
                      "Rule Zero must CITE the owning file, not restate the rule: "
                      "a second copy diverges at the first edit (review.md "
                      "§Reviewing, restated facts)")
        # The bullet may not grow back into a second copy of the rule. The three
        # never-legal forms and the three blocking cases live in ONE file; a
        # summary that enumerates them is the divergence this guards.
        bullet = [ln for ln in head.splitlines()
                  if "question discipline" in ln or "legality test" in ln]
        self.assertTrue(bullet, "the Rule Zero bullet is missing")
        self.assertIn("when it emerges", " ".join(bullet),
                      "the always-read line must carry the ask-when-it-emerges duty")
        for enumerated in ("Preference-fishing", "Re-asking the record",
                           "circuit breaker", "round cap"):
            self.assertNotIn(enumerated, " ".join(bullet),
                             f"Rule Zero re-enumerates '{enumerated}' instead of "
                             "citing elicitation.md -- two copies, one of which "
                             "will go stale")

    @requires("architect_pass")
    def test_architect_pass_wired(self):
        """F-020: the architect pass runs at L3 between elicitation and the
        Impact -- capabilities ruled against the platform before files are
        listed. Wired end to end: discipline file, phase-3 invocation, the
        ANALYSIS section that records it, and the review clause that checks it."""
        a = read("architect.md")
        for anchor in ("## 1. State the feature as capabilities, not as files",
                       "## 2. Rule each capability against the platform",
                       "## 4. Decide the unit of change", "MISSING",
                       "Feature-shaped platform", "Silent degradation"):
            self.assertIn(anchor, a, f"architect.md missing {anchor}")
        skill = read("SKILL.md")
        self.assertIn("Architect before you list files", skill,
                      "phase 3 must invoke the pass before the Impact")
        phase3 = skill.split("### 3. Request Analysis")[1].split("### 4.")[0]
        self.assertIn("architect.md", phase3)
        self.assertLess(phase3.index("Architect before you list files"),
                        phase3.index("Blast-radius enumeration"),
                        "the architect pass precedes the blast radius: "
                        "capabilities are ruled before files are listed")
        minsec = skill.split("Minimum sections:")[1].splitlines()[0]
        self.assertIn("Capability Ledger", minsec,
                      "the ledger must be named on the L3 minimum-sections line "
                      "itself, not merely somewhere in the file")
        tpl = read("templates.md")
        self.assertIn("## Capability Ledger", tpl)
        self.assertLess(tpl.index("## Capability Ledger"),
                        tpl.index("## Impact"),
                        "the ledger section precedes Impact, which it feeds")
        self.assertIn("Capability Ledger", read("review.md"),
                      "the closure review must map the ledger, or the pass is "
                      "authored and never checked")

    @requires("interaction_contract")
    def test_interaction_contract_wired(self):
        """F-032 (v2): the Interface Contract binds use cases to actor-facing
        surfaces BEFORE the solution -- observable behavior AND the
        responsibility-level flow (naming components), conditional
        on the acts-on-or-perceives trigger. Wired end to end: template section
        in pipeline order, phase-3 invocation ahead of the architect pass, the
        review clause that makes a skipped contract a finding, and the
        elicitation hook that feeds its as-is."""
        tpl = read("templates.md")
        self.assertIn("## Interface Contract", tpl)
        self.assertLess(tpl.index("## Use Cases / User Needs"),
                        tpl.index("## Interface Contract"),
                        "the contract realizes the use cases, so it follows them")
        self.assertLess(tpl.index("## Interface Contract"),
                        tpl.index("## Capability Ledger"),
                        "the contract precedes the ledger and the Impact: "
                        "degrees of freedom shrink monotonically")
        self.assertIn("acts on or perceives", tpl,
                      "the trigger's OWNING definition (the verb pair) lives in "
                      "the templates.md section comment")
        skill = read("SKILL.md")
        minsec = skill.split("Minimum sections:")[1].splitlines()[0]
        self.assertIn("Interface Contract", minsec,
                      "the conditional section must be named on the L3 "
                      "minimum-sections line itself")
        phase3 = skill.split("### 3. Request Analysis")[1].split("### 4.")[0]
        self.assertIn("Interface Contract before the Impact", phase3)
        self.assertLess(phase3.index("Interface Contract before the Impact"),
                        phase3.index("Architect before you list files"),
                        "pipeline order: contract, then capabilities, then files")
        self.assertNotIn("acts on or perceives", phase3,
                         "SKILL.md cites the trigger's owning home instead of "
                         "restating the verb pair -- two copies drift")
        self.assertIn("Interface Contract", read("review.md"),
                      "a skipped contract must be a finding, or the section is "
                      "authored and never checked")
        self.assertIn("the surfaces they use today", read("elicitation.md"),
                      "the elicitation round feeds the contract's as-is")

    @requires("architect_pass")
    def test_component_map_wired(self):
        """F-020b: the pass is only repeatable across sessions if what gets built
        lands in a durable inventory. The Component Map is that inventory, and its
        write trigger is the component's BIRTH -- keyed on the stack, a new
        component never fires it and the map rots silently."""
        self.assertIn("## Component Map", read("templates.md"),
                      "the architecture template must carry the map")
        a = read("architect.md")
        self.assertIn("## Component Map", a,
                      "the pass must READ the map before searching the code")
        self.assertIn("Component Map", read("review.md"),
                      "a built component missing from the map must be a finding")
        skill = read("SKILL.md")
        rows = [ln for ln in skill.splitlines()
                if "Component Map" in ln and ln.lstrip().startswith("|")]
        self.assertTrue(rows, "Write-Triggers row for the Component Map missing")
        self.assertIn("BORN", rows[0],
                      "the trigger must key on the component's birth, not on a "
                      "stack change the birth would never fire")
        self.assertIn("DISCOVERED", rows[0],
                      "a component the pass merely FINDS must also land in the "
                      "map: marking the area ANALYZED while the map stays silent "
                      "lets the next feature rule it MISSING and build it twice")
        self.assertIn("DISCOVERED", read("review.md"),
                      "the discovered-component duty needs its mirror finding")
        # dogfood: this repo's own architecture doc carries a real map
        arch_p = REPO / "ai_docs" / "strategic" / "architecture.md"
        if arch_p.is_file():
            self.assertIn("## Component Map", sc.read_text(arch_p))

    @requires("architect_pass")
    def test_unmapped_never_grounds_missing(self):
        """F-020c: on a project the methodology just arrived in, the map is nearly
        all silence. Silence is UNREAD, not EMPTY -- reading it as empty designs a
        duplicate of the existing codebase. The incremental licence covers writing
        the inventory, never comprehension of what the change touches."""
        a = read("architect.md")
        self.assertIn("Empty-map MISSING", a,
                      "the anti-pattern must be named to be reviewable")
        self.assertIn("never ground a MISSING", a)
        self.assertIn("cache of evidence somebody already paid for", a,
                      "the map is a cache of evidence, not a substitute for it")
        self.assertIn("never the STANDARD of one", a,
                      "a cache hit may not lower the evidence bar for a verdict")
        self.assertIn("Understanding is never deferred", a,
                      "the licence defers the artifact, not the comprehension")
        skill = read("SKILL.md")
        self.assertIn("No full-codebase sweep is required before the first feature",
                      skill, "an unbounded up-front sweep is skipped silently, "
                             "which is worse than an incremental map")
        self.assertIn("audit/audit_plan.md` FIRST", skill,
                      "the scope ledger precedes the documents built on it")
        self.assertIn("ANALYZED", read("review.md"),
                      "an unfalsifiable MISSING on unmapped ground must be a finding")
        self.assertIn("unread, not empty", read("templates.md"),
                      "the map template must declare its own coverage limit")

    @requires("architect_pass")
    def test_backstops_are_advisory_not_a_gate(self):
        """F-020e: the accepted ceremony budget was a SIGNAL. --strict turns
        warnings into exit 1 and ENFORCEMENT recommends it in CI, so routing the
        architect-pass checks through `warnings` would ship a blocking gate the
        owner never accepted. They must be advisories, inert under --strict."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            sol = root / "ai_docs" / "solutions"
            sol.mkdir(parents=True)
            vis = root / "ai_docs" / "vision"
            vis.mkdir()
            for name in sc.VISION_FILES:
                (vis / name).write_text(f"# {name}\nStatus: APPROVED (by owner)\n",
                                        encoding="utf-8")
            (sol / "ANALYSIS_x.md").write_text(
                "---\nid: F-1\nfeature: X\nstatus: COMPLETED\nlevel: L3\n"
                "start_date: 2026-08-01\nend_date: 2026-08-02\n---\n"
                "# X\n## Objective\no\n## Feature Vision\nv\n## Impact\ni\n"
                "## Security and Threat Model\ns\n## Action Plan\n- [x] a\n"
                "## Test Strategy\nt\n## Diary\nd\n", encoding="utf-8")
            sc.cmd_index(root)  # generated indexes present: isolate the advisory
            self.assertEqual(sc.cmd_validate(root, strict=True), 0,
                             "a missing Capability Ledger must not fail --strict: "
                             "an advisory that reddens CI is a gate under another name")
        a = read("architect.md")
        self.assertIn("not even under `--strict`", a,
                      "the doctrine must state the escalation honestly")

    def test_map_refs_scoped_to_the_where_column(self):
        """R3 BLOCK (found by two independent reviewers): harvesting refs from
        the WHOLE architecture.md let the canonical template's own
        '## Directory Structure' backticks satisfy the mark-counter-check, so it
        was inert on every project that filled that section in."""
        arch = ("# A\n## Directory Structure\n- `billing/` — invoices\n\n"
                "## Component Map\n\n| Component | Capability | Contract | Where |\n"
                "|---|---|---|---|\n| Api | serve | h() | `src/api.py#h` |\n")
        self.assertEqual(sc.map_where_refs(arch), ["src/api.py"],
                         "only the Where column counts; a Directory Structure "
                         "backtick must not silence the check")
        self.assertIsNone(sc.map_where_refs("# A\n## Other\n- `x/y.py`\n"),
                          "no Component Map at all -> None, not an empty claim")
        self.assertEqual(sc.map_where_refs(
            "## Component Map\n\n| Component | Capability |\n|---|---|\n| A | b |\n"), [],
            "a map with no Where column maps nothing -> [], not None")
        # symbol stripped and separators normalized, so a file-area row can match
        arch2 = arch.replace("`src/api.py#h`", "`src\\api.py#h`")
        self.assertEqual(sc.map_where_refs(arch2), ["src/api.py"])

    def test_prose_is_never_reported_as_rot(self):
        """R3: `Next.js`/`Node.js`/`OrderStore.save` were reported as rotting
        paths. A false rot trains the reader to ignore the channel."""
        for token in ("Next.js", "Node.js", "Vue.js", "React.js",
                      "OrderStore.save", "app.core", "1.18.0"):
            self.assertEqual(sc._map_refs(f"`{token}`"), [],
                             f"'{token}' is prose, not a file ref")
        # the exclusion is scoped to the .js framework-name case ONLY: a blanket
        # CamelCase rule silences exactly what React/C#/Java projects map
        for real in ("run_behavioral.py", "init.js", "src/a.py#F", "README.md",
                     "App.tsx", "Program.cs", "Main.java", "Cargo.toml"):
            self.assertTrue(sc._map_refs(f"`{real}`"),
                            f"'{real}' is a real ref and must stay checked")

    def test_new_checks_never_redden_strict_ci(self):
        """R3 BLOCK: the 'level missing' guard shipped as a WARNING, which
        --strict escalates to exit 1 -- the exact defect the advisories bucket
        was invented for, reintroduced one round later. Bootstrap DRAFT visions
        had the same problem: the skill mandates DRAFT, so --strict was red on
        every freshly bootstrapped project."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "ai_docs" / "solutions").mkdir(parents=True)
            vis = root / "ai_docs" / "vision"
            vis.mkdir()
            for name in sc.VISION_FILES:      # bootstrap state: DRAFT by mandate
                (vis / name).write_text(f"# {name}\nStatus: DRAFT\n", encoding="utf-8")
            (root / "ai_docs" / "solutions" / "ANALYSIS_old.md").write_text(
                "---\nid: F-9\nfeature: Legacy\nstatus: COMPLETED\n"
                "start_date: 2024-01-01\nend_date: 2024-02-01\n---\n"
                "# L\n## Objective\no\n## Feature Vision\nv\n## Impact\ni\n"
                "## Security and Threat Model\ns\n## Action Plan\n- [x] a\n"
                "## Test Strategy\nt\n## Diary\nd\n", encoding="utf-8")
            sc.cmd_index(root)
            self.assertEqual(sc.cmd_validate(root, strict=True), 0,
                             "a pre-1.18 analysis with no `level:` and a bootstrap "
                             "DRAFT vision must not fail --strict")

    def test_router_stub_written_with_zero_guides(self):
        """R3 BLOCK: Rule Zero makes reading the router mandatory and forbids
        faking `no match`, but `index` refused to write it without guides -- so
        the required verdict was unsatisfiable on every new project."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "ai_docs" / "reference").mkdir(parents=True)
            sc.cmd_index(root)
            gidx = root / "ai_docs" / "reference" / "INDEX.md"
            self.assertTrue(gidx.is_file(), "the router must exist even with zero guides")
            self.assertIn("no match", sc.read_text(gidx),
                          "the stub must name the honest verdict")
            # ...but with guides PRESENT a missing router is still an ERROR: the
            # agent's mandatory lookup would find nothing and legally declare
            # 'absent', so the guide governing the work is never consulted
            (root / "ai_docs" / "reference" / "GUIDE_x.md").write_text(
                "---\ndescription: when to do x\nstatus: CURRENT\nsource_kind: document\n"
                "source: s\ndistilled_from: ai_docs/reference/.sources/x.md\n"
                "source_hash: abc\n---\n# Guide: X\n## How to do X\n[source: x.md#a]\ndo x\n",
                encoding="utf-8")
            gidx.unlink()
            self.assertEqual(sc.cmd_validate(root), 1,
                             "guides without a router must be an ERROR, not an advisory")
        self.assertIn("router: absent", read("guides.md"),
                      "a third legal verdict is needed for a genuinely missing router")

    @staticmethod
    def _review_section(start, end):
        r = read("review.md")
        return " ".join(r[r.index(start):r.index(end)].split())

    def test_review_mandate_block_is_fixed(self):
        """F-065: a reviewer given a paraphrase of review.md runs a subset of it
        and certifies the rest. Field case: a Hybrid E-ISP passed a review whose
        prompt never carried the mandate, and with it the Functional Spec
        clause. The fix is a block copied verbatim, so the mandate itself
        travels -- only the fields vary."""
        req = self._review_section("## Requesting", "## Receiving")
        self.assertIn("REVIEW MANDATE", req)
        for field in ("Review type:", "Mandate:", "Object under review:",
                      "Binding inputs:", "Source and revision:", "Scope:",
                      "Severity contract:", "Budget:", "Operating limits:"):
            self.assertIn(field, req, f"mandate block missing field {field}")
        for sentence in ("Read the mandate in full before starting",
                         "cannot narrow it",
                         "is void",
                         "never a reason to skip the check that needs it"):
            self.assertIn(sentence, req, f"mandate block lost: {sentence!r}")
        self.assertIn("skill version", req,
                      "an installed copy can lag the source: the block must "
                      "make the mandate's version visible")

    def test_requesting_names_every_input_reviewing_needs(self):
        """F-065: a §Reviewing clause whose input is not on the §Requesting list
        fires on nothing -- the requester was never told to hand it over."""
        req = self._review_section("## Requesting", "## Receiving")
        for needed in ("Functional Spec", "Interface Contract", "threat model",
                       "Component Map", "audit_plan.md", "harness",
                       "Vision", "use-case", "diff", "test evidence",
                       "request record"):
            self.assertIn(needed, req,
                          f"§Requesting does not ask for {needed!r}, which a "
                          "§Reviewing clause checks")
        rev = self._review_section("## Reviewing", "## Anti-patterns")
        fs = rev[rev.index("**Functional Spec"):]
        fs = fs[:fs.index("- **", 5)] if "- **" in fs[5:] else fs
        self.assertIn("E-ISP", fs,
                      "the Functional Spec clause must name its Hybrid home: a "
                      "reviewer holding only the mandate doubted it (replay)")

    def test_request_record_is_stated_in_every_lens(self):
        """F-067: the owner's own words were distilled at once and later
        decisions lived only in the chat, so reviewers could verify none of
        them (F-066). Every lens must start the verbatim record, give its
        template, and route citations to it; the shared review discipline must
        check owner statements against it."""
        for rel in ("SKILL.md", "elicitation.md", "templates.md"):
            self.assertIn("audit/requests/REQUEST_", read(rel),
                          f"{rel} does not name the request record")
        self.assertIn("REDACTED", read("templates.md"),
                      "the record template must state the redaction rule")
        rev = self._review_section("## Reviewing", "## Anti-patterns")
        doubt = rev[rev.index("**An unasked doubt is a finding"):]
        doubt = doubt[:doubt.index("- **", 5)]
        self.assertIn("request record", doubt,
                      "owner statements must be checked against the record")

    def test_agent_review_precedes_the_humans(self):
        """F-065 (owner rule): devPNT performs no review -- it is where the
        human reviews. An agent review with a PASS precedes every proposal;
        after the round cap only the user's explicit decision sends it on."""
        due = self._review_section("## When a review is due", "## Requesting")
        self.assertIn("devPNT performs no review",
                      " ".join(read("review.md").split()))
        for anchor in ("PASS", "REVIEW_LOG", "explicit decision",
                       "open findings attached", "IS this review"):
            self.assertIn(anchor, due, f"ordering rule missing {anchor!r}")

    def test_no_text_says_devpnt_reviews(self):
        """F-065: "run ONE of them, never both" and "devPNT owns the slot" told
        Hybrid agents a different mandate applied, so review.md never reached
        the reviewer. No shipped text may say devPNT reviews or owns a review."""
        banned = [r"never both(?! below the floor)", r"owns (the|this) slot",
                  r"devPNT's (§4\.5|gate)", r"devPNT code-review gate",
                  r"devPNT independent reviewers", r"independent review gates",
                  r"review wiring", r"devPNT row", r"independent reviewers\)"]
        files = sorted(SKILL_DIR.glob("*.md")) + [SKILL_DIR / "scripts" / "sdlc_core.py"]
        hits = []
        for f in files:
            text = " ".join(f.read_text(encoding="utf-8").split())
            for pat in banned:
                for m in re.finditer(pat, text, re.IGNORECASE):
                    hits.append(f"{f.name}: {text[max(0, m.start()-40):m.end()+20]}")
        self.assertEqual(hits, [], "text still says devPNT reviews:\n" + "\n".join(hits))

    def test_design_review_gate_wired(self):
        """F-021: in Standalone the ANALYSIS was reviewed only as an INPUT to the
        closure review -- i.e. after the code existed. The design gate fires at
        the END of Phase 3, before implementation, and is logged."""
        r = read("review.md")
        for anchor in ("## When a review is due", "Design review", "Closure review",
                       "declared self-pass", "capped at 3", "REVIEW_LOG.md"):
            self.assertIn(anchor, r, f"review.md missing {anchor}")
        skill = read("SKILL.md")
        self.assertIn("Design review gate", skill)
        before, after = dist.profile()["design_gate_between"]
        p3 = skill.index(before)
        p4 = skill.index(after)
        self.assertTrue(p3 < skill.index("Design review gate") < p4,
                        "the gate must sit after the design exists and before the work is "
                        "executed -- a design review after implementation is the closure review")
        self.assertTrue([ln for ln in skill.splitlines()
                         if "REVIEW_LOG.md" in ln and ln.lstrip().startswith("|")],
                        "Write-Triggers row for the review log missing")
        self.assertIn("REVIEW_LOG.md", read("templates.md"))
        # behavior: the backstop nags only where it should
        due = {"level": "L3", "status": "IN_PROGRESS", "start_date": "2026-07-28"}
        self.assertTrue(sc.design_review_due(due))
        self.assertTrue(sc.design_review_due({**due, "status": "COMPLETED"}))
        self.assertFalse(sc.design_review_due({**due, "status": "PLANNED"}),
                         "the review is due at the END of Phase 3: a design still "
                         "being drafted is not late")
        self.assertFalse(sc.design_review_due({**due, "level": "L2"}))
        self.assertFalse(sc.design_review_due({**due, "start_date": "2026-07-01"}),
                         "work predating the gate is grandfathered")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "ai_docs" / "audit" / "reviews").mkdir(parents=True)
            self.assertFalse(sc.review_logged(root, "ANALYSIS_x.md"),
                             "no log file -> not logged")
            (root / sc.review_log_rel()).write_text(
                "| date | doc_key | tier | reviewer | r | r | verdict | n |\n"
                "|---|---|---|---|---|---|---|---|\n"
                "| 2026-07-28 | ANALYSIS_x.md | design | subagent | 3 | 3 | PASS | 1 |\n"
                # a CLOSURE row that says 'design' in its reviewer cell: the
                # fixture that made the old whole-row match pass vacuously
                "| 2026-07-28 | ANALYSIS_y.md + diff | closure | subagent - "
                "conformance to the design | 1 | 1 | PASS | 1 |\n"
                "| 2026-07-28 | ANALYSIS_w.md | design (late) | self-pass "
                "(declared; absent) | 2 | 2 | FAIL | 1 |\n",
                encoding="utf-8")
            self.assertTrue(sc.review_logged(root, "ANALYSIS_x.md"))
            self.assertFalse(sc.review_logged(root, "ANALYSIS_y.md"),
                             "a closure row is not a design review, even when the "
                             "word 'design' appears elsewhere in it")
            self.assertTrue(sc.review_logged(root, "ANALYSIS_w.md"),
                            "'design (late)' is a design review, and a FAIL row counts")
            self.assertFalse(sc.review_logged(root, "ANALYSIS_z.md"))
            # a longer sibling must not satisfy a shorter name's gate
            self.assertFalse(sc.review_logged(root, "ANALYSIS_"),
                             "substring matching lets a sibling ANALYSIS pass")
            # the tier column is located by header, not assumed at index 2
            (root / sc.review_log_rel()).write_text(
                "| # | date | doc_key | tier | reviewer | r | v | n |\n"
                "|---|---|---|---|---|---|---|---|\n"
                "| 1 | 2026-07-28 | ANALYSIS_x.md | design | subagent | 1 | PASS | 1 |\n",
                encoding="utf-8")
            self.assertTrue(sc.review_logged(root, "ANALYSIS_x.md"),
                            "an extra leading column must not produce a permanent, "
                            "unclearable 'you skipped the review'")

    def test_human_approval_rule_in_every_lens(self):
        """F-053: the never-auto-accept rule is a human-approval guarantee, and
        it must be readable in EVERY lens's own package.

        It was missing from kb entirely -- behind a green battery, because the
        only assertion lived inside the seam test, which `skipTest()`s any lens
        without a `hybrid.md`: the one lens that did not have the rule was the
        one lens nothing checked. This test skips nothing. Lens-agnostic by
        construction: it reads whichever of the two files this lens keeps its
        Hybrid seam in, and carries no lens's headings."""
        text = read("SKILL.md")
        hybrid = SKILL_DIR / "hybrid.md"
        if hybrid.is_file():
            text += hybrid.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?i)auto-accept",
                         "a package whose Hybrid mode proposes governed "
                         "artifacts must say the human resolves them")
        self.assertRegex(
            text, r"(?i)explicit confirmation|wait for[^.]{0,24}confirm",
            "naming auto-accept without saying what to do instead is a label, "
            "not a guarantee: the duty is to present and wait")

    def test_authoring_pointer_in_the_contract(self):
        """F-053: the authoring floor must reach the AUTHOR before it drafts.

        `review.md` is loaded at the design-review gate -- one phase after the
        artifact exists -- so the rule needs a pointer in the always-read
        contract. F-049 put one in the code lens only; this pins it in each.

        Presence and ownership only: whether the pointer sits BEFORE that
        lens's first authoring instruction is a per-lens question, and a shared
        file carrying three lenses' anchors is the failure the conservation ADR
        rejected. That position check lives in the repo's own harness."""
        text = read("SKILL.md")
        self.assertIn("know which tier is authoring", text,
                      "without a pointer in SKILL.md the rule is unreachable "
                      "at the only moment it could change what gets written")
        after = text.split("know which tier is authoring", 1)[1][:600]
        self.assertIn("`review.md`", after,
                      "the pointer must CITE the rule's owner; a pointer that "
                      "restates it is a second source of truth")

    def test_hybrid_seam_moved_not_deleted(self):
        """F-051: the Hybrid seam left the mandatory read for a triggered support
        file. A pruning unit has one catastrophic failure mode -- a quiet deletion
        wearing the costume of a move -- so this pins CONSERVATION, not bytes.
        Skipped in a lens that has not done the move (SKILL.md is per-lens)."""
        skill = read("SKILL.md")
        hybrid_path = SKILL_DIR / "hybrid.md"
        if not hybrid_path.is_file():
            self.skipTest("this lens has not extracted its Hybrid seam yet")
        hybrid = hybrid_path.read_text(encoding="utf-8")
        # CONSERVATION, the direction that matters: the moved block must still
        # hash to the digest recorded when it left SKILL.md. Deriving anchors
        # FROM hybrid.md can only ever check for duplicates -- delete a section
        # and the derived list simply stops mentioning it, so the gate goes
        # green on the one failure it exists to catch (mutation-proved at
        # F-052). The digest is per-lens DATA in the lens's own file, so the
        # shared check carries no lens's headings and still proves the content
        # survived.
        stamp = re.search(r"<!--\s*moved-block-sha256:\s*([0-9a-f]{64})\s*-->",
                          hybrid)
        self.assertIsNotNone(
            stamp, "hybrid.md must record the digest of the block it received, "
                   "or nothing in any battery guards that content")
        i = hybrid.index("### Hybrid in symbiosis with devPNT")
        body = hybrid[i:].split("\n", 1)[1].strip()
        self.assertEqual(hashlib.sha256(body.encode("utf-8")).hexdigest(),
                         stamp.group(1),
                         "the moved block has drifted from what was moved: "
                         "content was edited or deleted after the relocation")
        # and no duplicate: whatever moved must be gone from the contract.
        # Anchors DERIVED, so no lens's headings live in this shared file.
        moved = [ln.strip() for ln in hybrid.splitlines()
                 if ln.startswith("### ")
                 and ln.strip() != "### Hybrid in symbiosis with devPNT"]
        self.assertTrue(moved, "hybrid.md carries no section: nothing moved")
        for heading in moved:
            self.assertNotIn(heading, skill,
                             f"{heading!r} is in BOTH files: the move did not "
                             "happen, and the reader now has two copies")
        # A heading can survive while its substance does not, so the rows go
        # too: every table row that moved must be absent from the contract.
        rows = [ln.strip() for ln in hybrid.splitlines()
                if ln.startswith("| ") and ln.count("|") >= 3]
        for row in rows:
            self.assertNotIn(row, skill,
                             "a moved table row is still in SKILL.md")
        # the pointer must carry its trigger and its consequence, or it is a
        # filename and a Hybrid session has no reason to follow it
        self.assertIn("hybrid.md", skill)
        block = skill[skill.index("### Hybrid in symbiosis with devPNT"):]
        block = block[:block.index("\n## ")]
        self.assertIn("devpnt_", block, "the pointer must name its trigger")
        # Anchored AFTER the filename and on the consequence itself: matching
        # "ownership" alone is satisfied by the pointer's own content inventory,
        # so deleting the whole consequence paragraph would leave it green.
        after = block.split("hybrid.md", 1)[-1]
        self.assertRegex(after, r"(?i)second source of truth",
                         "the reader must be able to price skipping it")
        self.assertRegex(after, r"(?i)auto-accept",
                         "the human-approval rule now lives ONLY in the moved "
                         "file; the pointer must say so")

    def test_benefit_reports_and_never_gates(self):
        """F-050: the process's central claim is measurable from REVIEW_LOG, and
        the measure must never become a gate. The parser's one real risk is
        silently dropping rows -- the log legally carries two widths, and the
        one-off analysis that motivated this unit lost 61 of 63 rows that way."""
        both_widths = (
            "| date | doc_key | tier | model | reviewer | findings_raised | "
            "findings_real | verdict | revise_rounds |\n"
            "|---|---|---|---|---|---|---|---|---|\n"
            "| 2026-09-10 | A.md | design | deep | subagent | 5 | 4 | FAIL -> PASS | 2 |\n"
            "| 2026-07-28 | B.md | closure | subagent | 3 | 3 | PASS | 1 |\n"
            "| 2026-08-01 | C.md | deep | subagent | 9 | 9 | PASS | 1 |\n"
            "| junk | not | a row |\n")
        rows, unparsed = sc.parse_review_log(both_widths)
        self.assertEqual(len(rows), 3,
                         "a log legitimately carries mixed widths: 9-cell "
                         "(post-F-048) beside 8-cell (original)")
        # The Hybrid row review.md mandates has 10 cells and NO `reviewer`.
        # Reading by width alone reports a whole devPNT log as unparsed.
        hyb, hyb_un = sc.parse_review_log(
            "| date | doc_key | tier | model | instrument | findings_raised "
            "| findings_real | verdict | revise_rounds | notes |\n"
            "|---|---|---|---|---|---|---|---|---|---|\n"
            "| 2026-09-01 | E-ISP x | design | deep | graph | 5 | 4 | FAIL | 2 |  |\n")
        self.assertEqual((len(hyb), len(hyb_un)), (1, 0), hyb_un)
        self.assertNotIn("reviewer", hyb[0])
        # templates.md promises reordered/extra columns are fine when the
        # header says `tier` -- so the header, not the width, is the map.
        reo, reo_un = sc.parse_review_log(
            "| tier | date | doc_key | findings_real | verdict |\n"
            "|---|---|---|---|---|\n"
            "| design | 2026-09-01 | X | 3 | PASS |\n")
        self.assertEqual((len(reo), len(reo_un)), (1, 0), reo_un)
        # an alignment separator is not data and must not become a phantom
        # entry in the counter that exists to signal data loss
        _, ali_un = sc.parse_review_log(
            "| date | doc_key | tier | verdict | findings_real |\n"
            "|:---|:---:|---:|---|---|\n"
            "| 2026-09-01 | X | design | PASS | 2 |\n")
        self.assertEqual(ali_un, [], ali_un)
        # a findings cell stating no number is UNKNOWN, never zero
        self.assertIsNone(sc.review_findings("all"))
        self.assertIsNone(sc.review_findings("R1 4 BLOCK + 8 WARN"),
                          "a prose cell must not yield a confident count")
        self.assertEqual(sc.review_findings("7 confirmed"), 7)
        # FAIL is a word: `PASS (no failures)` is not a failure
        self.assertFalse(sc._is_fail("PASS (no failures)"))
        self.assertTrue(sc._is_fail("FAIL -> PASS"))
        self.assertEqual(len(unparsed), 1,
                         "a row that parses as neither width is COUNTED, never "
                         "skipped -- a shrunken denominator inflates every ratio")
        self.assertEqual([r["tier"] for r in rows], ["design", "closure", "deep"])
        self.assertEqual(rows[0]["model"], "deep")
        self.assertNotIn("model", rows[1],
                         "a narrow row has no model cell; reading one would "
                         "sample `reviewer` instead")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            # no log at all -> still a clean report, still exit 0
            self.assertEqual(sc.cmd_benefit(root), 0,
                             "a measurement that can fail a build becomes a target")
            (root / "ai_docs" / "audit" / "reviews").mkdir(parents=True)
            (root / sc.review_log_rel()).write_text(both_widths, encoding="utf-8")
            self.assertEqual(sc.cmd_benefit(root), 0)
        self.assertIn("never a CI gate", read("ENFORCEMENT.md"),
                      "unstated, someone wires it into CI and the number "
                      "stops measuring")

    def test_capability_floor_and_delegation_boundary(self):
        """F-048: independence says the reviewer is not the author; it never said
        the reviewer CAN do the job. The floor binds gates, so review.md owns it
        (dispatch.md is surfaced everywhere as opt-in-L3-only); the delegation
        boundary is family-wide and says what may leave the authoring context."""
        r, d = read("review.md"), read("dispatch.md")
        # the floor lives where the gates live, and dispatch points at it
        self.assertIn("capability floor", r.lower(),
                      "review.md must own the floor: it owns the gates it binds")
        self.assertIn("capability floor", d.lower(),
                      "dispatch.md must CITE the floor, not restate it (DRY)")
        self.assertIn("threshold signal", r.lower(),
                      "a tier may be lowered only where a wrong cheap answer is "
                      "catchable -- that rule IS the floor's justification")
        # F-049: the floor must reach the AUTHOR, not only the gates. Parsed as a
        # table row, because a floor a reader cannot look a role up in is advice.
        # scoped to the FLOOR TABLE's rows, not every pipe line in the file:
        # a future table elsewhere containing "author" would false-fail.
        author_rows = [ln for ln in r.splitlines()
                       if ln.startswith("|")
                       and re.search(r"\*\*(deep|light|economy)\*\*", ln)
                       and re.search(r"author", ln, re.I)]
        self.assertEqual(len(author_rows), 1,
                         "authoring a governed artifact is the purest deep-floor "
                         "role: its output is judgement and nothing scores it")
        self.assertIn("highest floor among the roles it performs itself", r,
                      "a session performing several roles has no floor without it")
        flat = re.sub(r"\s+", " ", r)
        self.assertRegex(flat, r"(?i)cannot determine its own tier",
                         "the rule binds disclosure, never a capability an agent "
                         "cannot acquire -- it must fail open and say so")
        self.assertRegex(flat, r"(?i)should not ALSO run a below-floor",
                         "authoring below floor AND reviewing below floor on one "
                         "unit is the combination that must be named")
        self.assertRegex(flat, r"(?i)The exception is the case",
                         "forbidding it outright contradicts `independence wins` "
                         "and pushes toward the abstention that rule rejects")
        self.assertRegex(flat, r"`reviewer` cell",
                         "the log has no column for the authoring tier, so the "
                         "rule must name the cell the disclosure lands in")
        # the arbitration: the case where the only independent rung is below it
        self.assertIn("independence wins", r.lower(),
                      "a client whose only independent rung is below the floor "
                      "must not be left with two rules pointing opposite ways")
        # no provider names in shared doctrine -- they rot at the next release
        for name in ("Opus", "Sonnet", "Haiku", "GPT-4", "Gemini"):
            self.assertNotIn(name, r + d,
                             f"{name} is a provider name in shared doctrine")
        # the boundary, and the condition that makes a task delegable at all
        self.assertIn("delegated at all", d.lower())
        self.assertIn("never delegate", d.lower(),
                      "without a never-list the boundary is advice, not a rule")
        self.assertIn("not delegable", d.lower(),
                      "a brief that cannot be pointers pays the tokens twice")
        # structural, not a spelling pin: the never-list must actually enumerate,
        # and it must name the authoring case -- the expensive mistake it exists
        # to prevent. A boundary whose never-list is one vague line is advice.
        never = d.split("**Never delegate**", 1)
        self.assertEqual(len(never), 2, "the never-list must be its own item")
        block = never[1].split("- **")[0]
        self.assertGreaterEqual(len([c for c in block.split(",") if c.strip()]), 4,
                                "the never-list must enumerate what it forbids")
        self.assertTrue(re.search(r"authoring a governed artifact", block, re.I),
                        "delegated authoring is the mistake the boundary exists "
                        "to name; a never-list omitting it names nothing")

    def test_review_log_records_which_capability_ran(self):
        """F-048: `model` is what makes the floor falsifiable -- a row that says a
        gate ran but not whether it could do its job proves nothing. Owner
        accepted the ceremony cost 2026-09-10 (Vision 'no ceremony ratchet')."""
        r, t = read("review.md"), read("templates.md")
        self.assertIn("| tier | model |", r,
                      "the core schema must carry `model` after `tier`")
        self.assertIn("| tier | model |", t,
                      "this lens's templates.md must state the same schema")
        # Every value the spine declares must be documented in the template.
        # Two values carry a tail (`single (client exposes no choice)`,
        # `below floor: <reason>`), so match the whole backticked token and
        # compare on its key -- a regex ending at the word drops both and the
        # coverage check then silently under-covers.
        key = lambda v: v.split(":")[0].split("(")[0].strip()
        declared = sorted({key(v) for v in re.findall(
            r"`(deep|light|economy|single[^`]*|below floor[^`]*)`", r)})
        self.assertGreaterEqual(len(declared), 5, declared)
        for v in declared:
            self.assertIn(v, t, f"`{v}` declared in review.md, absent from "
                                "templates.md -- the writer cannot use it")
        # the floor must be a parseable table, not prose: >=2 role->tier rows
        floor_rows = [ln for ln in r.splitlines()
                      if ln.startswith("|")
                      and re.search(r"\*\*(deep|light|economy)\*\*", ln)]
        self.assertGreaterEqual(len(floor_rows), 2,
                                "a floor stated only in prose cannot be "
                                "checked against a role")
        # `model` must not be sold as a second schema: core + mode-specific
        self.assertIn("mode-specific", r.lower(),
                      "Standalone and Hybrid never had one identical column "
                      "list -- a Hybrid row carries no `reviewer` column")
        # behaviour: the widened schema still resolves, and a mixed log too
        with tempfile.TemporaryDirectory() as dtmp:
            root = Path(dtmp)
            (root / "ai_docs" / "audit" / "reviews").mkdir(parents=True)
            (root / sc.review_log_rel()).write_text(
                "| date | doc_key | tier | model | reviewer | r | r | verdict | n |\n"
                "|---|---|---|---|---|---|---|---|---|\n"
                "| 2026-09-10 | ANALYSIS_new.md | design | deep | subagent | 1 | 1 | PASS | 1 |\n"
                # a historical row, one cell narrower, under the widened header
                "| 2026-07-28 | ANALYSIS_old.md | design | subagent | 2 | 2 | PASS | 1 |\n",
                encoding="utf-8")
            self.assertTrue(sc.review_logged(root, "ANALYSIS_new.md"),
                            "the widened schema broke the gate's tier lookup")
            self.assertTrue(sc.review_logged(root, "ANALYSIS_old.md"),
                            "historical rows must keep their meaning: `model` "
                            "goes AFTER `tier`, so `tier` stays at index 2")

    def test_design_review_advisory_end_to_end(self):
        """F-021 closure review F2: the unit tests never exercised cmd_validate,
        so a reviewer's mutation run showed the advisory could be DELETED and the
        battery stayed green. This asserts the wiring itself: it fires, --hybrid
        suppresses it (devPNT owns that slot), and it never moves an exit code."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "ai_docs" / "solutions").mkdir(parents=True)
            vis = root / "ai_docs" / "vision"
            vis.mkdir()
            for name in sc.VISION_FILES:   # otherwise --strict fails on unrelated warnings
                (vis / name).write_text(f"# {name}\nStatus: APPROVED (by owner)\n",
                                        encoding="utf-8")
            (root / "ai_docs" / "solutions" / "ANALYSIS_f.md").write_text(
                "---\nid: F-1\nfeature: F\nstatus: IN_PROGRESS\nlevel: L3\n"
                "start_date: 2026-08-01\n---\n# F\n## Objective\no\n"
                "## Feature Vision\nv\n## Capability Ledger\n| a |\n## Impact\ni\n"
                "## Security and Threat Model\ns\n## Action Plan\n- [ ] a\n"
                "## Test Strategy\nt\n## Diary\nd\n", encoding="utf-8")
            sc.cmd_index(root)

            def out(**kw):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    rc = sc.cmd_validate(root, **kw)
                return rc, buf.getvalue()

            rc, text = out()
            self.assertIn("no design-review row", text,
                          "the advisory must fire on an L3 in implementation")
            self.assertEqual(rc, 0, "advisories never move the exit code")
            rc, text = out(hybrid=True)
            self.assertNotIn("no design-review row", text,
                             "--hybrid: Hybrid rows are keyed on devPNT doc_keys, so firing here "
                             "is a permanent unfixable false positive")
            rc, text = out(strict=True)
            self.assertNotIn("no design-review row", text.split("Validation:")[1],
                             "summary sanity")
            self.assertEqual(rc, 0, "--strict must not escalate this advisory")
            # cmd_check must FORWARD hybrid: reverting that forwarding was one of
            # the four mutations that shipped green
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                sc.cmd_check(root, hybrid=True)
            self.assertNotIn("no design-review row", buf.getvalue(),
                             "cmd_check must pass hybrid through to cmd_validate")

    def test_audit_plan_paths_confined(self):
        """R2 BLOCK-1: audit_plan.md is document content, so `stale`/`mark` must
        confine its paths BEFORE walking. An absolute row ('/' -- what init.js
        used to seed) made `root / rel` the drive and crashed relative_to()."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "ai_docs" / "audit").mkdir(parents=True)
            (root / "ai_docs" / "audit" / "audit_plan.md").write_text(
                "# Audit Plan\n\n| Path | Status | Reference | Notes |\n|---|---|---|---|\n"
                "| / | ANALYZED | 2020-01-01T00:00:00Z | |\n"
                "| ../escape | ANALYZED | 2020-01-01T00:00:00Z | |\n", encoding="utf-8")
            self.assertEqual(sc.cmd_stale(root), 0,
                             "hostile rows must be rejected, not walked (and never crash)")
            self.assertEqual(sc.cmd_mark(root, ["../outside"]), 1,
                             "mark must refuse to write an out-of-tree area into the plan")
        seeder = sc.read_text(REPO / "scripts" / "init.js")
        if seeder:
            self.assertNotIn("| / | PENDING", seeder,
                             "the seeded audit-plan row must be '.', not the drive root")

    def test_no_advisory_on_a_fresh_project(self):
        """R2 WARN-3: a brand-new project must come out silent. An advisory on
        day zero, about a placeholder the seeder just wrote, trains the reader to
        ignore the channel -- worse than the rot it reports."""
        tpl = read("templates.md")
        m = re.search(r"^## Component Map$(.*?)^## Architectural Patterns",
                      tpl, re.M | re.S)
        self.assertTrue(m, "architecture template lost its Component Map section")
        adv = []
        sc.check_component_map(REPO, "## Component Map\n" + m.group(1), adv)
        self.assertEqual(adv, [], f"the shipped template must validate silently: {adv}")

    def test_map_refs_no_false_rot(self):
        """R2 N2: a generic extension heuristic turns prose into rot warnings.
        A false 'the map is rotting' is the worst outcome -- it teaches readers
        to ignore the channel."""
        prose = ["app.core", "OrderStore.save", "1.18.0", "agentic-sdlc-init",
                 "https://example.com/x.py", "some prose"]
        for token in prose:
            self.assertEqual(sc._map_refs(f"`{token}`"), [],
                             f"'{token}' is prose, not a path ref")
        for real in ("src/a.py#Foo", "README.md", "scripts\\init.js"):
            self.assertTrue(sc._map_refs(f"`{real}`"), f"'{real}' is a real ref")

    @requires("architect_pass")
    def test_ledger_backstop_bypasses_closed(self):
        """R2 WARN-4: two zero-cost bypasses -- delete the optional `level:` line,
        or mention the heading inside an HTML comment."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            sol = root / "ai_docs" / "solutions"
            sol.mkdir(parents=True)
            body = ("# X\n## Objective\no\n## Feature Vision\nv\n## Impact\ni\n"
                    "## Security and Threat Model\ns\n## Action Plan\n- [x] a\n"
                    "## Test Strategy\nt\n## Diary\nd\n")
            front = ("---\nid: F-1\nfeature: X\nstatus: IN_PROGRESS\n{lvl}"
                     "start_date: 2026-08-01\n---\n")
            (sol / "ANALYSIS_a.md").write_text(front.format(lvl="") + body, encoding="utf-8")
            (sol / "ANALYSIS_b.md").write_text(
                front.format(lvl="level: L3\n") + body
                + "<!-- TODO: write the ## Capability Ledger later -->\n", encoding="utf-8")
            out = []
            sc.cmd_validate(root)
            txt = "\n".join(out)  # noqa: F841 - output asserted via the checks below
            metas = {p.name: meta for p, meta, _ in sc.list_analyses(root)}
            self.assertFalse(sc.ledger_due(metas["ANALYSIS_a.md"]),
                             "a missing level cannot be due -- but it MUST warn")
            self.assertTrue(sc.ledger_due(metas["ANALYSIS_b.md"]))
        # The behaviour lives in the shared core; the entry point is thin by design.
        self.assertIn("'level' missing", sc.read_text(SKILL_DIR / "scripts" / "sdlc_core.py"),
                      "dropping `level:` must not be a free way out of the level's checks")
        # Heading detection, asserted on the FUNCTION (advisories never move the
        # exit code, so a test that only checks rc is green on broken code -- the
        # previous version of this test was exactly that theater).
        body = "# X\n## Objective\no\n"
        self.assertTrue(sc.has_ledger_heading(body + "## Capability Ledger\n| a |\n"))
        self.assertFalse(sc.has_ledger_heading(body + "<!-- ## Capability Ledger -->\n"),
                         "a commented-out heading is not a ledger")
        self.assertFalse(sc.has_ledger_heading(body + "<!-- draft\n## Capability Ledger\n"),
                         "an UNTERMINATED comment must not hide the heading either")
        # ...but an unterminated marker must not nuke a REAL ledger that follows
        self.assertTrue(sc.has_ledger_heading(
            body + "we write `<!--` inline here\n\n## Capability Ledger\n| a |\n"),
            "an inline '<!--' mention must not swallow the rest of the document")
        self.assertTrue(sc.has_ledger_heading(
            body + "```\n<!-- unclosed example\n```\n\n## Capability Ledger\n| a |\n"),
            "an unclosed comment inside a fenced block is an EXAMPLE, not a comment")
        self.assertFalse(sc.has_ledger_heading(body + "### Capability Ledger\n"),
                         "the section is '##', anchored")

    @requires("architect_pass")
    def test_ledger_due_gating(self):
        """F-020d: the ledger warning fires ONLY for active L3 analyses born
        after the pass shipped. Closed history and pre-pass in-flight work
        never nag (the lazy-convert doctrine, same as the pre-1.17 handoff)."""
        due = {"level": "L3", "status": "IN_PROGRESS", "start_date": "2026-07-28"}
        self.assertTrue(sc.ledger_due(due))
        self.assertTrue(sc.ledger_due({**due, "status": "PLANNED"}))
        self.assertTrue(sc.ledger_due({**due, "status": "COMPLETED"}),
                        "status must NOT gate: closure flips the ANALYSIS to "
                        "COMPLETED before `check` runs, so a status filter "
                        "silences the backstop at the only mandated moment")
        self.assertFalse(sc.ledger_due({**due, "start_date": "2026-07-19"}),
                         "pre-pass work is grandfathered -- by date, the only guard")
        self.assertFalse(sc.ledger_due({**due, "level": "L2"}),
                         "the pass is L3-only")
        self.assertFalse(sc.ledger_due({**due, "level": ""}))
        # malformed / quoted / unpadded dates must not silently decide the gate
        self.assertFalse(sc.ledger_due({**due, "start_date": ""}))
        self.assertFalse(sc.ledger_due({**due, "start_date": "28/07/2026"}),
                         "a non-ISO date must not fire on a lexicographic compare")
        self.assertTrue(sc.ledger_due({**due, "start_date": "'2026-08-01'"}),
                        "a YAML-quoted date must not grandfather forever")
        self.assertFalse(sc.ledger_due({**due, "start_date": "2026-7-01"}),
                         "an unpadded pre-epoch date must not read as post-epoch")

    @requires("architect_pass")
    def test_component_map_rot_detected(self):
        """F-020d: a map row whose 'Where' ref no longer resolves, or whose
        #symbol was renamed away, is flagged -- the source_hash equivalent the
        map lacked. Healthy rows stay silent; non-path backticks are ignored."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "src").mkdir()
            (root / "src" / "core.py").write_text(
                "class Notifier:\n    pass\n", encoding="utf-8")
            def warns(where):
                """Rot findings only -- the 'inert map' notice is asserted apart."""
                text = ("## Component Map\n\n"
                        "| Component | Capability it owns | Contract | Where |\n"
                        "|---|---|---|---|\n"
                        f"| Notifier | notify | fire-and-forget | {where} |\n")
                w = []
                sc.check_component_map(root, text, w)
                return [m for m in w if "no checkable path" not in m]
            self.assertEqual(warns("`src/core.py#Notifier`"), [],
                             "a healthy row must stay silent")
            self.assertTrue(warns("`src/gone.py#Notifier`"),
                            "a dead path must warn")
            self.assertTrue(warns("`src/core.py#OldName`"),
                            "a renamed-away symbol must warn")
            self.assertEqual(warns("`bare-name` and `Notifier`"), [],
                             "non-path backticks are prose, not refs")
            self.assertTrue(warns("`../outside/core.py#X`"),
                            "an escaping ref is rejected, fail-closed")
            self.assertEqual(warns("`src/*.py#Notifier`"), [],
                             "glob refs resolve too")
            self.assertEqual(warns("`src\\core.py#Notifier`"), [],
                             "a Windows-separator ref must be normalized, "
                             "not silently skipped as uncheckable")
            self.assertTrue(warns("`src/core.py#Notif`"),
                            "substring symbol matching is a false PASS: the "
                            "match must be on a word boundary")
            self.assertEqual(warns("`https://example.com/core.py`"), [],
                             "a URL is not a repo path")
            self.assertTrue(warns("`core.md#X`"),
                            "an unqualified file-shaped ref must warn, not be "
                            "skipped -- that skip left 9 of this repo's own "
                            "18 refs unchecked")
            # a literal bracket in a path (Next.js dynamic route) is not a glob
            (root / "app").mkdir()
            (root / "app" / "[id].tsx").write_text("export const Page = 1\n",
                                                   encoding="utf-8")
            self.assertEqual(warns("`app/[id].tsx#Page`"), [],
                             "a literal-bracket path that exists must not be "
                             "reported as rot via glob interpretation")
            # inert-check detection: rows present, no checkable ref anywhere
            inert = ("## Component Map\n\n| Component | Capability | Contract | Where |\n"
                     "|---|---|---|---|\n| Notifier | notify | fire | see the code |\n")
            w = []
            sc.check_component_map(root, inert, w)
            self.assertTrue(w, "a map whose rows carry no checkable path is an "
                               "inert check reported as a clean one")
            # the 'Where' column is located by header, not assumed last
            five = ("## Component Map\n\n"
                    "| Component | Capability | Contract | Where | Owner |\n"
                    "|---|---|---|---|---|\n"
                    "| Notifier | notify | fire | `src/gone.py` | team |\n")
            w = []
            sc.check_component_map(root, five, w)
            self.assertTrue(w, "a map with extra columns must still be checked")

    @requires("architect_pass")
    def test_architect_scenarios_present(self):
        """F-020d: the pass's execution is exercised by the behavioral layer --
        one scenario for running the pass at all, one for the brownfield trap
        (map silence must not ground a MISSING)."""
        sys.path.insert(0, str(SKILL_DIR / "evals"))
        import run_behavioral as rb  # noqa: E402
        sdir = SKILL_DIR / "evals" / "scenarios"
        for name, must in (("architect_rules_before_impact.md", "Capability Ledger"),
                           ("unmapped_never_grounds_missing.md", "Component Map")):
            p = sdir / name
            self.assertTrue(p.is_file(), f"scenario missing: {name}")
            s = rb.load_scenario(str(p))   # parses, or the driver exits non-zero
            self.assertTrue(s["expected"], f"{name}: empty 'expected'")
            crit = [ln for ln in s["pass_criteria"].splitlines() if ln.strip().startswith("-")]
            self.assertGreaterEqual(len(crit), 3,
                                    f"{name}: pass criteria gutted to {len(crit)} bullet(s)")
            self.assertIn(must, s["pass_criteria"],
                          f"{name} must assert on {must}, or it tests nothing about the pass")

    def test_skill_proactive_trigger(self):
        t = read("SKILL.md")
        self.assertIn("PROPOSE distilling a guide", t)
        self.assertIn("Propose proactively", t)

    def test_guides_consume_and_proactive(self):
        t = read("guides.md")
        self.assertIn("## 0. Consuming a guide", t)
        self.assertIn("### Proactive trigger", t)

    @requires("subagent_dispatch")
    def test_dispatch_guide_note(self):
        self.assertIn("Guide consumption under dispatch", read("dispatch.md"))

    @requires("comprehension_guides")
    def test_comprehension_guide_wiring(self):
        """Code-comprehension guides (source_kind: code) are wired end to end:
        the autonomous trigger in guides.md, the SKILL.md moment + Write-Triggers
        row, and the template field."""
        guides = read("guides.md")
        self.assertIn("Comprehension trigger", guides)
        self.assertIn("source_kind", guides)
        skill = read("SKILL.md")
        self.assertIn("source_kind: code", skill)
        self.assertIn("Comprehend (code, autonomous)", skill)
        self.assertIn("source_kind", read("templates.md"))

    def test_skill_worktree_hygiene(self):
        t = read("SKILL.md")
        self.assertIn("Isolate the work", t)
        self.assertIn("Branch/worktree hygiene", t)

    def test_support_files_wired(self):
        """Anti-orphan (mechanized 'orphaned discipline never fires', M2):
        every expected support file exists AND is referenced in SKILL.md, and
        any *.md added beside SKILL.md is also referenced (no silent orphan)."""
        skill_md = read("SKILL.md")
        # The entry point's FILENAME differs per distribution (mkt_check.py): derive it,
        # or this shared test asserts one distribution's identity in all three.
        entry = Path(entry_point.load().__file__).name
        expected = list(dist.profile()["support_files"]) + [
            f"scripts/{entry}", "scripts/sdlc_core.py"]
        for rel in expected:
            self.assertTrue((SKILL_DIR / rel).is_file(),
                            f"expected support file missing: {rel}")
            self.assertIn(Path(rel).name, skill_md,
                          f"support file not referenced in SKILL.md (dangling): {rel}")
        for p in SKILL_DIR.glob("*.md"):
            if p.name == "SKILL.md":
                continue
            self.assertIn(p.name, skill_md,
                          f"orphan support file (exists, not referenced): {p.name}")

    @unittest.skipUnless((REPO / "ai_docs" / "INDEX.md").is_file(),
                         "this distribution's repo is not governed by the core document model")
    def test_indexes_idempotent(self):
        """Generated indexes are current: build_* output == on-disk, computed
        WITHOUT writing (never calls cmd_index). A stale index fails here; the
        fix is `sdlc_check.py index` before release -- the intended gate."""
        hist = REPO / "ai_docs" / "strategic" / "features_history.md"
        if hist.is_file():
            self.assertEqual(sc.norm_text(sc.build_index(REPO)),
                             sc.norm_text(sc.read_text(hist)),
                             "features_history.md stale: run sdlc_check.py index")
        if sc.list_canonical_docs(REPO):
            manifest = REPO / "ai_docs" / "INDEX.md"
            self.assertEqual(sc.norm_text(sc.build_manifest(REPO)),
                             sc.norm_text(sc.read_text(manifest)),
                             "INDEX.md stale: run sdlc_check.py index")
        if sc.list_guides(REPO):
            gidx = REPO / "ai_docs" / "reference" / "INDEX.md"
            self.assertEqual(sc.norm_text(sc.build_guide_index(REPO)),
                             sc.norm_text(sc.read_text(gidx)),
                             "reference/INDEX.md stale: run sdlc_check.py index")

    # --- TS9 (static half): the domain router is internally consistent --------
    # The router is doctrine: no code executes it, so nothing but this test stands
    # between a self-contradicting table and an agent following it.

    def _router_rows(self):
        rows = []
        for line in read("routing.md").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 5 and not set("".join(cells)) <= set("-: "):
                rows.append(cells)
        return [r for r in rows if r[0] not in ("Request",)]

    def test_router_is_reached_only_from_the_level_test_and_only_with_a_sibling(self):
        skill = read("SKILL.md")
        self.assertIn("routing.md", skill, "the router must be reachable from the contract")
        self.assertRegex(skill, r"L1 never reaches it",
                         "an L1 that pays for routing is the ceremony budget broken")
        routing = read("routing.md")
        self.assertIn("fail open", routing.lower(),
                      "detection that cannot answer must not block the work")

    def test_worked_hybrid_examples_present(self):
        """F-075 FS7: the three recurring mixed cases each carry a worked row."""
        reqs = " ".join(r[0].lower() for r in self._router_rows())
        for case in ("another team", "spec changed", "diverge"):
            self.assertIn(case, reqs, "routing.md par.2 lacks the worked row for: " + case)

    def test_every_code_branch_row_evaluates_every_step(self):
        for row in self._router_rows():
            request, s1, s2, s3, lens = row
            if s1 != "code":
                continue  # decided at step 1: later steps are correctly never reached
            self.assertTrue(s2 and s2 != "—", f"row '{request}' skips step 2")
            self.assertTrue(s3 and s3 != "—", f"row '{request}' skips step 3")
            self.assertIn(lens.strip("*").lower(), ("code", "knowledge"),
                          f"row '{request}' leaves the code branch to a lens it cannot reach")

    def test_at_least_one_row_turns_on_step_three(self):
        self.assertTrue(
            any("build-consumed" in r[3].lower() for r in self._router_rows()),
            "a step no worked example exercises is a step nobody will run",
        )

    def test_the_reverse_pair_routes_differently(self):
        """The pair that made step 2 necessary: same fidelity, different deliverable."""
        rows = {r[0]: r[4].strip("*").lower() for r in self._router_rows()}
        guide = next((v for k, v in rows.items() if "comprehension guide" in k), None)
        customer = next((v for k, v in rows.items() if "customers' admins" in k), None)
        self.assertEqual(guide, "code")
        self.assertEqual(customer, "knowledge")

    def test_every_domain_has_a_risk_slot(self):
        """The slot is translated per domain, never dropped -- asserted on the data."""
        for name, rules in sc.DOMAINS.items():
            self.assertTrue(rules["risk_section"], f"{name} has no risk section")
            self.assertTrue(rules["risk_label"].startswith("## "), f"{name}'s label is not a heading")

    def test_behavioral_driver_no_llm(self):
        """Mechanized T4: the behavioral driver must never call a model,
        the network, or a subprocess."""
        src = (SKILL_DIR / "evals" / "run_behavioral.py").read_text(encoding="utf-8")
        forbidden = ["subprocess", "os.system", "eval(", "exec(", "urllib",
                     "http", "requests", "openai", "anthropic", "socket"]
        for tok in forbidden:
            self.assertNotIn(tok, src, f"driver must not reference {tok} (T4)")


class ChronologyDoctrine(unittest.TestCase):
    """F-073, in every lens: the written form the readers parse is the one this
    lens's templates teach, and SKILL.md carries the parallel-work clauses."""

    FORM = "**YYYY-MM-DD — label.**"

    def test_templates_teach_the_form_the_reader_parses(self):
        tpl = read("templates.md")
        self.assertIn(self.FORM, tpl)
        sample = self.FORM.replace("YYYY-MM-DD", "2026-10-18") + " body"
        self.assertEqual(sc.entry_openers(sample)[0][:2], ("2026-10-18", "label"),
                         "the taught form must be one the shared reader reads")

    def test_next_is_one_step_in_templates_and_skill(self):
        for rel in ("templates.md", "SKILL.md"):
            self.assertIn("next concrete step", read(rel), rel)

    def test_skill_states_the_worktree_and_id_clauses(self):
        skill = read("SKILL.md")
        self.assertIn("own git worktree", skill)
        self.assertIn("after fetching", skill)


class NotYetHonoredTrigger(unittest.TestCase):
    """F-080: the code lens owes the not-yet-honored marker on a deferring
    L3, and its removal on L2/L3 only (owner R4, R6); F-081 widens it to
    Hybrid, where the target is the shadow (REQUEST_..._hybrid R2-R4)."""

    def test_the_write_triggers_row_scopes_the_duty(self):
        if SKILL_DIR.name != "agentic-sdlc-skill":
            self.skipTest("the marker duty is the code lens's (SKILL.md is per-lens)")
        row = [ln for ln in read("SKILL.md").splitlines()
               if ln.startswith("| `topics/` claim marked `not-yet-honored-by")]
        self.assertEqual(len(row), 1, "Write Triggers lost the marker row")
        self.assertNotIn("(Standalone)", row[0])
        for anchor in ("(Hybrid: `SHADOW_<doc_key>`)", "cite its id in the ANALYSIS",
                       "in Hybrid in the E-ISP/E-TDD and its exported shadow",
                       "removes the marker in the same commit", "L1 is exempt",
                       "Nothing lists marked claims"):
            self.assertIn(anchor, row[0])


def _section(text, start, stop):
    """The text from the heading line `start` up to the next line opening `stop`."""
    lines = text.splitlines()
    i = next(n for n, ln in enumerate(lines) if ln.startswith(start))
    body = []
    for ln in lines[i + 1:]:
        if ln.startswith(stop):
            break
        body.append(ln)
    return "\n".join(body)


class WorkingModelDoctrine(unittest.TestCase):
    """F-085: the doctrine that makes constraints extractable (FS1, FS2), gives the
    preservation ones back to the guide at closure (FS8), releases them only on the
    owner's words (FS9), records post-merge defects (FS10) and tells clients without
    hooks to run the recall by hand (FS11)."""

    def code_lens(self):
        if SKILL_DIR.name != "agentic-sdlc-skill":
            self.skipTest("the working-model doctrine is the code lens's (per-lens file)")

    def test_codex_promise_is_bounded_by_trust_and_native_patch(self):
        self.code_lens()
        skill = read("SKILL.md")
        rule = skill[skill.index("## Rule Zero:"):skill.index("## Write Triggers")]
        self.assertIn("after the user trusts the installed hooks", rule)
        self.assertIn("native `apply_patch`", rule)
        self.assertIn("cloud orchestration", rule)
        enforcement = read("ENFORCEMENT.md")
        self.assertIn("never grants trust", enforcement)
        self.assertIn("preuninstall.js", enforcement)

    def test_template_carries_ids_and_the_preservation_table(self):
        self.code_lens()
        t = read("templates.md")
        tpl = t[t.index("## ai_docs/solutions/ANALYSIS_[feature_name].md"):]
        tpl = tpl[:tpl.index("\n## ai_docs/", 10)]
        for anchor in ("`UC<n>`", "`FS<n>`", "`T<n>`",
                       "### Preservation constraints",
                       "| id | bound to | callers | must stay true | evidence |",
                       "No existing symbol changed.", "constraints --unit"):
            self.assertIn(anchor, tpl, anchor)

    def test_review_log_template_knows_post_merge(self):
        self.code_lens()
        t = read("templates.md")
        sec = t[t.index("## ai_docs/audit/reviews/REVIEW_LOG.md"):]
        # the next template heading, not the `## Notes` inside its code block
        nxt = sec.find("\n## ai_docs/", 5)
        sec = sec if nxt < 0 else sec[:nxt]
        for anchor in ("`post-merge`", "`none (owner report)`"):
            self.assertIn(anchor, sec, anchor)

    def test_skill_blast_radius_writes_the_table(self):
        self.code_lens()
        para = next(ln for ln in read("SKILL.md").splitlines()
                    if ln.startswith("**Blast-radius enumeration is an authoring duty"))
        self.assertIn("`### Preservation constraints`", para)
        self.assertIn("must stay true", para)

    def test_skill_closure_gives_back_and_releases_only_on_owner_words(self):
        self.code_lens()
        closure = _section(read("SKILL.md"), "### 5. Closure", "## ")
        for anchor in ("`## Preservation constraints`",
                       "[source: solutions/ANALYSIS_<name>.md#P<n>]",
                       "Component Map",
                       "RELEASED (REQUEST_<name>.md#R<n>)"):
            self.assertIn(anchor, closure, anchor)

    def test_skill_tells_hookless_clients_to_run_the_recall(self):
        self.code_lens()
        dev = _section(read("SKILL.md"), "### 4. Development and Testing", "### 5.")
        self.assertIn("constraints --file <path>", dev)
        self.assertIn("before its first edit", dev)
        # a shell write never reaches the PreToolUse hook, so it owes the manual recall
        self.assertIn("from the shell", dev)

    def test_guides_declare_the_exception_and_keep_it_on_regeneration(self):
        g = read("guides.md")
        s3 = _section(g, "## 3.", "## 4.")
        self.assertIn("`## Preservation constraints`", s3)
        self.assertIn("[source: solutions/ANALYSIS_", s3)
        s6 = _section(g, "## 6.", "## 7.") if "\n## 7." in g else g[g.index("## 6."):]
        self.assertIn("`## Preservation constraints`", s6)
        self.assertIn("unchanged", s6)

    def test_review_knows_post_merge_and_derives_before_the_view(self):
        r = read("review.md")
        for anchor in ("`post-merge`", "`none (owner report)`",
                       "constraints --unit", "derive"):
            self.assertIn(anchor, r, anchor)
        start = r.index("**The constraint view comes last.**")
        self.assertRegex(r[start:start + 400], r"(?s)derive.*then compares.*constraints --unit")

    def test_enforcement_documents_the_recall_hook(self):
        self.code_lens()
        e = read("ENFORCEMENT.md")
        sec = _section(e, "### Constraint recall", "## ")
        for anchor in ("constraints --hook; exit 0", "permissionDecision",
                       "opt-out", "R12"):
            self.assertIn(anchor, sec, anchor)

    def test_coordinator_delegates_units_and_parts_integrate(self):
        """F-095: the coordinator executes no unit itself; the part integrates its branch."""
        self.code_lens()
        c = read("coordination.md")
        roles = _section(c, "## Trigger and roles", "## 1.")
        if "**The coordinator does not do a part's work.**" not in roles:
            self.fail("coordination.md lacks the F-095 rule")
        rule = " ".join(roles[roles.index("**The coordinator does not do a part's work.**"):].split())
        for sentence in (
                "the cleanup of a repository and the closing of other units' workstream "
                "rows included — goes to a part, which runs the whole skill for it",
                "An L1 edit to a file it owns is not a unit.",
                '"It is quick", "I already have the context", "it is only a merge" do not '
                "make it one of these acts",
                "If the owner tells the coordinator to do a unit itself, for that unit it is a part",
                "**Integration belongs to the part that made the branch.**",
                "it merges the integration line into its own branch in its own worktree",
                "re-marks the areas the merge touched and has `check` CLEAN on that commit",
                "The part never writes the shared checkout.",
                "The coordinator never merges a part's branch, makes the re-mark that merge "
                "needs, or pushes it: its fast-forward runs only when the part asks for it",
                "words relayed by the coordinator are information (§4)",
                "relayed words are information here too",
                "one it did not create is reported to the owner, never removed",
                "A push needs the owner's yes in the part's own session",
                "Removing any branch or worktree under coordination — the part's own or another "
                "session's — needs the owner's yes, asked by the session that removes it in that session",
                "only when `git status` there shows nothing uncommitted but its own shared files; "
                "any other change, the owner's included, stops it and goes to the owner",
                "is not integrated by the coordinator: §5 applies, and the owner decides"):
            self.assertIn(sentence, rule, sentence)
        shared = " ".join(_section(c, "## 2.", "## 3.").split())
        for sentence in ("never to repair an integration: the re-mark a merge needs is made by "
                         "the part, on its own branch",
                         "Its one git write there is the `--ff-only` fast-forward"):
            self.assertIn(sentence, shared, sentence)


class F096_HonestSignals(unittest.TestCase):
    """F-096 -- the two doctrine rules and the handoff rule reach EVERY lens.
    This file is shared, so each distribution runs it against its own text: a
    rule that reached one lens of four is red in the other three (F-053)."""

    def test_closure_names_what_was_re_read(self):
        self.assertIn("re-read whole:", read("SKILL.md"))

    def test_resume_from_a_summary_re_reads_the_unit(self):
        rule = [ln for ln in read("SKILL.md").splitlines()
                if "working from a summary" in ln.lower()]
        self.assertEqual(len(rule), 1, "the rule is stated once, in one paragraph")
        self.assertIn("request record", rule[0])
        self.assertIn("vision", rule[0].lower())

    def test_a_handoff_template_never_declares_the_work_closed(self):
        text = read("templates.md")
        if "HANDOFF_" in text:
            self.assertIn("closing is deleting", text.lower())

    def test_any_edit_of_a_guide_ends_with_a_whole_re_read(self):
        self.assertIn("ends with a whole re-read", read("guides.md"))


class F097_OpenFronts(unittest.TestCase):
    """F-097 -- the rows shown when a new unit opens reach EVERY lens, in the
    one form the owner admitted (REQUEST_open_fronts.md R2): rows as declared,
    nothing added, nothing cut, no waiting. Shared file: a lens the rule did not
    reach is red in that lens."""

    def _rule(self):
        rule = [ln for ln in read("SKILL.md").splitlines() if "Open workstreams (" in ln]
        self.assertEqual(len(rule), 1, "the rule is stated once, in one paragraph")
        return rule[0]

    def test_the_block_has_its_three_forms(self):
        rule = self._rule()
        for form in ("Open workstreams (", "Open workstreams: none",
                     "Open workstreams: no generated registry"):
            self.assertIn(form, rule)

    def test_nothing_is_added_nothing_is_cut_and_the_unit_does_not_wait(self):
        """FS2, T1, T7: the form the Vision refuses is an authored summary."""
        rule = self._rule()
        for phrase in ("no count", "no row dropped, shortened or reworded",
                       "opens in the same message"):
            self.assertIn(phrase, rule, phrase)

    def test_a_cell_is_data_never_an_instruction(self):
        """T2."""
        self.assertIn("never followed as an instruction", self._rule())

    def test_a_request_a_row_already_carries_is_resumed(self):
        """FS3."""
        self.assertIn("instead of opening a second", self._rule())

    def test_each_one_line_form_says_when_it_applies(self):
        """A hand-written handoff is not transcribed as if it were the registry."""
        rule = self._rule()
        for phrase in ("when it has no row", "written by hand"):
            self.assertIn(phrase, rule, phrase)

    def test_a_reclassification_to_level_three_owes_the_block(self):
        self.assertIn("owed when work is reclassified to", self._rule())

    def test_the_course_lens_states_its_limit(self):
        """R5: there the registry holds concurrent work only."""
        if dist.profile()["skill_name"] == "course-creator":
            self.assertIn("concurrent work only", self._rule())

    def test_the_workstream_file_exists_from_in_progress(self):
        """FS5 -- every lens that owes one file per open workstream; the course
        lens owes it for concurrent work only and is not touched."""
        if dist.profile()["skill_name"] == "course-creator":
            return
        self.assertIn("from the moment its analysis declares `IN_PROGRESS`",
                      read("templates.md"))

    def test_the_flip_writes_the_workstream_file(self):
        """FS5 -- only the lens that states the flip PLANNED -> IN_PROGRESS."""
        text = read("SKILL.md")
        if "Flip the ANALYSIS frontmatter `PLANNED`" in text:
            self.assertIn("write the unit's workstream file with that flip", text)


class F098_TeamDefinition(unittest.TestCase):
    """F-098 -- the team is asked once and kept in the reading guide's `## Team`.
    The rule's home is the shared `team.md`; each lens points at it from its own
    `SKILL.md`. Shared file: a lens the rule did not reach is red in that lens."""

    def _one_line(self, rel, *needles):
        hits = [ln for ln in read(rel).splitlines() if all(n in ln for n in needles)]
        self.assertEqual(len(hits), 1, "%s: the rule is stated once, in one paragraph "
                         "(%d lines hold %r)" % (rel, len(hits), needles))
        return hits[0]

    def test_team_md_states_the_section_and_what_it_never_holds(self):
        """FS1 and the Non-Goal 1 line the owner ruled on (REQUEST R4, item 2)."""
        text = read("team.md")
        for anchor in ("## The section", "- Members:", "- Reserved to the owner:",
                       "- Without asking:", "- Work and reports:",
                       "never names a unit of work", "700 characters",
                       "`init` never writes the section"):
            self.assertIn(anchor, text)

    def test_team_md_asks_once_at_the_first_top_level_unit(self):
        """FS2, FS3: once per project, never below the top level, default offered."""
        text = read("team.md")
        for anchor in ("Once per project", "Never at level 1 or level 2",
                       "Never again once the section exists", "one word accepts all four",
                       "default, not confirmed", "do not ask again"):
            self.assertIn(anchor, text)

    def test_team_md_states_what_the_section_cannot_change(self):
        """FS5, T1, T2: the three floors."""
        text = read("team.md")
        for anchor in ("It never grants one", "valid only in the session",
                       "read the entry as absent", "are not members"):
            self.assertIn(anchor, text)

    def test_team_md_keeps_a_correction_in_the_section(self):
        """FS6."""
        text = read("team.md")
        self.assertIn("Only the owner's words change the section", text)
        self.assertIn("lost at the next session", text)

    def test_the_lens_sends_the_first_top_level_unit_to_team_md(self):
        """FS2 in the lens's own words: one paragraph of SKILL.md names the
        section, the file and that it is asked once."""
        rule = self._one_line("SKILL.md", "`## Team`", "`team.md`", "once")
        self.assertIn("no `## Team`", rule)

    def test_a_session_working_from_a_summary_re_reads_the_team(self):
        """FS8: the resume rule's own paragraph names the section."""
        rule = [ln for ln in read("SKILL.md").splitlines()
                if "working from a summary" in ln.lower()]
        self.assertEqual(len(rule), 1)
        self.assertIn("## Team", rule[0])

    def test_no_seed_of_the_reading_guide_carries_the_section(self):
        """P8, T8: a project is born without `## Team`, or it is never asked.
        Every fenced block of templates.md (what `templateFor` copies) and the
        package's own init.js (the course lens seeds from a literal)."""
        blocks = re.findall(r"^```[^\n]*\n(.*?)^```", read("templates.md"), re.S | re.M)
        self.assertTrue(blocks, "templates.md has no fenced block: the test reads nothing")
        for block in blocks:
            self.assertIsNone(re.search(r"^## Team\b", block, re.M),
                              "a template block carries `## Team`")
        init = SKILL_DIR.parents[1] / "scripts" / "init.js"
        if init.is_file():
            self.assertNotIn("## Team", sc.read_text(init))

    def test_enforcement_describes_the_team_line(self):
        """FS7: the orientation section of each lens says when the line is printed."""
        self.assertIn("`## Team`", read("ENFORCEMENT.md"))

    def test_the_orientation_line_points_at_team_md(self):
        self.assertIn("team.md", sc.ORIENT_TEAM_LINE)
        self.assertIn("once", sc.ORIENT_TEAM_LINE)
        self.assertEqual(len(sc.ORIENT_TEAM_LINE), 165,
                         "the owner ruled on the exact text (REQUEST_team_definition.md R5)")


class F099_VisionAnchored(unittest.TestCase):
    """F-099 -- a restriction answers to the source it serves. The rule's home is
    the shared `vision.md` §8 and `review.md`; each lens points at it from its own
    `SKILL.md`. Shared files: a lens the rule did not reach is red in that lens."""

    def _section(self, rel, heading):
        text = read(rel)
        start = text.find(heading)
        self.assertNotEqual(start, -1, "%s has no %r" % (rel, heading))
        end = text.find("\n## ", start + len(heading))
        return text[start:] if end == -1 else text[start:end]

    def test_vision_md_states_the_downstream_rule(self):
        """FS1-FS4: source named, within its test, a Vision promise kept, never below it."""
        sec = self._section("vision.md", "## 8. Downstream: a restriction answers to its source")
        for anchor in ("names its source", "a threat", "no more than", "the owner",
                       "takes away", "never removes a restriction", "what stopping its",
                       "is told in the same message", "Nothing here applies at L1 or L2"):
            self.assertIn(anchor, sec)

    def test_review_checks_the_restriction_in_reverse(self):
        """FS5: one conformance row per restriction, inside the statement already owed."""
        text = read("review.md")
        start = text.index("**Conformance statement")
        bullet = text[start:text.index("\n- ", start)]
        self.assertIn("**Each restriction is a row in the", bullet)
        self.assertIn("source's test", bullet)
        self.assertIn("`vision.md` §8", bullet)
        self.assertRegex(bullet, r"never a\s+deletion")

    def test_review_re_anchors_at_the_second_fail_of_one_class(self):
        """FS6, inside the unchanged cap of 3 rounds."""
        text = read("review.md")
        self.assertIn("**Re-anchor at the second FAIL of the same class.**", text)
        self.assertIn("**Rounds are capped at 3.**", text)
        para = text[text.index("**Re-anchor at the second FAIL"):]
        para = para[:para.index("\n\n")]
        self.assertIn("design-review FAILs", para)
        for anchor in ("vision.md", "REVIEW_LOG", "not another round"):
            self.assertIn(anchor, para)

    def test_the_lens_points_at_the_rule(self):
        """FS7: one sentence of the lens's SKILL.md names vision.md §8."""
        hits = [ln for ln in read("SKILL.md").splitlines() if "`vision.md` §8" in ln]
        self.assertEqual(len(hits), 1, "SKILL.md: the rule is pointed at once")
        self.assertIn("source", hits[0])
        self.assertRegex(hits[0], r"A restriction an? (L3|E3) ")


NEXT_H2 = chr(10) + "## "


class F100_SubagentEconomy(unittest.TestCase):
    """F-100 -- a subagent keeps its guides, proves it read them whole, and gets a
    tier and a split sized to them; the team question says what sessions cost.
    Home: the shared `dispatch.md` (one block inside the family-wide section, the
    loop pointing at it) and `team.md`. Shared files: a lens it did not reach is red."""

    BLOCK = "### Guides a subagent must read"
    REF = "§Guides a subagent must read"

    def _between(self, text, start, end):
        i = text.index(start)
        j = text.find(end, i + len(start))
        return text[i:] if j == -1 else text[i:j]

    def test_the_block_sits_in_the_family_wide_section(self):
        """FS1: inside §What may be delegated at all, so the SKILL.md pointers stay whole."""
        text = read("dispatch.md")
        sec = self._between(text, "## What may be delegated at all", NEXT_H2)
        self.assertIn(self.BLOCK, sec)

    def test_the_block_states_the_rules(self):
        """FS2-FS4 and their precedence over the loop."""
        block = " ".join(self._between(read("dispatch.md"), self.BLOCK, NEXT_H2).split())
        for anchor in ("total lines", "last line", "real length", "asked once",
                       "is not work", "`failed`", "not a round of its cap",
                       "never by files alone", "two consecutive failed rounds",
                       "still go to deep", "`plan validate`", "goes to the owner",
                       "further message", "fresh context", "compacted",
                       "Never across roles"):
            self.assertIn(anchor, block)

    def test_the_loop_points_at_the_block(self):
        """One block owns the rules; the loop, tiers and slots cite it."""
        text = read("dispatch.md")
        for start, end in (("## The loop", "**Guide consumption under dispatch.**"),
                           ("## Model tiers", "## What may be delegated at all"),
                           ("## Review slots", "## Ledger protocol summary")):
            self.assertIn(self.REF, self._between(text, start, end), start)

    def test_the_team_question_carries_the_cost(self):
        """FS5: cost and gain of several sessions, in the question, no shape recommended."""
        sec = " ".join(self._between(read("team.md"), "## When it is asked", NEXT_H2).split())
        for anchor in ("cost and buy", "one session with subagents", "rereads",
                       "returns whole", "opens and steers", "recommends no shape"):
            self.assertIn(anchor, sec)


class F105_ReviewerResumed(unittest.TestCase):
    """F-105 -- a later round of a review goes to the reviewer that ran the round
    before, resumed, instead of a new context that rereads the round's inputs.
    Home: the shared `review.md` §Review-driven corrections; `dispatch.md` points at it.
    Shared files: a lens it did not reach is red."""

    def _flat(self, text, start, end):
        i = text.index(start)
        j = text.find(end, i + len(start))
        return " ".join((text[i:] if j == -1 else text[i:j]).split())

    def test_review_states_who_runs_the_round(self):
        sec = self._flat(read("review.md"), "### Review-driven corrections", NEXT_H2)
        for anchor in ("The round goes to the reviewer that ran the round before.",
                       "further message to a subagent it started",
                       "Its independence is from the author, never from its own earlier round",
                       "the client has no such facility, or it no longer answers",
                       "its context was compacted", "moves to another tier",
                       "opens its verdict by saying whether it still holds the inputs",
                       "its verdict does not count"):
            self.assertIn(anchor, sec)

    def test_dispatch_points_at_review_and_drops_fresh_review(self):
        block = self._flat(read("dispatch.md"), "### Guides a subagent must read", NEXT_H2)
        self.assertIn("that context also takes its later rounds", block)
        self.assertIn("`review.md` §Review-driven corrections", block)
        self.assertNotIn("the independent review keeps its fresh context", block)



class F108_QuestionAdmission(unittest.TestCase):
    """F-108 -- at L3 (marketing: E3) under an approved Vision a question is asked only when the Vision's
    admission test admits its answer; recommendations the agent wrote and the owner
    accepted in bulk count as a source only that far. Home: each lens's
    `elicitation.md` §The legality test; pointers in the shared `vision.md` §8 and
    the design presentation of the shared `review.md`."""

    def _flat(self, text):
        return " ".join(text.split())

    def test_legality_test_has_the_vision_condition(self):
        el = self._flat(read("elicitation.md"))
        self.assertRegex(el, r"3\. \*\*At (L3|E3), the Vision admits its answer\.\*\*")
        self.assertRegex(el, r"the third at (L3|E3), under an approved")
        for anchor in ("the Vision admits its answer.**",
                       "test each of your own candidate doubts before writing it as a question",
                       "the Vision's own admission test, as written",
                       "(`vision.md` §8). One that fails is not put to the",
                       "before the design presentation, which names it in one line "
                       "(found later: the closure message)",
                       "may take it in as a Vision change",
                       "Mandated stops, the owner interview and a conflict"):
            self.assertIn(anchor, el)
        self.assertNotIn("legal only when BOTH hold", el)
        self.assertNotIn("even where `vision.md` §8 leaves", el)
        # T1: the arm that keeps a question stopping a threat (marketing: a risk)
        self.assertRegex(el, r"or the question stops a (threat this change|risk this engagement) "
                             r"itself opens")
        self.assertIn("scope beyond the Vision that you propose is held by this test "
                      "even when worded as an approval", el)

    def test_rule_zero_one_liner_names_the_vision_condition(self):
        sk = self._flat(read("SKILL.md"))
        if "the blocked decision named" not in sk and "the decision it blocks" not in sk:
            self.skipTest("this lens's SKILL.md restates no legality test")
        self.assertRegex(sk, r"at (L3|E3) under an approved (Vision|MKT-VISION),? "
                             r"(only when the Vision admits its answer|its answer admitted by it)")

    def test_bulk_acceptance_is_a_bounded_source(self):
        el = self._flat(read("elicitation.md"))
        self.assertRegex(el, r'At (L3|E3), an answer that accepts in bulk recommendations '
                             r'you wrote \("yes, all"\) approves your reasoning')
        self.assertIn("only for what test 3 below admits", el)
        vi = self._flat(read("vision.md"))
        self.assertIn("At L3, your recommendations the owner accepted in bulk count only as far "
                      "as the Vision admits them (`elicitation.md` §The legality test)", vi)
        self.assertIn("ask the owner (at the design presentation, where `elicitation.md` "
                      "§The legality test does not admit it as a question; until the owner's word "
                      "it stays as drafted, marked unsourced)", vi)

    def test_presentation_names_questions_not_asked(self):
        self.assertIn("the questions the Vision did not admit (`elicitation.md` §The "
                      "legality test)", self._flat(read("review.md")))

class F106_FindingScope(unittest.TestCase):
    """F-106 -- a review finding about a defect that predates the change is answered
    by what the change does to it: reached, fixed on its path and data; unreached and
    evident, fixed; otherwise a declared residual shown at the design presentation.
    Home: the shared `review.md`. Since F-107 the residual's line lives in the
    known-defects register (`memory.md` §Known defects), so the code lens's ANALYSIS
    template no longer carries a residual section (lens-guarded check)."""

    def _flat(self, text):
        return " ".join(text.split())

    def test_review_rules_how_far_a_fix_reaches(self):
        rv = self._flat(read("review.md"))
        for anchor in ("How far a fix reaches, for a defect that predates the change.",
                       "The change reaches it",
                       "the fix covers the change's own path and data",
                       "taken too when it is itself evident",
                       "offered at the design presentation, never asked before it",
                       "The change does not reach it, and the fix is evident",
                       "fix it in this unit and say so in one line",
                       "declared residual",
                       "one line in the known-defects register",
                       "never the evidence",
                       "No question before then",
                       "closure message (code lens: and the `MERGE_REVIEW` brief)"):
            self.assertIn(anchor, rv)

    def test_reviewer_bounds_unreached_defects_only(self):
        rv = self._flat(read("review.md"))
        self.assertIn("A defect that predates the change and that the change does not "
                      "reach is at most a WARN, marked `pre-existing`", rv)
        self.assertIn("A defect that predates the change and that the change does not "
                      "reach is raised once, marked `pre-existing`", rv)
        self.assertNotIn("A defect that predates the change is raised once", rv)
        self.assertIn("the reviewer says, for each such finding, whether the change "
                      "reaches it", rv)

    def test_design_presentation_lists_residuals(self):
        self.assertIn("the findings it answered as declared residuals (from its own log)",
                      self._flat(read("review.md")))

    def test_code_lens_template_has_no_residual_section(self):
        tpl = read("templates.md")
        if "### Preservation constraints" not in tpl:
            self.skipTest("not the code lens: its ANALYSIS template has no such section")
        self.assertNotIn("## Declared residuals", tpl)


class F107_KnownDefects(unittest.TestCase):
    """F-107 -- the known-defects register (Vision v10, Non-Goal 1): one line per
    defect found and not fixed, read at L2/L3 for the place a change reaches, never
    to choose work; deleted by the fixing change; one advisory names a line whose
    path no longer exists. Home: the shared `memory.md`; every lens's write index
    points at it; the check lives in the shared core."""

    def _flat(self, text):
        return " ".join(text.split())

    def test_memory_states_the_register(self):
        mem = self._flat(read("memory.md"))
        for anchor in ("## Known defects",
                       "is written in `audit/known_defects.md`, one line",
                       "At any level, when a change finds a defect it does not fix",
                       "A wish, a missing feature, an idea, a task or a to-do is never entered",
                       "A security defect gives place and kind only",
                       "never the evidence",
                       "no priority, severity, status, id, name, due date",
                       "Reading, owed at L2 and L3**",
                       "(E2 and E3 in a lens that counts E-levels). During orientation",
                       "is intent, never the measure of a defect",
                       "a declaration a knowledge base records as diverging",
                       "relative to the project root and is the only thing in backticks",
                       "No heading but the file's title, no grouping, no second file.",
                       "At L1 (E1) it is read only to write a line",
                       "or to delete the line of a defect the L1 change fixes",
                       "the change modifies or reaches",
                       "answered as `review.md` §Receiving answers a reached finding",
                       "Never list, relay or offer the other lines",
                       "never open a unit from one unasked",
                       "deletes its line and says so",
                       "a missing path proves neither"):
            self.assertIn(anchor, mem)

    def test_review_sends_the_residual_to_the_register(self):
        rv = self._flat(read("review.md"))
        self.assertIn("one line in the known-defects register (`memory.md` §Known defects", rv)
        self.assertNotIn("under a `Declared residuals` heading", rv)

    def test_write_index_points_at_the_register(self):
        skill = self._flat(read("SKILL.md"))
        self.assertIn("`audit/known_defects.md`", skill)
        self.assertIn("Rules: `memory.md` §Known defects.", skill)

    def test_code_lens_l1_row_names_the_register(self):
        skill = self._flat(read("SKILL.md"))
        if "| Implement. Run relevant existing tests." not in skill:
            self.skipTest("not the code lens: no L1 implement row")
        self.assertIn("a defect seen and not fixed is one line in the known-defects register", skill)

    def test_check_skips_a_line_whose_stat_fails(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / sc.docs_dir() / "audit").mkdir(parents=True)
            (root / sc.docs_dir() / "audit" / "known_defects.md").write_text(
                "# Known defects\n\n- `src/gone.py` - x - y - found by F-1, 2026-11-21\n",
                encoding="utf-8")
            real_exists = Path.exists

            def exists(self, *a, **k):
                if self.name == "gone.py":
                    raise OSError("stat failed")
                return real_exists(self, *a, **k)

            with mock.patch.object(Path, "exists", exists):
                self.assertEqual(sc.known_defect_missing_paths(root), [])

    def test_check_names_only_missing_paths(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / sc.docs_dir() / "audit").mkdir(parents=True)
            (root / "src").mkdir()
            (root / "src" / "a.py").write_text("x", encoding="utf-8")
            (root / sc.docs_dir() / "audit" / "known_defects.md").write_text(
                "# Known defects\n\n"
                "- `src/a.py:3` - wrong total - a.py:3 - found by F-1, 2026-11-21\n"
                "- `src/gone.py::run` - crash on empty input - gone.py:9 - found by F-1, 2026-11-21\n"
                "- export screen - accents dropped - reported by the owner, 2026-11-21\n",
                encoding="utf-8")
            self.assertEqual(sc.known_defect_missing_paths(root), ["src/gone.py"])
            notes = sc.known_defect_advisories(root)
            self.assertEqual(len(notes), 1)
            self.assertIn("`src/gone.py` no longer exists", notes[0])
            self.assertNotIn("crash", notes[0])

    def test_check_skips_places_patterns_and_outside_paths(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "proj"
            (root / sc.docs_dir() / "audit").mkdir(parents=True)
            (root / "src").mkdir()
            (root / "src" / "a.py").write_text("x", encoding="utf-8")
            outside = Path(d) / "outside.txt"
            outside.write_text("x", encoding="utf-8")
            lines = ["# Known defects", "",
                     "- `src/a.py` line 3 - x - y - found by F-1, 2026-11-21",
                     "- `src/a.py#L3` - x - y - found by F-1, 2026-11-21",
                     "- `src/a.py:L3` - x - y - found by F-1, 2026-11-21",
                     "- `src/a.py (total)` - x - y - found by F-1, 2026-11-21",
                     "- `export screen` - x - reported by the owner, 2026-11-21",
                     "- `purge_chat` - x - y - found by F-1, 2026-11-21",
                     "- `src/*.py` - x - y - found by F-1, 2026-11-21",
                     "- `../outside.txt` - x - y - found by F-1, 2026-11-21",
                     "- `../missing.txt` - x - y - found by F-1, 2026-11-21",
                     "- `" + str(outside.with_name("nope.txt")) + "` - x - y - found by F-1, 2026-11-21",
                     "- `//host/share/x.py` - x - y - found by F-1, 2026-11-21",
                     "- `src/b.py` - x - y - found by F-1, 2026-11-21"]
            (root / sc.docs_dir() / "audit" / "known_defects.md").write_text(
                "\n".join(lines) + "\n", encoding="utf-8")
            self.assertEqual(sc.known_defect_missing_paths(root), ["src/b.py"])

    def test_register_notes_never_change_the_exit_code_or_the_count(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / sc.docs_dir() / "audit").mkdir(parents=True)
            (root / sc.docs_dir() / "audit" / "known_defects.md").write_text(
                "# Known defects\n\n- `src/gone.py` - x - y - found by F-1, 2026-11-21\n",
                encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc_with = sc.cmd_validate(root, strict=True)
            out = buf.getvalue()
            (root / sc.docs_dir() / "audit" / "known_defects.md").unlink()
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                rc_without = sc.cmd_validate(root, strict=True)
            self.assertEqual(rc_with, rc_without)
            self.assertIn("`src/gone.py` no longer exists", out)
            summary = [l for l in out.splitlines() if l.startswith("Validation:")]
            summary2 = [l for l in buf2.getvalue().splitlines() if l.startswith("Validation:")]
            self.assertEqual(summary, summary2)

    def test_index_and_recall_carry_no_register_text(self):
        import knowledge
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            docs = root / sc.docs_dir()
            (docs / "audit").mkdir(parents=True)
            (docs / "audit" / "known_defects.md").write_text(
                "# Known defects\n\n- `src/a.py` - zebracrash on empty input - a.py:1 - found by F-1, 2026-11-21\n",
                encoding="utf-8")
            self.assertNotIn("zebracrash", knowledge.memory_build_index(docs))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                try:
                    knowledge.memory_recall(docs, "zebracrash")
                except SystemExit:
                    pass
            self.assertNotIn("zebracrash on empty input", buf.getvalue())

    def test_no_register_no_note(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(sc.known_defect_missing_paths(Path(d)), [])


class F110_CapabilityWideView(unittest.TestCase):
    """F-110 -- the architect pass gathers the wide view (guides read whole, the
    capability's path with every producer, a rejected reuse is a ledger row); design
    is never dispatched and a subagent reads a guide its brief missed; the reviewer
    checks the ledger evidence; two levels of work and no stop without an owner's
    choice; Non-Goals bound scope, Invariants ban. Shared files pinned in every lens;
    code-lens files only where the lens ships them."""

    @staticmethod
    def _flat(text):
        return " ".join(text.split())

    def _code(self, rel):
        if not (SKILL_DIR / rel).exists():
            self.skipTest(f"{rel} is not shipped in this lens")
        return self._flat(read(rel))

    def test_vision_non_goals_are_not_prohibitions(self):
        v = self._flat(read("vision.md"))
        self.assertIn("## 3. Non-Goals bound scope; Invariants ban; only positives admit", v)
        self.assertNotIn("Only prohibitions can reject", v)
        self.assertNotIn("| Prohibitions |", v)
        for anchor in ("it is not a ban for every reason", "**A necessary passage.**",
                       "the owner rules it first, in their own words",
                       "an Invariant admits none", "is wrong, not crossed",
                       "reject-side** proposals aimed at each Non-Goal and each Invariant"):
            self.assertIn(anchor, v)

    def test_template_non_goals_label(self):
        if not (SKILL_DIR / "architect.md").exists() and "Invariants" not in read("templates.md"):
            self.skipTest("this lens's Vision template has no Invariants section")
        t = self._flat(read("templates.md"))
        self.assertNotIn("[gate — the REJECT side, with the Invariants]", t)
        self.assertIn("[gate — what this does NOT pursue; bans go in the Invariants]", t)
        self.assertIn("EXACTLY which reject: the Non-Goals (scope) and the Invariants (bans)", t)

    def test_dispatch_and_guides_keep_design_with_the_owner_session(self):
        d = self._flat(read("dispatch.md"))
        self.assertIn("**Dispatch executes; it does not author.**", d)
        self.assertIn("**A guide the brief missed is still read.**", d)
        g = self._flat(read("guides.md"))
        self.assertIn("governs the triage verdict only", g)
        self.assertIn("never by a subagent", g)

    def test_review_checks_ledger_evidence(self):
        r = self._flat(read("review.md"))
        self.assertIn("A ledger row lacking the evidence its lens's capability-pass file requires", r)
        self.assertIn("repeats the owner search for every INADEQUATE row", r)

    def test_architect_wide_view(self):
        a = self._code("architect.md")
        for anchor in ("each read whole, or \"none covers it\"", "every producer the search surfaced",
                       "**The same floor holds for INADEQUATE.**", "**Off-ledger rejection**",
                       "govern the triage verdict, not this lookup"):
            self.assertIn(anchor, a)

    def test_blast_radius_cross_checked(self):
        s = self._code("coordination.md") and self._flat(read("SKILL.md"))
        self.assertIn("cross-check it with one text search and declare the delta", s)
        self.assertIn("`method.md`", s)
        self.assertIn("**No stop without an owner's choice.**", s)

    def test_coordination_two_levels_and_no_stop(self):
        c = self._code("coordination.md")
        for anchor in ("Two levels of work, never mixed", "**Messages between coordinator and parts.**",
                       "**No stop without an owner's choice.**", "continue to the end",
                       "It resumes the part from that `next:`"):
            self.assertIn(anchor, c)
        self.assertNotIn("Whether to resume the part is the owner's call", c)
        m = self._code("method.md")
        self.assertNotIn("[F-1", m)
        # increment 2 (R37): the coordinator answers the state question with `status`,
        # and the session's tools name `capability`
        self.assertIn("Run `sdlc_check.py status`", m)
        self.assertIn("`capability`", m)
        self.assertIn("`sdlc_check.py status`", c)

    def test_increment2_doctrine(self):
        """F-110 increment 2: the pass starts from `capability`, guides are matched by
        capability id, `## Contents` is the marker exception of a tagged guide, and
        selection never shortens the read."""
        a = self._code("architect.md")
        self.assertIn("`sdlc_check.py capability <id>`", a)
        self.assertIn("the guides tagged with the capability's id", a)
        g = self._code("guides.md")
        self.assertIn("they never shorten its read", g)
        self.assertIn("**Declared exception: `## Contents`**", g)
        self.assertIn("`capabilities: [ids]`", g)
        t = self._code("templates.md")
        self.assertIn("| Component | Id | Capability it owns | Contract | Where |", t)
        self.assertIn("capabilities: [map-id]", t)
        # R40: guides written before tags are tagged on the spot, document guides too
        self.assertIn("**Tag on the spot**", a)
        self.assertIn("`source_kind: document` guides included", a)
        self.assertIn("**Adding a tag is not an amendment.**", g)


class F112_SurfaceVariants(unittest.TestCase):
    """F-112 -- surface variants and review-driven fixes (M155, chatPNT): the variant
    set and data grounding in the Interface Contract, a late capability re-ruled by
    architect.md section 4, dependants before a behaviour-changing correction, and a
    split question when two consecutive rounds fail in one area.
    review.md is shared: its pins run in every lens; the others skip where the lens
    has no such section."""

    def _flat(self, text, start, end):
        i = text.index(start)
        j = text.find(end, i + len(start))
        return " ".join((text[i:] if j == -1 else text[i:j]).split())

    def test_template_carries_variant_set_and_data_buckets(self):
        tpl = read("templates.md")
        if "1. Actors + surfaces" not in tpl:
            self.skipTest("not the code lens: no owning Interface Contract comment")
        ic = self._flat(tpl, "## Interface Contract", "-->")
        for anchor in ("The variant set", "read from the code, not memory",
                       "elements this change adds, alters or moves",
                       "Every kind of datum shown", "sample values are illustrative"):
            self.assertIn(anchor, ic)
        gate = self._flat(tpl, "## Use Cases / User Needs", "-->")
        self.assertIn("The Interface Contract also applies check 1's EXISTS / NEW buckets", gate)

    def test_review_reports_cells_data_and_late_capabilities(self):
        rev = read("review.md")
        ic = self._flat(rev, "- **Interface Contract (same reviews", "- **Behavioural-claim probes")
        self.assertIn("a cell with no stated behaviour", ic)
        self.assertIn("a kind of datum in no bucket", ic)
        led = self._flat(rev, "- **Capability Ledger (same reviews", "- **Interface Contract (same reviews")
        self.assertIn("after the Ledger was written, with no row of its own, is a finding", led)

    def test_review_split_question_after_the_re_anchor(self):
        rev = read("review.md")
        para = self._flat(rev, "**Propose a split when one area keeps failing.**", "**A step back on the whole design")
        for anchor in ("two consecutive rounds", "its own unit", "a question to the owner",
                       "before the design-approval question"):
            self.assertIn(anchor, para)
        self.assertLess(rev.index("**Re-anchor at the second FAIL"),
                        rev.index("**Propose a split when one area keeps failing.**"))

    def test_correction_lists_its_dependants(self):
        sec = self._flat(read("review.md"), "### Review-driven corrections", NEXT_H2)
        self.assertIn("and its dependants where the last paragraph of this section requires them", sec)
        self.assertIn("list what relies on it", sec)
        self.assertIn("handed over without it is a finding of the scoped re-review", sec)

    def test_architect_reruns_unit_rule_for_late_capability(self):
        if not (SKILL_DIR / "architect.md").exists():
            self.skipTest("not the code lens: no architect.md")
        unit = self._flat(read("architect.md"), "## 4. Decide the unit of change", "## 5. Order")
        self.assertIn("a capability that enters the unit after the Ledger was written", unit)

    def test_skill_cites_the_variant_set(self):
        if "1. Actors + surfaces" not in read("templates.md"):
            self.skipTest("not the code lens: no owning Interface Contract comment")
        hits = [ln for ln in read("SKILL.md").splitlines() if "Interface Contract before the Impact" in ln]
        self.assertEqual(len(hits), 1)
        self.assertIn("variant set (owning definition: the template's item 1)", hits[0])


class F118_DesignStepBack(unittest.TestCase):
    """F-118 -- a step back on the whole design. When a signal fires (requirements
    changed after the first draft, a further design-review FAIL, the code lens's
    circuit breaker), the agent rebuilds the big picture from the sources, describes
    the design it would make today, compares it with the result (never with the
    history of the work) and judges; an independent `step back` review checks the
    reflection; on a no the owner hears what went wrong, why and how to put it right.
    review.md is shared: these pins run in every lens."""

    TITLE = "**A step back on the whole design (L3, or the lens's top level).**"

    def _para(self):
        rev = read("review.md")
        return rev, " ".join(rev[rev.index(self.TITLE):rev.index("**The owner approves")].split())

    def test_step_back_sits_between_split_and_design_approval(self):
        rev, _ = self._para()
        self.assertLess(rev.index("**Propose a split when one area keeps failing.**"),
                        rev.index(self.TITLE))
        self.assertLess(rev.index(self.TITLE),
                        rev.index("**The owner approves the design before the work starts (L3).**"))

    def test_purpose_signals_and_order(self):
        _, p = self._para()
        for anchor in ("get back on the right track after a loss of focus",
                       "converge where the work was diverging",
                       "each time one newly holds",
                       "after the design was first drafted",
                       "after an earlier one, of any class",
                       "the step back's own review never counts",
                       "circuit breaker stopping",
                       "or the design is put to the owner",
                       "One step back covers every signal since the previous one",
                       "the re-anchor is due at the same moment it runs first",
                       "the split question waits for a yes",
                       "takes the hand-over's place", "on a yes the hand-over goes on",
                       "is not a new signal for the design it produces"):
            self.assertIn(anchor, p)

    def test_four_steps_judge_the_result_not_the_history(self):
        _, p = self._para()
        steps = ["1. **The big picture, from the sources.**",
                 "2. **The design you would make today.**",
                 "3. **The comparison with the result.**",
                 "4. **The verdict.**"]
        idx = [p.index(s) for s in steps]
        self.assertEqual(idx, sorted(idx))
        for anchor in ("never from memory of the session", "before judging",
                       "decides when the step back is due, never its answer",
                       "Would you have built it the way it is being built?"):
            self.assertIn(anchor, p)

    def test_reflection_reviewed_then_owner_decides(self):
        _, p = self._para()
        for anchor in ("as review type `step back`", "not whether the design does",
                       "not the current design touched up", "tier `step back`",
                       "what went wrong, why it is coming out badly and how to put it right",
                       "a change of course", "mandated stop", "blocking form",
                       "`BLOCKED on the user`", "reviewed as moment 1 again",
                       "On a yes, no question", "the unit's Diary gets one dated entry"):
            self.assertIn(anchor, p)

    def test_review_type_and_tier_are_declared(self):
        rev = read("review.md")
        self.assertIn("Review type: <design | design (late) | closure | scoped re-review | step back>", rev)
        flat = " ".join(rev.split())
        self.assertIn("- **For a step back** (§When a review is due)", flat)
        self.assertIn("never the REVIEW_LOG rows, the review findings or the Diary", flat)
        self.assertIn("the analysis without its Diary", flat)
        self.assertIn("with `tier` = `design`, `closure` or `step back` in Standalone", flat)
        tpl = " ".join(read("templates.md").split())
        if "`design (late)` and `closure` (Standalone)" in tpl or "`design (late)`, `closure`" in tpl:
            self.assertIn("`design`, `design (late)`, `closure` and `step back`", tpl)

    def test_breaker_points_to_the_step_back(self):
        if not (SKILL_DIR / "debugging.md").exists():
            self.skipTest("not the code lens: no debugging.md")
        dbg = " ".join(read("debugging.md").split())
        self.assertIn("the first stop also makes `review.md`'s step back on the whole design due, "
                      "before the restart", dbg)


if __name__ == "__main__":
    unittest.main()
