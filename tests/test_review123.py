"""Review 123: replay of the comparison between the box-number and per-excitation routes.

G1.  The two routes are compared at matching spatial geometry: the box number at scale s uses a spatial
torus of side 2s, whose slice carries N = 3(2s)^3 = 24 s^3 plaquettes, which at s = 2 is the 192 of
Review 107.  The identification is a STATED MODELLING CHOICE, not proved here.

G2.  THE PER-EXCITATION ROUTE IS EXHAUSTED AT s = 5.  At beta = 1/439 the budget admits alpha >= 1 through
s = 5, where N is 3000, and fails at s = 6, where N is 5184.

G3.  The coupling it needs grows as s^(3/2), bracketed between 34 and 36 times that power -- Review 120's
alpha proportional to N^(-1/2) read backwards.

G4.  So NOTHING IN THE REPOSITORY CERTIFIES THAT THE TWO ROUTES MEET.  The scales at which the box number
is believed to cross are FLOATING-POINT RECONNAISSANCE OUTSIDE BOTH REPOSITORIES; a control verifies no
certified number depends on them.  This review does NOT claim the routes cannot meet: a control verifies
that 1/beta = 1640 does carry s = 13.

G5.  To carry scale s the blocking chain must deliver a coupling at least as weak as about 35 s^(3/2).
Whether it does is HYPOTHESIS (H), YM4-27, OPEN and untouched.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review123"
TARGETS = ROOT / "docs" / "REVIEW123-REPLAY-TARGETS.md"
PINS = {
    BOX / "routes123.py": "9fe7768bd092a95c665650c375345115f072ab186ba95f13df18776292a5a882",
    BOX / "routes123.hbp": "00e8b57d6142207e7452f20be8721a6d2989f4ae5e8923305f823981ff71f6a2",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review123Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['**COMPARISON OF THE TWO ROUTES**', 'is a stated modelling choice and not proved', 'floating-point reconnaissance outside both repositories and no conclusion depends on them', 'this review does not claim the two routes cannot meet', 'It does not advance the open question', 'No division operator and no rational-number library', 'A control that fires on untampered input tests nothing']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "routes123.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "routes123.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "routes123.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 28)
        for piece in ['G1|box_number_at_scale_s_uses_spatial_side=2s|slice_plaquettes=3(2s)^3=24s^3', 'G1|at_s=2|N=192|review_107_own_slice=192|MATCH=YES', 'G2|beta=1/439|scales_carried=1,2,3,4,5|first_scale_not_carried=6|N_at_the_last_carried_scale=3000|N_at_the_first_failing_scale=5184', 'G3|s=13|N=52728|smallest_one_over_beta_needed=1640|times_weaker_than_439_x1000=3735', 'G3|law=34_s^(3/2)_<=_ONE_OVER_BETA_REQUIRED_<=_36_s^(3/2)', 'G4|per_excitation_route_stops_at_s=5|box_number_believed_to_cross_at_s=11_and_13|shortfall_in_s=6_and_8|shortfall_in_volume_at_the_composed_crossing=x17', 'G4|the_crossing_scales_are=FLOATING_POINT_RECONNAISSANCE_OUTSIDE_BOTH_REPOSITORIES|certified_here=NO|any_conclusion_below_depends_on_them=NO', 'G4|claim_that_the_routes_CANNOT_meet=NOT_MADE', 'G5|condition=THE_BLOCKING_CHAIN_MUST_WEAKEN_THE_COUPLING_AT_LEAST_AS_FAST_AS_S^(3/2)|whether_it_does=HYPOTHESIS_H=YM4-27|status=OPEN_AND_UNTOUCHED', 'REVIEW123|controls=8|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW123|per_excitation_route_stops_at_s=5|required_coupling_grows_as=S^(3/2)|routes_meet_at_the_reviews_coupling=NO|condition_now_rests_on=HYPOTHESIS_H')

    def test_negative_controls(self):
        cases = [('need(carried == [1, 2, 3, 4, 5]', 'need(carried == [1, 2, 3, 4, 5, 6]', 'ArithmeticError: the route is not exhausted exactly at scale five'), ('BETA_D = 439', 'BETA_D = 1700', 'ArithmeticError: the route is not exhausted exactly at scale five'), ('LAW_LOW = 34', 'LAW_LOW = 36', 'ArithmeticError: the required coupling falls below 36 s^(3/2) at s=2'), ('LAW_HIGH = 36', 'LAW_HIGH = 34', 'ArithmeticError: the required coupling exceeds 34 s^(3/2) at s=2'), ('return 24*raised(s, 3)', 'return 24*raised(s, 2)', 'ArithmeticError: the scale formula misses the rebuilt geometry at side 4'), ('need(failed[0] == 6', 'need(failed[0] == 7', 'ArithmeticError: the first failing scale is not six'), ('need(last_carried < RECON_CROSSING_COMPOSED', 'need(last_carried > RECON_CROSSING_COMPOSED', 'ArithmeticError: the route reaches the composed crossing'), ('need(rows[i][2] > rows[i-1][2]', 'need(rows[i][2] < rows[i-1][2]', 'ArithmeticError: the required coupling does not grow with the scale')]
        source = (BOX / "routes123.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "routes123.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "routes123.hbp"
            bad.write_bytes((BOX / "routes123.hbp").read_bytes().replace(b'scales_carried=1,2,3,4,5', b'scales_carried=1,2,3,4,6'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "routes123.hbp"])
            rejected += 1
        self.assertEqual(rejected, 9)
        print("R123_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
