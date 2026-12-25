"""Review 112: replay of the corrected coupling convention and the repaired Lemma B1, with controls.

A CORRECTION.  Corollary B4 of Review 111 passed the Wilson coupling 23/10 into a character expansion
whose parameter multiplies Tr U, while the project's weight is exp(beta * Tr U / 2), fixed in section 1
of Review 93.  It therefore evaluated the theory at beta = 23/5.

Read correctly, the suppression at the physical point is 958558/10^6, which is BELOW one, and the window
between the criterion and the physical point is a factor of 62, not 124.  Review 111's own assertion that
the suppression exceeds one FAILS at the corrected coupling; a control certifies that.

C3 repairs Lemma B1.  Its refutation of the A-1 claim stands - six plaquettes really do meet along one
link - but one shared link joins at most six plaquettes, so a connected animal of area A has at least
ceil((A-1)/5) shared links, which is two from area seven.  A per-plaquette factor survives there.  THE
RADIUS IS NOT RECOMPUTED, because the polymer remainder it would pass through is used by Review 111
without derivation; that is recorded as open.

Lemma B2 and Theorem B3 of Review 111 stand.  No conclusion of Reviews 101 to 110 changes.  The error
corrected here was found by an adversarial agent review, not by the author of Review 111.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review112"
TARGETS = ROOT / "docs" / "REVIEW112-REPLAY-TARGETS.md"
PINS = {
    BOX / "correct112.py": "345d2f5f184fdf9962af2e9fb946ab16c6d072ade041a69dd23310a64ae4da9d",
    BOX / "correct112.hbp": "fe5de4dbea558706b8f5c00969ed839864c2e245d14de6116d83caa36a1cfb53",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review112Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("**CORRECTION.**",
                      "By an adversarial agent review",
                      "the suppression at the physical point is **below one**",
                      "**weakened and not closed**",
                      "**not recomputed here**",
                      "does not advance the open question",
                      "stays at **\u03b2 \u2264 17/50**",
                      "Mutations that do not discriminate, recorded and not counted"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "correct112.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "correct112.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "correct112.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 6)
        self.assertIn("R112_C1 statement=THE_PHYSICAL_COUPLING_WAS_NOT_HALVED", lines[0])
        self.assertIn("project_weight=exp(beta*TrU/2)_REVIEW_93_SECTION_1", lines[0])
        self.assertIn("expansion_parameter_is=beta/2|review_111_passed=beta", lines[0])
        self.assertIn("so_it_evaluated=46/10|intended=23/10", lines[0])
        self.assertIn("R112_C2 statement=THE_SUPPRESSION_AT_THE_PHYSICAL_POINT_IS_BELOW_ONE",
                      lines[1])
        self.assertIn("withdrawn=REVIEW_111_COROLLARY_B4_SUPPRESSION_AND_WINDOW", lines[1])
        self.assertIn("reported_was=1394932/1000000|corrected_is=958558/1000000|above_one=NO",
                      lines[1])
        self.assertIn("no_suppression_at_all=WITHDRAWN", lines[1])
        self.assertIn("window_reported_was=124|window_is=62", lines[1])
        self.assertIn("R112_C3 statement=LEMMA_B1_IS_WEAKENED_NOT_CLOSED", lines[2])
        self.assertIn("least_shared_links_by_area=0,1,1,1,1|wanted_A_minus_one=0,1,2,3,4", lines[2])
        self.assertIn("six_plaquettes_on_one_link_share=1_link", lines[2])
        self.assertIn("forced_shared_links=ceil((A-1)/5)|first_area_with_two=7", lines[2])
        self.assertIn("radius_recomputed_here=NO", lines[2])
        self.assertIn("R112_OPEN statement=WHAT_THIS_CORRECTION_LEAVES_OPEN", lines[3])
        self.assertIn("the_polymer_remainder_as_a_relative_error=NOT_DERIVED", lines[3])
        self.assertIn("the_window=STILL_OPEN_AT_A_FACTOR_OF_62", lines[3])
        self.assertIn("R112_CONTROLS", lines[4])
        self.assertIn("rejected=8/8", lines[4])
        self.assertIn("class=CORRECTION|node=YM4-CORRECT-R112", lines[5])
        self.assertIn("corrects=YM4-SHARP-R111_COROLLARY_B4_AND_LEMMA_B1", lines[5])
        self.assertIn("stands=LEMMA_B2_AND_THEOREM_B3_OF_YM4-SHARP-R111", lines[5])
        self.assertIn("found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR", lines[5])
        self.assertIn("advances_the_open_question=NO|closes_the_open_problem=NO", lines[5])
        self.assertIn("R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED"
                      "|continuum_mass_gap=OPEN", lines[5])

    def test_N1_negative_controls(self):
        cases = (
            ("HALF = 2 ", "HALF = 1 ",
             "ArithmeticError: the corrected reading is not below one"),
            ("CRITERION = (18494, 1000000)", "CRITERION = (9247, 1000000)",
             "ArithmeticError: a window ratio moved"),
            ("WILSON = (23, 10) ", "WILSON = (23, 20) ",
             "ArithmeticError: the uncorrected reading is not above one"),
            ("LINK_PLAQUETTES = 6 ", "LINK_PLAQUETTES = 5 ",
             "ArithmeticError: a link is not in exactly six plaquettes"),
            ("JOIN = LINK_PLAQUETTES - 1 ", "JOIN = LINK_PLAQUETTES ",
             "ArithmeticError: controls"),
            ('need(enumerated == (0, 1, 1, 1, 1)', 'need(enumerated == (0, 1, 2, 3, 4)',
             "ArithmeticError: the enumerated minima moved"),
            ("EXACT = (0, 1, 20, 458, 11132, 280175)", "EXACT = (0, 1, 20, 458, 11132, 280176)",
             "ArithmeticError: an animal count moved"),
            ("TRUNCATION = 40", "TRUNCATION = 12",
             "ArithmeticError: a reported suppression moved"),
            ("if e & 1:", "if e & 2:",
             "ArithmeticError: the uncorrected reading is not above one"),
            ('need(shared == 1, "six plaquettes on one link do not share exactly one link")',
             'need(shared == 2, "six plaquettes on one link do not share exactly one link")',
             "ArithmeticError: six plaquettes on one link do not share exactly one link"),
        )
        source = (BOX / "correct112.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "correct112.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "correct112.hbp"
            bad.write_bytes((BOX / "correct112.hbp").read_bytes().replace(b"958558", b"958559"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "correct112.hbp"])
            rejected += 1
        self.assertEqual(rejected, 11)
        print("R112_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
