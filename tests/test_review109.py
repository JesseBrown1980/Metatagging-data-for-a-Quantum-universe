"""Review 109: replay of the four-dimensional blocking computation, with controls.

Review 108 computed the one-plaquette departure for decimation along ONE direction and said plainly that
the four-dimensional blocking was not computed.  This does the four-dimensional geometry and convergence,
and computes the departure there.

Y1: four links to a plaquette, SIX PLAQUETTES TO A LINK, TWENTY neighbours through a shared link, and a
minimal patch of four plaquettes, twelve links and four internal links, all by exact enumeration.  Y2: the
animal counts 1, 20, 458, 11132 are below the Fuss-Catalan bounds 1, 20, 590, 20540.  Y3: the ratio bound
is 54, so the tail is geometric; at the model suppression the polymer sum is at most 2390 millionths, with
a margin of eight.  Y4: the minimal surface gives rho_n^4/(n+1)^4 and the departure is computed, meeting
the requirement at every coupling by between 6.6e9 and 8.4e14.

THE CONVERGENCE CRITERION IS SUFFICIENT AND CRUDE, covering couplings below about one fifty-fourth - the
strong-coupling regime, not the bare coupling.  THE POLYMER MACHINERY IS USED, NOT REPROVED.  This does
not reach the continuum.  No conclusion of Reviews 101 to 108 changes; no status changes; the checked
homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review109"
TARGETS = ROOT / "docs" / "REVIEW109-REPLAY-TARGETS.md"
PINS = {
    BOX / "four109.py": "13fdd6b700361c5c48ca0c8273b951b443b63ba09b87ced483557f5768c3a2f2",
    BOX / "four109.hbp": "f25ad04cd80f6cf28348589b9aee9837a264ea1e6679e2728f92a43f2e04b3f1",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review106Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**THE FOUR-DIMENSIONAL COMPUTATION.**",
                      "The convergence criterion is sufficient and crude",
                      "The polymer machinery is used, not reproved",
                      "This does not reach the continuum",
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
                out = run(BOX / "four109.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "four109.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "four109.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 8)
        self.assertIn("R109_Y1 statement=THE_FOUR_DIMENSIONAL_PLAQUETTE_GEOMETRY_IS_EXACTLY_ENUMERATED"
                      "|evidence=PROVED_AND_CERTIFIED|side=6|plaquettes=7776|links=5184", lines[0])
        self.assertIn("links_per_plaquette=4|plaquettes_per_link=6"
                      "|neighbours_through_a_shared_link=20", lines[0])
        self.assertIn("minimal_patch_plaquettes=4|minimal_patch_links=12"
                      "|minimal_patch_internal_links=4", lines[0])
        self.assertIn("R109_Y2 statement=THE_SURFACE_COUNT_IS_BELOW_THE_FUSS_CATALAN_BOUND"
                      "|evidence=PROVED_AND_CERTIFIED|degree=20|areas=1,2,3,4"
                      "|enumerated=1,20,458,11132|bound=1,20,590,20540", lines[1])
        self.assertIn("R109_Y3 statement=THE_SURFACE_SUM_CONVERGES_AT_THE_MODEL_SUPPRESSION"
                      "|evidence=PROVED_AND_CERTIFIED|ratio_bound=54|model_suppression=1/439", lines[2])
        self.assertIn("polymer_sum_at_most=2390/1000000"
                      "|largest_suppression_that_converges=18425/1000000"
                      "|margin_over_the_model=8", lines[2])
        self.assertIn("R109_Y4 statement=THE_FOUR_DIMENSIONAL_DEPARTURE_IS_A_COMPUTED_NUMBER"
                      "|evidence=COMPUTED_EXACTLY|blocking=FOUR_DIMENSIONAL_SIDE_TWO", lines[3])
        self.assertIn("minimal_surface=FOUR_PLAQUETTES_AND_FOUR_INTERNAL_LINKS", lines[3])
        self.assertIn("requirement=3436565/16000000", lines[3])
        for piece in ("1/439:fitted_coupling=1678732656762786051",
                      "departure_at_most=16082311630685963",
                      "1/100:fitted_coupling=616811052490866282249",
                      "headroom=6590703671"):
            self.assertIn(piece, lines[4])
        self.assertNotIn("outside_the_radius", lines[4])
        self.assertIn("R109_CONTROLS rejected=7/7", lines[5])
        self.assertIn("carries=THE_COMPUTATION_OF_REVIEW_108_TO_THE_FOUR_DIMENSIONAL_BLOCKING",
                      lines[6])
        self.assertIn("polymer_machinery=THE_STANDARD_ARGUMENT_OF_REVIEW_105_USED_NOT_REPROVED",
                      lines[6])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_108|closes_the_open_problem=NO",
                      lines[6])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[7])

    def test_N1_negative_controls(self):
        cases = (
            ('    need(set(len(v) for v in index.values()) == {6}, '
             '"a link is not in exactly six plaquettes")',
             '    need(set(len(v) for v in index.values()) == {5}, '
             '"a link is not in exactly six plaquettes")',
             "ArithmeticError: a link is not in exactly six plaquettes"),
            ('    need(degrees == {DEGREE}, "a plaquette does not meet exactly twenty others")',
             '    need(degrees == {DEGREE+1}, "a plaquette does not meet exactly twenty others")',
             "ArithmeticError: a plaquette does not meet exactly twenty others"),
            ('    need((len(patch), len(seen), internal) == PATCH, "the patch geometry is wrong")',
             '    need((len(patch), len(seen), internal) == (4, 12, 3), '
             '"the patch geometry is wrong")',
             "ArithmeticError: the patch geometry is wrong"),
            ('        need(counts[a] <= bounds[a], '
             '"an animal count is above the Fuss-Catalan bound")',
             '        need(counts[a] >= bounds[a], '
             '"an animal count is above the Fuss-Catalan bound")',
             "ArithmeticError: an animal count is above the Fuss-Catalan bound"),
            ("    tail_den = raised(rd, areas)*(rd - k*rn)", "    tail_den = raised(rd, areas)*rd",
             "ArithmeticError: the polymer sum moved"),
            ('    need(k*rn < rd, "the polymer series is outside its radius")',
             '    need(k*rn < rd*1000, "the polymer series is outside its radius")',
             "ArithmeticError: a control did not bite"),
            ('        need(met, "the computed departure exceeds what Reviews 105 and 106 require")',
             '        need(not met, '
             '"the computed departure exceeds what Reviews 105 and 106 require")',
             "ArithmeticError: the computed departure exceeds what Reviews 105 and 106 require"),
            ("    lo = (raised(ln, PATCH[0])*(rem[1]-rem[0]), raised(ld, PATCH[0])*dim*rem[1])",
             "    lo = (raised(ln, PATCH[0])*(rem[1]+rem[0]), raised(ld, PATCH[0])*dim*rem[1])",
             "ArithmeticError: the minimal surface weight is wrong"),
            ("    dim = raised(n+1, PATCH[2])", "    dim = raised(n+1, PATCH[2]-1)",
             "ArithmeticError: the minimal surface weight is wrong"),
            ('        need(r[0]*bd <= bn*r[1], "the suppression is not below the coupling")',
             '        need(r[0]*bd >= bn*r[1], "the suppression is not below the coupling")',
             "ArithmeticError: the suppression is not below the coupling"),
            ('need(rejected == len(checks), "a control did not bite")',
             'need(rejected != len(checks), "a control did not bite")',
             "ArithmeticError: a control did not bite"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: the plaquette count is wrong"),
        )
        source = (BOX / "four109.py").read_text()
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
