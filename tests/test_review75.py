"""Review 75: replay, frozen targets and controls.

Two subjects are kept apart: a SPECIAL PERIODIC MODEL (periodic75.py, physical75.py), which is not
homogeneous Yang-Mills at any coupling, and results for the HOMOGENEOUS WILSON ACTION (transfer75.py,
join75.py). Targets were frozen in docs/REVIEW75-REPLAY-TARGETS.md before any program was imported.
The cube count (target P3) is independent: it uses only the coordinate rule on page 3 of the note.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest
from itertools import combinations, product

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review75"
TARGETS = ROOT / "docs" / "REVIEW75-REPLAY-TARGETS.md"
PDF = ROOT / "docs" / "YM4-ternary75.pdf"
PINS = {
    "periodic75.py": "ade0e755a0fea0042b316b9079932892dd8649ab3f2f02a71dac21553a1b5116",
    "physical75.py": "bbd792c5ce91cb780ee391876848edab7b1e78057f18f2be4a4652c5b515d98e",
    "transfer75.py": "0f1e2d000e462d00c4d50ca01083b5232ccf39f9d21595c09d1ad0b84e253509",
    "join75.py": "bd74c93b4024f5bf52f267c2d6ba876baec88fd27b541dc6aa8d1e9a731133f1",
    "replay.sh": "86ec827e6549bb66b699193e6ef96f9f37d999249441c997327e4cd66e573016",
    "periodic75.hbp": "ab5713e82827755f8869de15d97136af47547f6781accc92acfa49081b573d48",
    "periodic75-weights.hbp": "69db65f161c710da428148eb0e572cb5a631a6a32b988c6c10fe9471684bb54a",
    "physical75.hbp": "cbbe49e2d55adfcbec1e2ed4ac16a1eb77e19e2d6c606820d4c0e4b0042dc8dc",
    "transfer75.hbp": "5d365e382aa19832e8ecf7d34e760800af4310d51184d2b3ed82c18b805324e9",
    "join75.hbp": "d647036cecba696c386818ac6b6e9e89fb5f31e7ba018e9c0bf5e7c30abcb590",
}
PDF_SHA = "cdac33bea1d1ccd5128fd86480595fd66593054b73832762274d149dc9a073dc"
RUNS = (("periodic75", ()), ("periodic75", ("--weights",)), ("physical75", ()), ("transfer75", ()), ("join75", ()))
SCALE = 1000000000000


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def run(script, *args, optimize=False):
    # -E -s: no environment, no user site; the script directory stays importable (join75 imports transfer75)
    cmd = [sys.executable, "-E", "-s", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, timeout=600)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def tagged(name, tag):
    return [fields(x) for x in (BOX / name).read_text().splitlines() if x.startswith(tag + "|")]


class Review75Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", text)
        self.assertIn("**It is not homogeneous Yang–Mills at any coupling.**", text)
        for name, digest in PINS.items():
            self.assertEqual(sha(BOX / name), digest, name)
            self.assertIn(digest, text, name)
        self.assertEqual(sha(PDF), PDF_SHA)
        self.assertIn(PDF_SHA, text)

    def test_replay_normal_and_optimized(self):
        for stem, args in RUNS:
            receipt = (BOX / (stem + ("-weights" if args else "") + ".hbp")).read_bytes()
            for optimize in (False, True):
                with self.subTest(program=stem, args=args, optimize=optimize):
                    out = run(BOX / (stem + ".py"), *args, optimize=optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, receipt)

    def test_P1_P2_periodic_model_rows(self):
        rows = tagged("periodic75.hbp", "ROW")
        good = [r for r in rows if r["gamma"] == "1/5000" and r["z"] != "2/1"]
        self.assertEqual(len(good), 9)
        for r in good:
            cap = 965 if r["z"] == "1/1" else 985
            self.assertLess(1000 * int(r["max_ceil_1e12"]), cap * SCALE)
        self.assertEqual(max(int(r["max_ceil_1e12"]) for r in good), 984100014705)
        bad = [r for r in rows if r not in good]
        self.assertEqual([(r["gamma"], r["z"]) for r in bad], [("1/4000", "1/1"), ("1/5000", "2/1")])
        for r in bad:
            self.assertGreater(int(r["min_floor_1e12"]), SCALE)
        self.assertIn("physical_rows=147258|peak_ceil_1e12=984100014705|mismatches=0",
                      (BOX / "physical75.hbp").read_text())

    def test_P3_closed_cubes_at_both_scales(self):
        side = 9

        def move(x, i, d):
            return x[:i] + ((x[i] + d) % side,) + x[i + 1:]

        def strong(x, i, j):
            across = [k for k in range(4) if k not in (i, j) and x[k] % 3]
            if not across:
                return True
            k = across[0]
            return (i < k and x[i] % 3 != 1) or (j < k and x[i] % 3 == 1 and x[j] % 3 != 1)

        sites = list(product(range(side), repeat=4))
        big = {(x, i, j) for x in sites for i, j in combinations(range(4), 2) if strong(x, i, j)}
        self.assertEqual((len(big), 6 * len(sites) - len(big)), (19926, 19440))

        def closed(size, starts):
            good = total = 0
            for x in starts:
                for cube in combinations(range(4), 3):
                    total += 1
                    good += all((move(move(move(x, k, o), i, a), j, b), i, j) in big
                                for i, j in combinations(cube, 2)
                                for k in cube if k not in (i, j)
                                for o in (0, size) for a in range(size) for b in range(size))
            return good, total

        self.assertEqual(closed(1, sites), (0, 26244))
        self.assertEqual(closed(3, [x for x in sites if all(v % 3 == 0 for v in x)]), (324, 324))

    def test_H1_H2_H3_homogeneous_action(self):
        for r, side in zip(tagged("transfer75.hbp", "FLUX"), (2, 4, 6, 8)):
            self.assertEqual((int(r["L"]), r["BE"]), (side, "2-16beta"))
            self.assertEqual(int(r["curl_norm"]), 16 * int(r["norm"]))
        rows = {r["beta"]: r for r in tagged("transfer75.hbp", "RATIO")}
        self.assertEqual((rows["17/50"]["lower_floor_1e12"], rows["17/50"]["upper_ceil_1e12"]),
                         ("5369071267", "37443282659"))
        for beta, r in rows.items():
            self.assertLess(int(r["lower_floor_1e12"]), int(r["upper_ceil_1e12"]))
            self.assertEqual(int(r["upper_ceil_1e12"]) < SCALE, beta != "3/5", beta)
        join = tagged("join75.hbp", "JOIN")[-1]
        self.assertEqual((join["side"], join["cov_floor_1e18"], join["cov_ceil_1e18"]),
                         ("3", "2626218513", "2626218514"))

    def test_N1_negative_controls(self):
        first_weight = next(x for x in (BOX / "periodic75-weights.hbp").read_text().splitlines()
                            if x.startswith("WEIGHT|"))
        cases = (
            ("transfer75.py", "14,2,8,3,9,22", "14,14,8,3,9,22", "transfer75.py", "ValueError: fresh integration link"),
            ("transfer75.py", "(1,-1,0,0)", "(1,1,0,0)", "transfer75.py", "ValueError: horizontal"),
            ("periodic75.py", "1000*top<9*bot", "1000*top<8*bot", "periodic75.py", "ValueError: disk upper"),
            ("periodic75-weights.hbp", first_weight, first_weight.rsplit("|", 1)[0] + "|1", "physical75.py",
             "ArithmeticError: physical row threshold"),
        )
        for name, old, new, program, reason in cases:
            with self.subTest(reason=reason), tempfile.TemporaryDirectory() as tmp:
                for item in ("periodic75.py", "physical75.py", "transfer75.py", "periodic75-weights.hbp"):
                    (pathlib.Path(tmp) / item).write_bytes((BOX / item).read_bytes())
                source = (BOX / name).read_text()
                self.assertEqual(source.count(old), 1, old)
                (pathlib.Path(tmp) / name).write_text(source.replace(old, new))
                out = run(pathlib.Path(tmp) / program, optimize=True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
