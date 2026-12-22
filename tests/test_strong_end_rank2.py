"""Replay and adversarial checks for the rank-2 (second exact decimation) checker.

The checker ym4_rank2.py is kept byte for byte as forwarded. These tests run it
in fresh interpreters, compare its output with the committed receipts and with
the targets frozen in b34da98 (docs/STRONG-END-RANK2-REPLAY-TARGETS.md), and
check that mutated copies are rejected for the expected reason.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECKER = ROOT / "ym4_rank2.py"
RECEIPT = ROOT / "docs" / "STRONG-END-RANK2-RECEIPT.hbp"
WEIGHTS = ROOT / "docs" / "STRONG-END-RANK2-WEIGHTS.hbp"
TARGETS = ROOT / "docs" / "STRONG-END-RANK2-REPLAY-TARGETS.md"

CHECKER_SHA = "8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a"
RECEIPT_SHA = "2bf3f4566d2fd61fd28c798e00dec3cae64f0e77c17c64e6af3a7b21b4b08c3e"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script, *args, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True, timeout=600)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def frac(text):
    n, d = text.split("/")
    return int(n), int(d)


class StrongEndRank2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.normal = run(CHECKER)
        cls.lines = cls.normal.stdout.splitlines()

    def line(self, tag, contains=""):
        found = [x for x in self.lines if x.startswith(tag + "|") and contains in x]
        self.assertEqual(len(found), 1, (tag, contains))
        return found[0]

    def test_checker_bytes_are_the_forwarded_original(self):
        self.assertEqual(sha(CHECKER), CHECKER_SHA)
        self.assertIn(CHECKER_SHA, TARGETS.read_text())

    def test_receipt_replays_byte_for_byte_with_and_without_O(self):
        self.assertEqual(self.normal.returncode, 0, self.normal.stderr)
        self.assertEqual(self.normal.stdout, RECEIPT.read_text())
        self.assertEqual(sha(RECEIPT), RECEIPT_SHA)
        optimized = run(CHECKER, optimize=True)
        self.assertEqual(optimized.returncode, 0, optimized.stderr)
        self.assertEqual(optimized.stdout, self.normal.stdout)

    def test_weights_receipt(self):
        out = run(CHECKER, "--weights")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout, WEIGHTS.read_text())
        rows = [x for x in out.stdout.splitlines() if x.startswith("WEIGHT|")]
        self.assertEqual(len(rows), 182)
        values = [int(x.rsplit("|", 1)[1]) for x in rows]
        self.assertTrue(min(values) > 0)
        pin = hashlib.sha256(",".join(map(str, values)).encode("ascii")).hexdigest()
        self.assertEqual(fields(self.line("ROWS", "beta=13/40"))["weight_sha256"], pin)
        self.assertEqual([x for x in out.stdout.splitlines() if not x.startswith("WEIGHT|")], self.lines)

    def test_frozen_targets(self):
        targets = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", targets)
        self.assertEqual(self.line("CUT"),
                         "CUT|period_plaquettes=24576|sites=64|first=64|second=10|surviving=182|hit=60|unhit=4")
        recount = fields(self.line("RECOUNT"))
        self.assertEqual((recount["entries"], recount["mismatches"]), ("198744", "0"))
        rows = fields(self.line("ROWS", "beta=13/40"))
        n, d = frac(rows["weighted"])
        self.assertTrue(1000 * n < 997 * d)            # weighted maximum below 997/1000
        n, d = frac(rows["unweighted"])
        self.assertTrue(n > d)                         # equal weights fail
        self.assertEqual(rows["cap"], "997/1000")
        low = fields(self.line("ROWS", "beta=79/250"))
        n, d = frac(low["weighted"])
        self.assertTrue(1000 * n < 936 * d)
        self.assertTrue(self.lines[-1].startswith("PASS|finite_replay_only=YES"))
        self.assertIn("transfer_matrix_and_continuum=OPEN", self.lines[-1])

    def test_mutations_are_rejected(self):
        source = CHECKER.read_text()
        cases = [
            ("(Q(13,40),Q(997,1000))", "(Q(13,40),Q(996,1000))", "weighted comparison"),
            ("(9,0,0), (9,1,1), (13,1,2), (14,0,2))", "(9,0,0), (9,1,1), (13,1,2))", "coverage"),
            ("H = Q(69,1000)", "H = Q(60,1000)", "self"),
            ("F = Q(251,1000)", "F = Q(250,1000)", "F cap"),
            ("EX = Q(511,500)", "EX = Q(1021,1000)", "tilt cost"),
            ("C = Q(161,10000)", "C = Q(160,10000)", "cross"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for old, new, reason in cases:
                with self.subTest(reason=reason):
                    self.assertEqual(source.count(old), 1, old)
                    bad = pathlib.Path(tmp) / "mutant.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0)
                    self.assertIn("ValueError: " + reason, out.stderr)


if __name__ == "__main__":
    unittest.main()
