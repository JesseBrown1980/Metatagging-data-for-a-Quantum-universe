"""Strong-end Wasserstein R1: Kantorovich-Dobrushin mixing after one exact quarter decimation (4D SU(2) Wilson).

All arithmetic is integer (float_used=0). Rationals are (numerator, denominator) pairs of Python ints.
Predictions frozen at 1c976b1 (docs/STRONG-END-WASSERSTEIN-R1-PREDICTION.hbp) before this file existed.

CLAIM. For S = beta * sum_P (1 - tr(U_P)/2) on Z^4 and 0 <= beta <= 1/3, after integrating out the 2-periodic quarter
cover of STRONG-END-DECIMATION-V1, the sum of geodesic Wasserstein influences on a retained link satisfies
    alpha_R <= sqrt(3) t e^u (25/4 - 373 t/576) <= M(beta) = sqrt(3) t (25/4 - 5t/8) e^u,  t = beta^2, u = 25 t^2/16.
M increases on [0, 1/3]; M(3033/10000) < 1, so alpha_R < 1 for 0 <= beta <= 3033/10000. At 3034/10000 the majorant
exceeds 1 (nothing is claimed about mixing there).

What this file checks exactly (MEASURED), in the order of the argument:
 G. Geometry: perfect cover, 6 distinct removed links per retained link, 2 same-staple and 15 other-staple
    neighbours per factor (imported checks of STRONG-END-DECIMATION-V1).
 P. Polynomial identities behind the Poincare inequality Var_nu f <= (1/3) E_nu |grad f|^2 at every tilt
    (two completed squares, radial and angular reductions), with w = D^{3/2} e^{rz}, rho = D^{1/2} e^{rz}, D = 1 - z^2.
 S. Partition-function series Z_m(s) = sum_k s^k/(4^k k! (m)_k): 4m Z_m' = Z_(m+1), Z_m - Z_(m+1) = s Z_(m+2)/(4m(m+1)),
    Z_2(|h|^2) = E_Haar[e^{h.x}] coefficientwise; hence a_m = 2Z_m'/Z_m = 1/(2m + s a_(m+1)) and the deduced bounds
    a <= 1/4, phi'' in [-1/192, 0], and on 0 <= s <= 4: a >= 3/14, a_3 >= 2/13, -a' in [1/160, 1/96],
    1/4 - a >= s/(96 + 6s) >= (4/5) s/96. Spot checks of a(s) at s = 0..4 from series with rigorous tails.
 C. Constants of the influence bound: |h| <= 15t/2, u = 25t^2/16, L = 13/24, the near cubic (increasing, value
    5/4 - 299t/576 at B = 5), the far quadratic (vertex 3169/1320 < 5/2), PSD margin, row coefficient 373/576.
 V. Verdicts with e^u <= 1/(1-u) (pass) and e^u >= 1 + u (fail control).

WRITTEN PROOF, NOT FORMALIZED HERE (outside review forwarded by the user, read and re-derived by hand):
 the functional-analytic steps of the Poincare inequality (integration by parts, boundary terms, density),
 Var_kappa f <= e^u Var_nu f, the covariance-to-influence step, and the near/far standard-deviation bounds.
CLASSICAL, NAMED: Dobrushin uniqueness in Kantorovich form (Dobrushin 1970; Wu 2006, eq. 2.3 and Lemma 4.1).
"""
from math import comb, factorial

from strong_end_decimation_exact import cover_check, structure_check
from strong_end_dobrushin_exact import need, radd, rat, rcmp, rmul, rneg, rstr

ZERO, ONE = rat(0), rat(1)
SERIES_ORDER = 60


def rsub(a, b):
    return radd(a, rneg(b))


def rinv(a):
    need(a[0] != 0, "division_by_zero")
    return rat(a[1], a[0])


def rpow(a, n):
    out = ONE
    for _ in range(n):
        out = rmul(out, a)
    return out


# --------------------------------------------------------------------- P: polynomial identities in z and r
class P2:
    """Integer polynomial in z and r: {(i, j): c} means c z^i r^j."""

    def __init__(self, terms):
        self.t = {k: v for k, v in terms.items() if v}

    def __add__(self, o):
        out = dict(self.t)
        for k, v in o.t.items():
            out[k] = out.get(k, 0) + v
        return P2(out)

    def __neg__(self):
        return P2({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        out = {}
        for (i, j), v in self.t.items():
            for (k, l), w in o.t.items():
                out[(i + k, j + l)] = out.get((i + k, j + l), 0) + v * w
        return P2(out)

    def __eq__(self, o):
        return self.t == o.t

    def dz(self):
        return P2({(i - 1, j): i * v for (i, j), v in self.t.items() if i})


def c(n):
    return P2({(0, 0): n})


Z, R = P2({(1, 0): 1}), P2({(0, 1): 1})
D = c(1) - Z * Z


def polynomial_identities():
    """Each identity is a step of the Poincare proof; returns the number checked."""
    checks = []
    # (D w)'/w = (5/2) D' + r D = -5z + rD, for w = D^{3/2} e^{rz}  (doubled to stay in integers)
    checks.append(c(5) * D.dz() + c(2) * R * D == c(2) * (c(-5) * Z + R * D))
    # (rho D)'/rho = (3/2) D' + r D = -3z + rD: the z-generator of rho is L3 = D d^2 + (-3z + rD) d
    checks.append(c(3) * D.dz() + c(2) * R * D == c(2) * (c(-3) * Z + R * D))
    # two completed squares, b = 1, 2:  -(b r/5)(-5z + rD) + (b^2 + b(5-b)) r^2 D/25 = b r z   (times 25)
    for b in (1, 2):
        lhs = c(-5 * b) * R * (c(-5) * Z + R * D) + c(b * b + b * (5 - b)) * R * R * D
        checks.append(lhs == c(25 * b) * R * Z and b * (5 - b) > 0)
    # radial: (L3 p)' = L5 p' - (3 + 2rz) p'  ->  coefficient of p'': D' + (-3z + rD) = -5z + rD;
    #                                           coefficient of p' : -3 + r D' = -(3 + 2rz)
    checks.append(D.dz() + (c(-3) * Z + R * D) == c(-5) * Z + R * D)
    checks.append(c(-3) + R * D.dz() == -(c(3) + c(2) * R * Z))
    # angular: H = sqrt(D) v;  (z D rho)'/rho = D + (3/2) z D' + r z D = 1 - 4z^2 + rzD  (times 2)
    checks.append(c(2) * D + c(3) * Z * D.dz() + c(2) * R * Z * D == c(2) * (c(1) - c(4) * Z * Z + R * Z * D))
    #          (z^2 + 2) + (1 - 4z^2 + rzD) = D (3 + rz)
    checks.append(Z * Z + c(2) + (c(1) - c(4) * Z * Z + R * Z * D) == D * (c(3) + R * Z))
    need(all(checks), "polynomial_identity_failed")
    return len(checks)


# --------------------------------------------------------------------- S: series of Z_m and the bounds on a(s)
def zc(m, k):
    """Coefficient of s^k in Z_m: 1/(4^k k! (m)_k)."""
    rising = 1
    for i in range(k):
        rising *= m + i
    return rat(1, 4 ** k * factorial(k) * rising)


def series_identities(order=SERIES_ORDER):
    for m in range(2, 6):
        for k in range(order):
            need(rmul(rat(4 * m * (k + 1)), zc(m, k + 1)) == zc(m + 1, k), "4m Z_m' = Z_(m+1)")
        need(zc(m, 0) == zc(m + 1, 0) == ONE, "Z_m(0) = 1")
        for k in range(1, order):
            need(rsub(zc(m, k), zc(m + 1, k)) == rmul(zc(m + 2, k - 1), rat(1, 4 * m * (m + 1))), "three-term recurrence")
    for k in range(order):            # Z_2(r^2) = E_Haar[e^{r x1}] = sum r^{2k} Cat(k)/(4^k (2k)!)
        need(zc(2, k) == rat(comb(2 * k, k), (k + 1) * 4 ** k * factorial(2 * k)), "Z_2 is the Haar normaliser")
    return order


def deduced_bounds():
    """Exact consequences of a_m = 1/(2m + s a_(m+1)), 0 < a_m <= 1/(2m), -a_m' = a_m^2 (a_(m+1) + s a_(m+1)')."""
    a_max = {m: rat(1, 2 * m) for m in (2, 3, 4)}
    slope_max = {m: rmul(rmul(a_max[m], a_max[m]), a_max[m + 1]) for m in (2, 3)}        # -a_m' <= a_m^2 a_(m+1)
    need(slope_max[2] == rat(1, 96) and slope_max[3] == rat(1, 288), "slope caps")
    phi2 = rmul(slope_max[2], rat(1, 2))                                                  # phi'' = a'/2
    s_top = rat(4)
    a_min = rinv(radd(rat(4), rmul(s_top, a_max[3])))                                     # a >= 1/(4 + 4/6)
    a3_min = rinv(radd(rat(6), rmul(s_top, a_max[4])))                                    # a3 >= 1/(6 + 4/8)
    need(a_min == rat(3, 14) and a3_min == rat(2, 13), "lower bounds on [0, 4]")
    slope_min = rmul(rmul(a_min, a_min), rsub(a3_min, rmul(s_top, slope_max[3])))         # -a' >= a^2 (a3 - 4/288)
    need(rcmp(slope_min, rat(1, 160)) > 0, "-a' > 1/160 on [0, 4]")
    # 1/4 - a >= s/(96 + 6s) (from a3 >= 1/(6 + s/8)), and 96/(96 + 6 s) >= 4/5 for s <= 4
    need(rmul(rat(96), rinv(radd(rat(96), rmul(rat(6), s_top)))) == rat(4, 5), "deficit factor 4/5")
    secant = (rat(1, 160), rat(1, 96))
    need(rsub(rat(1, 120), secant[0]) == rsub(secant[1], rat(1, 120)) == rat(1, 480), "secant midpoint 1/120 +- 1/480")
    return {"phi2_min": rneg(phi2), "a_min": a_min, "a3_min": a3_min, "slope_min": slope_min, "slope_max": slope_max[2]}


def z_enclosure(m, s, order=40):
    """[lo, hi] for Z_m(s), s rational in [0, 4]: partial sum plus a geometric tail (term ratios <= s/(4 (order+1) m))."""
    lo = ZERO
    for k in range(order):
        lo = radd(lo, rmul(zc(m, k), rpow(s, k)))
    last = rmul(zc(m, order), rpow(s, order))
    ratio = rmul(s, rat(1, 4 * (order + 1) * m))
    need(rcmp(ratio, ONE) < 0, "tail ratio")
    return lo, radd(lo, rmul(last, rinv(rsub(ONE, ratio))))


def a_spot_checks():
    """a(s) = Z_3/(4 Z_2) at s = 0..4 lies in [3/14, 1/4] and decreases (rigorous enclosures)."""
    prev_hi = None
    out = []
    for n in range(5):
        s = rat(n)
        z2, z3 = z_enclosure(2, s), z_enclosure(3, s)
        lo, hi = rmul(z3[0], rinv(rmul(rat(4), z2[1]))), rmul(z3[1], rinv(rmul(rat(4), z2[0])))
        need(rcmp(lo, rat(3, 14)) >= 0 and rcmp(hi, rat(1, 4)) <= 0, "a(s) outside [3/14, 1/4]")
        if prev_hi is not None:
            need(rcmp(hi, prev_lo) <= 0 or n == 0, "a(s) not decreasing at sample points")
        prev_lo, prev_hi = lo, hi
        out.append((n, lo, hi))
    return out


# --------------------------------------------------------------------- C: constants of the influence bound
def near_bound(B, t):
    """2 sd <= B/4 + (tB/96)(-(4/5)(1 + B^2) + (13/6) B)."""
    inner = radd(rmul(rat(-4, 5), radd(ONE, rmul(B, B))), rmul(rat(13, 6), B))
    return radd(rmul(B, rat(1, 4)), rmul(rmul(t, B), rmul(inner, rat(1, 96))))


def far_bracket(B):
    """-(4/5) + (13/6) B - (11/30) B^2  (so that 2 sd <= 1/4 + (t/96) * bracket)."""
    return radd(radd(rat(-4, 5), rmul(rat(13, 6), B)), rmul(rat(-11, 30), rmul(B, B)))


def influence_constants():
    t_max = rat(1, 9)
    need(rmul(t_max, rat(36)) == rat(4), "s, s0 <= 4 for beta <= 1/3")
    need(rmul(rat(6 * 5), rat(1, 4)) == rat(15, 2), "|h| <= 6 * 5 * t/4")
    need(rmul(rat(6 * 100), rat(1, 384)) == rat(25, 16), "u = 6 (2t * 5)^2 / 384")
    L2 = radd(rat(1, 4), rmul(rmul(rat(15, 8), t_max), rmul(rat(15, 8), t_max)))
    need(L2 == rmul(rat(13, 24), rat(13, 24)), "L = 13/24")
    # near: derivative in B is >= 1/4 - (t/96)(4/5)(1 + 3 B^2) > 0 on B <= 5, t <= 1/9; value at B = 5
    need(rcmp(rsub(rat(1, 4), rmul(rmul(t_max, rat(1, 96)), rmul(rat(4, 5), rat(76)))), ZERO) > 0, "near cubic increasing")
    # symbolic in t: near_bound(5, t) = 5/4 + t * (5/96)(-(4/5) 26 + 65/6) = 5/4 - 299 t/576
    coeff = rmul(rat(5, 96), radd(rmul(rat(-4, 5), rat(26)), rat(65, 6)))
    need(coeff == rat(-299, 576), "near value at B = 5")
    # far: vertex of the bracket at B* = 65/22, value 3169/1320 < 5/2
    Bstar = rat(65, 22)
    need(far_bracket(Bstar) == rat(3169, 1320) and rcmp(rat(3169, 1320), rat(5, 2)) < 0, "far vertex")
    need(rcmp(rmul(rmul(rat(2), t_max), rat(25, 120)), rat(3, 14)) < 0, "far matrix PSD: 2 t B^2/120 < 3/14")
    far_coeff = rmul(rat(5, 2), rat(1, 96))
    need(far_coeff == rat(5, 192), "far: 2 sd <= 1/4 + 5t/192")
    # row: 6 c [2 (5/4 - 299 t/576) + 15 (1/4 + 5 t/192)], c = t e^u/(2 sqrt 3)  ->  sqrt3 t e^u (25/4 - 373 t/576)
    lead = radd(rmul(rat(2), rat(5, 4)), rmul(rat(15), rat(1, 4)))
    loss = radd(rmul(rat(2), rat(299, 576)), rmul(rat(15), rneg(rat(5, 192))))
    need(lead == rat(25, 4) and loss == rat(373, 576) and rcmp(rat(5, 8), loss) < 0, "row coefficient")
    return {"near_t": coeff, "far_vertex": rat(3169, 1320), "loss": loss, "L": rat(13, 24)}


# --------------------------------------------------------------------- V: verdicts
def m_squared(beta, loss=rat(5, 8), upper=True):
    """M^2 = 3 t^2 (25/4 - loss t)^2 e^{2u}, with e^u <= 1/(1-u) (upper) or >= 1 + u (lower)."""
    t = rmul(beta, beta)
    need(rcmp(beta, ZERO) >= 0 and rcmp(t, rat(1, 9)) <= 0, "beta outside [0, 1/3]")
    u = rmul(rat(25, 16), rmul(t, t))
    need(rcmp(u, ONE) < 0 and rcmp(rsub(rat(25, 4), rmul(loss, rat(1, 9))), ZERO) > 0, "majorant domain")
    eu = rinv(rsub(ONE, u)) if upper else radd(ONE, u)
    core = rmul(t, rsub(rat(25, 4), rmul(loss, t)))
    return rmul(rat(3), rmul(rmul(core, core), rmul(eu, eu)))


def verdict(beta):
    up = m_squared(beta, upper=True)
    if rcmp(up, ONE) < 0:
        return "MEASURED_PASS", up
    low = m_squared(beta, upper=False)
    return ("MEASURED_FAIL" if rcmp(low, ONE) > 0 else "UNDECIDED"), low


def decimal(a, digits=6, up=False):
    """a to `digits` places, rounded down (default, for lower bounds) or up (up=True, for upper bounds)."""
    sc = 10 ** digits
    n = -((-a[0] * sc) // a[1]) if up else a[0] * sc // a[1]
    return str(n // sc) + "." + str(n % sc).zfill(digits)


def exact_receipt():
    n_r, n_s, n_same, n_other, max_d2 = structure_check()
    cov = cover_check(4)
    npoly = polynomial_identities()
    order = series_identities()
    b = deduced_bounds()
    spots = a_spot_checks()
    k = influence_constants()
    rows = [
        "STRONG_END_WASSERSTEIN_R1|construction=exact_quarter_decimation_then_Kantorovich_Dobrushin|float_used=0|json=0",
        "GEOMETRY|torus_4^4_plaquettes=%d|exactly_one_removed=%d|retained_per_cell=%d|removed_per_retained=%d|same_staple=%d|other_staples=%d|json=0"
        % (cov[0], cov[1], n_r, n_s, n_same, n_other),
        "POINCARE|Var_nu<=(1/3)E|grad|^2_every_tilt|polynomial_identities=%d_EXACT|squares_b=1,2|functional_analysis=WRITTEN_PROOF_NOT_FORMALIZED|json=0" % npoly,
        "SERIES|4m*Z_m'=Z_(m+1)|three_term_recurrence|Z2=Haar_normaliser|orders=%d|m=2..5|json=0" % order,
        "BOUNDS|phi''>=%s|a>=%s|a3>=%s|-a'>=%s>1/160|-a'<=%s|deficit=(4/5)s/96|secant=1/120+-1/480|json=0"
        % (rstr(b["phi2_min"]), rstr(b["a_min"]), rstr(b["a3_min"]), rstr(b["slope_min"]), rstr(b["slope_max"])),
        "SPOT|" + "|".join("a(%d)_in=[%s,%s]" % (n, decimal(lo), decimal(hi, up=True)) for n, lo, hi in spots) + "|json=0",
        "CONSTANTS|h<=15t/2|u=25t^2/16|L=13/24|near_2sd<=5/4%s*t|far_vertex=%s<5/2|far_2sd<=1/4+5t/192|row_loss=%s|json=0"
        % (rstr(k["near_t"]), rstr(k["far_vertex"]), rstr(k["loss"])),
        "ROW|alpha_R<=sqrt3*t*e^u*(25/4-373t/576)<=M(beta)=sqrt3*t*(25/4-5t/8)*e^u|M_increasing_on_[0,1/3]|json=0",
    ]
    for p, r in ((23, 125), (3, 10), (3033, 10000), (3034, 10000)):
        v, m2 = verdict(rat(p, r))
        passed = v == "MEASURED_PASS"
        rows.append("BETA|beta=%d/%d|M^2_%s%s|verdict=%s|json=0" % (p, r, "<=" if passed else ">=", decimal(m2, up=passed), v))
    rows.append("COMPARE|rank1_TV=23/125|rank0_Wasserstein=1/(3sqrt3)|rank1_Wasserstein=3033/10000|json=0")
    rows.append("SCOPE|Wilson_action|one_exact_decimation|consequences=NAMED_Dobrushin_1970_Wu_2006|heat_bath_extension_beta_31/100=NOT_IN_THIS_CERTIFICATE"
                "|finite_board_ranks_2_to_40=OPEN|Clay_mass_gap=OPEN|json=0")
    return rows


if __name__ == "__main__":
    print("\n".join(exact_receipt()))
