"""Review 107: replay of the character grading of SU(2) and its hypotheses, with controls.

Review 106 proved the per-excitation bound from three hypotheses about an abstract graded space.  This
supplies the grading - the CHARACTER GRADING of SU(2), a link at spin j given the integer n = 2j and the
level of a state its total flux - and discharges the structural part of all three.

W1: a plaquette multiplies each of its four links by the fundamental and n (x) 1 = (n-1) + (n+1), so the
level moves by at most four.  Certified exactly as U_1 U_n = U_{n-1} + U_{n+1} between Chebyshev
polynomials with integer coefficients, with the tensor-power multiplicities cross-checked against the
ballot formula.  W2: every link lies in EXACTLY FOUR plaquettes, so at most 4m of the N terms act on a
state with m excited links, whatever N is - the whole difference from the triangle inequality.  W3: the
band structure is the character expansion, so beta is COMPUTED and not assumed, with an exact rational
tail bound.

WHAT REMAINS IS THE SIZE OF ONE TERM ON ONE PLAQUETTE.  This review discharges rather than reduces, but
it does not close the problem.  No conclusion of Reviews 101 to 106 changes; no status changes; the
checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review107"
TARGETS = ROOT / "docs" / "REVIEW107-REPLAY-TARGETS.md"
PINS = {
    BOX / "chars107.py": "c3796c3abc6557609f2d57edfcbff9a6d1b7df9be8872f81ca6c85678803c883",
    BOX / "chars107.hbp": "6826fbc2161b4850f3ad6f731e9c10fb7ee606842b486948dd854ab4dc6808b3",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review106Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction",
                      "**DISCHARGE OF STRUCTURAL HYPOTHESES.**",
                      "What remains an input is the size of one term",
                      "discharges rather than reduces",
                      "it does **not** close the problem",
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
                out = run(BOX / "chars107.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "chars107.hbp").read_bytes())

    def test_P1_to_P3_values(self):
        lines = (BOX / "chars107.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R107_W1 statement=A_PLAQUETTE_MOVES_THE_LEVEL_BY_AT_MOST_FOUR"
                      "|evidence=PROVED_AND_CERTIFIED|fusion_rule_checked_to_spin=24", lines[0])
        self.assertIn("characters=CHEBYSHEV_OF_THE_SECOND_KIND_WITH_INTEGER_COEFFICIENTS", lines[0])
        self.assertIn("level_changes=-4,-2,0,2,4|finite_range_k0=4", lines[0])
        self.assertIn("multiplicities_cross_checked_against_the_ballot_formula=336", lines[0])
        self.assertIn("R107_W2 statement=AT_MOST_FOUR_M_OF_THE_N_TERMS_ACT_ON_A_STATE_WITH_M_EXCITED"
                      "_LINKS|evidence=PROVED_AND_CERTIFIED"
                      "|every_link_lies_in_exactly_four_plaquettes=YES", lines[1])
        for piece in ("2:links=24,plaquettes=24", "3:links=81,plaquettes=81",
                      "4:links=192,plaquettes=192", "5:links=375,plaquettes=375,most_terms_acting=24"):
            self.assertIn(piece, lines[1])
        self.assertIn("bound_is_four_m_whatever_N_is=YES", lines[1])
        self.assertIn("R107_W3 statement=THE_BAND_STRUCTURE_IS_THE_CHARACTER_EXPANSION_AND_BETA_IS"
                      "_COMPUTED|evidence=PROVED_AND_CERTIFIED|truncation=40|tail=BOUNDED_EXACTLY"
                      "|sigma=2|largest_coupling_where_the_band_condition_holds=1/2", lines[2])
        self.assertIn("1/439:beta_at_most=2278/1000000:band_condition=HOLDS", lines[3])
        self.assertIn("1/2:beta_at_most=480388/1000000:band_condition=HOLDS", lines[3])
        self.assertIn("1/1:beta_at_most=866255/1000000:band_condition=FAILS", lines[3])
        self.assertIn("R107_CONTROLS rejected=7/7", lines[4])
        self.assertIn("grading=THE_CHARACTER_GRADING_OF_SU2", lines[5])
        self.assertIn("discharges=THE_STRUCTURAL_PART_OF_B1_A1_AND_A2", lines[5])
        self.assertIn("B1_discharged_for=THE_SINGLE_PLAQUETTE_MODEL_NOT_THE_BLOCKED_WEIGHT", lines[5])
        self.assertIn("what_remains=THE_SIZE_OF_ONE_TERM_WHICH_IS_NOW_A_ONE_PLAQUETTE_QUANTITY",
                      lines[5])
        self.assertIn("keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_106|closes_the_open_problem=NO",
                      lines[5])
        self.assertIn("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN",
                      lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ('need(left == right, "the fusion rule failed")',
             'need(left != right, "the fusion rule failed")',
             "ArithmeticError: the fusion rule failed"),
            ("        a, b = b, add(shift(b), negated(a))", "        a, b = b, add(shift(b), a)",
             "ArithmeticError: the fusion rule failed"),
            ('        need(state[n] == ballot(k, n), "the multiplicities disagree")',
             '        need(state[n] != ballot(k, n), "the multiplicities disagree")',
             "ArithmeticError: the multiplicities disagree"),
            ('    need(seen == {-4, -2, 0, 2, 4}, "the level changes are wrong")',
             '    need(seen == {-4, -2, 0, 2}, "the level changes are wrong")',
             "ArithmeticError: the level changes are wrong"),
            ('    need(set(count.values()) == {PLAQ_LINKS}, '
             '"a link is not in exactly four plaquettes")',
             '    need(set(count.values()) == {PLAQ_LINKS+1}, '
             '"a link is not in exactly four plaquettes")',
             "ArithmeticError: a link is not in exactly four plaquettes"),
            ('        need(act <= PLAQ_LINKS*len(excited), '
             '"more terms act than the counting allows")',
             '        need(act < PLAQ_LINKS*len(excited), '
             '"more terms act than the counting allows")',
             "ArithmeticError: more terms act than the counting allows"),
            ('    need(len(links) == 3*raised(side, 3), "the link count is wrong")',
             '    need(len(links) == 4*raised(side, 3), "the link count is wrong")',
             "ArithmeticError: the link count is wrong"),
            ('        need(shown*den >= num*REPORT, "the reported bound is not an upper bound")',
             '        need(shown*den <= num*REPORT, "the reported bound is not an upper bound")',
             "ArithmeticError: the reported bound is not an upper bound"),
            ('    need(best is not None, "the band condition never holds")',
             '    need(best is None, "the band condition never holds")',
             "ArithmeticError: the band condition never holds"),
            ('need(rejected == len(checks), "a control did not bite")',
             'need(rejected != len(checks), "a control did not bite")',
             "ArithmeticError: a control did not bite"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: the link count is wrong"),
        )
        source = (BOX / "chars107.py").read_text()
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
