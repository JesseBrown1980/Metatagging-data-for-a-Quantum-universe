"""Review 110: replay of the correction, the absorbing region and the composed chain, with controls.

Reviews 105 to 109 used the threshold exp(e) <= 1 + 1/25, which is LOOSER than the registered requirement
e(2) <= 359/10000.  Z0 corrects it with an exact rational bound on the exponential and redoes the budget:
the cap per excitation falls from 4436565 to 4244683 millionths and the admissible departure from 3436565
to 3244683 over sixteen million.  NOTHING FAILS.

Z1: the region rho <= 1/55 is ABSORBING and super-exponentially contracting - one step from the boundary
lands below ten to the minus eight, two steps below ten to the minus thirty-three.  Z2: the corrected
budget is met at six probes across the region, worst at the boundary with headroom 48910199, and the
probe at 1/439 reproduces Review 109's figure.  Z3: the chain composed under ONE hypothesis.

(H) IS NOT PROVED HERE AND NOTHING HERE WEAKENS IT.  It is the remaining physics and it is open.  No
status changes; the checked homogeneous endpoint stays at beta <= 17/50; the continuum mass gap is OPEN.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review110"
TARGETS = ROOT / "docs" / "REVIEW110-REPLAY-TARGETS.md"
PINS = {
    BOX / "close110.py": "a8163d085ee2ff02c0d28830e14db2a84c161414eb4caad7e8e50bd48cf288ab",
    BOX / "close110.hbp": "f86c416cd53c4020a67b8f05bb4f0ecbbb7935f7be3fbabeeb8dd02488c095ce",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review110Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**CORRECTION AND COMPOSITION.**",
                      "is NOT proved here, and nothing here weakens it",
                      "the **remaining physics**, and open",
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
                out = run(BOX / "close110.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "close110.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "close110.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 8)
        self.assertIn("R110_Z0 statement=THE_THRESHOLD_USED_BY_REVIEWS_105_TO_109_WAS_LOOSER_THAN"
                      "_THE_REGISTERED_ONE|evidence=PROVED_AND_CERTIFIED"
                      "|registered_e2=359/10000", lines[0])
        self.assertIn("exp_bound_at_most=1036553/1000000|old_threshold=1+1/25", lines[0])
        self.assertIn("old_cap_per_excitation=4436565/1000000"
                      "|corrected_cap_per_excitation=4244683/1000000", lines[0])
        self.assertIn("old_requirement=3436565/16000000"
                      "|corrected_requirement=3244683/16000000|nothing_fails=YES", lines[0])
        self.assertIn("R110_Z1 statement=THE_STRONG_COUPLING_REGION_IS_ABSORBING_AND_SUPER"
                      "_EXPONENTIALLY_CONTRACTING|evidence=PROVED_AND_CERTIFIED"
                      "|region=rho_at_most_1/55", lines[1])
        self.assertIn("after_one_step_below=1/100000000", lines[1])
        self.assertIn("each_step_strictly_decreases_the_suppression=YES", lines[1])
        self.assertIn("R110_Z2 statement=THE_CORRECTED_BUDGET_HOLDS_EVERYWHERE_IN_THE_REGION"
                      "|evidence=COMPUTED_EXACTLY|probes=6|worst_is_at_the_boundary=YES", lines[2])
        self.assertIn("corrected_requirement=3244683/16000000", lines[2])
        for piece in ("1/55:departure_at_most=4146224921493810047907",
                      "headroom=48910199",
                      "1/439:departure_at_most=16082311630685963",
                      "headroom=12609672798098"):
            self.assertIn(piece, lines[3])
        self.assertIn("R110_Z3 statement=THE_CHAIN_CLOSES_UNDER_ONE_HYPOTHESIS"
                      "|evidence=COMPOSED_AND_CERTIFIED"
                      "|hypothesis=SOME_BLOCKING_STEP_REACHES_rho_AT_MOST_1/55", lines[4])
        self.assertIn("link4=THE_BOX_NUMBER_IS_INSIDE_THE_REGISTERED_THRESHOLD_359/10000", lines[4])
        self.assertIn("link5=THE_SPECTRAL_RATIO_AT_THAT_SCALE_835/1000", lines[4])
        self.assertIn("hypothesis_proved_here=NO|hypothesis_weakened_here=NO", lines[4])
        self.assertIn("R110_CONTROLS rejected=7/7", lines[5])
        self.assertIn("corrects=THE_THRESHOLD_OF_REVIEWS_105_TO_109|nothing_fails=YES", lines[6])
        self.assertIn("the_hypothesis=FINITELY_MANY_BLOCKING_STEPS_REACH_THE_STRONG_COUPLING_REGION"
                      "|proved_here=NO|weakened_here=NO|this_is_the_remaining_physics=YES", lines[6])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_109|closes_the_open_problem=NO",
                      lines[6])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[7])

    def test_N1_negative_controls(self):
        cases = (
            ('    need(tn*OLD_THRESHOLD[1] < td*(OLD_THRESHOLD[1]+OLD_THRESHOLD[0]),',
             '    need(tn*OLD_THRESHOLD[1] > td*(OLD_THRESHOLD[1]+OLD_THRESHOLD[0]),',
             "ArithmeticError: the registered threshold is not tighter"),
            ('    need(en*od < on*ed, "the corrected requirement is not tighter")',
             '    need(en*od > on*ed, "the corrected requirement is not tighter")',
             "ArithmeticError: the corrected requirement is not tighter"),
            ('        need(na*b < a*nb, "the step did not decrease the suppression")',
             '        need(na*b > a*nb, "the step did not decrease the suppression")',
             "ArithmeticError: the step did not decrease the suppression"),
            ('        need(dn*ed <= en*dd, "the departure exceeds the corrected requirement")',
             '        need(dn*ed >= en*dd, "the departure exceeds the corrected requirement")',
             "ArithmeticError: the departure exceeds the corrected requirement"),
            ("    tail_num = raised(xn, terms+1)*(xd*(terms+2))", "    tail_num = 0",
             "ArithmeticError: the series tail was dropped"),
            ("    dim = raised(n+1, PATCH[2])", "    dim = raised(n+1, PATCH[2]-1)",
             "ArithmeticError: the minimal surface weight is wrong"),
            ("    return raised(rn, PATCH[0])*(pd+pn), "
             "raised(rd, PATCH[0])*raised(2, PATCH[2])*pd",
             "    return raised(rn, PATCH[0])*(pd+pn), "
             "raised(rd, PATCH[0])*raised(2, PATCH[2]-1)*pd",
             "ArithmeticError: one step does not land below ten to the minus eight"),
            ("    need(steps[0][0]*raised(10, 8) < steps[0][1], "
             '"one step does not land below ten to the minus eight")',
             "    need(steps[0][0]*raised(10, 10) < steps[0][1], "
             '"one step does not land below ten to the minus eight")',
             "ArithmeticError: one step does not land below ten to the minus eight"),
            ("    need(steps[1][0]*raised(10, 33) < steps[1][1], "
             '"two steps do not land below ten to the minus 33")',
             "    need(steps[1][0]*raised(10, 36) < steps[1][1], "
             '"two steps do not land below ten to the minus 33")',
             "ArithmeticError: two steps do not land below ten to the minus 33"),
            ('        need(2*rem[0] < rem[1], "the probe is outside the radius")',
             '        need(2*rem[0] > rem[1], "the probe is outside the radius")',
             "ArithmeticError: the probe is outside the radius"),
            ('need(rejected == len(checks), "a control did not bite")',
             'need(rejected != len(checks), "a control did not bite")',
             "ArithmeticError: a control did not bite"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: the minimal surface weight is wrong"),
        )
        source = (BOX / "close110.py").read_text()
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
