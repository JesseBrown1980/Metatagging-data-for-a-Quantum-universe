"""Review 115: replay of the blind-certificate audit, with controls.

A SECOND AUDIT RESULT, companion to Review 113.  Review 113 gave the test for a CONTROL - it is vacuous
if it fires on untampered input.  This one gives the test for a CERTIFICATE:

    A CERTIFICATE IS BLIND IF ITS VERDICT DOES NOT MOVE WHEN THE THING IT WITNESSES MOVES.

G1 closes the item Review 114 left queued: its determinant was computed by cofactor expansion and
flattening the alternating sign changed no verdict, because every verdict there was decided at order
two.  Cross-checked against the Leibniz expansion over permutations, which shares no code with the
recursion, the flattened sign is caught 58 of 60 times against 0 of any before.

G2.  Review 97 prints routes=2 for a statement about the gap between the ARITHMETIC and the GEOMETRIC
mean.  The second route never reads the geometric mean: over 150 pairs, corrupting it moved the first
verdict 43 times and the second 0 times.

G3.  Review 102 prints instances=851 for Lemma J0.  What it checks is trace log-convexity, true for
EVERY real symmetric matrix by Cauchy-Schwarz at even powers, and it passed on all 150 instances here
including the 150 where the hypothesis it claims to witness fails.

NO THEOREM IS WITHDRAWN.  Lemma J0 is TRUE and Review 97's identity is CORRECT.  Only the evidence is
at issue, and no frozen receipt is rewritten.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review115"
TARGETS = ROOT / "docs" / "REVIEW115-REPLAY-TARGETS.md"
PINS = {
    BOX / "blind115.py": "ec918bf7af3f7f3655d7d5e475a15a1fb6d0484a775d9d658be3884a4efa165d",
    BOX / "blind115.hbp": "d4b765b64613d7caecddd7aa2acc9458885a0540af46fba51b7d0114073927ae",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review115Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("**AUDIT RESULT**",
                      "By an adversarial agent review",
                      "**no theorem is withdrawn**",
                      "**Lemma J0 is true**",
                      "what those receipts mean",
                      "does not advance the open question",
                      "no division operator and no rational-number library",
                      "all eight caught"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "blind115.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "blind115.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "blind115.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 6)
        self.assertIn("R115_G1 statement=THE_DETERMINANT_RECURSION_IS_MADE_LOAD_BEARING", lines[0])
        self.assertIn("queued_by=YM4-REPAIRS-R114", lines[0])
        self.assertIn("remedy=LEIBNIZ_EXPANSION_OVER_PERMUTATIONS", lines[0])
        self.assertIn("matrices_cross_checked=60|routes_agree=ALWAYS", lines[0])
        self.assertIn("flattened_sign_caught=58_of_60|before_this_it_was_caught=0_of_ANY", lines[0])
        self.assertIn("R115_G2 statement="
                      "THE_SECOND_ROUTE_OF_REVIEW_97_NEVER_READS_THE_GEOMETRIC_MEAN", lines[1])
        self.assertIn("pairs=150|first_route_verdict_moved=43|second_route_verdict_moved=0",
                      lines[1])
        self.assertIn("so_routes=2_IS_NOT_TWO_CONFIRMATIONS_OF_THE_STATED_CLAIM", lines[1])
        self.assertIn("the_identity_itself_is_NOT_in_question=YES", lines[1])
        self.assertIn("R115_G3 statement=THE_LEMMA_J0_CHECK_HOLDS_FOR_EVERY_SYMMETRIC_MATRIX",
                      lines[2])
        self.assertIn("why_universal=CAUCHY_SCHWARZ_ON_THE_EIGENVALUES_AT_EVEN_POWERS", lines[2])
        self.assertIn("instances=150|passed=150", lines[2])
        self.assertIn("and_the_check_still_passed_on_all_of_them=YES", lines[2])
        self.assertIn("lemma_J0_itself_is_TRUE=YES", lines[2])
        self.assertIn("R115_G0 statement=A_CERTIFICATE_IS_BLIND_IF_ITS_VERDICT_DOES_NOT_MOVE", lines[3])
        self.assertIn("companion_to=THE_VACUOUS_CONTROL_TEST_OF_YM4-CONTROLS-R113", lines[3])
        self.assertIn("R115_CONTROLS", lines[4])
        self.assertIn("rejected=8/8", lines[4])
        self.assertIn("class=AUDIT_RESULT|node=YM4-BLIND-R115", lines[5])
        self.assertIn("withdraws=NO_THEOREM|lemma_J0_is_TRUE|review_97_identity_is_CORRECT",
                      lines[5])
        self.assertIn("closes=THE_ITEM_YM4-REPAIRS-R114_LEFT_QUEUED", lines[5])
        self.assertIn("R94_stays=CONDITIONAL|R89_stays=CONDITIONAL", lines[5])
        self.assertIn("checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[5])

    def test_N1_negative_controls(self):
        cases = (
            ("        sign = 1 if (flatten or j % 2 == 0) else -1", "        sign = 1",
             "ArithmeticError: the two determinant routes disagree"),
            ("    need(flat_caught*10 >= PERM_CASES*9,", "    need(flat_caught*10 >= PERM_CASES*20,",
             "ArithmeticError: the self-check rarely catches the flattened sign"),
            ("    need(two_moved == 0,", "    need(two_moved > 0,",
             "ArithmeticError: the second route did move when the geometric mean was corrupted"),
            ("    need(one_moved > 0,", "    need(one_moved == 0,",
             "ArithmeticError: the first route never moved either"),
            ("        bound = (am4[0]*true[0], am4[1]*true[1])",
             "        bound = (am4[0]*true[0], am4[1]*true[1]+1)",
             "ArithmeticError: the second route does not hold on its own construction"),
            ("    return b2*b6 >= b4*b4 and b4*b8 >= b6*b6",
             "    return b2*b6 >= b4*b4 and b4*b8 > b6*b6*1000",
             "ArithmeticError: the trace sequence is not log convex"),
            ("    return sum(x*x for x in rest) <= a*sum(rest)",
             "    return sum(x*x for x in rest) >= a*sum(rest)",
             "ArithmeticError: Lemma J0 failed against the largest eigenvalue"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: controls"),
        )
        source = (BOX / "blind115.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "blind115.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "blind115.hbp"
            bad.write_bytes((BOX / "blind115.hbp").read_bytes().replace(b"moved=0", b"moved=1"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "blind115.hbp"])
            rejected += 1
        self.assertEqual(rejected, 9)
        print("R115_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
