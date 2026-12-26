"""Review 120: replay of the volume scaling, the wall, and the law.

D1.  alpha_max^2 N is constant.  By exact integer bisection on Review 105's own 10^-6 grid, as N runs 48,
192, 768, 3072 the largest admissible alpha halves each time N quadruples and the product holds at
3779.15, with a spread of exactly two steps of that grid.  The m = 1 term carries 99.02 % of the sum.

D2.  The budget is empty at N = 3780.  Review 107's slice carries N = 192; a slice of side 11 does not fit.

D3.  The law is alpha proportional to N^{-1/2} -- the same exponent Review 118 reaches from the norm of the
vacuum-to-level-4 block.  The gain over the triangle inequality is sqrt(N) in place of N.

D4.  Review 105's headline, that the requirement no longer carries N at all, is withdrawn.  Theorems R and
S and the budget's arithmetic are untouched.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review120"
TARGETS = ROOT / "docs" / "REVIEW120-REPLAY-TARGETS.md"
PINS = {
    BOX / "volume120.py": "cbb5e9e6555162d2908d908316fbeb0e2f4b4eaa3e24e959a6f19ba4c5bebdc5",
    BOX / "volume120.hbp": "5ebeee282fa0d7d33a4b6f622ac78b0a86b27ebd20164d8138f01b4f5ccb1317",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review120Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['**CORRECTION OF A HEADLINE**', 'By an adversarial agent review', 'Theorems R and S of Review 105 and the arithmetic of its budget are untouched', 'what is withdrawn is a statement about the budget and not the budget', 'the gain over the triangle inequality is the square root of the volume', 'does not advance the open question', 'No division operator and no rational-number library', 'One mutation is recorded as non-discriminating']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "volume120.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "volume120.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "volume120.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 26)
        for piece in ['D1|N=48|alpha_max=8.873130|alpha_max^2_times_N=3779.15', 'D1|N=192|alpha_max=4.436565|alpha_max^2_times_N=3779.15', 'D1|N=3072|alpha_max=1.109141|alpha_max^2_times_N=3779.15', 'D1|review_105_receipt_alpha_at_N=192|reproduced=4.436565|spread_of_the_product_x10^6=1703|two_steps_of_the_alpha_grid_x10^6=1703', 'D1|the_budget_fixes=ALPHA_TO_THE_T_TIMES_N|at_the_frozen_T=2|that_is=ALPHA_SQUARED_TIMES_N', 'D1|m=1_term_share_of_the_level_sum_x10^6=990227|levels_summed=4', 'D2|largest_volume_with_alpha_at_least_one=3779|budget_empty_from=3780|review_107_slice=192|margin_in_volume=19', 'D2|smallest_slice_side_with_an_empty_budget=11|its_N=3993', 'D3|volume_ratio=64|alpha_ratio=8|square_root_of_the_volume_ratio=8|law=ALPHA_PROPORTIONAL_TO_N_TO_THE_MINUS_ONE_HALF', 'D3|review_118_B4_reaches_the_same_exponent_from_the_norm_of_the_block=SQRT_N|two_independent_routes=AGREE', 'D4|review_105_claim_the_requirement_no_longer_carries_N_at_all=WITHDRAWN', 'D4|theorems_R_and_S_of_review_105=UNTOUCHED|the_budget_arithmetic=UNTOUCHED', 'REVIEW120|controls=8|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW120|alpha_squared_times_N=CONSTANT|budget_empty_from_N=3780|law=N_TO_THE_MINUS_ONE_HALF|review_105_headline=WITHDRAWN')

    def test_negative_controls(self):
        cases = [('RECEIPT_ALPHA = 4436565', 'RECEIPT_ALPHA = 4436566', "ArithmeticError: the bisection does not reproduce Review 105's own receipt value"), ('need(lo + 1 == 3780', 'need(lo + 1 == 3781', 'ArithmeticError: the budget empties at a volume other than 3780'), ('need(first[1]//last[1] == 8', 'need(first[1]//last[1] == 64', 'ArithmeticError: alpha does not fall by the square root of the volume ratio'), ('SEPARATION = 2', 'SEPARATION = 1', 'ArithmeticError: alpha does not halve when N quadruples at N = 192'), ('BUDGET = (19803, GRID)', 'BUDGET = (19903, GRID)', 'ArithmeticError: the product alpha^2 N moves by more than two steps of the alpha grid'), ('    lhs = level_sum(CONSTANT, n, alpha_num, GRID, BETA[0], BETA[1], SEPARATION, 1, LEVELS)', '    lhs = level_sum(CONSTANT, n, alpha_num, GRID, BETA[0], BETA[1], SEPARATION, 1, 1)', 'ArithmeticError: the product alpha^2 N moves by more than two steps of the alpha grid')]
        source = (BOX / "volume120.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "volume120.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "volume120.hbp"
            bad.write_bytes((BOX / "volume120.hbp").read_bytes().replace(b'budget_empty_from=3780', b'budget_empty_from=3781'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "volume120.hbp"])
            rejected += 1
        self.assertEqual(rejected, 7)
        print("R120_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
