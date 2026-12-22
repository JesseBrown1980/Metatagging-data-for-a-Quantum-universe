"""Replay and adversarial checks for the direct third-elimination checker.

ym4_rank3.py is kept byte for byte as forwarded. Targets R1-R8 were frozen at
8f48ee1 in docs/STRONG-END-RANK3-REPLAY-TARGETS.md before it was imported.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECKER = ROOT / "ym4_rank3.py"
RECEIPT = ROOT / "docs" / "STRONG-END-RANK3-RECEIPT.hbp"
WEIGHTS = ROOT / "docs" / "STRONG-END-RANK3-WEIGHTS.hbp"
TARGETS = ROOT / "docs" / "STRONG-END-RANK3-REPLAY-TARGETS.md"

CHECKER_SHA = "41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e"
RECEIPT_SHA = "f15a44f41fbb0b8373863874758d2ed4bd7b2b27bf88e232eaca4834b2cf8868"
WEIGHTS_SHA = "9afe6cfed85e544eb0e180959762c743c542a1653641e8dd7ddb4d448771dd73"
ENDPOINTS = ("13/40", "163/500", "33/100", "1/3")
PEAKS = ("936668669", "943493206", "971156068", "994660854")
LIFTS = (47, 52, 99, 522)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script, *args, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True, timeout=900)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def frac(text):
    n, d = text.split("/")
    return int(n), int(d)


class Rank3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = run(CHECKER)
        cls.lines = cls.out.stdout.splitlines()

    def tagged(self, tag):
        return [x for x in self.lines if x.startswith(tag + "|")]

    def test_bytes_and_targets_pin(self):
        self.assertEqual(sha(CHECKER), CHECKER_SHA)
        targets = TARGETS.read_text()
        self.assertIn(CHECKER_SHA, targets)
        self.assertIn("Post-exploration replication, not a prospective prediction", targets)
        self.assertEqual(sha(RECEIPT), RECEIPT_SHA)
        self.assertEqual(sha(WEIGHTS), WEIGHTS_SHA)

    def test_R1_replay(self):
        self.assertEqual(self.out.returncode, 0, self.out.stderr)
        self.assertEqual(self.out.stdout, RECEIPT.read_text())
        optimized = run(CHECKER, optimize=True)
        self.assertEqual(optimized.returncode, 0, optimized.stderr)
        self.assertEqual(optimized.stdout, self.out.stdout)
        weights = run(CHECKER, "--weights")
        self.assertEqual(weights.stdout, WEIGHTS.read_text())
        values = [int(x.rsplit("|", 1)[1]) for x in weights.stdout.splitlines() if x.startswith("WEIGHT|")]
        self.assertEqual(len(values), 712)
        self.assertTrue(min(values) > 0)
        self.assertEqual([x for x in weights.stdout.splitlines() if not x.startswith("WEIGHT|")], self.lines)

    def test_R2_to_R4_structure(self):
        self.assertEqual(self.tagged("OVERLAP")[0],
                         "OVERLAP|rows=11648|row_max=19602|scale=10000|"
                         "loads_each_128=394911,426984,440908,481584,513903")
        self.assertEqual(fields(self.tagged("PACK")[0])["subsets_size_0_to_4"], "1,170,1366,614,5")
        self.assertEqual(self.tagged("DIRECT")[0],
                         "DIRECT|rotation_pairs=3600|remaining_H=15600|slots=[8, 28, 240, 672]"
                         "|unwrapped=132,161,132,161")
        self.assertEqual(self.tagged("UNWRAPPED"), ["UNWRAPPED|rows=182|slots=27|cuts=5|mismatches=0"])

    def test_R5_R6_R8_endpoints(self):
        ends = [fields(x)["beta"] for x in self.tagged("ENDPOINT")]
        self.assertEqual(tuple(ends), ENDPOINTS)
        for x in self.tagged("ENDPOINT"):
            self.assertTrue(int(fields(x)["max_E_ceil_1e9"]) <= 1024 * 10**6)   # below 128/125
        cuts = [int(fields(x)["hi_ceil_1e9"]) for x in self.tagged("CUT")]
        self.assertEqual(len(cuts), 20)
        self.assertTrue(all(c <= 998 * 10**6 for c in cuts))
        self.assertEqual(tuple(str(c) for c in cuts[2::5]), PEAKS)
        for x in self.tagged("WITNESS"):
            n, d = frac(fields(x)["peak"])
            self.assertTrue(n < d and fields(x)["links"] == "178")
        for x, bound in zip(self.tagged("LIFT"), LIFTS):
            self.assertEqual(fields(x)["full_inverse_strict_lt"], str(bound))
            b0 = int(fields(x)["inverse_ceil_1e6"].split(",")[-1])
            self.assertTrue((bound - 1) * 10**6 < b0 <= bound * 10**6)
        self.assertEqual(self.tagged("PHYSICAL"),
                         ["PHYSICAL|new_hidden=256|survivors=11392|mismatches=0"] * 4)
        self.assertTrue(self.lines[-1].endswith("physical_gap=OPEN|continuum=OPEN"))

    def test_R7_ablation(self):
        floors = [int(v) for v in fields(self.tagged("ABLATE")[0])["floor_1e9_rank2_inherited_no_rotation"].split(",")]
        self.assertEqual(len(floors), 3)
        self.assertTrue(floors[0] > 1020 * 10**6 and min(floors) > 10**9)

    def test_mutations(self):
        source = CHECKER.read_text()
        cases = [
            ("TILT,EX = R(57736,100000),R(535,1000),R(19,25)",
             "TILT,EX = R(57736,100000),R(535,1000),R(18,25)", "tilt"),
            ("MU,V,ROOT = R(1,5)", "MU,V,ROOT = R(19,100)", "third moments"),
            ("(1,3):(994660854,522)", "(1,3):(994660854,521)", "lift interval"),
            ("need(hi<R(995,1000),'selected target')", "need(hi<R(994,1000),'selected target')",
             "selected target"),
            ("mat=assemble(old,rot,co,1)", "mat=assemble(old,rot,co,0)", "peak value"),
            ("K=marginal(mat,ids,V,co,True)", "K=marginal(mat,ids,V,co,False)", "peak value"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for old, new, reason in cases:
                with self.subTest(reason=reason, old=old):
                    self.assertEqual(source.count(old), 1, old)
                    bad = pathlib.Path(tmp) / "mutant.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0)
                    self.assertEqual(out.stderr.strip().splitlines()[-1], "ValueError: " + reason)


if __name__ == "__main__":
    unittest.main()
