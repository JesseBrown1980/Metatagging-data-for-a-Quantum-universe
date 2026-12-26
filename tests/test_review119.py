"""Review 119: replay of the bootstrap, the ignored couplings, the quadratic term and the witness.

C1.  Review 106 applied Theorem V0 twice without establishing the second application's hypothesis.  The
shift is the least fixed point of F(d) = sum r_i/(d_i - d); a witness with F(w) <= w bounds it because F
is increasing below the smallest gap.  The least witness is exhibited for all 120 chainings.

C2.  d1 and d2 ignored the couplings between two levels on the same side of m.  The largest such push is
3632, up to a quarter of its own gap; the bootstrap closes against the reduced gaps too.

C3.  Forcing the quadratic term to zero certifies the same 120 instances.  It is not load-bearing in the
certificate, though the algebra of the note is right.

C4.  The receipt line hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL is withdrawn.  The
step is supplied here: (1 + x + y)^m >= 1 + m x + y, with level one the binding case and an equality.

C5.  Two controls chose a t that is not an eigenvalue of A.  One matrix replaces both: [[3,2],[2,0]], with
eigenvalues exactly 4 and -1, where the first-order reading is false and the quadratic one is at equality.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review119"
TARGETS = ROOT / "docs" / "REVIEW119-REPLAY-TARGETS.md"
PINS = {
    BOX / "chain119.py": "6af852209a82950c335c44ef3eac5bc5c1d989cd9c150c9068b6ad74056fca68",
    BOX / "chain119.hbp": "1166af517b621b6f99a931a8e58444398235f87b88ced695bb8c74045740567e",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review119Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['**REPAIR THAT CLOSES A HOLE**', 'By an adversarial agent review', 'the chaining is closed for the instances Review 106 runs, at its own constants', 'the quadratic term is not load-bearing in the certificate', 'no conclusion of Review 106 moves', 'does not advance the open question', 'No division operator and no rational-number library', 'exhibited, not derived in closed form', 'never changes a passing run']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "chain119.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "chain119.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "chain119.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 23)
        for piece in ['C1|instances=30|levels=4|chainings_certified=120|largest_witness=7|smallest_level_gap=14863|largest_witness_over_gap_x10^6=470', 'C1|statement=THE_SHIFT_IS_THE_LEAST_FIXED_POINT_OF_F_AND_A_WITNESS_BOUNDS_IT|evidence=PROVED_AND_CERTIFIED|the_hole_in_review_106=CLOSED', 'C2|chainings_recertified_against_reduced_gaps=120|gaps_actually_reduced=120|largest_ignored_push=3632|largest_share_of_its_gap_x10^6=244365|largest_witness=8', 'C2|row_cap_covers_the_diagonal_block_only=TRUE|conclusions_changed_by_the_omission=0|bootstrap_against_reduced_gaps=HOLDS', 'C3|quadratic_term=ON|certified=120|skipped=0|violations=0', 'C3|quadratic_term=ZEROED|certified=120|skipped=0|violations=0', 'C3|the_quadratic_term_is_load_bearing_in_the_certificate=NO', 'C4|alpha=1+c_eps+K_eps^2|grid_points=20|levels=1..8|covered=160|strict_above_level_one=112', 'C4|binding_case=LEVEL_ONE_WHERE_ALPHA_MUST_ABSORB_THE_QUADRATIC', 'review_106_receipt_hypothesis_S3_PROVED_FROM_LOCALITY_IN_THE_LEVEL=WITHDRAWN', 'C5|witness=[[3,2],[2,0]]|eigenvalues=-1,4|t=-1|dist_to_spec_P=4|frobenius_squared=4', 'C5|first_order_reading_dist<=norm=FALSE_AT_A_GENUINE_EIGENVALUE|quadratic_reading=AT_EQUALITY|strictness_of_V0_cannot_be_weakened_to_>=|V0_declines=YES', 'REVIEW119|controls=8|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW119|chaining=CLOSED_BY_BOOTSTRAP|ignored_couplings=MEASURED_AND_SURVIVED|quadratic_term=NOT_LOAD_BEARING|S3_receipt=WITHDRAWN_AND_SUPPLIED|two_controls=REPLACED_BY_ONE_EXACT_WITNESS')

    def test_negative_controls(self):
        cases = [('return lhs <= w*whole', 'return lhs >= w*whole', 'ArithmeticError: the witness is zero though the couplings are not'), ('            w = bootstrap_witness(terms, 1 << 20)\n            need(w is not None, "the bootstrap does not close at level %d" % m)', '            w = bootstrap_witness(terms, 1 << 20) + 1\n            need(w is not None, "the bootstrap does not close at level %d" % m)', 'ArithmeticError: the witness is not the least one'), ('reduced = [(r, d - p)', 'reduced = [(r, d - 0*p)', 'ArithmeticError: the ignored push was not taken off the gap'), ('WITNESS_T = -1', 'WITNESS_T = -2', 'ArithmeticError: the witness value -2 is not an eigenvalue'), ('base = (x[1]*y[1] + x[0]*y[1] + y[0]*x[1], x[1]*y[1])', 'base = (x[1]*y[1] + x[0]*y[1], x[1]*y[1])', 'ArithmeticError: alpha does not cover level 1 at x=0 y=1'), ('need(tally[True][0] == tally[False][0]', 'need(tally[True][0] != tally[False][0]', 'ArithmeticError: the two runs certify different counts')]
        source = (BOX / "chain119.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "chain119.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "chain119.hbp"
            bad.write_bytes((BOX / "chain119.hbp").read_bytes().replace(b'largest_witness=7', b'largest_witness=6'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "chain119.hbp"])
            rejected += 1
        self.assertEqual(rejected, 7)
        print("R119_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
