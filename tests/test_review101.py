"""Review 101: replay of the error bound, with controls.

Theorem H: if (1-d) B <= A <= (1+d) B then the box numbers differ by at most 8d/(1-d), with no factor of
the volume. This answers the question Review 100 left open. The order of quadratic forms is certified by
the decomposition of Review 98; no eigenvalues are computed anywhere. No status changes; the checked
homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review101"
TARGETS = ROOT / "docs" / "REVIEW101-REPLAY-TARGETS.md"
PINS = {
    BOX / "bound101.py": "f8d54ee34470e474f691efd405a073056c5c698c66056b0f5cc233cc6ca1da84",
    BOX / "bound101.hbp": "ae05fb5ae962ecde4299d621b5f8810dac10223afb964abe348be678ffaaecdd",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review101Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**ERROR BOUND.**",
                      "does not grow with the volume",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "bound101.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "bound101.hbp").read_bytes())

    def test_P1_to_P3_values(self):
        lines = (BOX / "bound101.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("statement=THE_BOX_NUMBER_ERROR_IS_BOUNDED_BY_THE_RELATIVE_OPERATOR_DISTANCE"
                      "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=168|trace_bounds=672"
                      "|largest_distance_needed=62/64|no_volume_factor=YES", lines[0])
        self.assertIn("|cases_within_one_eighth=118_of_168", lines[1])
        self.assertIn("statement=EVERY_BOX_NUMBER_OF_A_SYMMETRIC_OPERATOR_IS_AT_LEAST_ZERO"
                      "|evidence=CAUCHY_SCHWARZ_ON_THE_SQUARED_EIGENVALUES|checked_on=168_PAIRS", lines[2])
        self.assertIn("name=POSITIVE_SEMIDEFINITE_DECOMPOSITION_OF_REVIEW_98"
                      "|used_for=THE_ORDER_OF_QUADRATIC_FORMS|division=NONE|solver=NONE|eigenvalues=NONE",
                      lines[3])
        self.assertIn("R101_CONTROLS rejected=6/6", lines[4])
        self.assertIn("needs=A_TIME_LOCAL_TRANSFER_REPRESENTATION_AND_POSITIVITY", lines[5])
        self.assertIn("still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION",
                      lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(up and down, "Theorem H failed")', 'need(up and not down, "Theorem H failed")',
             "ArithmeticError: Theorem H failed"),
            ("up = an*bd*raised(q-p, 4) <= raised(q+p, 4)*bn*ad",
             "up = an*bd*raised(q+p, 4) <= raised(q-p, 4)*bn*ad",
             "ArithmeticError: Theorem H failed"),
            ("return raised(t2, 2), t4", "return raised(t2, 2), t4*t4",
             "ArithmeticError: a box number below one"),
            ("if a < 0:\n            return None", "if a < -1000000:\n            return None",
             "ArithmeticError: a trace bound failed"),
            ('need(trace_bounds(a, b, p, GRID, k), "a trace bound failed")',
             'need(not trace_bounds(a, b, p, GRID, k), "a trace bound failed")',
             "ArithmeticError: a trace bound failed"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: a box number below one"),
        )
        source = (BOX / "bound101.py").read_text()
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
