"""Review 76: replay, frozen targets and controls.

Models A and B are SPECIAL PERIODIC MODELS (cells76.py, physical76.py), not homogeneous Yang-Mills at any
coupling. wall76.py is a LOCAL DIAGNOSTIC for one shared wall. Targets were frozen in
docs/REVIEW76-REPLAY-TARGETS.md before any program was imported. The closed-cell count (target P3) is
independent: it uses only the coordinate rules of the notes. The 2.1 MB weight table is regenerated here and
compared by hash.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest
from itertools import combinations, product

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review76"
TARGETS = ROOT / "docs" / "REVIEW76-REPLAY-TARGETS.md"
PDF = ROOT / "docs" / "YM4-walls76.pdf"
PINS = {
    "cells76.py": "8df71b0c3e8ebb04eb373be94a611c31f3644917335753061e9383c0f3a81859",
    "physical76.py": "dec72f13097e338bc89f4141044e65aef874b6e60807f6c1bce2e37b56bd6504",
    "wall76.py": "cf7b887575aa4c83bbe106751fca0b3df77172a2a8be0d678071b3e0c4563bef",
    "cells76.hbp": "ab78a749fcfba5de43735b94964a5c22afb39bd0566a3b2f109325b0cf3175ab",
    "physical76.hbp": "4bcacdfd98e96fdbb36e5e381cf9b66520665dbd98b3aab40456c3af4aeffa42",
    "wall76.hbp": "3a54628eac7f24a8de83b0d49558363e833241b0a46c8b400511b21da7151447",
    "targets76.hbp": "67c80a813743b963fc0da4c177ba982de81a54979a7c33ce3ec1e6912ad47ea5",
}
PDF_SHA = "12c755bdb01a414e73fef19dfd201c3b4f4a6941350128e38251753f05ab8c32"
WEIGHTS_SHA = "10587d7074adadb7f47e6dd4d05f97fb1de2c5e26dce5055d68738abf11b50eb"
SCALE = 1000000000000


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(script, *args, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, timeout=900)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def tagged(name, tag):
    return [fields(x) for x in (BOX / name).read_text().splitlines() if x.startswith(tag + "|")]


class Review76Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = run(BOX / "cells76.py", "--weights")
        assert out.returncode == 0, out.stderr.decode()
        cls.weights = out.stdout

    def folder(self, tmp):
        for name in ("cells76.py", "physical76.py", "wall76.py"):
            (pathlib.Path(tmp) / name).write_bytes((BOX / name).read_bytes())
        (pathlib.Path(tmp) / "cells76-weights.hbp").write_bytes(self.weights)
        return pathlib.Path(tmp)

    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", text)
        self.assertIn("**They are not homogeneous Yang–Mills at any coupling.**", text)
        for name, digest in PINS.items():
            self.assertEqual(sha((BOX / name).read_bytes()), digest, name)
            self.assertIn(digest, text, name)
        self.assertEqual(sha(PDF.read_bytes()), PDF_SHA)
        self.assertIn(PDF_SHA, text)
        self.assertIn(WEIGHTS_SHA, text)

    def test_replay_normal_and_optimized(self):
        self.assertEqual(sha(self.weights), WEIGHTS_SHA)
        summary = b"".join(x for x in self.weights.splitlines(keepends=True) if not x.startswith(b"W|"))
        self.assertEqual(summary, (BOX / "cells76.hbp").read_bytes())
        self.assertEqual(sha(run(BOX / "cells76.py", "--weights", optimize=True).stdout), WEIGHTS_SHA)
        with tempfile.TemporaryDirectory() as tmp:
            box = self.folder(tmp)
            for stem in ("physical76", "wall76"):
                for optimize in (False, True):
                    with self.subTest(program=stem, optimize=optimize):
                        out = run(box / (stem + ".py"), optimize=optimize)
                        self.assertEqual(out.returncode, 0, out.stderr.decode())
                        self.assertEqual(out.stdout, (BOX / (stem + ".hbp")).read_bytes())

    def test_P1_P2_rows(self):
        rows = tagged("cells76.hbp", "ROW")
        self.assertEqual(len(rows), 18)
        for case, cap, peak in (("1", 97, 955522993894), ("2", 99, 970504688817)):
            mine = [r for r in rows if r["case"] == case]
            self.assertEqual({(r["axis"], r["p"], r["q"]) for r in mine},
                             {("3", "1", "1")} | {(a, p, q) for a in "0123" for p, q in (("3", "2"), ("2", "3"))})
            tops = [int(r["max_ceil_1e12"]) for r in mine]
            self.assertEqual(max(tops), peak)
            self.assertLess(100 * peak, cap * SCALE)
        text = (BOX / "physical76.hbp").read_text()
        self.assertIn("PASS|case=1|physical_rows=433440|ceil_1e12=955522993894|mismatches=0", text)
        self.assertIn("PASS|case=2|physical_rows=401472|ceil_1e12=970504688817|mismatches=0", text)

    def test_P3_closed_cells(self):
        side = 6
        marked = {"R75": (), "A": ((0, 0, 0, 0), (1, 1, 1, 1)),
                  "B": ((0, 0, 0, 0), (1, 1, 0, 0), (0, 1, 1, 1), (1, 0, 1, 1))}

        def move(x, i, d):
            return x[:i] + ((x[i] + d) % side,) + x[i + 1:]

        def base(x, i, j):
            across = [k for k in range(4) if k not in (i, j) and x[k] % 3]
            if not across:
                return True
            k = across[0]
            return (i < k and x[i] % 3 != 1) or (j < k and x[i] % 3 == 1 and x[j] % 3 != 1)

        sites = list(product(range(side), repeat=4))
        planes = list(combinations(range(4), 2))
        found = {}
        for name, cells in marked.items():
            strong = {(x, i, j) for x in sites for i, j in planes
                      if base(x, i, j) or (tuple((v + 1) // 3 % 2 for v in x) in cells
                                           and x[i] % 3 != 1 and x[j] % 3 != 1)}

            def closed(dims, size, starts):
                count = 0
                for x in starts:
                    for cube in combinations(range(4), dims):
                        good = True
                        for i, j in combinations(cube, 2):
                            rest = [k for k in cube if k not in (i, j)]
                            for off in product((0, size), repeat=len(rest)):
                                y = x
                                for k, o in zip(rest, off):
                                    y = move(y, k, o)
                                good = good and all((move(move(y, i, a), j, b), i, j) in strong
                                                    for a in range(size) for b in range(size))
                        count += good
                return count

            aligned = [x for x in sites if all(v % 3 == 0 for v in x)]
            found[name] = (strong, (len(strong), closed(3, 1, sites), closed(4, 1, sites), closed(3, 3, aligned)))
        self.assertEqual({k: v[1] for k, v in found.items()},
                         {"R75": (3936, 0, 0, 64), "A": (4096, 192, 32, 64), "B": (4256, 384, 64, 64)})
        self.assertTrue(found["R75"][0] < found["A"][0] and found["R75"][0] < found["B"][0])

    def test_W1_wall(self):
        rows = {(r["m"], r["case"], r["gamma"]): r for r in tagged("wall76.hbp", "WALL")}
        middle, junction = rows["4", "plane01", "5/2"], rows["2", "plane01", "5/2"]
        self.assertEqual(middle["contrast_1e12"], "102737813148,102737813149")
        self.assertEqual(junction["contrast_1e12"], "518768957628,518768957629")
        self.assertEqual(middle["sign_test_1e12"].split(",")[0], "43642928669")
        self.assertEqual(junction["sign_test_1e12"].split(",")[0], "232313742018")
        for m in ("4", "2"):
            self.assertEqual(rows[m, "off", "5/2"]["contrast_1e12"], "19733807,19733808")
        self.assertIn("uniform_exterior_upper=NO", (BOX / "wall76.hbp").read_text())

    def test_N1_negative_controls(self):
        first = next(x for x in self.weights.decode().splitlines() if x.startswith("W|1|3|1|1|"))
        cases = (
            ("wall76.py", "1027 if w==4", "1028 if w==4", "wall76.py", "ValueError: endpoint"),
            ("cells76.py", "enumerate((9,18,35))", "enumerate((8,18,35))", "cells76.py", "ArithmeticError: panel budget"),
            ("cells76.py", "damp=up(T*power(317,n),power(625,n))", "damp=T", "cells76.py",
             "ArithmeticError: tilted comparison"),
            ("cells76-weights.hbp", first, first.rsplit("|", 1)[0] + "|1", "physical76.py", "ValueError: physical price"),
        )
        for name, old, new, program, reason in cases:
            with self.subTest(reason=reason), tempfile.TemporaryDirectory() as tmp:
                box = self.folder(tmp)
                source = (box / name).read_text()
                self.assertEqual(source.count(old), 1, old)
                (box / name).write_text(source.replace(old, new))
                out = run(box / program, optimize=True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
