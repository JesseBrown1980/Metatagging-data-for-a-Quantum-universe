"""Review 106: replay of the proof of the per-excitation bound, with controls.

Review 105 left one hypothesis open: that a local perturbation moves an m-quantum state by a factor at
most alpha^m.  This note proves it from two structural properties of a local operator on a graded space -
locality in the level - with a Schur complement applied twice.  Applying it once, with the single nearest
gap, would cost a factor 1/beta; applying it twice, with the two natural splits, does not.

The eigenvalues are counted by the signs of the leading principal minors, so none is ever computed, and
the minors themselves are checked against determinants computed by expansion over permutations.

(B1), (A1) and (A2) are now the input and are NOT proved here for the blocked SU(2) transfer operator.
No conclusion of Reviews 101 to 105 changes; no status changes; the checked homogeneous endpoint stays at
beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review106"
TARGETS = ROOT / "docs" / "REVIEW106-REPLAY-TARGETS.md"
PINS = {
    BOX / "levels106.py": "da653d0304eac4498600f2fe3fa80723e318b75f7ac8cd5bd31d683154b8dc84",
    BOX / "levels106.hbp": "a94cd83dcde9528c533fcdbb95a5d6405f958399b7e623b743eea942868819fe",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review106Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**PROOF OF A HYPOTHESIS.**",
                      "are NOT proved here for the blocked SU(2) transfer operator",
                      "The frontier has moved; it has not been closed.",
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
                out = run(BOX / "levels106.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "levels106.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "levels106.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R106_V0 statement=A_SCHUR_COMPLEMENT_EXCLUDES_EIGENVALUES_QUADRATICALLY_IN_THE"
                      "_COUPLING|evidence=PROVED_AND_CERTIFIED|cases=590|violations=0", lines[0])
        self.assertIn("cases_within_a_factor_four_of_the_boundary=28", lines[0])
        self.assertIn("bound_is=QUADRATIC_NOT_LINEAR|minors_checked_against_expansion=378", lines[0])
        self.assertIn("R106_V statement=EVERY_LEVEL_M_EIGENVALUE_STAYS_IN_ITS_OWN_WINDOW"
                      "|evidence=PROVED_AND_CERTIFIED|cases=120|violations=0|levels=4", lines[1])
        self.assertIn("eigenvalues_counted_by=THE_SIGNS_OF_THE_LEADING_PRINCIPAL_MINORS", lines[1])
        self.assertIn("hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL", lines[1])
        self.assertIn("R106_V1 statement=THE_ONLY_RESIDUAL_ROLE_OF_THE_VOLUME_IS_TO_NOT_CLOSE_THE_LEVEL"
                      "_GAPS", lines[2])
        self.assertIn("at_the_model_beta_1/439_largest_extensive_distortion=217841499/1000000", lines[2])
        self.assertIn("old_route_demanded_N_eps_at_most=64/100|slice_plaquettes=192", lines[2])
        self.assertIn("per_plaquette_now=217841499/192000000|per_plaquette_before=64/19200", lines[2])
        self.assertIn("R106_V2 statement=ONE_SPLIT_COSTS_A_FACTOR_OF_ONE_OVER_BETA_AND_TWO_SPLITS_DO_NOT",
                      lines[3])
        self.assertIn("worst_ratio_of_the_two_bounds=46/4", lines[3])
        self.assertIn("cases_where_two_splits_win=113|one_over_beta=16", lines[3])
        self.assertIn("R106_CONTROLS rejected=8/8", lines[4])
        self.assertIn("proves=HYPOTHESIS_S3_OF_REVIEW_105_FROM_LOCALITY_IN_THE_LEVEL", lines[5])
        self.assertIn("engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE", lines[5])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_105", lines[5])
        self.assertIn("new_open_input=THAT_THE_BLOCKED_TRANSFER_OPERATOR_HAS_SUCH_A_GRADING"
                      "|proved_here=NO|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO",
                      lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(verdict, "Theorem V0 failed")', 'need(not verdict, "Theorem V0 failed")',
             "ArithmeticError: Theorem V0 failed"),
            ('need(verdict, "Theorem V failed")', 'need(not verdict, "Theorem V failed")',
             "ArithmeticError: Theorem V failed"),
            ("        if above_hi != seen or above_lo != seen + DIMS[m]:\n            return False",
             "        if above_hi != seen and above_lo != seen + DIMS[m]:\n            return False",
             "ArithmeticError: a control did not bite"),
            ("    shift = r1//d1 + r2//d2 + 2", "    shift = r1//d1 + r2//d2 - 2",
             "ArithmeticError: Theorem V failed"),
            ("    shift = r1//d1 + r2//d2 + 2", "    shift = 0*(r1//d1 + r2//d2) + 2",
             "ArithmeticError: a control did not bite"),
            ("    return len(m) - low", "    return low",
             "ArithmeticError: Theorem V failed"),
            ("        if (v > 0) != (last > 0):", "        if (v > 0) == (last > 0):",
             "ArithmeticError: Theorem V failed"),
            ("            a[i][j] = (a[k][k]*a[i][j] - a[i][k]*a[k][j])//prev\n"
             "        prev = a[k][k]\n    return out",
             "            a[i][j] = (a[k][k]*a[i][j] + a[i][k]*a[k][j])//prev\n"
             "        prev = a[k][k]\n    return out",
             "ArithmeticError: the leading principal minors are wrong"),
            ('need(worst[0] > worst[1]*8, "the two-split bound is not better")',
             'need(worst[0] > worst[1]*20, "the two-split bound is not better")',
             "ArithmeticError: the two-split bound is not better"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: the level gaps cannot be kept open"),
        )
        source = (BOX / "levels106.py").read_text()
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
