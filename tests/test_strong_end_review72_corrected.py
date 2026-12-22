"""Replay and adversarial checks for the corrected edition of Review 72 (page 6).

verify_page6.py is kept byte for byte as forwarded. ym4_range72_corrected.py is
ym4_range71.py with one coefficient changed (125 -> 150), exactly as the
forwarded replay.sh defines it; replay.sh itself is kept as a record in docs/.
Targets C1-C5 were frozen in docs/STRONG-END-REVIEW72-CORRECTED-REPLAY-TARGETS.md
before any of these files was imported.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TARGETS = DOCS / "STRONG-END-REVIEW72-CORRECTED-REPLAY-TARGETS.md"
PINS = {
    ROOT / "verify_page6.py": "00b22d3befb466580cb6874f4ab21e1237ddc6e4e7b9eff4d29a4346abde53a8",
    ROOT / "ym4_range72_corrected.py": "404a627af1a88c32195ba8eb2225ec75898d189459b7ef88b5178194d9fb5f1a",
    ROOT / "ym4_range71.py": "4548a5eaa7defed56a8ff78d1eb249b3f53aa6d0bcb341af5f483b72b63e0389",
    DOCS / "STRONG-END-REVIEW72-CORRECTED-REPLAY.sh": "94f3fd5818cd6a12e60d0c8317a8635e1d3d1ba89708c0def13da8778dc89494",
    DOCS / "YM4-comparison72-corrected.pdf": "2c612e9437609387735e0f0bb6d36121bb5e9e01541e0052880d574f9dd17b54",
    DOCS / "STRONG-END-REVIEW72-PAGE6.hbp": "9867939727b3827020c291410c8ce34daab0c1ee6ca503563922b070ee71682d",
    DOCS / "STRONG-END-REVIEW72-CORRECTED-RANGE.hbp": "24bdfc8f86a7d4d40d5c4143c101ec8854a72df0e44a620108d2ca9df4e92f8c",
    DOCS / "STRONG-END-REVIEW72-CORRECTED-RANGE-WEIGHTS.hbp": "1fc1914148f96efef0c17825832ae7972b133432901fac68551daef591bb00d5",
}
OLD, NEW = b"125*sq(t)*R(1,384)", b"150*sq(t)*R(1,384)"
CEILINGS = ((4524, 4672), (4754, 4918), (4888, 5062), (4947, 5124))
PAGE6 = (("13/40", 46712, 4671184828), ("1/3", 49174, 4917386499),
         ("169/500", 50611, 5061083679), ("17/50", 51240, 5123980448))


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def run(script, *args, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True, timeout=1800)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def up(n, d):
    return -((-n) // d)


class CorrectedReview72Tests(unittest.TestCase):
    def test_bytes_and_frozen_targets(self):
        targets = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", targets)
        for path, digest in PINS.items():
            self.assertEqual(sha(path), digest, path.name)
        for path in list(PINS)[:5]:
            self.assertIn(PINS[path], targets, path.name)

    def test_C1_page6_checker(self):
        normal = run(ROOT / "verify_page6.py")
        self.assertEqual(normal.returncode, 0, normal.stderr)
        self.assertEqual(normal.stdout, (DOCS / "STRONG-END-REVIEW72-PAGE6.hbp").read_text())
        self.assertEqual(run(ROOT / "verify_page6.py", optimize=True).stdout, normal.stdout)
        lines = normal.stdout.splitlines()
        rows = [fields(x) for x in lines if x.startswith("PAGE6|")]
        self.assertEqual([(r["beta"], int(r["ceil_1e7"]), int(r["ceil_1e12"])) for r in rows],
                         [(b, c7, c12) for b, c7, c12 in PAGE6])
        for r in rows:
            self.assertEqual(r["coefficient"], "150")
            n, d = (int(v) for v in r["budget"].split("/"))
            self.assertTrue(2500 * n < 13 * d)
            self.assertEqual(up(n * 10**7, d), int(r["ceil_1e7"]))
        self.assertEqual(lines[-1], "PASS|endpoints=4|inflated_300=REJECT|integer_arithmetic=YES")

    def test_C2_derived_file(self):
        before = (ROOT / "ym4_range71.py").read_bytes()
        self.assertEqual(before.count(OLD), 1)
        self.assertEqual(before.replace(OLD, NEW), (ROOT / "ym4_range72_corrected.py").read_bytes())

    def test_C3_C4_corrected_receipts(self):
        page6 = [int(fields(x)["ceil_1e7"]) for x in
                 (DOCS / "STRONG-END-REVIEW72-PAGE6.hbp").read_text().splitlines() if x.startswith("PAGE6|")]
        for args, first, second in (((), "STRONG-END-REVIEW72-RANGE.hbp", "STRONG-END-REVIEW72-CORRECTED-RANGE.hbp"),
                                    (("--weights",), "STRONG-END-REVIEW72-RANGE-WEIGHTS.hbp",
                                     "STRONG-END-REVIEW72-CORRECTED-RANGE-WEIGHTS.hbp")):
            with self.subTest(receipt=second):
                normal = run(ROOT / "ym4_range72_corrected.py", *args)
                self.assertEqual(normal.returncode, 0, normal.stderr)
                self.assertEqual(normal.stdout, (DOCS / second).read_text())
                self.assertEqual(run(ROOT / "ym4_range72_corrected.py", *args, optimize=True).stdout,
                                 normal.stdout)
                receipt = (DOCS / first).read_bytes()
                for a, b in CEILINGS:
                    old = b"|delta_var_ceil=%d|" % a
                    self.assertEqual(receipt.count(old), 1)
                    receipt = receipt.replace(old, b"|delta_var_ceil=%d|" % b)
                self.assertEqual(receipt, (DOCS / second).read_bytes())
                changed = sum(x != y for x, y in zip((DOCS / first).read_bytes().split(b"\n"),
                                                     (DOCS / second).read_bytes().split(b"\n")))
                self.assertEqual(changed, 4)
        # C4: the two independent computations agree at every endpoint.
        self.assertEqual([up(c, 10) for c in page6], [b for _, b in CEILINGS])
        text = (DOCS / "STRONG-END-REVIEW72-CORRECTED-RANGE.hbp").read_text()
        self.assertIn("hi_ceil_1e9=998257728", text)
        self.assertTrue(text.splitlines()[-1].endswith("physical_gap=OPEN|continuum=OPEN"))

    def test_C5_controls(self):
        cases = (
            ("verify_page6.py", "coefficient = 5*5*(1+5)", "coefficient = 5*5*(1+4)",
             "ArithmeticError: Taylor bound at B=5", False),
            ("ym4_range72_corrected.py", "DG=R(52,10000)", "DG=R(51,10000)",
             "ValueError: variance budget", False),
            ("ym4_range71.py", "DG=R(52,10000)", "DG=R(51,10000)", None, True),
        )
        with tempfile.TemporaryDirectory() as tmp:
            for name, old, new, reason, passes in cases:
                with self.subTest(name=name):
                    source = (ROOT / name).read_text()
                    self.assertEqual(source.count(old), 1, old)
                    bad = pathlib.Path(tmp) / name
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    if passes:
                        self.assertEqual(out.returncode, 0, out.stderr)
                    else:
                        self.assertNotEqual(out.returncode, 0)
                        self.assertEqual(out.stderr.strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
