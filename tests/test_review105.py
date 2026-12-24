"""Review 105: replay of the replacement of the triangle inequality over the slice, with controls.

Reviews 101 to 104 reduce the box-number error to a two-sided comparison of spectra, and everything after
that is proved.  The one large factor left was the single estimate used to supply the distance: the
unexplained part of the blocked action is a sum of one local term per plaquette of the slice, and the
distance was bounded by the triangle inequality, d <= N eps with N = 192.  Lemma R0 shows that bound is
TIGHT for the spread, so it cannot be improved as it stands.  Theorem R needs the comparison only on the
low-lying spectrum, which leaves the volume factor multiplying the model's spectral tail alone.  Theorem S
replaces the sum over plaquettes by a sum over excitation levels, which caps the distortion PER EXCITATION
and places NO CAP on the total across the slice.

The level-wise hypothesis of Theorem S is the new open input and is NOT proved here.  No conclusion of
Reviews 101 to 104 changes; no status changes; the checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review105"
TARGETS = ROOT / "docs" / "REVIEW105-REPLAY-TARGETS.md"
PINS = {
    BOX / "cluster105.py": "6ee768074ef85473f9a2d828e74e5f2f21bfc4c40a07e64f1ce936517c3bd934",
    BOX / "cluster105.hbp": "12c5a6b7f8734b8dd4a534eee40916443ece94164983e93accf1f404624c986d",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review105Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**REPLACEMENT OF AN ESTIMATE.**",
                      "is the new open input and is NOT proved here",
                      "replaces one open problem by a weaker open problem; it does not close it",
                      "Mutations that do not discriminate, recorded rather than counted",
                      "stays at **\u03b2 \u2264 17/50**",
                      "The continuum mass gap is OPEN."):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "cluster105.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "cluster105.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "cluster105.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R105_R0 statement=THE_TRIANGLE_INEQUALITY_IS_TIGHT_FOR_THE_SPREAD"
                      "|evidence=PROVED_AND_CERTIFIED|slice_sizes=1,2,3,8,24,192", lines[0])
        self.assertIn("consequence=THE_VOLUME_FACTOR_IS_REAL_AND_THE_SPREAD_ROUTE_CANNOT_BE_RESCUED",
                      lines[0])
        self.assertIn("R105_R statement=THE_COMPARISON_IS_ONLY_NEEDED_ON_THE_LOW_LYING_SPECTRUM"
                      "|evidence=PROVED_AND_CERTIFIED|cases=462|violations=0"
                      "|cases_where_the_comparison_of_review_104_fails_on_the_tail=270"
                      "|volume_factor_now_multiplies=THE_SPECTRAL_TAIL_ONLY", lines[1])
        self.assertIn("R105_S statement=THE_SUM_OVER_PLAQUETTES_IS_REPLACED_BY_A_SUM_OVER_EXCITATION_LEVELS"
                      "|evidence=PROVED_AND_CERTIFIED|cases=867|violations=0"
                      "|cases_with_an_eigenvalue_distorted_by_more_than_two_excitations_worth=243"
                      "|cap_on_the_total_distortion_across_the_slice=NONE", lines[2])
        self.assertIn("R105_BUDGET threshold=1/25|model_box_number=1/500|slice_plaquettes=192"
                      "|separation=2|largest_admissible_box_ratio=19803/1000000", lines[3])
        self.assertIn("old_route_cap_per_plaquette=1+5988/1000000", lines[3])
        self.assertIn("theorem_S_cap_per_excitation=4436565/1000000"
                      "|theorem_S_cap_on_the_total=NONE", lines[3])
        self.assertIn("R105_CONTROLS rejected=8/8", lines[4])
        self.assertIn("replaces=THE_TRIANGLE_INEQUALITY_OVER_THE_SLICE_OF_REVIEWS_101_TO_104", lines[5])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_102_103_104", lines[5])
        self.assertIn("new_open_input=A_BOUNDED_DISTORTION_PER_EXCITATION_LEVEL_WHICH_A_CLUSTER_EXPANSION"
                      "_SUPPLIES|proved_here=NO|weaker_than_the_old_open_input=YES", lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(ok, "Theorem R failed")', 'need(not ok, "Theorem R failed")',
             "ArithmeticError: Theorem R failed"),
            ('need(ok, "Theorem S failed")', 'need(not ok, "Theorem S failed")',
             "ArithmeticError: Theorem S failed"),
            ("xn = raised(q+p, t)*head*raised(ld, t) + raised(ln*q, t)*tail",
             "xn = raised(q+p, t)*head*raised(ld, t)",
             "ArithmeticError: Theorem R failed"),
            ("        if not a[i]*raised(ad, m)*b[0] <= a[0]*raised(an, m)*b[i]:",
             "        if not a[i]*raised(ad, m)*b[0] >= a[0]*raised(an, m)*b[i]:",
             "ArithmeticError: Theorem S was not exercised"),
            ("        if not b[i]*raised(bd, m) <= b[0]*raised(bn, m):",
             "        if not b[i]*raised(bd, m) >= b[0]*raised(bn, m):",
             "ArithmeticError: Theorem S was not exercised"),
            ("        if holds(mid):\n            lo = mid\n        else:\n            hi = mid-1",
             "        if holds(mid):\n            hi = mid-1\n        else:\n            lo = mid",
             "ArithmeticError: the budget is empty at its floor"),
            ("terms = [[1 if s > j else 0 for s in range(n+1)] for j in range(n)]",
             "terms = [[1 if s >= j else 0 for s in range(n+1)] for j in range(n)]",
             "ArithmeticError: a local term does not have unit spread"),
            ("    return an*an*xd*xd <= raised(xd+xn, 2)*a2, (xn, xd)",
             "    return an*an*xd*xd <= raised(xd+xn, 2)*a2*2, (xn, xd)",
             "ArithmeticError: a control did not bite"),
            ("    return san*ud <= un*sad, (un, ud)",
             "    return san*ud <= un*sad*2, (un, ud)",
             "ArithmeticError: a control did not bite"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: Theorem R failed"),
        )
        source = (BOX / "cluster105.py").read_text()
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
