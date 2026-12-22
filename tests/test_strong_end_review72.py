"""Replay and adversarial checks for Review 72 (revised comparison, signed time).

ym4_range71.py, ym4_bridge72.py, compare72.py and spacetime72.py are kept byte
for byte as forwarded. Targets V1-V6 were frozen at c37781d in
docs/STRONG-END-REVIEW72-REPLAY-TARGETS.md before any of them was imported.
compare72.py and spacetime72.py import the PR #22 checker as `pr22`; the tests
supply it as a copy of ym4_rank3.py in a temporary folder.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TARGETS = DOCS / "STRONG-END-REVIEW72-REPLAY-TARGETS.md"
PINS = {
    "ym4_range71.py": "4548a5eaa7defed56a8ff78d1eb249b3f53aa6d0bcb341af5f483b72b63e0389",
    "ym4_bridge72.py": "08b8e3da7d4536ccee6f72e74f2c369936d155910638977909cdd7ea600009d9",
    "compare72.py": "c6d693b7dcf91720d292942a79a320c989bf78d9115b0ac2269bd46b10cced22",
    "spacetime72.py": "1966448f3e6d2e69748fb46e87eede563a1c0ba0c8439ccf960a2017c048f7f0",
    "ym4_rank3.py": "41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e",
}
RECEIPTS = {
    "STRONG-END-REVIEW72-RANGE.hbp": "1bb4490d49595a34226cdbd5d4ef7ffb340fee9b485509b9c71c8cd57ae66a3b",
    "STRONG-END-REVIEW72-RANGE-WEIGHTS.hbp": "56d74a0fdc479333c3613243612827696cb7d906cdcbde5ead79b9bda81214d6",
    "STRONG-END-REVIEW72-BRIDGE.hbp": "de44ab51f736a6e4fa7d9c28ad007be337b8ba42e4ff35f05ced479da502e7d2",
    "STRONG-END-REVIEW72-BRIDGE-WEIGHTS.hbp": "cb302ac961ef108a1a8e4d81ed8fbf347a9c50599aeea8f0a4302f3a7a6616eb",
    "STRONG-END-REVIEW72-COMPARE.hbp": "059e2198914baeead1da8913e9e49d6bfb63c762111f4f08b365424ac7ebb739",
    "STRONG-END-REVIEW72-SPACETIME.hbp": "abbded6b0d89f0ab3c9e23e026601bf16336eaed6c4da999a28f726d26372b20",
}


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def run(script, *args, optimize=False, isolated=True, cwd=None):
    flags = ["-I"] if isolated else ["-E", "-s"]
    cmd = [sys.executable, *flags, "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True, timeout=1800, cwd=cwd)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def frac(text):
    n, d = text.split("/")
    return int(n), int(d)


def receipt(name):
    return (DOCS / name).read_text()


def tagged(text, tag, contains=""):
    return [x for x in text.splitlines() if x.startswith(tag + "|") and contains in x]


class Review72Tests(unittest.TestCase):
    def test_bytes_and_receipts(self):
        targets = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", targets)
        for name, digest in PINS.items():
            self.assertEqual(sha(ROOT / name), digest, name)
            self.assertIn(digest, targets)
        for name, digest in RECEIPTS.items():
            self.assertEqual(sha(DOCS / name), digest, name)

    def test_V1_replays_and_weights(self):
        for script, out, weights in (("ym4_range71.py", "STRONG-END-REVIEW72-RANGE.hbp",
                                      "STRONG-END-REVIEW72-RANGE-WEIGHTS.hbp"),
                                     ("ym4_bridge72.py", "STRONG-END-REVIEW72-BRIDGE.hbp",
                                      "STRONG-END-REVIEW72-BRIDGE-WEIGHTS.hbp")):
            with self.subTest(script=script):
                normal = run(ROOT / script)
                self.assertEqual(normal.returncode, 0, normal.stderr)
                self.assertEqual(normal.stdout, receipt(out))
                self.assertEqual(run(ROOT / script, optimize=True).stdout, normal.stdout)
                self.assertEqual(run(ROOT / script, "--weights").stdout, receipt(weights))

    def test_V2_V3_revised_comparison(self):
        text = receipt("STRONG-END-REVIEW72-RANGE.hbp")
        ceilings = [fields(x)["hi_ceil_1e9"] for x in tagged(text, "CUT", "|id=3|")]
        self.assertEqual(ceilings, ["900252039", "953833409", "984782198", "998257728"])
        lifts = [fields(x)["full_inverse_strict_lt"] for x in tagged(text, "LIFT")]
        self.assertEqual(lifts, ["32", "65", "192", "1648"])
        last = text.split("ENDPOINT|beta=17/50")[1]
        for k in ("1", "2", "4", "5"):
            low = int(fields(tagged(last, "CUT", "|id=%s|" % k)[0])["lo_floor_1e9"])
            self.assertTrue(low > 10**9)
        controls = [int(v) for v in fields(tagged(text, "CONTROLS")[0])["floor_1e9_ratio_inherited"].split(",")]
        self.assertEqual(controls, [1008642917, 1036171560])
        for x in tagged(text, "WITNESS"):
            n, d = frac(fields(x)["peak"])
            self.assertTrue(n < d)
        self.assertEqual(len(tagged(text, "PHYSICAL", "mismatches=0")), 4)
        self.assertTrue(text.splitlines()[-1].endswith("physical_gap=OPEN|continuum=OPEN"))

    def test_V4_bridge_and_independent_peaks(self):
        bridge = receipt("STRONG-END-REVIEW72-BRIDGE.hbp")
        rows = tagged(bridge, "ROW")
        self.assertEqual(len(rows), 24)
        for x in rows:
            n, d = frac(fields(x)["q"])
            self.assertTrue(n < d)
        floors = [fields(x)["two_times_diff_over_sum"] for x in tagged(bridge, "LOG_BOUND")]
        self.assertEqual(floors, ["18/29", "4/7", "2/5", "2/11", "2/3", "14/27", "2/7", "2/21"])
        for x in tagged(bridge, "CONTROL"):
            self.assertTrue(int(fields(x)["min_floor_1e9"]) > 10**9)
        # The orbit construction (no project imports) gives exactly the same peak
        # fractions as the two lattice checkers at z = 1.
        own = [fields(x)["q"] for x in tagged(bridge, "ROW", "|z=1/1|")]
        rank3 = [fields(x)["peak"] for x in tagged((DOCS / "STRONG-END-RANK3-RECEIPT.hbp").read_text(), "WITNESS")]
        revised = [fields(x)["peak"] for x in tagged(receipt("STRONG-END-REVIEW72-RANGE.hbp"), "WITNESS")]
        self.assertEqual(own, rank3 + revised)

    def test_V5_V6_cross_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            for name in ("ym4_range71.py", "ym4_bridge72.py", "compare72.py", "spacetime72.py"):
                shutil.copy2(ROOT / name, tmp / name)
            shutil.copy2(ROOT / "ym4_rank3.py", tmp / "pr22.py")
            for script, name in (("compare72.py", "STRONG-END-REVIEW72-COMPARE.hbp"),
                                 ("spacetime72.py", "STRONG-END-REVIEW72-SPACETIME.hbp")):
                with self.subTest(script=script):
                    out = run(tmp / script, isolated=False, cwd=tmp)
                    self.assertEqual(out.returncode, 0, out.stderr)
                    self.assertEqual(out.stdout, receipt(name))
        self.assertTrue(receipt("STRONG-END-REVIEW72-COMPARE.hbp").endswith(
            "PASS|matrices=8|entries=253472|weights=1424|mismatches=0\n"))
        self.assertTrue(receipt("STRONG-END-REVIEW72-SPACETIME.hbp").endswith(
            "PASS|physical_time_rows=182272|mismatches=0\n"))

    def test_mutations(self):
        cases = [
            ("ym4_range71.py", "need(hi<R(999,1000),'selected target')",
             "need(hi<R(998,1000),'selected target')", "selected target"),
            ("ym4_range71.py", "DG=R(52,10000)", "DG=R(49,10000)", "variance budget"),
            ("ym4_bridge72.py", "('R3',17,50,998257728,11,10)", "('R3',17,50,998257727,11,10)",
             "baseline endpoint"),
            ("ym4_bridge72.py", "('R3',17,50,998257728,11,10)", "('R3',17,50,998257728,6,5)",
             "positive row margin R3 17/50 6/5"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for name, old, new, reason in cases:
                with self.subTest(name=name, reason=reason):
                    source = (ROOT / name).read_text()
                    self.assertEqual(source.count(old), 1, old)
                    bad = pathlib.Path(tmp) / name
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0)
                    self.assertEqual(out.stderr.strip().splitlines()[-1], "ValueError: " + reason)


if __name__ == "__main__":
    unittest.main()
