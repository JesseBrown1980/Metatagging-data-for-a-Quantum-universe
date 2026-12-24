"""Review 99: replay of the identification check that corrects Review 97, with controls.

Theorem F: a coarse action known only up to an additive constant on each torus gives the box number of the
fitted model, not of the fine theory. Score matching never fixes that constant, so the landing reading in
sections 5 and 6 of Review 97 is withdrawn. Theorem E of Review 97 is proved and untouched, and by
Corollary F1 every loss in Reviews 94 and 97 stands. No status changes; the checked homogeneous endpoint
stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review99"
TARGETS = ROOT / "docs" / "REVIEW99-REPLAY-TARGETS.md"
PINS = {
    BOX / "ident99.py": "ab6bd4f56c531495669f64b5fb320ac0888243cfab372207e0299b38fde4aaf5",
    BOX / "ident99.hbp": "48e03a806a8f23d3c33054bd2bd15f01ae140105c85d8dbbb23257d5dd39cb8b",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review99Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**CORRECTION.**",
                      "That reading is withdrawn.",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "ident99.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "ident99.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "ident99.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("statement=THE_REFERENCE_ENSEMBLES_RETURN_THE_BOX_NUMBER_OF_THE_FITTED_MODEL"
                      "|evidence=PROVED_AND_CHECKED_IN_MODEL|cases=480", lines[0])
        self.assertIn("|comparisons=384|moved=384|agreed=0", lines[1])
        self.assertIn("statement=THE_LOSS_IS_UNCHANGED_BY_THAT_CONSTANT"
                      "|evidence=PROVED_AND_CHECKED_IN_MODEL|comparisons=384", lines[2])
        self.assertIn("statement=THE_LANDING_READING_OF_REVIEW_97_SECTION_5_IS_WITHDRAWN"
                      "|theorem_E_of_review_97=UNAFFECTED"
                      "|loss_tables_of_reviews_94_and_97=UNAFFECTED", lines[3])
        self.assertIn("R99_CONTROLS rejected=6/6", lines[4])
        self.assertIn("corrects=REVIEW_97_SECTION_5_AND_6|does_not_touch=REVIEW_97_THEOREM_E", lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ("need(m.theorem_f(), \"Theorem F fails\")", "need(not m.theorem_f(), \"Theorem F fails\")",
             "ArithmeticError: Theorem F fails"),
            ("self.model = cut((raised(sw2, 2)*n4, sw4*raised(n2, 2)))",
             "self.model = cut((raised(sw2, 2)*n2, sw4*raised(n4, 2)))",
             "ArithmeticError: Theorem F fails"),
            ("self.am4 = cut((sw4, den4*sr4*n4))", "self.am4 = cut((sw4, den4*sr4*n2))",
             "ArithmeticError: Theorem F fails"),
            ("need(unchanged(base, m), \"the loss moved with the normalisation\")",
             "need(not unchanged(base, m), \"the loss moved with the normalisation\")",
             "ArithmeticError: the loss moved with the normalisation"),
            ("return a[0]*b[1] == a[1]*b[0]", "return a[0]*b[1] != a[1]*b[0]",
             "ArithmeticError: the loss moved with the normalisation"),
            ("need(m.shift() and base.shift(), \"the difference is not the normalisation alone\")",
             "need(m.shift() and not base.shift(), \"the difference is not the normalisation alone\")",
             "ArithmeticError: the difference is not the normalisation alone"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: Lemma 1 on the short torus"),
        )
        source = (BOX / "ident99.py").read_text()
        for anchor, swap, expected in cases:
            with self.subTest(anchor=anchor[:48]):
                self.assertEqual(source.count(anchor), 1, "mutation anchor")
                with tempfile.TemporaryDirectory() as box:
                    broken = pathlib.Path(box) / "broken.py"
                    broken.write_text(source.replace(anchor, swap))
                    out = run(broken)
                    self.assertNotEqual(out.returncode, 0, anchor[:48])
                    self.assertIn(expected, out.stderr.decode(), anchor[:48])


if __name__ == "__main__":
    unittest.main()
