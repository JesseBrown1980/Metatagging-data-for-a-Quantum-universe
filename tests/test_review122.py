"""Review 122: replay of the corrected allowance, the graded head with one tail block, and the budget.

F1.  Review 118's figure of 19 for Lemma V1's gain IS WITHDRAWN FOR 52.  Review 106 sets LEVELS = 3 and
loops over range(LEVELS+1), so its highest level is THREE and the band width it needs is 3! = 6, not
4! = 24.  The 19 came from a four-level run Review 106 never performs.  The chain is 340, then 77, then 52.

F2.  The grading is not lost above level five; it becomes a GRADED HEAD plus ONE TAIL BLOCK.  The levels
above the head need not be separated from each other, only from the head.  One inequality on the
coefficients, c_(a+b) c_0 <= c_a c_b, certified for every pair with a + b at most 192, gives both extremes
for every partition and hence the whole tail inside (0, beta^(L+1)].  The tail is strictly below level L
exactly when L! beta < 1, which at beta = 1/439 holds to L = 5.

F3.  THEOREM S DOES NOT NEED THE GRADING ABOVE LEVEL FIVE, so Review 118's open item is CLOSED.  Review
117's majorant bounds the tail using no property of the decomposition, and beyond the graded head the tail
is four parts in ten thousand billion of the budget.  By Review 120 alpha^2 N is constant, so nx does not
depend on N and the tail bound is volume-independent.

F4.  Review 118's finding that the bands overlap from level six STANDS AS A FACT; only the suggestion that
Theorem S is thereby in trouble is withdrawn.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review122"
TARGETS = ROOT / "docs" / "REVIEW122-REPLAY-TARGETS.md"
PINS = {
    BOX / "tail122.py": "31b028e529401a5b913051229596b3bf11d16febb62946afd1b306347e59433e",
    BOX / "tail122.hbp": "04050ac8eb2dd90c4142464348c0f92e55a649f23aa5e78dbd32d64d1403cd20",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review122Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['**CORRECTION PLUS A CLOSED OPEN ITEM**', "Review 118's finding that the bands overlap from level six stands as a fact", 'what is withdrawn is only the suggestion that Theorem S is thereby in trouble', 'the continuum limit, hypothesis (H) and the box-number route are untouched', 'does not advance the open question', 'No division operator and no rational-number library', 'not proved for all `a` and `b`', 'Review 118 over-corrected']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "tail122.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "tail122.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "tail122.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 32)
        for piece in ['F1|review_106_LEVELS=3|loops_over=range(LEVELS+1)|levels_run=0..3|highest_level=3|band_width_needed=3_FACTORIAL=6', 'F1|sigma=6|m=3|allowance_x10^6=33671931|gain_over_64/100=52|HONEST_at_review_106_levels', 'F1|sigma=24|m=4|allowance_x10^6=12520427|gain_over_64/100=19|review_118_published_a_FOUR_level_run', 'corrected_to=52|chain=340_THEN_77_THEN_52', 'F2|coefficient_inequality=c_(a+b)_c_0<=c_a_c_b|pairs_checked=9216|largest_a_plus_b=192|truncation=200|violations=0', 'F2|tail_block_strictly_below_level_L_iff=BETA^(L+1)<c_L/c_0|equivalently=L_FACTORIAL_BETA<1|largest_such_L=5|beta=1/439', 'F2|STRUCTURE|levels_0..5=GRADED_INDIVIDUALLY|levels_6_and_above=ONE_BLOCK_STRICTLY_BELOW_LEVEL_5', 'F3|tail_beyond_the_graded_head_level_5|parts_per_10^18_of_budget=3998988|uses_the_level_decomposition=NO|uses_only_the_majorant=YES', 'F3|review_118_B2_open_item_theorem_S_level_sum_above_level_five=CLOSED', 'F3|nx_at_N=48_equals_nx_at_N=192_to_within_1_part_in_10^6=YES', 'F4|review_118_B2_FACT_the_bands_overlap_from_level_6=STANDS', 'REVIEW122|controls=8|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW122|review_118_gain_19=WITHDRAWN_FOR_52|structure=GRADED_HEAD_0..5_PLUS_ONE_TAIL_BLOCK|review_118_B2_open_item=CLOSED|theorems_moved=NONE')

    def test_negative_controls(self):
        cases = [('need(rows[1][3] == 52', 'need(rows[1][3] == 19', "ArithmeticError: the honest gain at Review 106's levels is not 52"), ('LEVELS_106 = 3', 'LEVELS_106 = 4', "ArithmeticError: Review 106's highest level is not three"), ('need(c[a+b]*c[0] <= c[a]*c[b]', 'need(c[a+b]*c[0] >= c[a]*c[b]', 'ArithmeticError: superadditivity fails at a=1 b=1'), ('need(best == 5', 'need(best == 6', 'ArithmeticError: the tail block does not separate up to level five'), ('TRUNCATION = 200', 'TRUNCATION = 40', 'ArithmeticError: a character coefficient is not positive'), ('need(rlt(share_head, (1, REPORT))', 'need(rlt(share_head, (1, PARTS))', 'ArithmeticError: the tail beyond the graded head is not negligible'), ('need(c[n]*c[0] <= c[n-1]*c[1]', 'need(c[n]*c[0] >= c[n-1]*c[1]', 'ArithmeticError: the b=1 case fails at n=2'), ('need(rows[0][3] == 77', 'need(rows[0][3] == 52', "ArithmeticError: Review 116's gain is not the 77 it published")]
        source = (BOX / "tail122.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "tail122.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "tail122.hbp"
            bad.write_bytes((BOX / "tail122.hbp").read_bytes().replace(b'largest_such_L=5', b'largest_such_L=6'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "tail122.hbp"])
            rejected += 1
        self.assertEqual(rejected, 9)
        print("R122_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
