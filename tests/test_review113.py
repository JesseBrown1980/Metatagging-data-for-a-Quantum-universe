"""Review 113: replay of the vacuous-control audit, with controls.

An AUDIT RESULT.  A control is vacuous if its firing condition is already satisfied by UNTAMPERED
input: it then fires whether or not the thing it guards is broken, and adds nothing to a rejection
count.  Seven controls across Reviews 94, 95, 96 and 99 are vacuous by that test, in three kinds -
arithmetic constants, theorems restated as corruptions, and conditions that cannot depend on the claim
they stand in front of.  Five are replaced by controls that PASS on untampered input and FIRE on
tampered input; two more, and two identified elsewhere, are recorded as not repaired here.

NO THEOREM IS WITHDRAWN.  The audit found all six matrix laws of Review 96 true and checked
elementwise, Theorem D of Review 94 correct, and four of Review 95's five certificates genuine.  What
changes is what the rejection counts in those receipts mean.  Review 96 matters most because it is the
only one of the four with a dependant: Review 98 lists it.

The frozen receipts of Reviews 94, 95, 96 and 99 are NOT rewritten; this review stands beside them.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review113"
TARGETS = ROOT / "docs" / "REVIEW113-REPLAY-TARGETS.md"
PINS = {
    BOX / "controls113.py": "320f181276614ff1ae5aa891ce703ae860703d5860d871deb5722b5f3200957b",
    BOX / "controls113.hbp": "a6e9d52ed0dd2a48a03f8d539d00c95b29e469bc6a4dc9508fc9d13c9e53c63e",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review113Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("**AUDIT RESULT.**",
                      "By an adversarial agent review",
                      "no theorem is withdrawn",
                      "the evidentiary weight those receipts claim",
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
                out = run(BOX / "controls113.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "controls113.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "controls113.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R113_E1 statement=A_CONTROL_IS_VACUOUS_IF_IT_FIRES_ON_UNTAMPERED_INPUT",
                      lines[0])
        self.assertIn("consequence=IT_ADDS_NOTHING_TO_A_REJECTION_COUNT", lines[0])
        self.assertIn("R113_E2 statement=SEVEN_NAMED_CONTROLS_ACROSS_FOUR_REVIEWS_ARE_VACUOUS",
                      lines[1])
        self.assertIn("evidence=EACH_FIRES_ON_UNTAMPERED_INPUT_IN_EVERY_CASE|cases=240|firings=1680",
                      lines[1])
        self.assertIn("review_96=perturbed_gram,reversed_power_sum,am_gm_direction", lines[1])
        self.assertIn("review_94=reversed_jensen,wrong_box_size|review_95=identity_plus_one",
                      lines[1])
        self.assertIn("review_99=x_not_equal_x", lines[1])
        self.assertIn("R113_E2_KINDS arithmetic_constants=am_gm_direction,identity_plus_one"
                      ",x_not_equal_x", lines[2])
        self.assertIn("theorems_restated=perturbed_gram,reversed_power_sum", lines[2])
        self.assertIn("cannot_depend_on_the_claim=reversed_jensen,wrong_box_size", lines[2])
        self.assertIn("R113_E3 statement=FIVE_REPLACEMENTS_PASS_CLEAN_AND_FIRE_TAMPERED", lines[3])
        self.assertIn("cases=240|clean_passes=1200|tampered_firings=1200", lines[3])
        self.assertIn("R113_E4 statement=TWO_ARE_NOT_REPLACED_HERE", lines[4])
        self.assertIn("also_identified_not_yet_demonstrated=REVIEW_97_SECOND_ROUTE"
                      ",REVIEW_102_LEMMA_J0_COUNTER", lines[4])
        self.assertIn("R113_CONTROLS", lines[5])
        self.assertIn("rejected=8/8", lines[5])
        self.assertIn("class=AUDIT_RESULT|node=YM4-CONTROLS-R113", lines[6])
        self.assertIn("withdraws=NO_THEOREM", lines[6])
        self.assertIn("what_changes=THE_EVIDENTIARY_WEIGHT_THEIR_REJECTION_COUNTS_CLAIM", lines[6])
        self.assertIn("review_96_matters_most=IT_HAS_A_DEPENDANT_YM4-LAWS-R98", lines[6])
        self.assertIn("R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED"
                      "|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ("        b = a + c", "        b = a",
             "ArithmeticError: a replacement control failed to fire on tampered input"),
            ("    two = trace(power(t, 2))*(2 if tampered else 1)",
             "    two = trace(power(t, 2))",
             "ArithmeticError: a replacement control failed to fire on tampered input"),
            ("    return not (2*p*q <= p*p + q*q)", "    return (2*p*q <= p*p + q*q)",
             "ArithmeticError: a replacement control fired on untampered input"),
            ("    if tampered:\n        left, right = right, left\n    return left < right",
             "    if tampered and False:\n        left, right = right, left\n"
             "    return left < right",
             "ArithmeticError: a replacement control failed to fire on tampered input"),
            ("    b = value*value + (1 if tampered else 0)", "    b = value*value",
             "ArithmeticError: a replacement control failed to fire on tampered input"),
            ("    need(vac_fires_clean == 7*CASES", "    need(vac_fires_clean == 6*CASES",
             "ArithmeticError: not every vacuous control was exercised"),
            ("    return not (v != v)", "    return (v != v)",
             "ArithmeticError: a control named vacuous did not fire on untampered input"),
            ("        b = a + c\n    return det2([[a, b], [b, c]]) < 0",
             "        b = a + c\n    return det2([[a, b], [b, c]]) > 0",
             "ArithmeticError: a replacement control fired on untampered input"),
        )
        source = (BOX / "controls113.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "controls113.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "controls113.hbp"
            bad.write_bytes((BOX / "controls113.hbp").read_bytes().replace(b"firings=1680",
                                                                          b"firings=1681"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "controls113.hbp"])
            rejected += 1
        self.assertEqual(rejected, 9)
        print("R113_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
