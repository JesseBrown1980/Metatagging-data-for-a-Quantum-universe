"""Review 127: the whole blocked weight at strong coupling, a limit on Review 112, and errata for Review 126.

The replay checks bytes, both Python modes, the values in the receipts, twelve source mutations and one tamper,
and that each erratum is about something the frozen receipts and programs of Reviews 109 to 126 really contain.
It certifies the arithmetic and the enumeration.  The proof is in docs/REVIEW127.md and no human has reviewed it.
"""
import hashlib
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review127"
PINS = {
    "enum127.hbp": "6b6507128bf3abfab45ade52844b97c73df627ea0bd9682da846e060aec6db29",
    "enum127.py": "734076b59bebfc09f9f0f4f96bfccbee8cd423057601d90daca3bc0a7107873f",
    "sharp111d.hbp": "5fa797ae1c477fe4a1197affad7b0da1d18c6a519344c53dd759a47f191ec331",
    "sharp111d.py": "d69d1a87db76ff913fb93bc8fc4f694bc6aeb1b1de6c13e04a5549cbf6b9456a",
    "whole127.hbp": "b2d50da8f177b4ef863039c457b7ce389f1814c92869e28b848adf1188ef0235",
    "whole127.py": "692c9fdce8bd93756c8a88623fb4acc200acd68e1cd63025e1f85a7e9c88c296",
}
PIECES = (
    'WRITTEN PROOF WITH CERTIFIED ARITHMETIC, ONE OBSTRUCTION, AND ERRATA FOR REVIEW 126',
    'Post-exploration replication, not a prospective prediction',
    'No human review and no external review are recorded',
    'The decades of Review 110 are NOT proved by this',
    'The 16 representations in use stay undecided',
    'No number of Review 126 changes',
    'The checked endpoint stays at β ≤ 17/50',
    'No division operator and no rational-number library',
    'A control never changes a passing run',
)
VALUES = {
    'enum127.hbp': (6, (
        'box=B2_T4|evidence=ENUMERATED_COMPLETELY|roots=96|symmetry_used=NONE',
        'most_through_one_face=size4:1,size6:4,size8:20,size9:24',
        'box=B3_T4|evidence=ENUMERATED_COMPLETELY|roots=486',
        'most_through_one_face=size6:4,size9:1',
        'EVERY_CLOSED_SET_OF_AREA_B_SQUARED_IS_THE_FLAT_DISK',
        'R127_G_CONTROLS rejected=3/3',
    )),
    'whole127.hbp': (12, (
        'beta_at_most_1/27_B2:relative_error=5436015/10^12:box_number=115910431/10^12',
        'beta_at_most_1/27_B3:relative_error=27228004/10^12:box_number=54457491/10^12',
        'beta_at_most_1/15_B2:relative_error=2713535260/10^12:box_number=6691317028/10^12',
        'beta_at_most_1/15_B3:relative_error=13299710751/10^12:box_number=26957954502/10^12',
        'rows=17|distinct=15|largest_b=1/55|covered_to=1/54',
        'THIS_DOES_NOT_PROVE_THE_DECADES_OF_REVIEW_110',
        'endpoint_moved=NO',
        'true_over_disk_is_above=2902/1000|review_110_allows_at_most=1151796/10^6',
        'the_16_representations_in_use=UNDECIDED',
        'REVIEW_117_SMALLEST_HEADROOM_MOVES|it_is=22|it_comes_from=REVIEW_108',
        'R127_CONTROLS rejected=7/7',
        'human_review=NONE|external_review=NONE',
        'checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN',
    )),
    'sharp111d.hbp': (8, (
        'leading_coefficient=rho^9_over_(n+1)^8|side_two_was=rho^4_over_(n+1)^3',
    )),
}
MUTATIONS = (
    ('enum127.py', 'if any(u[l] % b for l in range(4) if l != k):', 'if any(u[l] % b for l in range(4)):', 'the fixed links are not the coarse paths'),
    ('enum127.py', '            best = sorted({g for f in chosen for l in sides[f] for g in around[l] if g not in state})', '            best = []', 'a set was not seen once from each of its faces'),
    ('enum127.py', '(8, 20), (9, 24)', '(8, 20), (9, 23)', 'the per-face maxima moved'),
    ('whole127.py', 'h = 5*h + (8*m-5)*c.get(m, 0)', 'h = 5*h + (4*m-5)*c.get(m, 0)', 'the prefix count moved'),
    ('whole127.py', 'CASES = ((54, 37), (30, 17))', 'CASES = ((54, 37), (30, 19))', 'an activity is not dominated'),
    ('whole127.py', 'u = mul((6*4*64*block**4, 1), add(small, large))', 'u = mul((6*4*64*block**6, 1), add(small, large))', 'a box bound is above the registered threshold'),
    ('whole127.py', 'add((119, 100), half)', 'add((149, 100), half)', 'an activity is not dominated'),
    ('whole127.py', '119**4 > 2*100**4', '118**4 > 2*100**4', 'a moment constant is too small'),
    ('whole127.py', 'SLICE, LABEL, INVERSE = 3*8*8*8, 34, 55', 'SLICE, LABEL, INVERSE = 3*8*8*8, 33, 55', 'the detour does not exceed the allowance'),
    ('whole127.py', '(28*SLICE+3) < 15*INVERSE*INVERSE', '(28*SLICE+3) < 14*INVERSE*INVERSE', 'the exponent is not below fifteen'),
    ('whole127.py', 'R108 = (3, 14, 205, 504, 1635, 9131)', 'R108 = (3, 14, 205, 504, 1635, 9500)', 'the smallest headroom of Review 117 moved'),
    ('sharp111d.py', '    dim = raised(n+1, patch_shape[0]-1)', '    dim = raised(n+1, patch_shape[2])', 'the minimal surface weight is wrong'),
)


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review127Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = " ".join((ROOT / "docs" / "REVIEW127-REPLAY-TARGETS.md").read_text().split())
        for piece in PIECES:
            self.assertIn(piece, text)
        for name, digest in PINS.items():
            self.assertEqual(hashlib.sha256((BOX / name).read_bytes()).hexdigest(), digest, name)
            self.assertIn(digest, text, name)

    def test_replay_normal_and_optimized(self):
        for name in ("enum127", "whole127", "sharp111d"):
            for optimize in (False, True):
                with self.subTest(program=name, optimize=optimize):
                    out = run(BOX / (name + ".py"), optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, (BOX / (name + ".hbp")).read_bytes())

    def test_receipt_values(self):
        for name, (lines, pieces) in VALUES.items():
            text = (BOX / name).read_text()
            self.assertEqual(len(text.splitlines()), lines, name)
            for piece in pieces:
                self.assertIn(piece, text)

    def test_the_two_new_programs_use_the_same_counts(self):
        text = (BOX / "enum127.hbp").read_text()
        source = (BOX / "whole127.py").read_text()
        for b, line in ((2, "2: ((4, 1), (6, 4), (8, 20), (9, 24))"), (3, "3: ((6, 4), (9, 1))")):
            shown = ",".join("size%s:%s" % x for x in re.findall(r"\((\d+), (\d+)\)", line))
            self.assertIn(line, source)
            self.assertEqual(text.count("most_through_one_face=%s|" % shown), 2, b)

    def test_every_erratum_is_real(self):
        old = (ROOT / "review126" / "sharp111c.hbp").read_text()
        new = (BOX / "sharp111d.hbp").read_text()
        self.assertIn("rho^9_over_(n+1)^12|side_two_was=rho^4_over_(n+1)^4", old)
        self.assertEqual(old.replace("(n+1)^12", "(n+1)^8").replace("(n+1)^4", "(n+1)^3"), new)
        for name in ("review109/four109.py", "review110/close110.py", "review111/sharp111.py"):
            source = (ROOT / name).read_text()
            self.assertNotIn("strip", source.lower(), name)
            self.assertIn("the minimal surface weight is wrong", source, name)
        self.assertIn("smallest_headroom=22", (ROOT / "review117" / "stale117.hbp").read_text())
        self.assertIn("headroom=3295351785", (ROOT / "review126" / "four109c.hbp").read_text())
        note = (ROOT / "docs" / "REVIEW126.md").read_text()
        self.assertIn("Corrected by Review 127", note)
        self.assertNotIn("nothing else changed", note)
        self.assertNotIn("headroom columns included", note)

    def test_negative_controls(self):
        rejected = 0
        for name, old, new, expected in MUTATIONS:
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
        raw = (BOX / "whole127.hbp").read_bytes().replace(b"endpoint_moved=NO", b"endpoint_moved=YES")
        self.assertNotEqual(hashlib.sha256(raw).hexdigest(), PINS["whole127.hbp"])
        rejected += 1
        self.assertEqual(rejected, 13)
        print("R127_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
