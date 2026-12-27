"""Review 126: the disk factor is 1/d^(A-1), and two thresholds of Review 110 are withdrawn.

A CORRECTION OF A PUBLISHED RESULT, found by an adversarial agent review of the repository at 7c0a8ce3
and verified here independently, by Schur orthogonality and union-find loop counting alone, before any
of it was accepted.

D1.  Only Schur orthogonality is used: no character gluing identity, no cubature rule, no design.

D2.  After the internal integrations the patch integral is d raised to the number of closed index loops,
divided by d raised to the internal link count.

D3.  The disk exponent is the AREA MINUS ONE, not the internal link count.  On the two-by-two patch
Reviews 109 and 110 divide by d^4 where the truth is d^3; on the three-by-three patch Review 111 divides
by d^12 where the truth is d^8.

D4.  The two agree exactly on a strip, where the interior vertex count (W-1)(H-1) is zero.  That is why
every strip control in all three programs passes while the formula is wrong.

D5.  Review 110's Theorem Z1 claims one blocking step from 1/55 lands below 10^-8 and two steps below
10^-33.  BOTH ARE WITHDRAWN.  The corrected values reach 10^-7 and 10^-32 and no further, and the first
is unreachable rather than tight: the corrected LEADING TERM ALONE is 1/73205000.  What survives is the
shape of Z1 and not its constants.

The corrected copies of Reviews 109, 110 and 111 are shipped here and replayed.  Every departure still
meets its requirement, with the headroom divided by two, two and sixteen.  The original programs and
their frozen receipts are NOT rewritten.  The checked endpoint beta <= 17/50 is untouched and the
continuum mass gap remains OPEN.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review126"
TARGETS = ROOT / "docs" / "REVIEW126-REPLAY-TARGETS.md"
PINS = {
    BOX / "close110c.hbp": "a3914a560bde40d6348bcf66a1101c819406ffa00698c1ff32844d1b9e962087",
    BOX / "close110c.py": "62a0f1e6c33c1907bd6c8a3e3a55f8db55494c0f8ddc475e1146cf475530043c",
    BOX / "disk126.hbp": "8ad0782acb60b09c35393b92bc3a162b08fdca367387215bc52acb484218fab0",
    BOX / "disk126.py": "a2df65fb24b85065557f8b781a20851a0948edf7583fa6b743b9fce1bd9e4491",
    BOX / "four109c.hbp": "9d0c5d3391c9303495b9cb67c90ed1a9aead33a91b56b9c721a119342a0f25ad",
    BOX / "four109c.py": "8bf3e529952f0c13d8575bc329e9c7e17f3a59a8f46b382518a765bf96fe881b",
    BOX / "sharp111c.hbp": "4b88cd5645e714694951572403128a6c33aad16d41420ef1d9225eab106e5073",
    BOX / "sharp111c.py": "8f4792f26942c8999cb08a4177ed04567ccbd02d7df2207d07c7915285de86ae",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review126Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['CORRECTION OF A PUBLISHED RESULT',
                      'By an adversarial agent',
                      "Two decade constants of Review 110's Theorem Z1 are withdrawn",
                      'Reviews 109 and 111 is corrected',
                      'The frozen receipts of Reviews 109, 110 and 111 are not rewritten',
                      'Every departure still meets its requirement after the correction',
                      'beta <= 17/50 is untouched',
                      'does not advance the open question',
                      'No division operator and no rational-number library',
                      'A control never changes a passing run']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "disk126.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "disk126.hbp").read_bytes())
                out = run(BOX / "four109c.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "four109c.hbp").read_bytes())
                out = run(BOX / "close110c.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "close110c.hbp").read_bytes())
                out = run(BOX / "sharp111c.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "sharp111c.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "disk126.hbp").read_text()
        self.assertEqual(len((BOX / "disk126.hbp").read_text().splitlines()), 11)
        self.assertEqual(len((BOX / "four109c.hbp").read_text().splitlines()), 8)
        self.assertEqual(len((BOX / "close110c.hbp").read_text().splitlines()), 8)
        self.assertEqual(len((BOX / "sharp111c.hbp").read_text().splitlines()), 8)
        for piece in ['R126_D1 statement=ONLY_SCHUR_ORTHOGONALITY_IS_USED', 'character_gluing_used=NO|cubature_used=NO|design_used=NO', 'R126_D3 statement=THE_DISK_EXPONENT_IS_THE_AREA_MINUS_ONE_NOT_THE_INTERNAL_LINKS', '2x2:area=4:links=12:internal=4:vertices=1:loops=2:true_exponent=3:stored_exponent=4', '3x3:area=9:links=24:internal=12:vertices=4:loops=5:true_exponent=8:stored_exponent=12', '3x1:area=3:links=10:internal=2:vertices=0:loops=1:true_exponent=2:stored_exponent=2', 'R126_D4 statement=THE_TWO_AGREE_EXACTLY_ON_STRIPS_WHICH_IS_WHY_IT_SURVIVED', 'patch=2x2|review=109|area=4|internal_links=4|interior_vertices=1|stored_exponent=4|true_exponent=3', 'patch=3x3|review=111|area=9|internal_links=12|interior_vertices=4|stored_exponent=12|true_exponent=8', 'stored_is_too_small_by_a_factor_of=d=2:16,d=3:81,d=4:256,d=5:625', 'R126_D5 statement=TWO_PUBLISHED_THRESHOLDS_OF_REVIEW_110_THEOREM_Z1_ARE_WITHDRAWN', 'published_one_step_below=1/10^8|published_two_steps_below=1/10^33', 'corrected_one_step_below=1/10^7|corrected_two_steps_below=1/10^32', 'the_corrected_leading_term_alone_is=1/73205000|which_already_exceeds=1/10^8', 'so_the_published_decade_is_unreachable_not_merely_tight=YES', 'each_step_still_strictly_decreases_the_suppression=YES', 'R126_CONTROLS rejected=7/7', 'checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN']:
            self.assertIn(piece, text)

    def test_the_correction_moved_the_published_numbers(self):
        """the corrected receipts must differ from the originals exactly where the factor enters."""
        pairs = (("four109c", "review109/four109.hbp"), ("close110c", "review110/close110.hbp"),
                 ("sharp111c", "review111/sharp111.hbp"))
        for new, old in pairs:
            with self.subTest(review=old):
                a = (BOX / (new + ".hbp")).read_text()
                b = (ROOT / old).read_text()
                self.assertNotEqual(a, b, old)
                self.assertEqual(len(a.splitlines()), len(b.splitlines()), old)
        self.assertIn("after_one_step_below=1/10000000", (BOX / "close110c.hbp").read_text())
        self.assertIn("after_one_step_below=1/100000000", (ROOT / "review110/close110.hbp").read_text())

    def test_negative_controls(self):
        cases = [('disk126.py', '    true = e + 1 - l', '    true = e', 'the true exponent is not the area minus one'), ('disk126.py', 'NEW_DECADES = (7, 32)', 'NEW_DECADES = (6, 32)', 'the corrected decade is not the one reported'), ('disk126.py', '        union(parent, index(fa, pa+1), index(fb, pb))', '        union(parent, index(fa, pa+1), index(fb, pb+1))', 'the loop count is not E - A + 2'), ('disk126.py', '    vertices = [(x, y) for x in range(1, w) for y in range(1, h)]', '    vertices = [(x, y) for x in range(0, w) for y in range(1, h)]', 'the link, vertex and area counts do not close'), ('disk126.py', 'OLD_DECADES = (8, 33)', 'OLD_DECADES = (9, 33)', 'the stored run does not meet its own published decade'), ('disk126.py', '    return raised(rn, PATCH[0])*(pd+pn), raised(rd, PATCH[0])*raised(2, exponent)*pd', '    return raised(rn, PATCH[0])*(pd+pn), raised(rd, PATCH[0])*raised(2, exponent+1)*pd', 'the corrected run still meets the published decade'), ('four109c.py', '    dim = raised(n+1, PATCH[0]-1)', '    dim = raised(n+1, PATCH[2])', 'the minimal surface weight is wrong'), ('close110c.py', '    dim = raised(n+1, PATCH[0]-1)', '    dim = raised(n+1, PATCH[2])', 'the minimal surface weight is wrong'), ('sharp111c.py', '    dim = raised(n+1, patch_shape[0]-1)', '    dim = raised(n+1, patch_shape[2])', 'the minimal surface weight is wrong')]
        rejected = 0
        for name, old, new, expected in cases:
            with self.subTest(mutation=name + ":" + old[:34]):
                source = (BOX / name).read_text()
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / name
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "disk126.hbp"
            bad.write_bytes((BOX / "disk126.hbp").read_bytes()
                            .replace(b"true_exponent=3", b"true_exponent=4"))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "disk126.hbp"])
            rejected += 1
        self.assertEqual(rejected, 10)
        print("R126_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
