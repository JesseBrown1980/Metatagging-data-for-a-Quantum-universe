"""Review 116: replay of the Lemma V1 correction, with controls.

A CORRECTION, and the OLDEST of the audit's findings to be repaired.

Lemma V1 of Review 106 states sigma beta (1 + c M eps) < 1 - c m eps.  Both occurrences are the SAME
distortion counted over different sets - M = 192 plaquettes against m = 3 levels - so they are locked
at M/m = 64 and a solution must move them together.  The program bisects the left as a free variable
while the right stays FROZEN at 3/1000, and the answer it returns asserts a left-hand distortion about
1134 times the right-hand one it was solved against.

Solved with one eps the condition gives c M eps < M (1 - sigma beta) / (sigma beta M + m), which rises
to M/m = 64 as beta falls to zero and NEVER REACHES IT.  The reported 217841499/10^6 exceeds 64, so it
was unattainable at ANY coupling.

The defensible values are 49326278/10^6 at the model coupling and 6222222/10^6 at the instance
coupling, and the gain over the old 64/100 is about SEVENTY-SEVEN fold where Review 106 reported about
THREE HUNDRED AND FORTY.  THE GAIN IS STILL REAL AND LARGE; what is withdrawn is its size.

Theorem V0, Theorem V and Lemma V2 are UNTOUCHED, no later review consumes this number, and Review
106's frozen receipt is NOT rewritten.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review116"
TARGETS = ROOT / "docs" / "REVIEW116-REPLAY-TARGETS.md"
PINS = {
    BOX / "budget116.py": "c7a4158ebc8bb795d180d23fc90b764c67aba99921f5310d1be7fed3b09a4afd",
    BOX / "budget116.hbp": "e11b15667c8cd64a933e1c6f701f9ef83e0fa262de9992dea1f33e396eeace23",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review116Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("**CORRECTION.**",
                      "By an adversarial agent review",
                      "the gain is still real and large",
                      "**Theorem V0, Theorem V and Lemma V2 are untouched**",
                      "no later review consumes the number",
                      "does not advance the open question",
                      "No division operator and no rational-number library",
                      "all nine caught"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "budget116.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "budget116.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "budget116.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R116_H1 statement=THE_TWO_SIDES_OF_LEMMA_V1_WERE_SOLVED_AT_DIFFERENT_VALUES",
                      lines[0])
        self.assertIn("left_hand_c_M_eps=BISECTED_AS_A_FREE_VARIABLE", lines[0])
        self.assertIn("right_hand_c_m_eps=FROZEN_AT_c_LEVELS_EPS=3/1000", lines[0])
        self.assertIn("reported_left=217841499/1000000|matching_right=192/1000", lines[0])
        self.assertIn("they_differ_by_about=1134_FOLD|but_they_are_locked_at=M_over_m=64", lines[0])
        self.assertIn("reproduced_from_review_106=YES", lines[0])
        self.assertIn("R116_H2 statement="
                      "THE_REPORTED_VALUE_IS_ABOVE_A_CEILING_THAT_HOLDS_AT_EVERY_COUPLING", lines[1])
        self.assertIn("ceiling=M/m=192/3", lines[1])
        self.assertIn("reported_exceeds_the_ceiling=YES", lines[1])
        self.assertIn("so_it_was_unattainable_at_ANY_coupling=YES|couplings_probed=6", lines[1])
        self.assertIn("R116_H3 statement=THE_DEFENSIBLE_VALUES", lines[2])
        self.assertIn("at_the_model_beta_1/439=49326278/1000000_EXACTLY_83904/1701", lines[2])
        self.assertIn("at_the_instance_beta_1/16=6222222/1000000_EXACTLY_2688/432", lines[2])
        self.assertIn("R116_H4 statement=THE_GAIN_IS_REAL_AND_REMAINS_LARGE", lines[3])
        self.assertIn("reported_gain=ABOUT_340_FOLD|corrected_gain=ABOUT_77_FOLD", lines[3])
        self.assertIn("symmetric_reading_allowance=437/441", lines[3])
        self.assertIn("so_this_correction_adopts=ABOUT_77_FOLD", lines[3])
        self.assertIn("R116_SCOPE_NOTE statement=WHAT_DOES_NOT_MOVE", lines[4])
        self.assertIn("theorem_V0=UNTOUCHED|theorem_V=UNTOUCHED|lemma_V2=UNTOUCHED", lines[4])
        self.assertIn("no_later_review_consumes_this_number=YES", lines[4])
        self.assertIn("R116_CONTROLS", lines[5])
        self.assertIn("rejected=8/8", lines[5])
        self.assertIn("class=CORRECTION|node=YM4-BUDGET-R116", lines[6])
        self.assertIn("corrects=LEMMA_V1_OF_YM4-LEVELS-R106", lines[6])
        self.assertIn("the_gain_is_still_real_and_large=YES", lines[6])
        self.assertIn("oldest_audit_finding_repaired=YES", lines[6])
        self.assertIn("R94_stays=CONDITIONAL|R89_stays=CONDITIONAL", lines[6])
        self.assertIn("checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ("SLICE = 192  ", "SLICE = 1920 ",
             "ArithmeticError: the two sides are not further apart than their fixed ratio"),
            ("LEVELS = 3   ", "LEVELS = 1   ",
             "ArithmeticError: the model figure is not reproduced"),
            ("    den = sigma*bn*cap + m*bd", "    den = sigma*bn*cap",
             "ArithmeticError: an allowance reached or passed the ceiling"),
            ("    num = cap*(bd - sigma*bn)", "    num = cap*bd",
             "ArithmeticError: the corrected instance value is not smaller"),
            ("    return (cap, m)", "    return (cap*1000, m)",
             "ArithmeticError: the reported value does not exceed the ceiling"),
            ("    inner = grid - LEVELS*CONST*grid*EPS[0]//EPS[1]", "    inner = grid",
             "ArithmeticError: the model figure is not reproduced"),
            ("    need((shown_model, shown_inst) == (49326278, 6222222),",
             "    need((shown_model, shown_inst) == (49326279, 6222222),",
             "ArithmeticError: a corrected figure moved"),
            ("    need((gain_reported, gain_corrected, gain_symmetric) == (340, 77, 1),",
             "    need((gain_reported, gain_corrected, gain_symmetric) == (340, 340, 1),",
             "ArithmeticError: a gain figure moved"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: controls"),
        )
        source = (BOX / "budget116.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "budget116.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "budget116.hbp"
            bad.write_bytes((BOX / "budget116.hbp").read_bytes().replace(b"49326278", b"49326279"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "budget116.hbp"])
            rejected += 1
        self.assertEqual(rejected, 10)
        print("R116_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
