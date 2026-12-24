"""Review 93: replay, frozen targets, an exactly solvable model for the remainder lemma, and controls.

HOMOGENEOUS SU(2) Wilson action in four dimensions, 17/25 <= beta <= 59/80, periodic cubic slices of even side >= 4: PROOF CANDIDATE.
Targets were frozen in docs/REVIEW93-REPLAY-TARGETS.md before any program was imported. The Z2 model is independent of the imported programs.
The checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import itertools
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review93"
BASE = tuple(ROOT / ("review" + n) for n in ("82", "85", "88", "90", "91"))
TARGETS = ROOT / "docs" / "REVIEW93-REPLAY-TARGETS.md"
PINS = {
    BOX / "reach93.py": "bada1350389922020bfecfcaa5b1988b1651d7a68131ffe88181f88c08ec72e0",
    BOX / "reach93.hbp": "1c42a8cc1bf8c6862756c6236840e45cecaa47a387acb2adbb1ee88bd99a183c",
    BOX / "recon93.py": "09b59d6f8dbd9c427289c4e56c0e0009ce3e6b5e418dcc3281dd7ecb932d83f7",
    BOX / "recon93.hbp": "ab477e36e81595e25a1705bc9d30c30b60e777a250cc84dbf50774479d138bed",
    BASE[0] / "half82.py": "7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b",
    BASE[0] / "recon82.py": "5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6",
    BASE[1] / "reach85.py": "1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d",
    BASE[1] / "recon85.py": "9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01",
    BASE[2] / "reach88.py": "7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b",
    BASE[2] / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
    BASE[3] / "reach90.py": "57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0",
    BASE[3] / "recon90.py": "9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90",
    BASE[4] / "reach91.py": "5c5d1c4b057aeadc74d4cc2417d1dd719b88a2543b4f3d940af07c2f08376656",
    BASE[4] / "recon91.py": "254a90925269c3a4c9698b98c7d98fcb109fb92f725c920dd7302103ed70a747",
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def run(script, optimize=False):
    """the programs import those of Reviews 82, 85, 88, 90 and 91"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    return subprocess.run(cmd, capture_output=True, timeout=1500)


# ---- Z2 gauge theory on the 2x2x2 slice with j open directions, plaquette weight q + p*sigma: exact integers ----
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=3))
LINKS = tuple((x, k) for x in SITES for k in range(3))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def power(x, n):
    out = 1
    for _ in range(n):
        out *= x
    return out


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


def size(chain):
    return bin(chain).count("1")


def lives(chain, j):
    """the chain uses no link that wraps around one of the directions 0..j-1"""
    return not any(chain & b for (x, k), b in BIT.items() if k < j and x[k] == 1)


FACES = tuple((BIT[x, a] | BIT[step(x, a), b] | BIT[step(x, b), a] | BIT[x, b], a, b, x) for x in SITES for a, b in ((0, 1), (0, 2), (1, 2)))
LINES = tuple((BIT[x, k] | BIT[step(x, k), k], k) for k in range(3) for x in SITES if x[k] == 0)


def remainder(p, q, j):
    """for every centre twist of the slice: the remainder of Lemma D and the bound of Lemma E, both times q^(2 faces + 2 links)"""
    faces = [f for f in FACES if lives(f[0], j)]
    links = sum(1 for b in BIT.values() if lives(b, j))
    group = {0}
    for m in [f[0] for f in faces] + [a | b for (a, k), (b, i) in itertools.combinations(LINES, 2) if k == i and lives(a | b, j)]:
        if m not in group:
            group |= {c ^ m for c in group}
    cost = {c: power(p, size(c)) * power(q, links - size(c)) for c in group if c}
    low = [c for c in cost if size(c) == 4]
    assert min(size(c) for c in cost) == 4 and all(size(c) % 2 == 0 for c in cost)
    high = sum(v * v for c, v in cost.items() if size(c) >= 6)
    planes = [(a, b) for a, b in ((0, 1), (0, 2), (1, 2)) if a >= j]
    out = []
    pairs = {}
    for r in range(len(planes) + 1):
        for twist in itertools.combinations(planes, r):
            weight = {0: 1}
            for m, a, b, x in faces:
                s = -p if (a, b) in twist and x[a] == x[b] == 0 else p
                new = {}
                for c, v in weight.items():
                    new[c] = new.get(c, 0) + q * v
                    new[c ^ m] = new.get(c ^ m, 0) + s * v
                weight = new
            exact = 0
            for d, v in weight.items():
                if d not in pairs:
                    pairs[d] = sum(k * cost[c ^ d] for c, k in cost.items() if c != d)
                exact += v * v * pairs[d]
            square = sum(v * v for v in weight.values())
            four = cost[low[0]]
            bound = sum(four * four * weight.get(a ^ b, 0) * weight.get(a ^ b, 0) for a in low for b in low)
            bound += 2 * len(low) * four * power(p, 6) * power(q, links - 6) * square + square * high
            out.append((exact, bound))
    return len(faces), len(low), out


class Review93Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction", "Class: **PROOF CANDIDATE**", "stays at **β ≤ 17/50**"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for stem in ("reach93", "recon93"):
            for optimize in (False, True):
                with self.subTest(program=stem, optimize=optimize):
                    out = run(BOX / (stem + ".py"), optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, (BOX / (stem + ".hbp")).read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "reach93.hbp").read_text().splitlines()
        cells = [x.split("|") for x in lines if x.startswith("CELL|")]
        ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
        values = [int(x.split("exp(e2)-1_1e6<=")[1].split("|")[0]) for x in lines if x.startswith("CELL|")]
        self.assertEqual(len(cells), 59)
        self.assertEqual((ends[0][0] * 25, ends[-1][1] * 80, 9344 * 100), (17 * 12800, 59 * 12800, 73 * 12800))
        self.assertTrue(all(a[1] == b[0] for a, b in zip(ends, ends[1:])))
        for number, low, high, largest, count in ((359, 8704, 9344, 35997, 39), (408, 9344, 9440, 41324, 20)):
            part = [v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high]
            self.assertEqual((max(part), len(part)), (largest, count))
            # 1 + x + x^2/2 at x = number/10000 is a lower bound of exp(x)
            self.assertLessEqual(largest * 200000000, 1000000 * (2 * number * 10000 + number * number))
        gaps = [x for x in lines if x.startswith("GAP|")]
        self.assertEqual(len(gaps), 2)
        self.assertIn("e(2)<=359/10000|lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63", gaps[0])
        self.assertIn("e(2)<=408/10000|lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124", gaps[1])
        other = (BOX / "recon93.hbp").read_text()
        for piece in ("ENERGY6|states=3364|agree_with=recon82|", "count=29|cover=[13600/20000,14600/20000]|largest_exp(e2)-1_1e9<=36483709|", "rate=835/1000,n=63|PASS",
                      "count=17|cover=[14600/20000,14750/20000]|largest_exp(e2)-1_1e9<=41490123|", "rate=91/100,n=124|PASS"):
            self.assertIn(piece, other)

    def test_P4_exact_model_for_lemma_E(self):
        shape = {0: (24, 42, 8), 1: (16, 28, 2), 2: (10, 16, 1), 3: (6, 6, 1)}
        for p, q in WEIGHTS:
            for j in (0, 1, 2, 3) if (p, q) == (4, 25) else (1, 2, 3):
                with self.subTest(p=p, q=q, open_directions=j):
                    faces, low, rows = remainder(p, q, j)
                    self.assertEqual((faces, low, len(rows)), shape[j])
                    self.assertTrue(all(0 < exact <= bound for exact, bound in rows))
                    self.assertTrue(all(100 * bound < (126 if q == 4 else 109) * exact for exact, bound in rows))

    def test_N1_negative_controls(self):
        cases = (
            ("reach93.py", "+rest[0]+2*rest[1]+4*rest[2]+8*rest[3]-S", "+old['rest'][0]+2*old['rest'][1]+4*old['rest'][2]+8*old['rest'][3]-S", "ArithmeticError: cell 8704"),
            ("reach93.py", "PARTS = [(359, 835, 1000,", "PARTS = [(320, 835, 1000,", "ArithmeticError: cell 8704"),
            ("reach93.py", "[8704, 8768,", "[8706, 8768,", "ArithmeticError: cover"),
            ("reach93.py", "NEUTRAL6 = [{(I6, 0, 1): 128,", "NEUTRAL6 = [{(I6, 0, 1): 127,", "ArithmeticError: neutral, energy 6"),
            ("recon93.py", "PARTS = (((359,", "PARTS = (((320,", "ArithmeticError: cell 13600"),
            ("recon93.py", '"theta": (1, 1, 1, 1, 2)', '"theta": (1, 1, 1, 2, 2)', "ArithmeticError: the lists of states of energy 6 agree"),
        )
        for name, old, new, reason in cases:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as tmp:
                source = (BOX / name).read_text()
                self.assertEqual(source.count(old), 1, old)
                path = pathlib.Path(tmp) / name
                path.write_text(source.replace(old, new))
                out = run(path, True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
