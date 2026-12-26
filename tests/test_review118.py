"""Review 118: replay of the band width, the level wall, the allowance and the volume.

B1.  The width of the level-m band is m FACTORIAL, not the constant 2 Review 107 checked at level one.
Certified by enumerating every partition of m: the spread partition is the maximum and the single-part
partition the minimum, and the required ratio is within one of m! at every level checked.

B2.  THE LEVELS STOP AT SIX.  The grading needs m! beta < 1, which at beta = 1/439 holds to m = 5 and
fails at m = 6.  Separating all 192 levels of the slice would need a coupling below 1/192!.

B3.  Lemma V1's factor is 19 at the levels Review 106 runs.  The 340 of Review 106 and the 77 of Review
116 are both withdrawn; both used SIGMA = 2.

B4.  Lemma W2's premise is false -- 188 of 192 plaquettes touch no excited link and every one still
raises the level by four -- and the constant of (A2) carries the volume as its square root.

B5.  Review 117's receipt line last_of_the_audit_open_items=YES is withdrawn.  Six serious items, one
closed.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review118"
TARGETS = ROOT / "docs" / "REVIEW118-REPLAY-TARGETS.md"
PINS = {
    BOX / "band118.py": "c09308d9ddf8a76ebf036b6a8a9b158b788eaf72011ee48db6a5bfe19842e2f9",
    BOX / "band118.hbp": "13fffe2499820b246408bed95de113a5d14a2c89d8622ecbeb24e6152b7b33ab",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review118Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['**CORRECTION WITH A STRUCTURAL LIMIT**', 'By an adversarial agent review', 'the gain of Reviews 105 to 107 is real but is the square root of the volume', 'the level grading is unavailable above level five', 'no replacement for the level sum above that point is supplied here', 'does not advance the open question', 'No division operator and no rational-number library', "Review 117's frozen receipt is not rewritten", 'never changes a passing run']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "band118.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "band118.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "band118.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 44)
        for piece in ['B1|the_two_routes_to_the_multiplicities_agree=YES|truncation=40', 'B1|level=3|sigma_required_x10^6=5999993|factorial=6|sigma_2_of_review_106_suffices=NO', 'B1|level=7|sigma_required_x10^6=5039979659|factorial=5040', 'B1|sigma_2_of_review_106_first_fails_at_level=3|correct_width_at_level_m=m_FACTORIAL', 'B2|level=5|m_factorial_times_beta_x10^6=273348|bands_separate=YES', 'B2|level=6|m_factorial_times_beta_x10^6=1640091|bands_separate=NO', 'B2|bands_first_overlap_at_level=6|beta=1/439|grading_available_up_to_level=5', 'B2|levels_of_the_slice=192|coupling_needed_to_separate_them=below_1/192_factorial|denominator_decimal_digits=357', 'B2|theorem_S_level_sum_above_level_five=OPEN_NO_REPLACEMENT_SUPPLIED_HERE', 'B3|sigma=2|m=3|allowance_x10^6=49326278|gain_over_64/100=77|review_106_and_116', 'B3|sigma=24|m=4|allowance_x10^6=12520427|gain_over_64/100=19|honest_at_level_4', 'B3|review_106_factor_340=WITHDRAWN|review_116_factor_77=WITHDRAWN|honest_gain_at_the_levels_review_106_runs=19', 'B4|side=4|N=192|distinct_level_4_images=192|norm_squared_over_eps2_beta4=192|smallest_c_with_(4c)^2>=N=4', 'B4|side=4|excited_links=1|plaquettes_touching_no_excited_link=188|each_still_raises_the_level_by=4|W2_premise_acts_as_the_identity=FALSE', 'B4|constant_of_A2_carries_the_volume_as=SQUARE_ROOT_OF_N|review_107_claim_volume_free=WITHDRAWN', 'B5|review_117_receipt_last_of_the_audit_open_items=WITHDRAWN|serious_items_in_the_findings_on_105_106_107=6|closed_by_review_117=1|remaining=5', 'REVIEW118|controls=8|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW118|band_width=M_FACTORIAL|bands_overlap_from_level=6|honest_gain=19|volume_in_A2=SQRT_N|review_117_closing_claim=WITHDRAWN')

    def test_negative_controls(self):
        cases = [('SIGMA_REVIEW_106 = 2', 'SIGMA_REVIEW_106 = 1000', 'ArithmeticError: SIGMA = 2 fails at a level other than three'), ('need(rle(sig, (fact, 1))', 'need(rle(sig, (fact-1, 1))', 'ArithmeticError: the factorial does not cover the band at level 1'), ('need(first_overlap == 6', 'need(first_overlap == 7', 'ArithmeticError: the bands first overlap at a level other than six'), ('low = partition_value(c, (m,))', 'low = partition_value(c, tuple([1]*m))', 'ArithmeticError: a partition falls below the single-part partition'), ('== 188,', '== 187,', 'ArithmeticError: the untouched count on the side-4 slice is not 188'), ('table[2][3], 1) == 19', 'table[2][3], 1) == 77', 'ArithmeticError: the honest gain at level four is not 19')]
        source = (BOX / "band118.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "band118.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "band118.hbp"
            bad.write_bytes((BOX / "band118.hbp").read_bytes().replace(b'first_overlap_at_level=6', b'first_overlap_at_level=7'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "band118.hbp"])
            rejected += 1
        self.assertEqual(rejected, 7)
        print("R118_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
