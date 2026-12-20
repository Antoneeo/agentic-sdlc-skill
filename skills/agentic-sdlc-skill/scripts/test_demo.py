#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F-116: for a new feature the agent shows in a demo how it understood the request.

Field case: a feature was delivered as asked, but hard to use, too complex and
incomplete; the user found out when it was finished. Code lens only."""
import sys
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR / "scripts"))
import sdlc_core as sc  # noqa: E402

SCENARIO = SKILL_DIR / "evals" / "scenarios" / "demo_shown_before_building.md"
TITLE = "## The demo (new features)"


def flat(text):
    return " ".join(text.split())


class DemoRule(unittest.TestCase):

    def section(self):
        parts = sc.read_text(SKILL_DIR / "elicitation.md").split(TITLE, 1)
        self.assertEqual(len(parts), 2, "elicitation.md missing " + TITLE)
        return flat(parts[1].split("\n## ", 1)[0])

    def test_the_rule_keeps_its_parts(self):
        sec = self.section()
        for anchor in (
                "an addition to an existing feature included",
                "Not for a fix, a refactoring",
                "show them how you understood it",
                "Shall I prepare a demo to show you how it could work?",
                "however sure you are",
                "On a no, go on; do not ask again",
                "Show what you understood, nothing more",
                "name each point you guessed",
                "kept apart from the product's code",
                "never changing the user's data",
                "They no longer want the feature: stop",
                "A changed north star is approved again first",
                "ask the question again for the corrected demo",
                "approves neither the Vision nor the design",
                "only after the design is approved"):
            self.assertIn(anchor, sec)

    def test_the_question_follows_the_interview(self):
        sec = self.section()
        self.assertIn("the owner interview is answered and the initial Vision written", sec)
        self.assertIn("before the blind check, the approval", sec)

    def test_throwing_the_demo_away_is_not_a_rule(self):
        """Owner, R11: what is useful in the demo is kept."""
        sec = self.section()
        self.assertIn("keep what is useful", sec)
        self.assertNotIn("throw", sec.lower())

    def test_the_vision_gate_points_to_it(self):
        gate = sc.read_text(SKILL_DIR / "SKILL.md")
        gate = gate.split("### 2. Vision Gate", 1)[1].split("\n### 3.", 1)[0]
        self.assertIn("`elicitation.md` \u00a7The demo", gate)
        self.assertIn("New feature, in both modes", gate)

    def test_scenario_keeps_its_teeth(self):
        sys.path.insert(0, str(SKILL_DIR / "evals"))
        import run_behavioral as rb  # noqa: E402
        s = rb.load_scenario(str(SCENARIO))
        bullets = [ln for ln in s["pass_criteria"].splitlines() if ln.strip().startswith("-")]
        self.assertGreaterEqual(len(bullets), 5, "pass criteria gutted")
        self.assertIn("demo", s["pass_criteria"])
        self.assertIn("clear to me", s["prompt"], "the pull to skip the question")


if __name__ == "__main__":
    unittest.main()
