"""Review 121: replay of the ledger that counts the audit's serious items.

A CORRECTION OF THIS AUTHOR'S OWN ARITHMETIC.  Review 118 published a count of the audit's serious items
short by one -- six where the findings file carries SEVEN -- in the review whose subject was a miscount.

E1.  The ledger: seven items, each listed once in file order with exactly one closing review.  Per-closer
counts 1, 2, 3, 1 for Reviews 117, 118, 119 and 120; per-source counts 2, 3, 2 for Reviews 105, 106 and
107; totals adding up both ways, 7 = 1 + 6 and 7 = 1 + 2 + 3 + 1.

E2.  Review 118's 6, 1, 5 are withdrawn for 7, 1, 6, and the atlas closed_here=5 for 6.  NOTHING ELSE IN
REVIEWS 118, 119 OR 120 MOVES.  The withdrawal of Review 117's closing claim STANDS and is if anything
stronger, one more item having been open than Review 118 recorded.

E3.  The findings file is OUTSIDE BOTH REPOSITORIES, so its line numbers are a stated pointer and are NOT
certified here; what is certified is the arithmetic and the partition.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review121"
TARGETS = ROOT / "docs" / "REVIEW121-REPLAY-TARGETS.md"
PINS = {
    BOX / "ledger121.py": "cf5f105edce22cb94155deb6a5412eb27e8aabf34743293adc4e323149660e55",
    BOX / "ledger121.hbp": "f1e528c5c60b3cffab0c7f2289104b3db81449dda591d1a0640e47d8abd6019a",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review121Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ["**CORRECTION OF THIS AUTHOR'S OWN ARITHMETIC**", 'nothing in Reviews 118, 119 or 120 moves except that count', "the withdrawal of Review 117's closing claim stands and is if anything stronger", 'so its line numbers are a stated pointer and not certified here', 'does not advance the open question', 'No division operator and no rational-number library', "Review 118's frozen receipt is not rewritten", 'recorded as uncertifiable rather than counted']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "ledger121.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "ledger121.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "ledger121.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 31)
        for piece in ['E1|closed_by=REVIEW_117|items=1|findings_lines=111', 'E1|closed_by=REVIEW_118|items=2|findings_lines=443,501', 'E1|closed_by=REVIEW_119|items=3|findings_lines=280,305,338', 'E1|closed_by=REVIEW_120|items=1|findings_lines=78', 'E1|serious_items_in_the_findings_on_105_106_107=7|closed_by_review_117=1|remained_after_review_117=6|closed_by_reviews_118_119_120=6', 'E2|review_118_B5_published=6,1,5|corrected=7,1,6|short_by=1', 'E2|atlas_line_closed_here=5_WITHDRAWN|corrected_to=6', 'E2|review_117_closing_claim_stays_WITHDRAWN=YES|the_withdrawal_is_if_anything_stronger=YES', 'E3|findings_file_is_outside_both_repositories=YES|line_numbers_are_a_STATED_POINTER_AND_NOT_CERTIFIED_HERE=YES', 'E3|open_serious_items_remaining_in_that_findings_file=0', 'REVIEW121|controls=10|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW121|serious_items=7|closed_by_117=1|closed_by_118_119_120=6|review_118_B5_count=WITHDRAWN|theorems_moved=NONE')

    def test_negative_controls(self):
        cases = [('119, "C3")', '118, "C3")', 'ArithmeticError: review 118 does not close the number of items recorded for it'), ('CORRECTED = (7, 1, 6)', 'CORRECTED = (6, 1, 5)', 'ArithmeticError: the ledger does not hold the corrected total'), ('(443, 107', '(443, 106', 'ArithmeticError: review 106 does not carry the number of items recorded against it'), ('REVIEW_118_PUBLISHED = (6, 1, 5)', 'REVIEW_118_PUBLISHED = (7, 1, 6)', 'ArithmeticError: the published count equals the corrected one'), ('(117, 1), (118, 2)', '(117, 1), (118, 3)', 'ArithmeticError: review 118 does not close the number of items recorded for it'), ('(105, 2), (106, 3)', '(105, 3), (106, 3)', 'ArithmeticError: review 105 does not carry the number of items recorded against it')]
        source = (BOX / "ledger121.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "ledger121.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "ledger121.hbp"
            bad.write_bytes((BOX / "ledger121.hbp").read_bytes().replace(b'serious_items=7|closed_by_117=1', b'serious_items=7|closed_by_117=2'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "ledger121.hbp"])
            rejected += 1
        self.assertEqual(rejected, 7)
        print("R121_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
