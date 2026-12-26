"""Review 124: replay of the per-excitation route's coupling window.

H1.  Review 105's budget target 19803/10^6 is fixed by (1+x)^2 <= 1 + 1/25 and THE THRESHOLD ALONE -- not
by beta, the volume, the separation or the model.  That is what makes holding x fixed while varying beta
legitimate, as Review 123 did.

H2.  THE WINDOW NARROWS AS THE SLICE GROWS: widest Wilson beta 571/10^4 at side 2, falling to 51/10^4 at
side 10, with beta = c_1/c_0 recomputed from the expansion at every bisection step rather than
approximated by b.  It is the same at truncation 12, 20, 40 and 60, so it is a property of the MODEL and
not of the cut.

H3.  THE PROJECT'S OWN COUPLINGS LIE OUTSIDE THE WINDOW AT EVERY SLICE SIZE: the checked endpoint 17/50
and the proof-candidate top 33/50 are inadmissible on every slice, 5.9 and 11.5 times beyond the widest
window.  The window lies STRICTLY INSIDE the box-number range, so nothing certified is lost.

H4.  So the two sides MOVE APART: Review 123 certified the required coupling grows as s^(3/2), and this
review certifies the admitted coupling shrinks as the slice grows.  Both from the same budget, with NO
PHYSICS INPUT needed.

H5.  The continuum direction makes it worse, but asymptotic freedom is a STATED PHYSICAL INPUT and H4 does
not rest on it.  Review 123's blocking-chain suggestion IS WITHDRAWN.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review124"
TARGETS = ROOT / "docs" / "REVIEW124-REPLAY-TARGETS.md"
PINS = {
    BOX / "window124.py": "9b0fa568a48b3c85ae7ec6b5673c5b9715141609f34b7052ca38d04b400c6fe3",
    BOX / "window124.hbp": "d82563afb74a3fdce246fdea6f5f6de1dc996a43c355b61973195a4af731a999",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review124Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ["**NEGATIVE RESULT ABOUT A ROUTE'S RANGE, AND A WITHDRAWAL**", 'Reviews 105, 106 and 107 are not shown to be wrong and their theorems stand', 'what is established is the range in which they are available', 'asymptotic freedom is a stated physical input and H4 does not rest on it', 'the box-number route is untouched and nothing certified is lost', 'It does not advance the open question; it removes a false lead', 'No division operator and no rational-number library', 'recorded as non-discriminating rather than counted as a pass']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "window124.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "window124.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "window124.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 33)
        for piece in ['H1|target_x=19803/10^6|defined_by=(1+x)^2<=1+1/25|depends_on=THE_THRESHOLD_ALONE', 'H2|side=2|N=24|widest_b_x10^6=28588|widest_wilson_beta_x10^4=571', 'H2|side=10|N=3000|widest_b_x10^6=2556|widest_wilson_beta_x10^4=51', 'H2|window_at_side_4_is_THE_SAME_AT_EVERY_TRUNCATION=12,20,40,60|widest_b_x10^6=10106', 'H2|window_is_WIDEST_AT_THE_SMALLEST_SLICE=side_2|and_NARROWS_as_the_slice_grows=YES', 'H3|wilson_beta=17/50|checked_homogeneous_endpoint|admissible_on_ANY_slice=NO|times_beyond_the_widest_window_x1000=5946|times_beyond_review_107_slice_x1000=16821', 'H3|wilson_beta=33/50|proof_candidate_top|admissible_on_ANY_slice=NO|times_beyond_the_widest_window_x1000=11543', 'H3|the_window_lies_STRICTLY_INSIDE_the_box_number_registered_range=YES', 'H4|both_from_THE_SAME_BUDGET|the_gap_widens_in_BOTH_DIRECTIONS_AT_ONCE=YES|physics_input_needed_to_see_it=NONE', 'H5|asymptotic_freedom=A_STATED_PHYSICAL_INPUT_NOT_CERTIFIED_IN_THIS_REPOSITORY|H4_rests_on_it=NO', 'H5|review_123_suggestion_that_the_blocking_chain_might_supply_the_weakening=WITHDRAWN', 'H5|reviews_105_106_107_shown_to_be_wrong=NO|their_theorems=STAND', 'REVIEW124|controls=9|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW124|window_narrows_with_the_slice=YES|project_couplings_inside_it=NONE|review_123_blocking_suggestion=WITHDRAWN|theorems_moved=NONE')

    def test_negative_controls(self):
        cases = [('BUDGET_X = 19803', 'BUDGET_X = 19804', 'ArithmeticError: the budget target does not satisfy its own defining inequality'), ('THRESHOLD = (1, 25)', 'THRESHOLD = (1, 24)', 'ArithmeticError: a larger target also satisfies the defining inequality'), ('need(rows[i][2] < rows[i-1][2]', 'need(rows[i][2] > rows[i-1][2]', 'ArithmeticError: the window does not narrow as the slice grows'), ('CHECKED_ENDPOINT = (17, 50)', 'CHECKED_ENDPOINT = (17, 5000)', 'ArithmeticError: the route admits checked_homogeneous_endpoint at side 2'), ('    return c1, c0', '    return bn, bd', 'ArithmeticError: the control BETA_EQUALS_B was not rejected'), ('need(rows[0][2] > rows[-1][2]', 'need(rows[0][2] < rows[-1][2]', 'ArithmeticError: the admitted coupling does not shrink with the slice'), ('need(widest[0] == min(SIDES)', 'need(widest[0] == max(SIDES)', 'ArithmeticError: the widest window is not at the smallest slice')]
        source = (BOX / "window124.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "window124.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "window124.hbp"
            bad.write_bytes((BOX / "window124.hbp").read_bytes().replace(b'widest_wilson_beta_x10^4=571', b'widest_wilson_beta_x10^4=572'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "window124.hbp"])
            rejected += 1
        self.assertEqual(rejected, 8)
        print("R124_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
