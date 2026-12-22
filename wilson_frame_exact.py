"""Wilson frame V1: the frame operator derived from the SU(2) Wilson action, in integers.

The V1/V2 frame engine steps frames by a permutation (every eigenvalue on the unit
circle, so nothing decays) and illustrates gauge transfer with a chosen 2x2 kernel.
This module replaces the chosen kernel by the transfer that the Wilson action itself
defines, and checks it against the proved strong-end bounds.

1. One-link frame (a spatial circle of one link, normalized temporal Wilson weight
   exp(beta Tr(U V^-1)/2)): on class functions the frame operator is diagonal in
   characters with eigenvalues kappa_r = I_(r+1)(beta)/I_1(beta), r = 0, 1, 2, ...
   Every kappa_r is positive, so this frame step is a positive operator.
2. The 3+1-dimensional frame on the periodic spatial 2^3 torus (24 links), with all
   24 spatial plaquettes and the full Gauss projection:
       T = B^(1/2) P K P B^(1/2),   exp(-48 beta) <= B <= 1   (4D repo, WG03).
   K is diagonal on spin networks with eigenvalue prod_l kappa_(2 j_l). Every link has
   two distinct endpoints, so a gauge-invariant nonvacuum network uses at least two
   links of spin >= 1/2; the twelve two-link winding loops achieve kappa_1^2. Hence
       exp(-48 beta) kappa_1^2 <= lambda_1 / lambda_0 <= exp(24 beta) kappa_1^2,
   using min-max for both K^(1/2) B K^(1/2) bounds, lambda_0 <= 1, and the vacuum
   floor lambda_0 >= <1, T 1> >= (E_Haar B^(1/2))^2 >= exp(-24 beta) (Jensen).
3. Consistency with the proved strong end: rank 0 gives lambda_1/lambda_0 <= 9 beta for
   beta < 1/9 (VOL06: 18 beta for beta < 1/18) on every spatial torus whose links have
   distinct endpoints. The test fails if the exact lower edge ever exceeds the proved bound.
4. No preferred frame direction: the 384 signed axis permutations map the plaquette
   set of the 2^4 and 4^4 tori onto itself, so the Wilson action, and with it every
   bound proved with one axis called time, holds with any axis called time.

Integers only: rationals are (numerator, denominator) pairs; Bessel and exponential
series carry explicit tail bounds; every displayed bound is rounded outward.
"""
import sys
from itertools import permutations, product

SCALE = 1000000000000000   # 10^15, displayed decimals only; every comparison is exact
GRID = ((1, 1000), (1, 100), (1, 18), (1, 10), (11, 100), (1, 5), (13, 40), (1, 3), (17, 50))


def need(ok, label):
    if not ok:
        raise ValueError(label)


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def q(n, d=1):
    need(d != 0, "zero denominator")
    if d < 0:
        n, d = -n, -d
    g = gcd(n, d) or 1
    return (n // g, d // g)


def add(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def sub(a, b):
    return add(a, (-b[0], b[1]))


def mul(a, b):
    return q(a[0] * b[0], a[1] * b[1])


def div(a, b):
    need(b[0] != 0, "division by zero")
    return q(a[0] * b[1], a[1] * b[0])


def lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def floor_at(a, scale=SCALE):
    return (a[0] * scale) // a[1]


def ceil_at(a, scale=SCALE):
    return -((-a[0] * scale) // a[1])


def coarsen(lo, hi, scale=int("1" + "0" * 60)):
    """Round an interval outward to a fixed denominator to keep sizes small."""
    return q(floor_at(lo, scale), scale), q(ceil_at(hi, scale), scale)


def factorial(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def bessel_j(beta, m, terms=60):
    """Interval for J_m(beta) = sum_k (beta^2/4)^k / (k! (k+m)!), so I_m = (beta/2)^m J_m."""
    x = q(beta[0] * beta[0], 4 * beta[1] * beta[1])
    term = q(1, factorial(m))
    total = (0, 1)
    for k in range(terms):
        total = add(total, term)
        term = mul(term, q(x[0], x[1] * (k + 1) * (k + 1 + m)))
    # term is now a_terms; later ratios are at most rho
    rho = q(x[0], x[1] * (terms + 1) * (terms + 1 + m))
    need(lt(rho, (1, 1)), "bessel tail ratio")
    tail = div(term, sub((1, 1), rho))
    return coarsen(total, add(total, tail))


def kappa(beta, r):
    """Interval for kappa_r = I_(r+1)(beta)/I_1(beta) = (beta/2)^r J_(r+1)/J_1."""
    j1 = bessel_j(beta, 1)
    jr = bessel_j(beta, r + 1)
    half = (1, 1)
    for _ in range(r):
        half = mul(half, q(beta[0], 2 * beta[1]))
    return coarsen(mul(half, div(jr[0], j1[1])), mul(half, div(jr[1], j1[0])))


def exp_interval(x, terms=120):
    """Interval for exp(x), x >= 0 rational."""
    need(x[0] >= 0, "exp argument sign")
    term = (1, 1)
    total = (0, 1)
    for k in range(terms):
        total = add(total, term)
        term = mul(term, q(x[0], x[1] * (k + 1)))
    rho = q(x[0], x[1] * (terms + 1))
    need(lt(rho, (1, 1)), "exp tail ratio")
    return coarsen(total, add(total, div(term, sub((1, 1), rho))))


def torus_links(L, D):
    return [(x, mu) for x in product(range(L), repeat=D) for mu in range(D)]


def shift(x, mu, s, L):
    y = list(x)
    y[mu] = (y[mu] + s) % L
    return tuple(y)


def plaquettes(L, D):
    out = set()
    for x in product(range(L), repeat=D):
        for mu in range(D):
            for nu in range(mu + 1, D):
                out.add(frozenset(((x, mu), (shift(x, mu, 1, L), nu), (shift(x, nu, 1, L), mu), (x, nu))))
    return out


def image_link(link, perm, signs, L):
    x, mu = link
    y = [0] * len(x)
    for a in range(len(x)):
        y[perm[a]] = (signs[a] * x[a]) % L
    y = tuple(y)
    nu = perm[mu]
    if signs[mu] < 0:          # a reflected link runs backwards: relabel by its other end
        y = shift(y, nu, -1, L)
    return (y, nu)


def axis_symmetry(L, D=4):
    plaq = plaquettes(L, D)
    count = 0
    for perm in permutations(range(D)):
        for signs in product((1, -1), repeat=D):
            image = {frozenset(image_link(l, perm, signs, L) for l in p) for p in plaq}
            need(image == plaq, "plaquette set not invariant")
            count += 1
    return count, len(plaq)


def spatial_torus_geometry():
    """The spatial 2^3 torus: endpoints distinct on every link; two-link winding loops."""
    L, D = 2, 3
    links = torus_links(L, D)
    distinct = sum(1 for x, mu in links if shift(x, mu, 1, L) != x)
    loops = set()
    for x, mu in links:
        y = shift(x, mu, 1, L)
        need(shift(y, mu, 1, L) == x, "winding closes after two steps")
        loops.add(frozenset(((x, mu), (y, mu))))
    plaq = plaquettes(L, D)
    return len(links), distinct, len(loops), len(plaq)


def permutation_frame_witness():
    """The reversible frame step contains 3-cycles; v = (1,-1,0) has <v, P v> = -1."""
    perm = (1, 2, 0)                       # e_i -> e_perm(i)
    v = (1, -1, 0)
    pv = [0, 0, 0]
    for i in range(3):
        pv[perm[i]] += v[i]
    return sum(v[i] * pv[i] for i in range(3))


def main():
    need(sys.argv[1:] == [], "no arguments")
    print("WILSON_FRAME|version=1|kernel=derived_from_SU2_Wilson_action|arithmetic=integer|json=0")
    links, distinct, loops, plaq = spatial_torus_geometry()
    need((links, distinct, loops, plaq) == (24, 24, 12, 24), "spatial 2^3 geometry")
    print("TORUS2_GEOMETRY|spatial_links=%d|distinct_endpoints=%d|winding_loops=%d|spatial_plaquettes=%d"
          "|second_K_eigenvalue=kappa1^2|json=0" % (links, distinct, loops, plaq))
    upper_below_one = []
    for p, d in GRID:
        beta = q(p, d)
        ks = [kappa(beta, r) for r in range(1, 5)]
        order = lt(ks[0][1], (1, 1)) and all(lt(ks[i + 1][1], ks[i][0]) for i in range(3)) and ks[3][0][0] > 0
        need(order, "kappa order %d/%d" % (p, d))
        need(lt(ks[0][1], mul(beta, (1, 4))), "kappa1 < beta/4 at %d/%d" % (p, d))
        k1lo, k1hi = ks[0]
        e48 = exp_interval(mul(beta, (48, 1)))
        e24 = exp_interval(mul(beta, (24, 1)))
        ratio_lo = div(mul(k1lo, k1lo), e48[1])
        ratio_hi = mul(e24[1], mul(k1hi, k1hi))
        below = lt(ratio_hi, (1, 1))
        upper_below_one.append(below)
        print("FRAME|beta=%d/%d|kappa1_floor_1e15=%d|kappa1_ceil_1e15=%d|kappa2_ceil_1e15=%d|order=1>k1>k2>k3>k4>0"
              "|kappa1_lt_beta_over_4=YES|positive=YES|json=0" % (p, d, floor_at(k1lo), ceil_at(k1hi), ceil_at(ks[1][1])))
        line = ("TORUS2|beta=%d/%d|ratio_floor_1e15=%d|ratio_ceil_1e15=%d|upper_below_1=%s"
                % (p, d, floor_at(ratio_lo), ceil_at(ratio_hi), "YES" if below else "NO"))
        if lt(beta, (1, 9)):
            need(lt(ratio_lo, mul(beta, (9, 1))), "rank 0 contradicted at %d/%d" % (p, d))
            line += "|rank0_9beta=CONSISTENT"
        if lt(beta, (1, 18)):
            need(lt(ratio_lo, mul(beta, (18, 1))), "VOL06 contradicted at %d/%d" % (p, d))
            line += "|vol06_18beta=CONSISTENT"
        if beta == (1, 10):
            need(lt(ratio_hi, mul(beta, (9, 100))), "looseness at 1/10")
            line += "|exact_upper_lt_9beta/100=YES"
        print(line + "|json=0")
    need(upper_below_one == [True] * 6 + [False] * 3, "window informative pattern")
    witness = permutation_frame_witness()
    need(witness == -1, "permutation witness")
    print("CONTRAST|wilson_frame_eigenvalues=positive|permutation_frame_quadratic_witness=%d"
          "|permutation_frame_positive=REJECT|json=0" % witness)
    for L in (2, 4):
        count, n = axis_symmetry(L)
        need(count == 384, "group order")
        print("AXIS_SYMMETRY|torus=%d^4|signed_permutations=%d|plaquettes=%d|invariant=YES|preferred_frame_axis=NONE|json=0"
              % (L, count, n))
    print("SCOPE|one_link_frame=EXACT|torus2_window=WG03_sandwich_and_Jensen|rank0_and_VOL06=CONSISTENT"
          "|R72_on_2^3=NOT_CLAIMED|window_uninformative_from=13/40|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
