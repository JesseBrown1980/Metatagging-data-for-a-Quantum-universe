"""Review 104: replay of the weakened hypothesis and the correction of Corollary H2, with controls.

Corollary H2 of Review 101 claimed a bound on the logarithms gives the order of quadratic forms. That is
false - the exponential is not operator monotone - and it is withdrawn. What it gives, by Weyl, is the
TWO-SIDED eigenvalue comparison, which is the only thing Theorems H, J and K ever use. The hypothesis is
strictly weaker and no conclusion changes. One control drops the lower side of the comparison and shows
Theorem H then fails, so the two-sidedness is certified. No status changes; the checked homogeneous
endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review104"
TARGETS = ROOT / "docs" / "REVIEW104-REPLAY-TARGETS.md"
PINS = {
    BOX / "weaker104.py": "16b99c5f5080253f17c9f962c5006a7cbcb9621ffb09206d50df4e22d503b597",
    BOX / "weaker104.hbp": "ee28a63fc8f9375fa9af7866200dc916e422123ee5008b5e52133b1653a72a33",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review104Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**CORRECTION AND WEAKENING.**",
                      "the two-sidedness is therefore certified",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "weaker104.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "weaker104.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "weaker104.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("statement=THE_EIGENVALUE_COMPARISON_IS_STRICTLY_WEAKER_THAN_THE_ORDER_OF_QUADRATIC_FORMS"
                      "|evidence=PROVED_AND_CERTIFIED|identical_spectra_pairs=4|neither_order_holds=4",
                      lines[0])
        self.assertIn("statement=THEOREMS_H_AND_J_HOLD_UNDER_THE_EIGENVALUE_COMPARISON_ALONE"
                      "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=1185|violations=0"
                      "|cases_where_the_order_of_quadratic_forms_fails=869", lines[1])
        self.assertIn("statement=COROLLARY_H2_OF_REVIEW_101_IS_CORRECTED", lines[2])
        self.assertIn("reason=THE_EXPONENTIAL_IS_NOT_OPERATOR_MONOTONE", lines[2])
        self.assertIn("conclusions_of_reviews_101_102_103=UNCHANGED", lines[2])
        self.assertIn("statement=ONLY_THE_SPREAD_OF_THE_LOGARITHM_DIFFERENCE_MATTERS_NOT_ITS_NORM", lines[3])
        self.assertIn("R104_CONTROLS rejected=6/6", lines[4])
        self.assertIn("corrects=COROLLARY_H2_OF_REVIEW_101", lines[5])
        self.assertIn("strengthens=THEOREMS_H_J_K_BY_A_WEAKER_HYPOTHESIS", lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(theorem_h(a, b, p, GRID), "Theorem H failed under the weaker hypothesis")',
             'need(not theorem_h(a, b, p, GRID), "Theorem H failed under the weaker hypothesis")',
             "ArithmeticError: Theorem H failed under the weaker hypothesis"),
            ('need(theorem_j(a, b, p, GRID), "Theorem J failed under the weaker hypothesis")',
             'need(not theorem_j(a, b, p, GRID), "Theorem J failed under the weaker hypothesis")',
             "ArithmeticError: Theorem J failed under the weaker hypothesis"),
            ("return all((q-p)*y <= q*x <= (q+p)*y for x, y in zip(ea, eb))",
             "return all(q*x <= (q+p)*y for x, y in zip(ea, eb))",
             "ArithmeticError: Theorem H failed under the weaker hypothesis"),
            ('need(characteristic(a) == characteristic(b), "the two matrices have different spectra")',
             'need(characteristic(a) != characteristic(b), "the two matrices have different spectra")',
             "ArithmeticError: the two matrices have different spectra"),
            ('need(not semidefinite(difference(b, a)), "the order of quadratic forms holds one way")',
             'need(semidefinite(difference(b, a)), "the order of quadratic forms holds one way")',
             "ArithmeticError: the order of quadratic forms holds one way"),
            ("return an*bd*raised(q-p, 4) <= raised(q+p, 4)*bn*ad",
             "return an*bd*raised(q+p, 4) <= raised(q-p, 4)*bn*ad",
             "ArithmeticError: Theorem H failed under the weaker hypothesis"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: a box number below zero"),
        )
        source = (BOX / "weaker104.py").read_text()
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
