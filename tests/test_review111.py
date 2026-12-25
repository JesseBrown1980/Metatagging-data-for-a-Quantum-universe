"""Review 111: replay of the side-three blocking and two closed routes, with controls.

Review 109 computed the departure for a blocking of side TWO while the rest of the atlas is built on side
THREE.  B3 carries it over: the minimal surface is nine plaquettes with twelve internal links, so the
leading coefficient is rho^9/(n+1)^12 and the departures improve by ten to twenty orders of magnitude.

B1 and B2 are NEGATIVE RESULTS, recorded rather than discarded.  B1: the shared-link route to a wider
radius is FALSE, because a link lies in six plaquettes so five can meet along one, and the least number of
shared links is one at every area, not A - 1.  B2: the exact animal counts 1, 20, 458, 11132, 280175
tighten the sum but move the radius by under one per cent, because the radius is set by the tail and the
measured ratios are LOWER bounds on the growth constant, not upper ones.

THE RADIUS IS UNCHANGED and the open window - a factor of about 124 in the coupling - is not narrowed.
No conclusion of Reviews 101 to 110 changes; the checked endpoint stays at beta <= 17/50; continuum OPEN.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review111"
TARGETS = ROOT / "docs" / "REVIEW111-REPLAY-TARGETS.md"
PINS = {
    BOX / "sharp111.py": "ef4fe2b23aca643d5c1809d6d2c9dbe576b53dbdee0948733b86f8847762dc42",
    BOX / "sharp111.hbp": "31aa3a169a96bfd26032a9d39e971eeb85e557c13120b1d05d95a20143e6e4b1",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review111Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**CONVENTION REPAIR AND TWO NEGATIVE RESULTS.**",
                      "**both attempts fail**",
                      "**cannot be taken**",
                      "does not advance the open question",
                      "Sensitivity, recorded",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "sharp111.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "sharp111.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "sharp111.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 8)
        self.assertIn("R111_B1 statement=THE_SHARED_LINK_ROUTE_TO_A_WIDER_RADIUS_IS_FALSE"
                      "|evidence=REFUTED_BY_COMPLETE_ENUMERATION", lines[0])
        self.assertIn("least_shared_links_by_area=0,1,1,1,1|wanted_A_minus_one=0,1,2,3,4", lines[0])
        self.assertIn("expansion_parameter_unchanged=YES|radius_unchanged=YES", lines[0])
        self.assertIn("R111_B2 statement=THE_EXACT_COUNTS_TIGHTEN_THE_SUM_BUT_NOT_THE_RADIUS",
                      lines[1])
        self.assertIn("exact=1,20,458,11132,280175|fuss_catalan=1,20,590,20540,784245", lines[1])
        self.assertIn("measured_growth_about=25|provable_growth_bound=54", lines[1])
        self.assertIn("radius_with_bounds=18452/1000000"
                      "|radius_with_exact_counts=18494/1000000", lines[1])
        self.assertIn("MEASURED_RATIOS_ARE_LOWER_BOUNDS_NOT_UPPER", lines[1])
        self.assertIn("R111_B3 statement=THE_BLOCKING_IS_CARRIED_TO_SIDE_THREE", lines[2])
        self.assertIn("minimal_surface_plaquettes=9|links=24|internal_links=12", lines[2])
        self.assertIn("leading_coefficient=rho^9_over_(n+1)^12"
                      "|side_two_was=rho^4_over_(n+1)^4", lines[2])
        self.assertIn("requirement=3244683/16000000|met_at_every_probe=YES|probes=6", lines[2])
        self.assertIn("1/439:departure_at_most=3849849231841577388478625417068", lines[3])
        self.assertIn("headroom=203494605284291888309607461473601", lines[3])
        self.assertIn("R111_B4 statement=THE_WINDOW_BETWEEN_THE_CRITERION_AND_THE_PHYSICAL_POINT",
                      lines[4])
        self.assertIn("criterion_reaches_coupling=18494/1000000|physical_coupling=23/10", lines[4])
        self.assertIn("suppression_there_is_at_least=1394932/1000000"
                      "|suppression_there_exceeds_one=YES|ratio_of_couplings_about=124", lines[4])
        self.assertIn("narrowed_by_this_review=NOTHING", lines[4])
        self.assertIn("R111_CONTROLS rejected=7/7", lines[5])
        self.assertIn("two_routes_to_a_wider_radius=BOTH_CLOSED_AND_RECORDED|radius=UNCHANGED"
                      "|advances_the_open_question=NO", lines[6])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_110|closes_the_open_problem=NO",
                      lines[6])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[7])

    def test_N1_negative_controls(self):
        cases = (
            ('        need(least[a] == 1, "the least number of shared links is not one")',
             '        need(least[a] == a-1, "the least number of shared links is not one")',
             "ArithmeticError: the least number of shared links is not one"),
            ('        need(counts[a] == EXACT[a], "an animal count moved")',
             '        need(counts[a] == EXACT[a]+1, "an animal count moved")',
             "ArithmeticError: an animal count moved"),
            ('        need(counts[a] <= fuss_catalan(a, DEGREE), '
             '"an animal count is above its bound")',
             '        need(counts[a] >= fuss_catalan(a, DEGREE), '
             '"an animal count is above its bound")',
             "ArithmeticError: an animal count is above its bound"),
            ('    need((r_ex - r_fc)*100 < r_fc, '
             '"the exact counts moved the radius by more than one per cent")',
             '    need((r_ex - r_fc)*100000 < r_fc, '
             '"the exact counts moved the radius by more than one per cent")',
             "ArithmeticError: the exact counts moved the radius by more than one per cent"),
            ('    need(g3 == PATCH3 and g2 == PATCH2, "the patch geometry is wrong")',
             '    need(g3 == PATCH2 and g2 == PATCH2, "the patch geometry is wrong")',
             "ArithmeticError: the patch geometry is wrong"),
            ('        need(dn*REQUIREMENT[1] <= REQUIREMENT[0]*dd, '
             '"the departure exceeds the requirement")',
             '        need(dn*REQUIREMENT[1] >= REQUIREMENT[0]*dd, '
             '"the departure exceeds the requirement")',
             "ArithmeticError: the departure exceeds the requirement"),
            ('    need(phys[0] > phys[1], '
             '"the suppression at the physical point is not above one")',
             '    need(phys[0] < phys[1], '
             '"the suppression at the physical point is not above one")',
             "ArithmeticError: the suppression at the physical point is not above one"),
            ("    dim = raised(n+1, patch_shape[2])", "    dim = raised(n+1, patch_shape[2]-1)",
             "ArithmeticError: the minimal surface weight is wrong"),
            ("    area = patch_shape[0]", "    area = patch_shape[0]-1",
             "ArithmeticError: the minimal surface weight is wrong"),
            ('        need(2*rem[0] < rem[1], "the probe is outside the radius")',
             '        need(2*rem[0] > rem[1], "the probe is outside the radius")',
             "ArithmeticError: the probe is outside the radius"),
            ('need(rejected == len(checks), "a control did not bite")',
             'need(rejected != len(checks), "a control did not bite")',
             "ArithmeticError: a control did not bite"),
            ("if e & 1:", "if e & 2:",
             "ArithmeticError: the minimal surface weight is wrong"),
        )
        source = (BOX / "sharp111.py").read_text()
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
