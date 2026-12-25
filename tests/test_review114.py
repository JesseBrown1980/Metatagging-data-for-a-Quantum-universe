"""Review 114: replay of the four repairs from the audit, with controls.

F1.  Theorem Z3 of Review 110 carried evidence=COMPOSED_AND_CERTIFIED while ONE comparison of two
constants stood behind it and its five links were text in a format string.  Composed here, the chain
demands a reference box number of 7957/10^6, about FOUR AND A HALF TIMES TIGHTER than the registered
359/10000.

F2.  Theorem L of Review 103 is stated for a product over sites while its proof writes each factor on
its OWN block.  The anchored kernel keeps reflection positivity in 16 of 16 parameter sets here; with
one factor reading across the reflection plane it fails in 12 of 16.  The sentence that Review 97's
smearing is a product over sites by construction is WITHDRAWN, because that stencil reaches one fine
link per step.  DECIMATION IS ANCHORED, so Reviews 108 to 111 are unaffected.

F3.  Lemma 3 of Review 89 writes the first term of a logarithmic derivative as positive when it is
2(my - rho)/((1+my)(1+rho)), NON-POSITIVE because rho >= my.  THE LEMMA IS TRUE; the repair is that psi
decreases along the level set of F, certified at eight levels by exact rational enclosure of rho, with
no division anywhere - every comparison is cross-multiplied over integer pairs.

F4.  M3 and M4 of Review 98 are certified at whole-number q from 2 to 6, while Review 82 uses
q = (n+1)/n between 64/63 and 3/2.  The sets are DISJOINT, and Review 98's proof of M3 chains whole
powers and does not extend.  Nothing downstream is wrong - M4 is Holder, M3 is Schatten monotonicity -
but "M3 and M4 in general" and "laws closed" are withdrawn.  M4 is certified at the exponents used.

NO TRUE THEOREM IS WITHDRAWN and no frozen receipt is rewritten.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review114"
TARGETS = ROOT / "docs" / "REVIEW114-REPLAY-TARGETS.md"
PINS = {
    BOX / "repairs114.py": "b632cac07ada39d87c8844eb6eda962a7bacab3527ef7eee96d2f38ebe987659",
    BOX / "repairs114.hbp": "e46f463787ebe7f192f1a8c1e871c335e0b7bfb543389faa980853d41082ef53",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review114Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("**FOUR REPAIRS.**",
                      "By an adversarial agent review",
                      "**no true theorem is withdrawn**",
                      "**Lemma 3 is true and repaired**",
                      "tighter than the registered threshold",
                      "does not advance the open question",
                      "no division operator and no rational-number library",
                      "Mutations that do not discriminate, recorded and not counted"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "repairs114.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "repairs114.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "repairs114.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R114_F1 statement=THEOREM_Z3_IS_COMPOSED_HERE_FOR_THE_FIRST_TIME", lines[0])
        self.assertIn("what_stood_behind_it="
                      "ONE_COMPARISON_OF_TWO_CONSTANTS_359000_LESS_THAN_10000000", lines[0])
        self.assertIn("its_five_links_were=TEXT_IN_A_FORMAT_STRING", lines[0])
        self.assertIn("departure=3244683/16000000", lines[0])
        self.assertIn("largest_admissible_reference_box_number=7957/1000000", lines[0])
        self.assertIn("registered_threshold=359/10000|the_chain_demands_about=4_TIMES_TIGHTER",
                      lines[0])
        self.assertIn("R114_F2 statement=THEOREM_L_NEEDS_THE_ANCHOR_ITS_PROOF_USES", lines[1])
        self.assertIn("anchored_keeps_reflection_positivity=16/16", lines[1])
        self.assertIn("one_factor_reading_across_the_plane_breaks_it=12/16", lines[1])
        self.assertIn("withdrawn=REVIEW_97_SMEARING_IS_A_PRODUCT_OVER_SITES_BY_CONSTRUCTION",
                      lines[1])
        self.assertIn("decimation_is_anchored_and_unaffected=YES", lines[1])
        self.assertIn("so_REVIEWS_108_TO_111_ARE_UNAFFECTED=YES", lines[1])
        self.assertIn("R114_F3 statement="
                      "THE_APPENDIX_PROOF_OF_LEMMA_3_HAS_THE_FIRST_TERM_WITH_THE_WRONG_SIGN",
                      lines[2])
        self.assertIn("true_first_term=2(my-rho)/((1+my)(1+rho))_NON_POSITIVE_BECAUSE_rho>=my",
                      lines[2])
        self.assertIn("the_lemma_is_TRUE=YES", lines[2])
        self.assertIn("rho_handled_by=EXACT_RATIONAL_ENCLOSURE_NO_DIVISION", lines[2])
        self.assertIn("levels_checked=8|corrected_expression_positive_at_every_one=YES", lines[2])
        self.assertIn("must_be_fixed_in=REVIEW_82_AND_THE_APPENDIX_OF_REVIEW_89", lines[2])
        self.assertIn("R114_F4 statement=THE_LAWS_WERE_CERTIFIED_AT_EXPONENTS_THE_CHAIN_NEVER_USES",
                      lines[3])
        self.assertIn("the_two_sets_are_DISJOINT=YES", lines[3])
        self.assertIn("overstated=M3_AND_M4_IN_GENERAL,LAWS_CLOSED", lines[3])
        self.assertIn("M4_certified_here_at_the_exponents_used=110_INSTANCES", lines[3])
        self.assertIn("M3_at_rational_q=WRITTEN_PROOF_NOT_CERTIFIED_HERE", lines[3])
        self.assertIn("R114_OPEN statement=WHAT_THESE_REPAIRS_LEAVE_OPEN", lines[4])
        self.assertIn("the_chain_now_demands="
                      "A_REFERENCE_BOX_NUMBER_4_TIMES_TIGHTER_THAN_REGISTERED", lines[4])
        self.assertIn("R114_CONTROLS", lines[5])
        self.assertIn("rejected=8/8", lines[5])
        self.assertIn("class=FOUR_REPAIRS|node=YM4-REPAIRS-R114", lines[6])
        self.assertIn("no_true_theorem_is_withdrawn=YES|lemma_3_is_TRUE_and_repaired=YES", lines[6])
        self.assertIn("decimation_and_so_REVIEWS_108_TO_111=UNAFFECTED", lines[6])
        self.assertIn("R94_stays=CONDITIONAL|R89_stays=CONDITIONAL", lines[6])
        self.assertIn("checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ("DEPARTURE = (3244683, 16000000)", "DEPARTURE = (3436565, 16000000)",
             "ArithmeticError: the composed budget moved"),
            ("EXP_CAP = (1036553, 10**6)", "EXP_CAP = (1436553, 10**6)",
             "ArithmeticError: the composed demand is not tighter than the registered threshold"),
            ("    rn, rd = dd + dn, dd - dn ", "    rn, rd = dd - dn, dd + dn ",
             "ArithmeticError: the composed demand is not tighter than the registered threshold"),
            ("    need(tried == 16 and broke == 12,", "    need(tried == 16 and broke == 11,",
             "ArithmeticError: the anchoring tally moved"),
            ("    anchored = tuple(range(RING))\n"
             "    crossing = (0, RING-1) + tuple(range(2, RING-1)) + (1,)",
             "    anchored = tuple(range(RING))\n    crossing = tuple(range(RING))",
             "ArithmeticError: the anchoring hypothesis never bites"),
            ("    need(sign_at(lo, den) < 0 < sign_at(hi, den),",
             "    need(sign_at(lo, den) > 0 > sign_at(hi, den),",
             "ArithmeticError: the root is not bracketed"),
            ("        need(rlt(a_upper, b_exact),", "        need(rlt(b_exact, a_upper),",
             "ArithmeticError: the corrected sign expression is not positive"),
            ("        b_lo = two_over_one_plus((m*yn*yn, yd*yd))",
             "        b_lo = two_over_one_plus((m*yn, yd))",
             "ArithmeticError: the corrected sign expression is not positive"),
            ("    return raised(s_hi, n)*raised(s_lo, 2) >= raised(s_mid, n + 2)",
             "    return raised(s_hi, n)*raised(s_lo, 2) >= raised(s_mid, n + 3)",
             "ArithmeticError: M4 failed at an exponent the chain actually uses"),
            ("if e & 1:", "if e & 2:", "ArithmeticError: the composed budget moved"),
        )
        source = (BOX / "repairs114.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "repairs114.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "repairs114.hbp"
            bad.write_bytes((BOX / "repairs114.hbp").read_bytes().replace(b"7957", b"7958"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "repairs114.hbp"])
            rejected += 1
        self.assertEqual(rejected, 11)
        print("R114_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
