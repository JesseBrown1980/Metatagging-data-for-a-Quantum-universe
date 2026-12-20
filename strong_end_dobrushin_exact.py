"""Strong-end Dobrushin certificate for 4D SU(2) Wilson lattice gauge theory.

All arithmetic is integer (float_used=0). Rationals are (numerator, denominator)
pairs reduced by gcd; real enclosures are integer intervals at a fixed decimal
scale, rounded outward.

Statement checked here (MEASURED): for the SU(2) Wilson action
S = beta * sum_P (1 - tr(U_P)/2) on Z^4 with 0 <= beta <= 1/3, the Dobrushin
interdependence coefficient of the single-link conditional laws satisfies
alpha <= 9*beta. So alpha < 1 whenever beta < 1/9.

Proof outline (each numbered step is an integer check below, or elementary):
 1. Geometry: a link lies in 6 plaquettes and shares a plaquette with 18 other
    links, each in exactly one common plaquette (exhaustive enumeration).
 2. The conditional law of one link U, a unit quaternion u on S^3 with Haar
    (uniform) measure, has density exp(beta <u, y>) / Z, where y is the
    (conjugated) sum of its 6 staples, |y| <= 6. Changing one neighbour changes
    one staple s -> s', so y -> y' = y + d with |d| = |s' - s| <= 2.
 3. With y_t = y + t d and p_t the corresponding law,
    TV(p_0, p_1) <= (1/2) int_0^1 E_t |d/dt log p_t| dt
                  = (beta/2) int_0^1 E_t |<u - m_t, d>| dt
                 <= (beta/2) |d| sup_t sqrt(lambda_max(Cov_t)).
 4. Cov_t is diagonal in a frame aligned with y_t: one parallel variance
    Var(t) and three transverse variances (1 - E[t^2]) / 3, where t = <u, y_t/|y_t|>
    has density proportional to sqrt(1 - t^2) exp(x t), x = beta |y_t|, so that
    E[t] = I2/I1 and E[t^2] = (I2/x + I3) / I1 (modified Bessel functions).
 5. Lemma A: E[t^2] >= 1/4 for every x >= 0 (coefficientwise, all orders).
    Lemma B: Var(t) <= 1/4 for 0 <= x <= 2, i.e. D(x) = I1^2/4 - I1 (I2/x + I3) + I2^2 >= 0
    (exact coefficients up to order 122 are nonnegative, plus an explicit tail bound).
    Hence lambda_max(Cov_t) <= 1/4 whenever beta |y_t| <= 2, which holds for beta <= 1/3.
 6. TV <= (beta/2) * 2 * (1/2) = beta/2, and alpha <= 18 * beta/2 = 9 beta.

Consequences that are CLASSICAL and only NAMED here (not re-proved): Dobrushin's
uniqueness theorem (one infinite-volume Gibbs measure) and the Dobrushin-Foellmer
covariance estimate (local covariances decay at least like alpha^r over r lattice
units, uniformly in volume); with reflection positivity this bounds the transfer
gap below by -log(alpha) per lattice unit.
"""
from math import factorial, gcd
from itertools import product

from frame_matrix_exact import need


# ---------------------------------------------------------------- rationals
def rat(n, d=1):
    need(type(n) is int and type(d) is int and d != 0, "bad_rational")
    if d < 0:
        n, d = -n, -d
    g = gcd(n, d) or 1
    return (n // g, d // g)


def radd(a, b):
    return rat(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rmul(a, b):
    return rat(a[0] * b[0], a[1] * b[1])


def rneg(a):
    return (-a[0], a[1])


def rcmp(a, b):
    """-1, 0, 1 as a < b, a == b, a > b."""
    x, y = a[0] * b[1], b[0] * a[1]
    return (x > y) - (x < y)


def rstr(a):
    return str(a[0]) if a[1] == 1 else str(a[0]) + "/" + str(a[1])


# ----------------------------------------------------------------- geometry
def _add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def _unit(mu):
    return tuple(1 if k == mu else 0 for k in range(4))


def plaquette_links(x, mu, nu):
    return ((x, mu), (_add(x, _unit(mu)), nu), (_add(x, _unit(nu)), mu), (x, nu))


def link_neighbourhood():
    """Exhaustive: plaquettes through the link (0, axis 0) and the links sharing one."""
    e = ((0, 0, 0, 0), 0)
    plaqs = []
    for x in product((-1, 0, 1), repeat=4):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                pl = plaquette_links(x, mu, nu)
                if e in pl:
                    plaqs.append(pl)
    shared = {}
    for pl in plaqs:
        for f in pl:
            if f != e:
                shared[f] = shared.get(f, 0) + 1
    return len(plaqs), len(shared), max(shared.values()), min(shared.values())


# ------------------------------------------------- Bessel series coefficients
def bessel_coeff(n, k):
    """Coefficient of (x/2)^(2k+n) in I_n(x)."""
    return rat(1, factorial(k) * factorial(k + n))


def lemma_A(orders=400):
    """E[t^2] - 1/4 = (I2/x + I3 - I1/4) / I1. Coefficient of (x/2)^(2k+1) of the
    numerator: (1/2) c2_k + c3_(k-1) - c1_k / 4, which equals 3k / (4 k! (k+2)!) >= 0."""
    negative = 0
    for k in range(orders):
        c = rmul(rat(1, 2), bessel_coeff(2, k))
        if k >= 1:
            c = radd(c, bessel_coeff(3, k - 1))
        c = radd(c, rneg(rmul(rat(1, 4), bessel_coeff(1, k))))
        need(rcmp(c, rat(3 * k, 4 * factorial(k) * factorial(k + 2))) == 0,
             "lemma_A_closed_form_mismatch")
        negative += rcmp(c, (0, 1)) < 0
    return orders, negative


def _series(n, top):
    return {2 * k + n: bessel_coeff(n, k) for k in range(top // 2 + 2) if 2 * k + n <= top + 2}


def _mul(a, b, top):
    out = {}
    for p, c in a.items():
        for q, d in b.items():
            if p + q <= top:
                out[p + q] = radd(out.get(p + q, (0, 1)), rmul(c, d))
    return out


def lemma_B_series(top=122):
    """Coefficients d_p of (x/2)^p in D(x) = I1^2/4 - (I2/x) I1 - I1 I3 + I2^2, p <= top."""
    i1, i2, i3 = _series(1, top), _series(2, top + 1), _series(3, top)
    i2x = {p - 1: rmul(rat(1, 2), c) for p, c in i2.items()}       # I2/x in powers of x/2
    d = {}
    for s, f in ((_mul(i1, i1, top), rat(1, 4)), (_mul(i2x, i1, top), rat(-1)),
                 (_mul(i1, i3, top), rat(-1)), (_mul(i2, i2, top), rat(1))):
        for p, c in s.items():
            d[p] = radd(d.get(p, (0, 1)), rmul(f, c))
    return {p: c for p, c in d.items() if p <= top}


def lemma_B(top=122):
    """Var(t) <= 1/4 on 0 <= x <= 2.  1/4 - Var = D / I1^2, and for 0 <= x <= 2
    D(x) >= (x/2)^4 (d_4 - sum_{p > top} |d_p|), because every d_p with p <= top is >= 0.
    Tail: |d_p| <= 3 B(p/2 - 2) with B(k) = (2^k / k!)^2, B(k+1) <= B(k)/2 for k >= 2,
    so the tail is at most 6 B(top/2 - 1)."""
    need(type(top) is int and top >= 8 and top % 2 == 0, "bad_order")
    d = lemma_B_series(top)
    odd_nonzero = sum(1 for p, c in d.items() if p % 2 and c[0] != 0)
    negative = sum(1 for p, c in d.items() if rcmp(c, (0, 1)) < 0)
    need(d.get(2, (0, 1)) == (0, 1), "lemma_B_d2_not_zero")
    d4 = d[4]
    k0 = top // 2 - 1
    tail = rat(6 * 4 ** k0, factorial(k0) ** 2)
    tail_ok = rcmp(tail, d4) < 0
    return {"orders": top, "d2": d.get(2, (0, 1)), "d4": d4, "d6": d[6],
            "odd_nonzero": odd_nonzero, "negative": negative, "tail": tail,
            "tail_below_d4": tail_ok}


# ---------------------------------------------------------- Dobrushin bound
NEIGHBOURS = 18
STAPLE_SUM_MAX = 6
STAPLE_CHANGE_MAX = 2
SQRT_LAMBDA_MAX = rat(1, 2)          # from lambda_max(Cov) <= 1/4 (lemmas A and B)
X_DOMAIN_MAX = 2                     # lemma B certified for 0 <= x <= 2


def dobrushin_alpha_bound(beta):
    """Upper bound on alpha for the Wilson action at rational beta, or None when
    beta lies outside the certified domain (beta * STAPLE_SUM_MAX > X_DOMAIN_MAX)."""
    need(type(beta) is tuple and len(beta) == 2 and beta[0] >= 0 and beta[1] > 0, "bad_beta")
    if rcmp(rmul(beta, rat(STAPLE_SUM_MAX)), rat(X_DOMAIN_MAX)) > 0:
        return None
    tv = rmul(rmul(rmul(beta, rat(1, 2)), rat(STAPLE_CHANGE_MAX)), SQRT_LAMBDA_MAX)
    return rmul(rat(NEIGHBOURS), tv)


def dobrushin_verdict(beta):
    """Three-valued: MEASURED_PASS (alpha bound < 1), MEASURED_FAIL (bound >= 1:
    this certificate does not apply; nothing is claimed about mixing),
    NOT_MEASURED|reason=BUDGET (beta outside the certified Lemma B domain)."""
    a = dobrushin_alpha_bound(beta)
    if a is None:
        return "NOT_MEASURED|reason=BUDGET", None
    return ("MEASURED_PASS" if rcmp(a, rat(1)) < 0 else "MEASURED_FAIL"), a


def crude_alpha_bound(beta):
    """Calibration: TV <= tanh(osc/4) with osc = 2 beta |d| <= 4 beta, and tanh(z) <= z,
    give alpha <= 18 beta: the classical threshold beta < 1/18."""
    return rmul(rat(NEIGHBOURS), beta)


# ------------------------------------------- Bessel enclosures (character tails)
SCALE = 10 ** 40


def _floor(a, b):
    return a // b


def _ceil(a, b):
    return -((-a) // b)


def bessel_interval(n, p, r, min_terms=60):
    """Integer interval [lo, hi] * 10^-40 containing I_n(p/r), via the positive series
    with a geometric tail (remaining terms <= 2 x next term once the ratio is <= 1/2)."""
    hx_num, hx_den = p, 2 * r
    tnum, tden = hx_num ** n, hx_den ** n * factorial(n)
    lo, k = 0, 0
    while True:
        lo += _floor(tnum * SCALE, tden)
        rn, rd = hx_num ** 2, hx_den ** 2 * (k + 1) * (k + 1 + n)
        tnum, tden, k = tnum * rn, tden * rd, k + 1
        if 2 * rn <= rd and k > min_terms:
            return (lo, lo + _ceil(2 * tnum * SCALE, tden) + k + 1)


def ratio_interval(a, b):
    """[a_lo/b_hi, a_hi/b_lo] at SCALE."""
    need(b[0] > 0, "nonpositive_denominator")
    return (_floor(a[0] * SCALE, b[1]), _ceil(a[1] * SCALE, b[0]))


def activity(p, r):
    """Fundamental character activity u = I2/I1 of the plaquette weight at beta = p/r."""
    return ratio_interval(bessel_interval(2, p, r), bessel_interval(1, p, r))


def character_cutoff(p, r, tol_exp=20):
    """Smallest n with I_(n+1)/I_1 < 10^-tol_exp: characters up to dimension n carry the rest."""
    i1 = bessel_interval(1, p, r)
    n = 1
    while True:
        n += 1
        hi = ratio_interval(bessel_interval(n, p, r), i1)[1]
        if hi * 10 ** tol_exp < SCALE:
            return n - 1


def show(iv, digits=6):
    sc = 10 ** digits
    lo, hi = _floor(iv[0] * sc, SCALE), _ceil(iv[1] * sc, SCALE)
    return ("[" + str(lo // sc) + "." + str(lo % sc).zfill(digits) + "," +
            str(hi // sc) + "." + str(hi % sc).zfill(digits) + "]")


# ------------------------------------------------------------------ receipt
def exact_receipt():
    geo = link_neighbourhood()
    need(geo == (6, NEIGHBOURS, 1, 1), "geometry_disagrees")
    a_orders, a_neg = lemma_A(400)
    need(a_neg == 0, "lemma_A_failed")
    b = lemma_B(122)
    need(b["negative"] == 0 and b["odd_nonzero"] == 0 and b["tail_below_d4"], "lemma_B_failed")
    need(b["d4"] == (1, 8) and b["d6"] == (7, 96), "lemma_B_frozen_values_disagree")
    rows = [
        "GEOMETRY|plaquettes_per_link=6|neighbour_links=18|common_plaquettes_per_neighbour=1|exhaustive=1|json=0",
        "LEMMA_A|E[t^2]>=1/4|orders_checked=" + str(a_orders) + "|closed_form=3k/(4k!(k+2)!)|negative=0"
        "|all_x>=0|verdict=MEASURED_PASS|json=0",
        "LEMMA_B|Var(t)<=1/4|orders_checked=" + str(b["orders"]) + "|d2=0|d4=" + rstr(b["d4"]) +
        "|d6=" + rstr(b["d6"]) + "|negative=0|odd_nonzero=0|tail<=6B(60)<d4|domain_x=[0,2]"
        "|verdict=MEASURED_PASS|json=0",
        "COVARIANCE|lambda_max<=1/4|domain_x=[0,2]|beta*staple_sum<=2_for_beta<=1/3|json=0",
        "DOBRUSHIN|tv_one_neighbour<=beta/2|alpha<=9*beta|valid_beta=[0,1/3]|strict_alpha<1_for=beta<1/9|json=0",
    ]
    for p, r in ((1, 18), (1, 12), (1, 10), (1, 9), (1, 3), (1, 2)):
        verdict, a = dobrushin_verdict(rat(p, r))
        rows.append("DOBRUSHIN_POINT|beta=" + rstr(rat(p, r)) + "|check=alpha_bound<1|alpha_bound=" +
                    ("none" if a is None else rstr(a)) + "|verdict=" + verdict + "|json=0")
    rows.append("CALIBRATION|oscillation_bound=18*tanh(beta)<=18*beta|classical_threshold=1/18"
                "|this_bound_threshold=1/9|json=0")
    rows.append("ACTIVITY|u(1/18)=" + show(activity(1, 18)) + "|u(1/9)=" + show(activity(1, 9)) + "|json=0")
    rows.append("CHARACTER_CUTOFF|tol=1e-20|beta=1/18:" + str(character_cutoff(1, 18)) +
                "|beta=1/8:" + str(character_cutoff(1, 8)) + "|json=0")
    rows.append("BOUNDARY|Wilson_action_only|effective_blocked_actions=NOT_TESTED"
                "|uniqueness_and_covariance_decay=CLASSICAL_NAMED|transfer_gap_via_reflection_positivity=CLASSICAL_NAMED"
                "|finite_board_ranks_1_to_40=OPEN|Clay_mass_gap=OPEN|float_used=0|json=0")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    print(exact_receipt(), end="")
