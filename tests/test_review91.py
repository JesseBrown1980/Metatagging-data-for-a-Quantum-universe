"""Review 91: replay, frozen targets, an exactly solvable model for the peeling lemma, and controls.

HOMOGENEOUS SU(2) Wilson action in four dimensions, 13/20 <= beta <= 17/25, periodic cubic slices of even side >= 4: PROOF CANDIDATE.
Targets were frozen in docs/REVIEW91-REPLAY-TARGETS.md before any program was imported. The Z2 model is independent of the imported programs.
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
BOX = ROOT / "review91"
BASE = (ROOT / "review82", ROOT / "review85", ROOT / "review88", ROOT / "review90")
TARGETS = ROOT / "docs" / "REVIEW91-REPLAY-TARGETS.md"
PINS = {
    BOX / "reach91.py": "5c5d1c4b057aeadc74d4cc2417d1dd719b88a2543b4f3d940af07c2f08376656",
    BOX / "reach91.hbp": "f14c77a5c04660892ab3a6d7f15545e2f2184516101c60a314b7297063bfb560",
    BOX / "recon91.py": "254a90925269c3a4c9698b98c7d98fcb109fb92f725c920dd7302103ed70a747",
    BOX / "recon91.hbp": "0232f726fd123fc5f63c0b790abddd8ca6539331ae48c8217a0c025fe3af6487",
    BASE[0] / "half82.py": "7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b",
    BASE[0] / "recon82.py": "5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6",
    BASE[1] / "reach85.py": "1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d",
    BASE[1] / "recon85.py": "9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01",
    BASE[2] / "reach88.py": "7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b",
    BASE[2] / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
    BASE[3] / "reach90.py": "57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0",
    BASE[3] / "recon90.py": "9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90",
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def run(script, optimize=False):
    """the programs import those of Reviews 82, 85, 88 and 90"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    return subprocess.run(cmd, capture_output=True, timeout=900)


# ---- Z2 gauge theory on the 2x2x2 slice, plaquette weight q + p*sigma: every matrix element is an exact integer over q^24 ----
D = pow(10, 40)
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=3))
LINKS = tuple((x, k) for x in SITES for k in range(3))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def up(a, b):
    return -(-a // b)


def times(a, b):
    return up(a * b, D)


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


PLAQ = {}
for _x in SITES:
    for _a, _b in ((0, 1), (0, 2), (1, 2)):
        PLAQ[BIT[_x, _a] | BIT[step(_x, _a), _b] | BIT[step(_x, _b), _a] | BIT[_x, _b]] = (_a, _b, _x)
LINE = tuple(BIT[x, k] | BIT[step(x, k), k] for k in range(3) for x in SITES if x[k] == 0)


def parity(chain):
    """number of links crossing each direction, modulo 2"""
    return tuple(sum(1 for x in SITES if x[k] == 0 and chain & BIT[x, k]) % 2 for k in range(3))


def closed(masks):
    """all sums modulo 2 of the given chains"""
    out = {0}
    for m in masks:
        if m not in out:
            out |= {c ^ m for c in out}
    return out


CHAINS = closed(tuple(PLAQ) + LINE)
LOW = [c for c in CHAINS if bin(c).count("1") == 4]
NEUTRAL = [0] + sorted(c for c in LOW if parity(c) == (0, 0, 0))
FACTORS = {c: [c] if c in PLAQ else [m for m in LINE if m & c == m] for c in NEUTRAL}


def means(p, q, plaquettes, twist=0):
    """{chain: sum over plaquette sets with this boundary of sign p^area q^(n-area)}, exact"""
    table = {0: 1}
    for m in plaquettes:
        a, b, x = PLAQ[m]
        s = -p if twist >> (a + b - 1) & 1 and x[a] == x[b] == 0 else p
        new = {}
        for r, v in table.items():
            new[r] = new.get(r, 0) + q * v
            new[r ^ m] = new.get(r ^ m, 0) + s * v
        table = new
    return table


def element_bound(p, q):
    """Lemma A of Review 88 for a product of plaquettes and winding lines, as a function of the list of factors"""
    flat = {(d, h): means(p, q, [m for m, (a, b, x) in PLAQ.items() if 3 - a - b == d and x[d] == h]) for d in range(3) for h in (0, 1)}
    norm = up((pow(q * q + p * p, 4) + pow(2 * p * q, 4)) * D, pow(q, 8))
    small = closed([m for m, (a, b, x) in PLAQ.items() if a + b == 1 and x[2] == 0] + [m for m in LINE if m & sum(BIT[x, k] for x in SITES if x[2] == 0 for k in (0, 1)) == m])
    k = sum(up(pow(p, bin(c).count("1")) * D, pow(q, bin(c).count("1"))) for c in small if c)
    t = [up(pow(p, n) * D, pow(q, n)) for n in range(8)]

    def bound(parts, rest=True):
        best = None
        for d in range(3):
            along = [m for m in parts if any(m & BIT[x, d] for x in SITES)]
            if len(along) > 1 or any(m not in PLAQ for m in along):
                continue
            half = [0, 0]
            for m in parts:
                if m not in along:
                    for (x, _), b in BIT.items():
                        half[x[d]] ^= m & b
            ch = [parity(h) for h in half]
            if ch[0] != ch[1]:
                return 0
            c = sum(ch[0])
            main = 0 if c else times(*(up(flat[d, h].get(half[h], 0) * D, pow(q, 4)) for h in (0, 1)))
            if along:
                v = times(t[1], main) + rest * times(norm, (t[1] + t[3] if c == 1 else t[3] + t[5]) + times(t[1], k))
            elif c:
                v = rest * times(norm, 2 * t[2 if c == 1 else 4] + times(t[2], k))
            else:
                v = main + rest * times(norm, 2 * t[4] + min(times(t[2], k), 4 * (t[4] + 2 * t[6]) + times(t[4], k)))
            best = v if best is None else min(best, v)
        return best

    return bound


def lives(chain, j):
    """the chain uses no link that wraps around one of the directions 0..j-1"""
    return not any(chain & b for (x, k), b in BIT.items() if k < j and x[k] == 1)


def walsh(v):
    v = list(v)
    h = 1
    while h < len(v):
        for i in range(0, len(v), 2 * h):
            for k in range(i, i + h):
                v[k], v[k + h] = v[k] + v[k + h], v[k] - v[k + h]
        h *= 2
    return v


def peel(p, q):
    """2^4 torus with 0 to 4 open directions, exact. Level j: the slice with j open directions, all its centre twists.
    Returns for j = 0..3 the flux-free weight, the same with the time direction open, the mean of (E F)^2, each as (numerator, denominator),
    the remainder R_j over the first denominator, and whether R_j lies below the bound of Review 91."""
    out = []
    bound = element_bound(p, q)
    t = [up(pow(p, n) * D, pow(q, n)) for n in range(11)]
    for j in range(4):
        faces = [m for m in PLAQ if lives(m, j)]
        edges = sum(1 for (x, k) in BIT if not (k < j and x[k] == 1))
        pairs = [a ^ b for a, b in itertools.combinations(LINE, 2) if parity(a ^ b) == (0, 0, 0) and lives(a | b, j)]
        order = [0]
        for m in faces + pairs:
            if m not in order[:1] and m not in set(order):
                order += [c ^ m for c in order]
        place = {c: i for i, c in enumerate(order)}
        cost = [pow(p, bin(c).count("1")) * pow(q, edges - bin(c).count("1")) for c in order]
        both = [x // len(order) for x in walsh([x * x for x in walsh(cost)])]
        planes = [(a, b) for a, b in ((0, 1), (0, 2), (1, 2)) if a >= j]
        closed_time = open_time = square = twists = 0
        for r in range(len(planes) + 1):
            for chosen in itertools.combinations(planes, r):
                weight = means(p, q, faces, sum(1 << (a + b - 1) for a, b in chosen))
                closed_time += sum(v * v * both[place[c]] for c, v in weight.items())
                open_time += sum(v * v * cost[place[c]] for c, v in weight.items())
                square += weight.get(0, 0) * weight.get(0, 0)
                twists += 1
        n = len(faces)
        whole = twists * pow(q, 2 * n + 2 * edges)
        rest = closed_time - 2 * open_time * pow(q, edges) + square * pow(q, 2 * edges)
        # the bound: pairs of states of energy 4 one by one, then everything with a state of energy >= 6
        states = [s for s in NEUTRAL if s and lives(s, j)]
        block = sum(times(v, v) for s in states for u in states for v in [bound(sorted(set(FACTORS[s]) ^ set(FACTORS[u])))])
        second = up(means(2 * p * q, p * p + q * q, faces).get(0, 0) * D, pow(q, 2 * n))
        kernel = up((sum(cost) - cost[0]) * D, pow(q, edges))
        tail = times(times(t[6], second), kernel)
        limit = times(t[8], block) + min(2 * tail, 2 * len(states) * times(t[10], second) + tail)
        out.append(dict(states=len(states), faces=n, closed=(closed_time, whole), open=(open_time, twists * pow(q, 2 * n + edges)), square=(square, twists * pow(q, 2 * n)),
                        rest=rest, below=0 <= rest * D <= limit * whole))
    return out


def same(a, b):
    return a[0] * b[1] == b[0] * a[1]


class Review91Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction", "Class: **PROOF CANDIDATE**", "stays at **β ≤ 17/50**"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for stem in ("reach91", "recon91"):
            for optimize in (False, True):
                with self.subTest(program=stem, optimize=optimize):
                    out = run(BOX / (stem + ".py"), optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, (BOX / (stem + ".hbp")).read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "reach91.hbp").read_text().splitlines()
        cells = [x.split("|") for x in lines if x.startswith("CELL|")]
        ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
        values = [int(c[6].split("<=")[1]) for c in cells]
        self.assertEqual(len(cells), 15)
        self.assertEqual((ends[0][0] * 20, ends[-1][1] * 25), (13 * 6400, 17 * 6400))
        self.assertEqual(4320 * 40, 27 * 6400)
        self.assertTrue(all(a[1] == b[0] for a, b in zip(ends, ends[1:])))
        for number, low, high, largest in ((359, 4160, 4320, 36431), (408, 4320, 4352, 41590)):
            self.assertEqual(max(v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high), largest)
            # 1 + x + x^2/2 at x = number/10000 is a lower bound of exp(x)
            self.assertLessEqual(largest * 200000000, 1000000 * (2 * number * 10000 + number * number))
        gaps = [x for x in lines if x.startswith("GAP|")]
        self.assertEqual(len(gaps), 2)
        self.assertIn("e(2)<=359/10000|lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63", gaps[0])
        self.assertIn("e(2)<=408/10000|lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124", gaps[1])
        other = (BOX / "recon91.hbp").read_text()
        for piece in ("states=54,36,20,6|plaquettes=24,16,10,6|links=24,20,16,12|sup=492,328,172,24|found_by=ENUMERATION",
                      "cover=[5200/8000,5400/8000]|largest_exp(e2)-1_1e9<=36227491|", "rate=835/1000,n=63|PASS",
                      "cover=[5400/8000,5440/8000]|largest_exp(e2)-1_1e9<=40701468|", "rate=91/100,n=124|PASS"):
            self.assertIn(piece, other)

    def test_P4_exact_model_for_lemma_D(self):
        for p, q in WEIGHTS:
            with self.subTest(p=p, q=q):
                level = peel(p, q)
                self.assertEqual([(v["states"], v["faces"]) for v in level], [(42, 24), (28, 16), (16, 10), (6, 6)])
                self.assertTrue(all(same(level[j]["open"], level[j + 1]["closed"]) for j in range(3)))
                self.assertFalse(any(same(level[j]["open"], level[j]["closed"]) for j in range(4)))
                self.assertTrue(all(v["below"] and v["rest"] > 0 for v in level))

    def test_N1_negative_controls(self):
        cases = (
            ("reach91.py", "up = r.upper((x,)+tuple(ys[1:]), one, two)", "up = r.upper(ys, one, two)", "ArithmeticError: cell 4160"),
            ("reach91.py", "(408, 91, 100,", "(400, 91, 100,", "ArithmeticError: cell 4320"),
            ("reach91.py", "[4160, 4178,", "[4162, 4178,", "ArithmeticError: cover"),
            ("reach91.py", "(408, 91, 100,", "(408, 87, 100,", "ArithmeticError: rate at n = 99"),
            ("reach91.py", "if d != normal)", "if d == normal)", "ArithmeticError: states"),
            ("recon91.py", "for j, weight in enumerate((1, 2, 4, 8)):", "for j, weight in enumerate((8, 8, 8, 8)):", "ArithmeticError: cell 5200"),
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
