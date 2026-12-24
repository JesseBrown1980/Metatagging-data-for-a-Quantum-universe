"""Review 97: replay of the landing-cost check, frozen targets, and controls.

Theorem E: the loss of Theorem D of Review 94 is exactly the four-slice mean gap. Proved, and checked here
by exact integer arithmetic in the solvable model of Review 94. The measurement quoted in the note is
floating point and outside the certificate path. No status changes; the checked homogeneous endpoint stays
at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review97"
TARGETS = ROOT / "docs" / "REVIEW97-REPLAY-TARGETS.md"
PINS = {
    BOX / "gap97.py": "ee31241137e13bb50277764e65a5069cc0c6ddca1795b904210da83a68d6aba2",
    BOX / "gap97.hbp": "6240f3ad1ae270205a995e9f84151891a1587ea8dbdf3f89984a5d5d1d92c03a",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=1800)


class Review97Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**LANDING, EXACT COST.**",
                      "One spacing is not all spacings",
                      "floating point, outside the certificate path",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "gap97.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "gap97.hbp").read_bytes())

    def test_P1_to_P6_values(self):
        lines = (BOX / "gap97.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 9)
        self.assertIn("statement=BOX_NUMBER_EQUALS_REFERENCE_PLUS_TWO_MEANS|evidence=PROVED_AND_CHECKED_IN_MODEL"
                      "|cases=96|routes=2", lines[0])
        self.assertIn("statement=THEOREM_D_LOSS_IS_THE_FOUR_SLICE_MEAN_GAP|evidence=PROVED_AND_CHECKED_IN_MODEL"
                      "|cases=96|equalities=1|strict=95", lines[1])
        self.assertIn("statement=TWO_SLICE_TORUS_USED_EXACTLY|evidence=PROVED", lines[2])
        self.assertIn("|shifts=8", lines[3])
        self.assertIn("|zeros=12", lines[4])
        self.assertIn("over_one_per_cent=93|over_one_tenth=82|over_a_factor_of_two=0", lines[5])
        self.assertIn("model_counts_are_not_evidence_about_yang_mills=YES", lines[5])
        self.assertIn("R97_CONTROLS rejected=6/6", lines[6])
        self.assertIn("integer_only=YES|division=NONE|geometric_mean=NEVER_FORMED"
                      "|model=ISING_RING_NOT_YANG_MILLS", lines[7])
        self.assertIn("no_status_change=YES|continuum_mass_gap=OPEN", lines[8])

    def test_N1_negative_controls(self):
        cases = (
            ("left >= right, left == right\n\n    def bound_holds",
             "left > right, left == right\n\n    def bound_holds",
             "ArithmeticError: arithmetic mean below geometric mean"),
            ("need(sw4 == ring(tall*b, q, p)*den4", "need(sw4 == ring(tall*b+1, q, p)*den4",
             "ArithmeticError: Lemma 1 on the tall torus"),
            ("return left == right\n\n    def loss_above", "return left != right\n\n    def loss_above",
             "ArithmeticError: the loss is not the mean gap"),
            ("return self.true[0]*self.bound_den*self.am4[0] == self.true[1]*self.bound_num*self.am4[1]",
             "return self.true[0]*self.bound_den*self.am4[1] == self.true[1]*self.bound_num*self.am4[0]",
             "ArithmeticError: the exact identity fails"),
            ("return out, raised(2*c, T)", "return out, raised(2*c, T+1)",
             "ArithmeticError: Lemma 1 on the short torus"),
            ("Landing(b, q, p, c, a, k*Q, k*P)", "Landing(b, q, p, c, a, k*Q, P)",
             "ArithmeticError: the loss moved when D was shifted"),
            ("Landing(b, q, p, 1, 0, Q, 0).loss_power()", "Landing(b, q, p, 1, 0, Q, 1).loss_power()",
             "ArithmeticError: a constant ratio still lost something"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: Lemma 1 on the short torus"),
            ("gn *= raised(w4[V], self.weights[V])", "gn *= raised(w4[V], self.weights[V]+1)",
             "ArithmeticError: arithmetic mean below geometric mean"),
        )
        source = (BOX / "gap97.py").read_text()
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
