"""Review 108: replay of the computation of the one-plaquette departure, with controls.

Review 107 left exactly one input - the size of one term on one plaquette.  Being a one-plaquette
quantity it can be COMPUTED, and this computes it exactly through the character expansion, where every
group integral becomes rational arithmetic on the coefficients.

X1: the characters of SU(2) are orthonormal, certified by expanding in the Chebyshev basis and reading the
trivial coefficient.  X2: convolution multiplies the coefficients and divides by the dimension, so one
decimation step takes c_n to c_n^2/(n+1); classical, with its algebra certified here.  X3: the departure
of the blocked weight from the fitted single-plaquette model, every ratio carried as a certified integer
interval.  X4: the computed departure MEETS what Reviews 105 and 106 require at every coupling tested, by
a factor between 23 and 79480, and this is ASSERTED and not merely printed.

THE BLOCKING IS DECIMATION ALONG ONE DIRECTION.  THE FULL FOUR-DIMENSIONAL BLOCKING OF THE WILSON ACTION
IS NOT COMPUTED HERE.  No conclusion of Reviews 101 to 107 changes; no status changes; the checked
homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review108"
TARGETS = ROOT / "docs" / "REVIEW108-REPLAY-TARGETS.md"
PINS = {
    BOX / "block108.py": "cd0415eade53435d423ff25999f9973e85fb795fae1112ea93523181a795916a",
    BOX / "block108.hbp": "d96bb7ddff4c5baa140b2823800934dfb82fccd3fb2b67b745f786a95684ee42",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review106Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**COMPUTATION OF THE LAST INPUT.**",
                      "is NOT computed here",
                      "discharges the last input **in a model**",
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
                out = run(BOX / "block108.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "block108.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "block108.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 8)
        self.assertIn("R108_X1 statement=THE_CHARACTERS_OF_SU2_ARE_ORTHONORMAL"
                      "|evidence=PROVED_AND_CERTIFIED|pairs_checked=289", lines[0])
        self.assertIn("group_integrals_become_rational_arithmetic=YES", lines[0])
        self.assertIn("R108_X2 statement=CONVOLUTION_MULTIPLIES_THE_COEFFICIENTS_AND_DIVIDES_BY_THE"
                      "_DIMENSION", lines[1])
        self.assertIn("associative=YES|delta_is_the_unit=YES|top_spin=16", lines[1])
        self.assertIn("R108_X3 statement=THE_ONE_PLAQUETTE_DEPARTURE_IS_A_COMPUTED_NUMBER_NOT_AN"
                      "_ASSUMPTION|evidence=COMPUTED_EXACTLY"
                      "|blocking=DECIMATION_ALONG_ONE_DIRECTION", lines[2])
        self.assertIn("every_ratio_is_a_certified_interval=YES", lines[2])
        self.assertIn("largest_departure_over_the_couplings=9131/1000000", lines[2])
        for piece in ("1/20:fitted_coupling=1248/1000000:departure_at_most=3/1000000",
                      "1/4:fitted_coupling=30617/1000000:departure_at_most=504/1000000",
                      "1/2:fitted_coupling=115642/1000000:departure_at_most=9131/1000000"
                      ":meets_the_requirement=YES"):
            self.assertIn(piece, lines[3])
        self.assertNotIn("meets_the_requirement=NO", lines[3])
        self.assertIn("R108_X4 statement=THE_COMPUTED_DEPARTURE_IS_COMPARED_WITH_WHAT_REVIEWS_105_AND"
                      "_106_ASK|evidence=COMPUTED_EXACTLY|alpha=4436565/1000000", lines[4])
        self.assertIn("requirement_eps_at_most=3436565/16000000", lines[4])
        self.assertIn("R108_CONTROLS rejected=7/7", lines[5])
        self.assertIn("computes=THE_LAST_INPUT_LEFT_BY_REVIEW_107", lines[6])
        self.assertIn("blocking=DECIMATION_ALONG_ONE_DIRECTION_WHERE_THE_CHARACTER_ALGEBRA_CLOSES",
                      lines[6])
        self.assertIn("four_dimensional_blocking_of_the_wilson_action=NOT_COMPUTED_HERE", lines[6])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_107|closes_the_open_problem=NO",
                      lines[6])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[7])

    def test_N1_negative_controls(self):
        cases = (
            ('need(value == (1 if a == b else 0), "the characters are not orthonormal")',
             'need(value == (0 if a == b else 1), "the characters are not orthonormal")',
             "ArithmeticError: the characters are not orthonormal"),
            ("        out.append((num, k+1))", "        out.append((num, 1))",
             "ArithmeticError: the delta is not the unit"),
            ('    need(m[0] < m[1], "the character series is not under control")',
             '    need(m[0] > m[1], "the character series is not under control")',
             "ArithmeticError: the character series is not under control"),
            ('        need(shown*ed >= en*REPORT, "the reported departure is not an upper bound")',
             '        need(shown*ed <= en*REPORT, "the reported departure is not an upper bound")',
             "ArithmeticError: the reported departure is not an upper bound"),
            ("    return -(-raised(2*bn, cut)*2*bn//room)", "    return 0",
             "ArithmeticError: a control did not bite"),
            ("        if r[0]*target[1] <= target[0]*r[1]:",
             "        if r[0]*target[1] >= target[0]*r[1]:",
             "ArithmeticError: the character series is not under control"),
            ("    return ALPHA[0] - ALPHA[1], ALPHA[1]*LINKS*MAXLEVEL",
             "    return ALPHA[0] - ALPHA[1], ALPHA[1]*LINKS*MAXLEVEL*100000",
             "ArithmeticError: the computed departure exceeds what Reviews 105 and 106 require"),
            ("        if num > 0 and num*best[1] > best[0]*den:",
             "        if num > 0 and num*best[1] < best[0]*den:",
             "ArithmeticError: a control did not bite"),
            ('        need(d <= top, "the degree is above the basis")',
             '        need(d <= top//2, "the degree is above the basis")',
             "ArithmeticError: the degree is above the basis"),
            ('need(rejected == len(checks), "a control did not bite")',
             'need(rejected != len(checks), "a control did not bite")',
             "ArithmeticError: a control did not bite"),
            ("if e & 1:", "if e & 2:",
             "ArithmeticError: the character series is not under control"),
        )
        source = (BOX / "block108.py").read_text()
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
