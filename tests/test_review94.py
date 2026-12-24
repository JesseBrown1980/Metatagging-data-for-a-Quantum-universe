"""Review 94: replay of the exactly solvable check, frozen targets, and controls.

CONDITIONAL NOTE on what is missing for the continuum mass gap: Lemma 1 (blocking keeps the partition function) and
Theorem D (landing criterion). It proves no case of the hypothesis H(l) and no mass gap. The model is an Ising ring
and has no gauge group. The checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review94"
TARGETS = ROOT / "docs" / "REVIEW94-REPLAY-TARGETS.md"
PINS = {BOX / "land94.py": "d5a78ebb67dc0493b77455b13e6ee60c3e05a02c4f597c195edcd67aa715597b", BOX / "land94.hbp": "ec9353c0de478b36919ad05fca56ce99dff9b968326c917b8e21ba87f12708b1"}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review94Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction", "**CONDITIONAL NOTE.**",
                      "It proves no case of H(\u2113) and no mass gap", "stays at **\u03b2 \u2264 17/50**"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "land94.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "land94.hbp").read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "land94.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 5)
        self.assertIn("|cases=96|blocking_keeps_the_partition_function=EXACT|violations=0|", lines[0])
        self.assertIn("|cases=192|exact_integer_comparison=YES|violations=0|equalities=2|strict=190|", lines[1])
        self.assertIn("|cases=144|holds=IDENTITY_NOT_INEQUALITY|proves_nothing_by_itself=YES|", lines[2])
        self.assertIn("|rejected=6/6|", lines[3])
        self.assertIn("|hypothesis_H(l)=OPEN|continuum_mass_gap=OPEN|", lines[4])

    def test_N1_negative_controls(self):
        cases = (
            ("for j in range(T):\n                w *= c+a*V[j]*s[j*b]", "for j in range(T-1):\n                w *= c+a*V[j]*s[j*b]",
             "ArithmeticError: Lemma 1 at b = 1"),
            ("return raised(2*q, n)+raised(2*p, n)", "return raised(2*q, n)+raised(2*p, n)+1", "ArithmeticError: Lemma 1 at b = 1"),
            ("    return left, right, left-right", "    return right, left, right-left", "ArithmeticError: Jensen at b = 1, T = 2"),
            ("mean = cut((mean[0], mean[1]*Z))", "mean = cut((mean[0], mean[1]*Z*2))", "ArithmeticError: Jensen at b = 1, T = 2"),
            ("left = box[0]*ref[1]*raised(d2, 2)*n4", "left = box[0]*ref[1]*raised(d2, 3)*n4", "ArithmeticError: identity at b = 1"),
        )
        source = (BOX / "land94.py").read_text()
        for old, new, reason in cases:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as tmp:
                self.assertEqual(source.count(old), 1, old)
                path = pathlib.Path(tmp) / "land94.py"
                path.write_text(source.replace(old, new))
                out = run(path, True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
