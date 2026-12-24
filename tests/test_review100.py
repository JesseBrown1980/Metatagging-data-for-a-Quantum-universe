"""Review 100: replay of the check that corrects Review 99, with controls.

Theorem G: the procedure of Review 97 returns the box number of the fitted model exactly, and does not
depend on the reference. Review 99's Corollary F2 is withdrawn: a local action has no free constant. The
landing reading of Review 97 stays withdrawn, now because nothing bounds the model's box-number error.
Corollary F1 of Review 99 and Theorem E of Review 97 stand. No status changes; the checked homogeneous
endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review100"
TARGETS = ROOT / "docs" / "REVIEW100-REPLAY-TARGETS.md"
PINS = {
    BOX / "model100.py": "ef728a93a9dda58ac7e9b18a3c4e464b745bad60a270fbc747eb96e13d2329e5",
    BOX / "model100.hbp": "b46dcb5e34744da3b56e42321524880844357c2c0498368a54565ad65ba69ed4",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


class Review100Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**CORRECTION OF A CORRECTION.**",
                      "stays withdrawn",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "model100.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "model100.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "model100.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 8)
        self.assertIn("statement=THE_PROCEDURE_RETURNS_THE_BOX_NUMBER_OF_THE_MODEL_EXACTLY"
                      "|evidence=PROVED_AND_CHECKED_IN_MODEL|cases=432"
                      "|independent_of_the_reference=288|free_constants=NONE", lines[0])
        self.assertIn("statement=COROLLARY_F2_OF_REVIEW_99_IS_WITHDRAWN", lines[1])
        self.assertIn("|fitted_on_a_local_expectation=36|off_by_more_than_one_per_cent=16", lines[2])
        self.assertIn("statement=THE_LANDING_READING_OF_REVIEW_97_STAYS_WITHDRAWN"
                      "|reason=NOTHING_BOUNDS_THE_BOX_NUMBER_ERROR_OF_THE_MODEL"
                      "|not=THE_REVIEW_99_REASON", lines[3])
        self.assertIn("statement=COROLLARY_F1_OF_REVIEW_99_STANDS"
                      "|loss_tables_of_reviews_94_and_97=UNAFFECTED"
                      "|theorem_E_of_review_97=UNAFFECTED", lines[4])
        self.assertIn("R100_CONTROLS rejected=6/6", lines[5])
        self.assertIn("corrects=REVIEW_99_COROLLARY_F2|restores=THE_PRECISE_STATUS_OF_REVIEW_97", lines[6])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[7])

    def test_N1_negative_controls(self):
        cases = (
            ('need(procedure[0]*model[1] == procedure[1]*model[0], "Theorem G fails")',
             'need(procedure[0]*model[1] != procedure[1]*model[0], "Theorem G fails")',
             "ArithmeticError: Theorem G fails"),
            ("am2 = cut((sm2, sr2))", "am2 = cut((sm2, sr4))", "ArithmeticError: Theorem G fails"),
            ("model = cut((raised(sm2, 2), sm4))", "model = cut((raised(sm4, 2), sm2))",
             "ArithmeticError: Theorem G fails"),
            ('need(first[0]*procedure[1] == first[1]*procedure[0],',
             'need(first[0]*procedure[1] != first[1]*procedure[0],',
             "ArithmeticError: the procedure moved with the reference"),
            ("expE = cut((raised(sr2, 2), sr4))", "expE = cut((raised(sr4, 2), sr2))",
             "ArithmeticError: Theorem G fails"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: Lemma 1 on the short torus"),
        )
        source = (BOX / "model100.py").read_text()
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
