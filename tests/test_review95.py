"""Review 95: replay of the integer certificates, frozen targets, and controls.

Certificates for the polynomial cores of the inequalities of Reviews 82 and 89. They cover those cores only:
the reductions from each lemma to its core, and every other estimate in the chain, are not covered. The program
uses integer arithmetic and no solver. No status changes; the checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review95"
TARGETS = ROOT / "docs" / "REVIEW95-REPLAY-TARGETS.md"
PINS = {BOX / "certify95.py": "84ca750880f7af0a9c4d948e3993b259899b110efe676b9d98284a350d0778e2", BOX / "certify95.hbp": "a6c92dbd898ed113fdabd42f1dc8b63699b530ae24cdab881bdc9661b4d6a8cf"}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review95Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction", "**CERTIFICATES.**",
                      "stays at **\u03b2 \u2264 17/50**", "integer arithmetic only and no solver"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "certify95.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "certify95.hbp").read_bytes())

    def test_P1_to_P5_values(self):
        lines = (BOX / "certify95.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("|check=POLYNOMIAL_IDENTITY_OVER_Z|monomials=4|difference=0|", lines[0])
        self.assertIn("|with=m=1+k,rho=my+s|expansion=my^2k+2mys+s^2|negative_coefficients=0|", lines[1])
        self.assertIn("|check=BERNSTEIN_ON_[0,1]^2|degrees=5,1|smallest_coefficient=1452940350|negative=0|", lines[2])
        self.assertIn("|check=BERNSTEIN_ON_[0,1]|degree=3|smallest_coefficient=500000|negative=0|", lines[3])
        self.assertIn("|check=POLYNOMIAL_IDENTITY_OVER_Z|difference=0|", lines[4])
        self.assertIn("|rejected=8/8|", lines[5])
        self.assertIn("|certificates=INTEGER_ARITHMETIC_ONLY|solver=NONE|", lines[6])
        self.assertIn("|continuum_mass_gap=OPEN|", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ("scale(mul(add(b, neg(a)), add(one, neg(mul(a, b)))), 2)", "scale(mul(add(b, neg(a)), add(one, neg(mul(a, b)))), 3)",
             "ArithmeticError: Lemma 1 identity"),
            ("def lemma4_polynomial(top=3, cap=1053, tau=29):", "def lemma4_polynomial(top=3, cap=1053, tau=28):",
             "ArithmeticError: Lemma 4 Bernstein"),
            ("def lemma2_polynomial(ell=27725, slope=377):", "def lemma2_polynomial(ell=27000, slope=377):",
             "ArithmeticError: Lemma 2 Bernstein"),
            ("        for k in itertools.product(*[range(e[i], d[i]+1) for i in range(n)]):",
             "        for k in itertools.product(*[range(e[i], d[i]) for i in range(n)]):",
             "ArithmeticError: controls"),
            ("    left = add(scale(mul(mul(rho, rho), add(one, mul(m, mul(y, y)))), 2),",
             "    left = add(scale(mul(mul(rho, rho), add(one, mul(m, mul(y, y)))), 3),",
             "ArithmeticError: Lemma 3 identity"),
        )
        source = (BOX / "certify95.py").read_text()
        for old, new, reason in cases:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as tmp:
                self.assertEqual(source.count(old), 1, old)
                path = pathlib.Path(tmp) / "certify95.py"
                path.write_text(source.replace(old, new))
                out = run(path, True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
