"""Review 102: replay of the multiplicative bound, with controls.

Theorem J: if (1-d) B <= A <= (1+d) B then exp(e_A) <= (1 + r^2 (exp(e_B) - 1))^2, so the box-number error
of a fitted model is proportional to the box number rather than added to it, and the admissible distance
grows as the box number falls. Theorem J does NOT supersede Theorem H of Review 101: both are proved, both
are checked on every instance, and which is tighter depends on the regime. No status changes; the checked
homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review102"
TARGETS = ROOT / "docs" / "REVIEW102-REPLAY-TARGETS.md"
PINS = {
    BOX / "tight102.py": "395084d0b5a5898a1146e1ff3a2cecadc809c334cd46c1bacb1a3076b0a7100c",
    BOX / "tight102.hbp": "dc893df8b11cacbb339a94e712f2cc054e1b3bc7696bef95afb273ec33e922bb",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review102Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**MULTIPLICATIVE BOUND.**",
                      "Theorem J is not always better",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "tight102.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "tight102.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "tight102.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("statement=THE_BOX_NUMBER_ERROR_IS_PROPORTIONAL_TO_THE_BOX_NUMBER"
                      "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=851|violations=0"
                      "|eigenvalues=NONE", lines[0])
        self.assertIn("statement=THE_TRACE_SEQUENCE_IS_LOG_CONVEX_SO_S4_IS_AT_MOST_S2"
                      "|evidence=PROVED_AND_CHECKED|instances=851", lines[1])
        self.assertIn("both_hold=851|generic_J_tighter=108_of_402|gapped_J_tighter=246_of_449"
                      "|small_box_number_J_tighter=313_of_377", lines[2])
        self.assertIn("statement=THE_ADMISSIBLE_RELATIVE_DISTANCE_GROWS_AS_THE_MODEL_BOX_NUMBER_FALLS"
                      "|opposite_of=THEOREM_H", lines[3])
        self.assertIn("R102_CONTROLS rejected=6/6", lines[4])
        self.assertIn("replaces=THE_ADDITIVE_BOUND_OF_REVIEW_101", lines[5])
        self.assertIn("still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION",
                      lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(theorem_j(a, b, p, GRID), "Theorem J failed")',
             'need(not theorem_j(a, b, p, GRID), "Theorem J failed")',
             "ArithmeticError: Theorem J failed"),
            ("return raised(a2, 2)*raised(q-p, 4)*raised(b4, 2) <= a4*raised(inner, 2)",
             "return raised(a2, 2)*raised(q+p, 4)*raised(b4, 2) <= a4*raised(inner, 2)",
             "ArithmeticError: Theorem J failed"),
            ("return b2*b6 >= b4*b4 and b4*b8 >= b6*b6", "return b2*b6 <= b4*b4 and b4*b8 >= b6*b6",
             "ArithmeticError: the trace sequence is not log-convex"),
            ("need(raised(t2, 2) >= t4", "need(raised(t2, 2) <= t4",
             "ArithmeticError: a box number below zero"),
            ('need(theorem_h(a, b, p, GRID), "Theorem H failed")',
             'need(not theorem_h(a, b, p, GRID), "Theorem H failed")',
             "ArithmeticError: Theorem H failed"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: a box number below zero"),
        )
        source = (BOX / "tight102.py").read_text()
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
