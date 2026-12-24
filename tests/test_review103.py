"""Review 103: replay of the sharpening and the discharged hypothesis, with controls.

Lemma K: the sharp bound on S_2 is the lower root of u S_2^2 - 2 S_2 + u >= 0, not u, which recovers the
factor of two Review 102 lost. Theorem L: blocking with a product kernel keeps reflection positivity, which
discharges the positivity hypothesis of Reviews 101 and 102. The other hypothesis, that the blocked weight
has a transfer operator at all, still stands. No status changes; the checked homogeneous endpoint stays at
beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review103"
TARGETS = ROOT / "docs" / "REVIEW103-REPLAY-TARGETS.md"
PINS = {
    BOX / "sharp103.py": "2f8016147ec0c095a5eb89d137881419902c508e6844d0501063713eb4adeab2",
    BOX / "sharp103.hbp": "76c1bee90149931e971090e1954dcbf7e8a570984fc9748c775b52523bf57921",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review103Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**SHARPENING AND A HYPOTHESIS DISCHARGED.**",
                      "shown to be able to fail",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "sharp103.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "sharp103.hbp").read_bytes())

    def test_P1_and_P2_values(self):
        lines = (BOX / "sharp103.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 6)
        self.assertIn("statement=THE_SHARP_BOUND_ON_S2_IS_THE_LOWER_ROOT_NOT_U"
                      "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=224"
                      "|sharper_than_review_102=217", lines[0])
        self.assertIn("statement=BLOCKING_WITH_A_PRODUCT_KERNEL_KEEPS_REFLECTION_POSITIVITY"
                      "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=96|broken=0"
                      "|discharges=THE_POSITIVITY_HYPOTHESIS_OF_REVIEWS_101_AND_102"
                      "|still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION", lines[1])
        self.assertIn("name=POSITIVE_SEMIDEFINITE_DECOMPOSITION_OF_REVIEW_98", lines[2])
        self.assertIn("R103_CONTROLS rejected=6/6", lines[3])
        self.assertIn("hypotheses_of_reviews_101_and_102=ONE_DISCHARGED_ONE_REMAINING", lines[4])
        self.assertIn("still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION",
                      lines[4])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[5])

    def test_N1_negative_controls(self):
        cases = (
            ('need(theorem_k(a, b, p, 64, sn), "Theorem K failed")',
             'need(not theorem_k(a, b, p, 64, sn), "Theorem K failed")',
             "ArithmeticError: Theorem K failed"),
            ("return un*sn*sn*sd + un*sd*sd*sd <= 2*sn*sd*sd*ud",
             "return un*sn*sn*sd + un*sd*sd*sd >= 2*sn*sd*sd*ud",
             "ArithmeticError: Theorem K failed"),
            ('need(broken == 0, "blocking broke reflection positivity")',
             'need(broken != 0, "blocking broke reflection positivity")',
             "ArithmeticError: blocking broke reflection positivity"),
            ("V = (v0,)+left+(vm,)+tuple(reversed(right))", "V = (v0,)+left+(vm,)+tuple(right)",
             "ArithmeticError: the fine weight is not reflection positive"),
            ("need(T % 2 == 0 and T >= 4", "need(T % 2 == 1 and T >= 4",
             "ArithmeticError: the ring is too short to reflect"),
            ("if a < 0:\n            return None", "if a < -1000000:\n            return None",
             "ArithmeticError: Theorem K failed"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: a box number below zero"),
        )
        source = (BOX / "sharp103.py").read_text()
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
