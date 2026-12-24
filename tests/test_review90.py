"""Reviews 89 and 90: replay, frozen targets, exact models and controls.

Review 90: HOMOGENEOUS SU(2) Wilson action in four dimensions, 16/25 <= beta <= 33/50, periodic cubic slices of even side >= 4: PROOF CANDIDATE.
Review 89: CONDITIONAL theorem; its hypothesis for small lattice spacing is OPEN.
Targets were frozen in docs/REVIEW90-REPLAY-TARGETS.md before any program was imported. The Z2 model and the trace examples are independent of the
imported programs. The checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import itertools
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review90"
BRIDGE = ROOT / "review89"
BASE = (ROOT / "review82", ROOT / "review85", ROOT / "review88")
TARGETS = ROOT / "docs" / "REVIEW90-REPLAY-TARGETS.md"
PINS = {
    BRIDGE / "bridge89.py": "468842f7301f33f2b931fda90d8bcf673ae4d4d39339fcb8c5a293598d888b5a",
    BRIDGE / "bridge89.hbp": "451f2d82562026e8549d03c04d59f6050d7c821a01ed05431db171b39644ebcd",
    BOX / "reach90.py": "57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0",
    BOX / "reach90.hbp": "4ed1a9dd496332025e3cc7cb936559a3f5e80f329601d4213326b3fd33e044d0",
    BOX / "recon90.py": "9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90",
    BOX / "recon90.hbp": "869e4440523bb253e5b139c909cc563773442ec5b8911004dc78ffe429cce935",
    BOX / "surfaces90.py": "55409c25a31e8bfb79f50fb0d6e1ff42a8eb5ccb08fefe6a400d6aad8c9e2a1c",
    BOX / "surfaces90.hbp": "4ef6cbfad6d4322e1d5b58950365ec910624927fb084008eca0640839e9f6e5d",
    BASE[0] / "half82.py": "7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b",
    BASE[0] / "recon82.py": "5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6",
    BASE[1] / "reach85.py": "1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d",
    BASE[1] / "recon85.py": "9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01",
    BASE[2] / "reach88.py": "7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b",
    BASE[2] / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"
PROGRAMS = (BRIDGE / "bridge89.py", BOX / "reach90.py", BOX / "recon90.py", BOX / "surfaces90.py")


def run(script, optimize=False):
    """the box programs import those of Reviews 82, 85 and 88"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    return subprocess.run(cmd, capture_output=True, timeout=900)


# ---- Z2 gauge theory on the periodic 4x2x2 lattice, plaquette weight q + p*sigma. States of the 2x2 slice are its closed chains (32); a matrix
# element <s|F2|t> depends on s xor t, a link carries p or q. Traces of four steps are exact integers over q^48. ----
D = pow(10, 40)
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=2))
LINKS = tuple((x, k) for x in SITES for k in range(2))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def up(a, b):
    return -(-a // b)


def times(*v):
    out = D
    for x in v:
        out = up(out * x, D)
    return out


def root(x):
    lo, hi = 0, 1 << (x.bit_length() // 2 + 70)
    while hi - lo > 1:
        c = (lo + hi) // 2
        lo, hi = (lo, c) if c * c >= x * D else (c, hi)
    return hi


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


FACES = [BIT[x, 0] | BIT[step(x, 0), 1] | BIT[step(x, 1), 0] | BIT[x, 1] for x in SITES]
WINDING = [BIT[x, k] | BIT[step(x, k), k] for k in range(2) for x in SITES if x[k] == 0]


def closed(masks):
    out = {0}
    for m in masks:
        if m not in out:
            out |= {c ^ m for c in out}
    return sorted(out)


CHAINS = closed(FACES + WINDING)
CHARGE = {c: tuple(sum(1 for x in SITES if x[k] == 0 and c & BIT[x, k]) % 2 for k in range(2)) for c in CHAINS}
SIZE = {c: bin(c).count("1") for c in CHAINS}


def product(a, b):
    return {(i, j): sum(a[i, k] * b[k, j] for k in CHAINS) for i in CHAINS for j in CHAINS}


def slice_weight(p, q, sign):
    """chain -> coefficient of the slice weight over q^4; `sign` is the centre twist of the slice plane, carried by the first plaquette"""
    out = {0: 1}
    for i, m in enumerate(FACES):
        new = {}
        for c, v in out.items():
            new[c] = new.get(c, 0) + q * v
            new[c ^ m] = new.get(c ^ m, 0) + (sign if i == 0 else 1) * p * v
        out = new
    return {c: out.get(c, 0) for c in CHAINS}


def insertions(p, q):
    """exact |E F chi(p)| for all eight twists, every short plaquette of one layer and every plaquette over one time step, against the bounds"""
    t = up(p * D, q)
    low = p * D // q
    e1 = times(t, t, t, t)
    square = up((pow(q * q + p * p, 4) + pow(2 * p * q, 4)) * D, pow(q, 8))
    k = sum(up(pow(p, SIZE[c]) * D, pow(q, SIZE[c])) for c in CHAINS if c)
    t2 = times(t, t)
    mu, mu_low, nu = D + e1, D - e1, t + times(t, t2)
    c = root(times(t2, t2, square - mu_low * mu_low // D))
    d = root(times(t2, t2, square))
    e = root(times(t2, k, square))
    f = ((mu, c), (c, e))
    g = ((nu, d), (d, e))
    other = sum(times(g[w][x], f[x][y], f[y][z], f[z][w]) for w, x, y, z in itertools.product((0, 1), repeat=4) if w or x or y or z)
    main = low - times(t, t2)
    for _ in range(3):
        main = main * mu_low // D
    long = low
    for _ in range(4):
        long = long * mu_low // D
    bounds = {"short": main - other, "long": long - times(t, k, square, e, e)}
    count = below = untwisted = 0
    total = {}
    for sign in (1, -1):
        w = slice_weight(p, q, sign)
        cost = {c: pow(p, SIZE[c]) * pow(q, 8 - SIZE[c]) for c in CHAINS}
        one = {(i, j): w[i ^ j] * cost[j] for i in CHAINS for j in CHAINS}
        two = product(one, one)
        three = product(two, one)
        for a, b in itertools.product((1, -1), repeat=2):
            turn = {c: (a if CHARGE[c][0] else 1) * (b if CHARGE[c][1] else 1) for c in CHAINS}
            total[sign, a, b] = sum(turn[i] * two[i, j] * two[j, i] for i in CHAINS for j in CHAINS)
            values = [("short", sum(w[i ^ j ^ m] * cost[j] * turn[j] * three[j, i] for i in CHAINS for j in CHAINS)) for m in FACES]
            # F K F K F K F without the last kernel, then the kernel with one more character on one link
            inner = {c: sum(three[c, j] * w[j ^ c] for j in CHAINS) for c in CHAINS}
            for l in BIT.values():
                values.append(("long", sum(turn[c] * inner[c] * pow(p, bin(c ^ l).count("1")) * pow(q, 8 - bin(c ^ l).count("1")) for c in CHAINS)))
            for kind, v in values:
                count += 1
                below += abs(v) * D < bounds[kind] * pow(q, 48)
                untwisted += abs(v) * D < low * pow(q, 48)
    # partition functions: the mean over the twists is the flux-free weight, the largest is the one without twist
    whole = pow(q, 48)
    per = D + 4 * (low * low // D) * (low * low // D) // D * (low * low // D) // (D + e1)
    start = D
    for _ in range(4):
        start = start * per // D
    half = {}
    w = slice_weight(p, q, 1)
    for i in CHAINS:
        for j in CHAINS:
            half[CHARGE[i]] = half.get(CHARGE[i], 0) + w[i ^ j] * w[i ^ j] * pow(p, SIZE[i] + SIZE[j]) * pow(q, 16 - SIZE[i] - SIZE[j])
    cap = sum(v * v for v in half.values())
    return dict(count=count, below=below, untwisted=untwisted, mean=sum(total.values()) * D >= 8 * start * whole, largest=max(total.values()) <= cap)


# ---- trace estimates of the bridge theorem, on small integer examples ----

def trace_examples(cases):
    """T = diag(1, x_1/8, ...), A an integer matrix, torus of N steps. The three estimates of the proof as exact integer inequalities; returns the failures.
    Powers of T are kept as integers over 8^N."""
    state = 89
    bad = tested = 0

    def draw(n):
        nonlocal state
        state = (state * 1103515245 + 12345) % 2147483648
        return state // 65536 % n
    for _ in range(cases):
        dim = 3 + draw(3)
        mu = [8] + [1 + draw(7) for _ in range(dim - 1)]
        A = [[draw(19) - 9 for _ in range(dim)] for _ in range(dim)]
        n = 5 + draw(3)
        N, w, g = 2 * n, 1, 1
        j = 1 + draw(n - 2 * w - g - 1)
        M, p = N - 2 * w, n - 2 * w - j
        one = pow(8, N)
        at = lambda i, k: pow(mu[i], k)
        R = sum(at(i, N) for i in range(1, dim))                                               # over 8^N
        zero = sum(A[a][b] * A[a][b] * at(b, M) * 64 for a in range(dim) for b in range(dim))    # Z <theta A A>, over 8^N
        mean = sum(A[b][b] * at(b, N - w) * 8 for b in range(dim))
        C = [[sum(A[c][a] * at(c, j) * A[c][b] for c in range(dim)) for b in range(dim)] for a in range(dim)]                     # over 8^j
        four = sum(C[a][b] * C[a][b] * at(a, g) * at(b, 2 * p - g) for a in range(dim) for b in range(dim))                    # over 8^(2j+2p)
        last = sum(at(a, j) * at(b, M - j) * A[a][b] * A[a][b] for a in range(1, dim) for b in range(1, dim))                    # over 8^M
        top = max(mu[1:])
        first = sum(at(a, j) * A[a][0] * A[a][0] for a in range(1, dim))                                                         # over 8^j
        tests = ((A[0][0] * one - mean) * (A[0][0] * one - mean) <= R * zero,
                 last * last * pow(8, 2 * N + 2 * j + 2 * p) <= R * four * pow(8, N + 2 * M),
                 first * one <= pow(top, j) * (zero - A[0][0] * A[0][0] * one))
        tested += 3
        bad += tests.count(False)
    return tested, bad


class Review90Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ("Post-exploration replication, not a prospective prediction", "Class of Review 90: **PROOF CANDIDATE**",
                      "Class of Review 89: **CONDITIONAL**", "stays at **β ≤ 17/50**"):
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for path in PROGRAMS:
            for optimize in (False, True):
                with self.subTest(program=path.name, optimize=optimize):
                    out = run(path, optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, path.with_suffix(".hbp").read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "reach90.hbp").read_text().splitlines()
        cells = [x.split("|") for x in lines if x.startswith("CELL|")]
        ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
        values = [int(c[7].split("<=")[1]) for c in cells]
        self.assertEqual(len(cells), 8)
        self.assertEqual((ends[0][0] * 25, ends[-1][1] * 50), (16 * 3200, 33 * 3200))
        self.assertEqual(2080 * 20, 13 * 3200)
        self.assertTrue(all(a[1] == b[0] for a, b in zip(ends, ends[1:])))
        for number, low, high, largest in ((359, 2048, 2080, 33921), (408, 2080, 2112, 41522)):
            self.assertEqual(max(v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high), largest)
            # 1 + x + x^2/2 at x = number/10000 is a lower bound of exp(x)
            self.assertLessEqual(largest * 200000000, 1000000 * (2 * number * 10000 + number * number))
        gaps = [x for x in lines if x.startswith("GAP|")]
        self.assertEqual(len(gaps), 2)
        self.assertIn("e(2)<=359/10000|lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63", gaps[0])
        self.assertIn("e(2)<=408/10000|lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124", gaps[1])
        other = (BOX / "recon90.hbp").read_text()
        for piece in ("plaquettes=48|with_long_side=32|cubes=16|(4,4,2,2)|cubes=256|found_by=ENUMERATION",
                      "cover=[2560/4000,2600/4000]|largest_exp(e2)-1_1e9<=32989967|", "rate=835/1000,n=63|PASS",
                      "cover=[2600/4000,2640/4000]|largest_exp(e2)-1_1e9<=40769554|", "rate=91/100,n=124|PASS"):
            self.assertIn(piece, other)

    def test_P4_exact_model_for_lemma_C(self):
        for p, q in WEIGHTS:
            with self.subTest(p=p, q=q):
                r = insertions(p, q)
                self.assertEqual((r["count"], r["below"]), (96, 0))
                self.assertGreater(r["untwisted"], 0)  # control: without the twist factors the bound fails
                self.assertTrue(r["mean"] and r["largest"])

    def test_P5_trace_estimates_of_the_bridge(self):
        self.assertEqual(trace_examples(2000), (6000, 0))

    def test_P6_constants_of_the_bridge(self):
        # exp(1/25) from above by its series, against G(r) = (1+r)^2/(1+r^2) at r = 2042/100000
        num, den = 0, 1
        for k in range(12, 0, -1):
            num, den = den + num, 25 * k * den  # Horner: x/k (1 + ...)
        top, bottom = den + num, den
        r, s = 2042, 100000
        self.assertGreater((s + r) * (s + r) * bottom * pow(10, 12), (s * s + r * r) * (top * pow(10, 12) + bottom))
        self.assertLess((s + r - 1) * (s + r - 1) * bottom, (s * s + (r - 1) * (r - 1)) * top)
        lines = (BRIDGE / "bridge89.hbp").read_text().splitlines()
        self.assertIn("HYPOTHESIS_AT_SMALL_SPACING=OPEN", lines[-1])

    def test_N1_negative_controls(self):
        cases = (
            (BOX / "reach90.py", "two = lo_free4(c1, lo, t.Flat(p, q, n), d1)", "two = old", "ArithmeticError: cell"),
            (BOX / "reach90.py", "(408, 91, 100,", "(400, 91, 100,", "ArithmeticError: cell"),
            (BOX / "reach90.py", "[2048, 2060,", "[2050, 2060,", "ArithmeticError: cover"),
            (BOX / "reach90.py", "(408, 91, 100,", "(408, 87, 100,", "ArithmeticError: rate at n = 99"),
            (BOX / "recon90.py", "(16, 32, 48, 16, 256)", "(32, 32, 64, 16, 256)", "ArithmeticError: counts"),
            (BOX / "surfaces90.py", "haar = {2: 1, 4: 2}", "haar = {2: 1, 4: 1}", "ArithmeticError: Haar integral"),
            (BRIDGE / "bridge89.py", "TAU, SEED = (29, 25), 2042", "TAU, SEED = (23, 20), 2042", "ArithmeticError: tau"),
            (BRIDGE / "bridge89.py", "TAU, SEED = (29, 25), 2042", "TAU, SEED = (29, 25), 2041", "ArithmeticError: seed"),
        )
        for source_path, old, new, reason in cases:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as tmp:
                source = source_path.read_text()
                self.assertEqual(source.count(old), 1, old)
                path = pathlib.Path(tmp) / source_path.name
                path.write_text(source.replace(old, new))
                out = run(path, True)
                self.assertNotEqual(out.returncode, 0)
                self.assertTrue(out.stderr.decode().strip().splitlines()[-1].endswith(reason), out.stderr.decode()[-300:])


if __name__ == "__main__":
    unittest.main()
