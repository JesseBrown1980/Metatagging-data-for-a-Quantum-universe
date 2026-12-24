"""Review 96: replay of the matrix-law checks, frozen targets, and controls.

The matrix steps around the polynomial cores of Review 95. Three of the six laws are checked on instances only
and are not proved here. No status changes; the checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review96"
TARGETS = ROOT / "docs" / "REVIEW96-REPLAY-TARGETS.md"
PINS = {BOX / "matrix96.py": "803ccbf5877bcee407be46f24f6d13b6b4e690c7533ddabf86d5221a284e90cb", BOX / "matrix96.hbp": "f69ebfb8f557c972e827aa10b84b41283de34d16ca85a03ee95aed837a1ff685"}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review96Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction", "**MATRIX LAWS.**",
                      "Instances are not a proof of a general law", "stays at **\u03b2 \u2264 17/50**"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "matrix96.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "matrix96.hbp").read_bytes())

    def test_P1_to_P6_values(self):
        lines = (BOX / "matrix96.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 10)
        self.assertIn("|evidence=CERTIFIED_PER_INSTANCE_BY_SYLVESTER|sizes=2,3,4,5|instances=240|", lines[0])
        self.assertIn("|evidence=CERTIFIED_PER_INSTANCE|denominators=CLEARED|orthogonality=EXACT|instances=180|", lines[1])
        self.assertIn("|evidence=CERTIFIED_PER_INSTANCE_BY_A_2x2_GRAM_DETERMINANT|instances=240|", lines[2])
        self.assertIn("|evidence=CHECKED_ON_INSTANCES|instances=1440|", lines[3])
        self.assertIn("|evidence=CHECKED_ON_INSTANCES|instances=714|", lines[4])
        self.assertIn("|evidence=CHECKED_ON_INSTANCES|core=AM_GM_CERTIFIED|instances=1350|", lines[5])
        self.assertIn("|evidence=CERTIFIED_POLYNOMIAL_IDENTITY|instances=500|", lines[6])
        self.assertIn("|rejected=6/6|", lines[7])
        self.assertIn("|integer_only=YES|division=NONE|solver=NONE|", lines[8])
        self.assertIn("|instances_are_not_a_proof=YES|", lines[9])
        self.assertIn("|continuum_mass_gap=OPEN|", lines[9])

    def test_N1_negative_controls(self):
        cases = (
            ("return all(d > 0 for d in minors(a))", "return all(d >= 0 for d in minors(a))",
             "ArithmeticError: controls"),
            ("need(determinant(g) >= 0, \"M2 Cauchy-Schwarz\")", "need(determinant(g) > 0, \"M2 Cauchy-Schwarz\")",
             "ArithmeticError: M2 Cauchy-Schwarz"),
            ("need(trace(power(t, ss*q)) <= trace(power(t, ss))**q, \"M3 power sums\")",
             "need(trace(power(t, ss*q)) >= trace(power(t, ss))**q, \"M3 power sums\")",
             "ArithmeticError: M3 power sums"),
            ("need(left >= two**(2*q-1), \"M4 Holder\")", "need(left <= two**(2*q-1), \"M4 Holder\")",
             "ArithmeticError: M4 Holder"),
            ("need(middle <= side, \"M5 trace convexity\")", "need(middle >= side, \"M5 trace convexity\")",
             "ArithmeticError: M5 trace convexity"),
        )
        source = (BOX / "matrix96.py").read_text()
        for old, new, reason in cases:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as tmp:
                self.assertEqual(source.count(old), 1, old)
                path = pathlib.Path(tmp) / "matrix96.py"
                path.write_text(source.replace(old, new))
                out = run(path, True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
