"""Review 117: replay of the four stale-receipt corrections, with controls.

A HOUSEKEEPING CORRECTION, the LAST of the audit's open items.  No theorem is withdrawn and no
conclusion changes: every defect is in what a receipt or a note SAYS about a result, not in the result.

J1.  Review 110 corrected the budget from 4436565 to 4244683 millionths and the requirement from
3436565 to 3244683 over sixteen million, FORWARD ONLY.  Reviews 108 and 109 still carry the superseded
ALPHA in their programs and their frozen receipts.  All ELEVEN departures those reviews publish clear
the CORRECTED requirement, smallest headroom TWENTY-TWO fold, so nothing fails; the target they name is
what is wrong.

J2.  Theorem S of Review 105 sums only to LEVELS = 4 with NOTHING BOUNDING THE TAIL.  Summed to the
honest limit N = 192 the bound holds and THE LARGEST ADMISSIBLE ALPHA IS UNCHANGED; the whole tail
beyond level four is 1224160140 parts per 10^18 of the budget and beyond level eight under one part per
10^18.  An explicit majorant is supplied and shown to dominate the exact tail.

J3.  Section 5 of Review 91 quotes x <= 0.006873 where the last cell certifies 6886540/10^9 - a
displayed upper bound claiming MORE than was proved.

J4.  Review 85's evidence table says recon85.py gives "the same numbers from separate code"; it gives
41434071/10^9 where reach85.py gives 41584/10^6.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review117"
TARGETS = ROOT / "docs" / "REVIEW117-REPLAY-TARGETS.md"
PINS = {
    BOX / "stale117.py": "532f773ac8cb1b6915b0ede3f15726a7c201b8b4f43b2b5da984851e42357501",
    BOX / "stale117.hbp": "05c73388621104d2dbc1ae6426e4139c9f78bc77c9b6a20852fd51c6d4049e4c",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review117Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("**HOUSEKEEPING CORRECTION**",
                      "By an adversarial agent review",
                      "no theorem is withdrawn and no conclusion changes",
                      "every defect is in what a receipt says, not in the result",
                      "does not advance the open question",
                      "No division operator and no rational-number library",
                      "all ten caught",
                      "never changes a passing run"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "stale117.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "stale117.hbp").read_bytes())

    def test_P1_to_P4_values(self):
        lines = (BOX / "stale117.hbp").read_text().splitlines()
        self.assertEqual(len(lines), 7)
        self.assertIn("R117_J1 statement=REVIEW_110_APPLIED_ITS_CORRECTION_FORWARD_ONLY", lines[0])
        self.assertIn("reviews_still_carrying_the_superseded_target=108_AND_109", lines[0])
        self.assertIn("published_requirement=3436565/16000000", lines[0])
        self.assertIn("corrected_requirement=3244683/16000000|corrected_is_tighter=YES", lines[0])
        self.assertIn("published_departures_checked=11|all_meet_the_corrected_requirement=YES",
                      lines[0])
        self.assertIn("smallest_headroom=22|so_no_conclusion_moves=YES", lines[0])
        self.assertIn("R117_J2 statement=THE_LEVEL_SUM_WAS_TRUNCATED_WITHOUT_A_TAIL_BOUND", lines[1])
        self.assertIn("summed_to=LEVELS=4|honest_limit=N=192_PLAQUETTES", lines[1])
        self.assertIn("the_whole_tail_beyond_level_four_is=1224160140_PARTS_PER_10^18_OF_THE_BUDGET",
                      lines[1])
        self.assertIn("what_lies_beyond_level_eight_is=UNDER_ONE_PART_PER_10^18", lines[1])
        self.assertIn("largest_admissible_alpha_with_the_tail=4436565|as_published=4436565"
                      "|unchanged=YES", lines[1])
        self.assertIn("an_explicit_majorant_is_supplied_and_dominates_the_exact_tail=YES", lines[1])
        self.assertIn("R117_J3 statement="
                      "REVIEW_91_QUOTES_A_BOUND_TIGHTER_THAN_ITS_OWN_CERTIFICATE", lines[2])
        self.assertIn("quoted_in_section_5=6873/1000000"
                      "|certified_by_the_last_cell=6886540/1000000000", lines[2])
        self.assertIn("R117_J4 statement="
                      "REVIEW_85_EVIDENCE_TABLE_CLAIMS_TWO_PROGRAMS_AGREE_WHEN_THEY_DO_NOT",
                      lines[3])
        self.assertIn("recon85_largest=41434071/1000000000|reach85_largest=41584/1000000"
                      "|they_differ=YES", lines[3])
        self.assertIn("R117_J0 statement="
                      "EVERY_DEFECT_HERE_IS_IN_WHAT_A_RECEIPT_SAYS_NOT_IN_THE_RESULT", lines[4])
        self.assertIn("theorems_withdrawn=NONE|conclusions_changed=NONE", lines[4])
        self.assertIn("R117_CONTROLS", lines[5])
        self.assertIn("rejected=8/8", lines[5])
        self.assertIn("class=HOUSEKEEPING_CORRECTION|node=YM4-STALE-R117", lines[6])
        self.assertIn("last_of_the_audit_open_items=YES", lines[6])
        self.assertIn("R94_stays=CONDITIONAL|R89_stays=CONDITIONAL", lines[6])
        self.assertIn("checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN", lines[6])

    def test_N1_negative_controls(self):
        cases = (
            ("CORRECTED_ALPHA = (4244683, 1000000)", "CORRECTED_ALPHA = (4436565, 1000000)",
             "ArithmeticError: the corrected requirement is not reproduced"),
            ("    return alpha[0] - alpha[1], alpha[1]*LINKS*MAXLEVEL",
             "    return alpha[0], alpha[1]*LINKS*MAXLEVEL",
             "ArithmeticError: the published requirement is not reproduced"),
            ("R108_DEPARTURES = (3, 14, 205, 504, 1635, 9131)",
             "R108_DEPARTURES = (3, 14, 205, 504, 1635, 913100)",
             "ArithmeticError: a Review 108 departure misses the corrected requirement"),
            ("    need(resolved == a,", "    need(resolved == a+1,",
             "ArithmeticError: the largest admissible alpha moved when the tail was included"),
            ("    den = factorial(k)*raised(wd, k)*((mmax + 2)*wd - wn)",
             "    den = factorial(k)*raised(wd, k)*((mmax + 2)*wd - wn)*1000000",
             "ArithmeticError: the majorant does not dominate the exact tail"),
            ("    num = raised(wn, k)*(mmax + 2)*wd", "    num = raised(wn, k)*wd",
             "ArithmeticError: the majorant does not dominate the exact tail"),
            ("R91_QUOTED = (6873, 1000000)", "R91_QUOTED = (6900, 1000000)",
             "ArithmeticError: the quoted bound is not tighter than the certified one"),
            ("R85_REACH = (41584, 1000000)", "R85_REACH = (41434071000, 1000000000000)",
             "ArithmeticError: the two programs agree"),
            ("beyond_eight[0]*BUDGET[1]*raised(10, 18)",
             "beyond_eight[0]*BUDGET[1]*raised(10, 40)",
             "ArithmeticError: the series has not settled by level eight"),
            ("if e & 1:", "if e & 2:",
             "ArithmeticError: the truncated sum misses the budget"),
        )
        source = (BOX / "stale117.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "stale117.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "stale117.hbp"
            bad.write_bytes((BOX / "stale117.hbp").read_bytes().replace(b"headroom=22",
                                                                       b"headroom=23"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "stale117.hbp"])
            rejected += 1
        self.assertEqual(rejected, 11)
        print("R117_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
