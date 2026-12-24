"""Review 98: replay of the certificates for the three laws Review 96 could only check, with controls.

M5 is proved outright by a sum-of-squares identity, and for every real symmetric T, which is weaker than the
hypothesis Review 96 assumed; only an even first exponent is covered. M3 and M4 are proved in the note and
carried by per-instance integer certificates. No status changes; the checked homogeneous endpoint stays at
beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review98"
TARGETS = ROOT / "docs" / "REVIEW98-REPLAY-TARGETS.md"
PINS = {
    BOX / "laws98.py": "a90079435865c75b7d3812ca9fd339270378216abe659b5c7ab63687e8c13d06",
    BOX / "laws98.hbp": "43c42fc6edbe7524565e49726c2030a50fe4cc8c46a91e519419dbdd244d360d",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review98Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**LAWS CLOSED.**",
                      "an odd first exponent is not covered",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "laws98.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "laws98.hbp").read_bytes())

    def test_L1_to_L3_values(self):
        lines = (BOX / "laws98.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("law=M5_TRACE_CONVEXITY|was=CHECKED_ON_INSTANCES|now=PROVED"
                      "|evidence=SUM_OF_SQUARES_IDENTITY|first_exponent=EVEN_ONLY"
                      "|positive_semidefiniteness_of_T=NOT_NEEDED|instances=1000|violations=0", lines[0])
        self.assertIn("law=M3_POWER_SUMS|was=CHECKED_ON_INSTANCES|now=CERTIFIED_PER_INSTANCE"
                      "|evidence=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION|instances=200"
                      "|chain_steps=600|violations=0", lines[1])
        self.assertIn("law=M4_HOLDER|was=CHECKED_ON_INSTANCES|now=CERTIFIED"
                      "|evidence=TANGENT_LINE_POSITIVE_COEFFICIENT_IDENTITY|exponents=3,5,7,9,11"
                      "|smallest_coefficient=1|instances=400|violations=0", lines[2])
        self.assertIn("name=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION", lines[3])
        self.assertIn("R98_CONTROLS rejected=7/7", lines[4])
        self.assertIn("three_laws_of_R96_closed=M3,M4,M5|M5_even_first_exponent_only=YES", lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(left == right, "the sum-of-squares identity failed")',
             'need(left != right, "the sum-of-squares identity failed")',
             "ArithmeticError: the sum-of-squares identity failed"),
            ("g, rest = 2*m, 2*p-2*m", "g, rest = 2*m+1, 2*p-2*m-1",
             "ArithmeticError: the sum-of-squares identity failed"),
            ("need(total == scale*trace(product(p, q))", "need(total == scale*trace(product(q, q))",
             "ArithmeticError: the decomposition does not reproduce the trace"),
            ("out = [(c*a, u) for c, u in out]", "out = [(c, u) for c, u in out]",
             "ArithmeticError: the decomposition does not reproduce the trace"),
            ("gap = difference(times(identity(n), t), a)", "gap = difference(a, times(identity(n), t))",
             "ArithmeticError: Tr A times the identity does not dominate A"),
            ("need(poly and min(poly.values()) > 0", "need(poly and min(poly.values()) < 0",
             "ArithmeticError: a coefficient of the quotient is not positive"),
            ("need(left == (u-m)*(u-m)*evaluate(poly, u, m)", "need(left == (u-m)*evaluate(poly, u, m)",
             "ArithmeticError: the tangent identity failed"),
            ("n = sum(v*v for v in x)", "n = sum(v for v in x)",
             "ArithmeticError: the weighted identity failed"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: the power-sum law failed"),
        )
        source = (BOX / "laws98.py").read_text()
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
