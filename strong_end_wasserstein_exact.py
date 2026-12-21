"""Strong-end Wasserstein V1 (rank 0): Dobrushin's criterion in Kantorovich form for 4D SU(2) Wilson theory.

All arithmetic is integer (float_used=0). Rationals are (numerator, denominator) pairs of Python ints.

CLAIM (MEASURED by this file). For S = beta * sum_P (1 - tr(U_P)/2) on Z^4 and the geodesic metric on each link,
the Kantorovich-Dobrushin coefficient satisfies alpha_W <= 3*sqrt(3)*beta whenever 0 <= beta <= 29/150.
So alpha_W < 1 iff 27*beta^2 < 1, i.e. for beta < 1/(3*sqrt(3)) = 0.19245..., above the rank-1 TV threshold 23/125.

Argument.
 1. Geometry (as in strong_end_dobrushin_exact): 18 plaquette neighbours per link; changing a neighbour V -> V'
    moves one staple of the link's staple sum y by |V - V'| <= d_geo(V, V'), since quaternion products are isometries.
 2. The single-link law is p(u) ∝ exp(beta <u, y>) on S^3; write z = beta |y| in [0, 6 beta] and y along e1.
    For a geodesic-1-Lipschitz f and a unit direction e, d/dt E_{y + t d}[f] = beta |d| Cov(f, <u, e>), d = |d| e.
 3. Flow bound: if a vector field V on S^3 solves -div_p V = g - E_p g, then Cov_p(f, g) = E_p <grad f, V> <= E_p |V|.
    Parallel direction e1, g = u1: V1 = C(u1) grad u1 with the exact zonal solution of
        (1 - s^2) C' - 3 s C + z (1 - s^2) C = m(z) - s,   m(z) = E_z[u1].
    Transverse direction e2, g = u2: V2 = A(u1) grad u2 with A(s) = int_0^1 r^2 exp(-z s (1 - r)) dr, which solves
        s A' + (3 + z s) A = 1 exactly, hence -div_p V2 = u2.
    For e = cos(phi) e1 + sin(phi) e2 use V = cos(phi) V1 + sin(phi) V2; the cross term E<V1, V2> = -E[C A u1 u2]
    vanishes by u2 -> -u2, so K := sup Cov <= sqrt(max(P, T)) with P = E|V1|^2 = E[C^2 (1 - u1^2)] and
    T = E|V2|^2 = E[A^2 (2 + u1^2)/3].
 4. Lemma T: T(z) <= 1/12 for 0 <= z <= 29/25. With D(z) = E_0[e^{z u1}] (Haar moments E_0[u1^(2i)] = Cat(i)/4^i),
    T = N_T / D and D/12 - N_T = sum_p q_p z^p with q_0 = 0, q_odd = 0, q_p >= 0 checked exactly to order 40, and the
    tail bounded by |q_p| <= 3^p/(5 p!).
 5. Lemma P: P(z) <= 1/12 for 0 <= z <= 29/25. With Ct = D * C (entire in z), Ct = sum_k Ct_k(s) z^k where the
    polynomials Ct_k solve T[Ct_k] = R_k - (1 - s^2) Ct_(k-1), T[c] = (1 - s^2) c' - 3 s c, R_k = coefficient of z^k in
    D_1 - s D, D_1 = E_0[u1 e^{z u1}] (solvability checked exactly at every order). P = N_P / D^3 with
    N_P = E_0[Ct^2 (1 - u1^2) e^{z u1}]; D^3/12 - N_P = sum_p q_p z^p, q_0 = 0, q_p >= 0 checked exactly to order 40,
    tail by Cauchy's estimate on |z| = 12: |Ct| <= kappa e^{2R} (|D| + |D_1|) <= 2 e^{3R} with
    kappa = sup_s (1 - s^2)^{-3/2} min(int_{-1}^s, int_s^1) (1 - t^2)^{1/2} dt <= 1 (proved below), so
    |D^3/12 - N_P| <= e^{3R}/12 + 4 e^{7R} <= 5 e^{7R} and |q_p| <= 5 e^{7R} / R^p.
 6. alpha_W <= 18 beta sqrt(1/12) = 3 sqrt(3) beta for 6 beta <= 29/25.
 kappa <= 1: with s = cos(a), int_s^1 (1 - t^2)^{1/2} dt = (a - sin a cos a)/2 = int_0^a sin^2 b db and
 (1 - s^2)^{3/2} = sin^3 a, so the kernel factor is f(a) = (a - sin a cos a)/(2 sin^3 a) and f <= 1 means
 int_0^a 2 sin^2 b db <= int_0^a 6 sin^2 b cos b db. For a <= arccos(1/3) the integrands compare (cos b >= 1/3).
 For a in [arccos(1/3), pi/2] the left side is at most pi/2 and the right side 2 sin^3 a >= 2 (8/9)^{3/2}; the check
 (pi/4)^2 < (8/9)^3 (with pi < 355/113) is done below in integers. s < 0 is the mirror image (use int_{-1}^s).

CLASSICAL, NAMED (not re-proved): Dobrushin's uniqueness theorem in Kantorovich (Wasserstein) form for a metric on the
single-spin space (Dobrushin 1970), and the resulting decay of the dependence on distant boundary conditions.
"""
from math import comb, factorial, isqrt

from strong_end_dobrushin_exact import need, radd, rat, rcmp, rmul, rneg, rstr

ORDER = 40                 # exact coefficients checked to this order in both lemmas
Z0 = rat(29, 25)           # tilt range [0, Z0]; Z0^2 = 841/625 >= 4/3, so Z0 >= 2/sqrt(3)
CAUCHY_R = 12              # radius for the Cauchy estimate in Lemma P
E_UPPER = rat(2721, 1001)  # e < 2721/1001
PI_LOWER, PI_UPPER = rat(333, 106), rat(355, 113)
ZERO, ONE = rat(0), rat(1)


def mu(j):
    """Haar moment E_0[u1^j] on S^3: Cat(j/2)/4^(j/2) for even j, else 0."""
    if j % 2:
        return ZERO
    i = j // 2
    return rat(comb(2 * i, i), (i + 1) * 4 ** i)


def rpow(a, n):
    out = ONE
    for _ in range(n):
        out = rmul(out, a)
    return out


def rsum(xs):
    out = ZERO
    for x in xs:
        out = radd(out, x)
    return out


# --------------------------------------------------------------------- series of D and D1
def d_series(order):
    return [rat(mu(p)[0], mu(p)[1] * factorial(p)) for p in range(order + 1)]


def d1_series(order):
    return [rat(mu(p + 1)[0], mu(p + 1)[1] * factorial(p)) for p in range(order + 1)]


def series_mul(a, b, order):
    return [rsum(rmul(a[i], b[p - i]) for i in range(p + 1)) for p in range(order + 1)]


# --------------------------------------------------------------------- Lemma T (transverse)
def a_coeff(k):
    return rat(2, factorial(k) * (k + 1) * (k + 2) * (k + 3))


def lemma_T(order=ORDER):
    a = [a_coeff(k) for k in range(order + 1)]
    b = [rsum(rmul(a[k], a[n - k]) for k in range(n + 1)) for n in range(order + 1)]
    D = d_series(order)
    q = []
    for p in range(order + 1):
        nt = ZERO
        for n in range(p + 1):
            j = p - n
            mom = rat(2 * mu(p)[0] * mu(p + 2)[1] + mu(p + 2)[0] * mu(p)[1], 3 * mu(p)[1] * mu(p + 2)[1])
            term = rmul(rmul(b[n], rat(1, factorial(j))), mom)
            nt = radd(nt, term if n % 2 == 0 else rneg(term))
        q.append(radd(rmul(D[p], rat(1, 12)), rneg(nt)))
    need(q[0] == ZERO, "lemma_T_q0")
    need(all(q[p] == ZERO for p in range(1, order + 1, 2)), "lemma_T_odd")
    negative = [p for p in range(order + 1) if rcmp(q[p], ZERO) < 0]
    # majorants: a_k <= 1/(3 k!), b_n <= (1/9) 2^n/n!, |moments| <= 1  =>  |q_p| <= (1/12 + 1/9) 3^p/p! <= 3^p/(5 p!)
    need(all(rcmp(a[k], rat(1, 3 * factorial(k))) <= 0 for k in range(order + 1)), "lemma_T_a_majorant")
    need(all(rcmp(b[n], rat(2 ** n, 9 * factorial(n))) <= 0 for n in range(order + 1)), "lemma_T_b_majorant")
    p0 = order + 1
    x = rmul(rat(3), Z0)                                     # 3 z0
    first = rat(rpow(x, p0)[0], rpow(x, p0)[1] * 5 * factorial(p0))
    ratio = rmul(x, rat(1, p0 + 1))                          # term ratio bound for p >= p0
    need(rcmp(ratio, ONE) < 0, "lemma_T_tail_ratio")
    tail = rmul(first, rat(ratio[1], ratio[1] - ratio[0]))
    margin = rmul(q[2], rmul(Z0, Z0))
    need(rcmp(tail, margin) < 0, "lemma_T_tail_dominates")
    need(not negative, "lemma_T_negative_coefficient")
    return {"q": q, "negative": negative, "tail": tail, "margin": margin}


# --------------------------------------------------------------------- Lemma P (parallel)
def solve_T(F):
    """Polynomial c with (1 - s^2) c' - 3 s c = F (F a coefficient list); exact solvability required."""
    d = len(F) - 2                                   # deg F = d + 1 -> deg c = d
    if d < 0:
        need(all(f == ZERO for f in F), "solve_T_constant_rhs")
        return [ZERO]
    c = [ZERO] * (d + 3)
    for j in range(d, -1, -1):                       # coefficient of s^(j+1): (j+2) c_(j+2) - (j+3) c_j = F_(j+1)
        c[j] = rmul(radd(rmul(rat(j + 2), c[j + 2]), rneg(F[j + 1])), rat(1, j + 3))
    need(c[1] == F[0], "solvability_failed")          # coefficient of s^0: c_1 = F_0
    return c[:d + 1]


def poly_add(a, b):
    n = max(len(a), len(b))
    return [radd(a[i] if i < len(a) else ZERO, b[i] if i < len(b) else ZERO) for i in range(n)]


def poly_mul(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x[0]:
            for j, y in enumerate(b):
                if y[0]:
                    out[i + j] = radd(out[i + j], rmul(x, y))
    return out


def one_minus_s2(c):
    return poly_add(c + [ZERO, ZERO], [ZERO, ZERO] + [rneg(x) for x in c])


def ct_polys(order=ORDER):
    D, D1 = d_series(order), d1_series(order)
    polys = []
    prev = None
    for k in range(order + 1):
        F = [D1[k], rneg(D[k])]                                    # R_k = D1_k - s D_k
        if prev is not None:
            F = poly_add(F, [rneg(x) for x in one_minus_s2(prev)])
        while len(F) > 2 and F[-1] == ZERO:
            F.pop()
        c = solve_T(F)
        polys.append(c)
        prev = c
    need(polys[0] == [rat(1, 3)], "Ct0_is_1/3")
    return polys


def lemma_P(order=ORDER):
    C = ct_polys(order)
    D = d_series(order)
    D3 = series_mul(series_mul(D, D, order), D, order)
    maxdeg = 2 * order + 2 + order + 2
    nu = [radd(mu(n), rneg(mu(n + 2))) for n in range(maxdeg + 1)]   # E_0[s^n (1 - s^2)]
    NP = [ZERO] * (order + 1)
    for a_ in range(order + 1):
        for b_ in range(order + 1 - a_):
            conv = poly_mul(C[a_], C[b_])
            for c_ in range(order + 1 - a_ - b_):
                val = rsum(rmul(conv[n], nu[n + c_]) for n in range(len(conv)) if conv[n][0])
                NP[a_ + b_ + c_] = radd(NP[a_ + b_ + c_], rmul(val, rat(1, factorial(c_))))
    q = [radd(rmul(D3[p], rat(1, 12)), rneg(NP[p])) for p in range(order + 1)]
    need(q[0] == ZERO, "lemma_P_q0")
    need(all(q[p] == ZERO for p in range(1, order + 1, 2)), "lemma_P_odd")
    negative = [p for p in range(order + 1) if rcmp(q[p], ZERO) < 0]
    # Cauchy tail on |z| = R: |q_p| <= 5 e^{7R} / R^p
    R = CAUCHY_R
    big = rmul(rat(5), rpow(E_UPPER, 7 * R))
    p0 = order + 1
    ratio = rmul(Z0, rat(1, R))
    need(rcmp(ratio, ONE) < 0, "lemma_P_tail_ratio")
    tail = rmul(rmul(big, rpow(ratio, p0)), rat(ratio[1], ratio[1] - ratio[0]))
    margin = rmul(q[2], rmul(Z0, Z0))
    need(rcmp(tail, margin) < 0, "lemma_P_tail_dominates")
    need(not negative, "lemma_P_negative_coefficient")
    return {"q": q, "negative": negative, "tail": tail, "margin": margin, "degree_top": len(C[-1]) - 1}


# --------------------------------------------------------------------- kappa <= 1 and the threshold
def kappa_check():
    """pi/4 < (8/9)^{3/2}: compare (pi/4)^2 < (8/9)^3 with pi < 355/113."""
    lhs = rmul(rmul(PI_UPPER, PI_UPPER), rat(1, 16))
    rhs = rpow(rat(8, 9), 3)
    need(rcmp(lhs, rhs) < 0, "kappa_tail_interval")
    return lhs, rhs


def wasserstein_verdict(beta):
    """alpha_W <= 3 sqrt(3) beta; strict alpha < 1 iff 27 beta^2 < 1; the lemmas need 6 beta <= Z0."""
    need(rcmp(rmul(rat(6), beta), Z0) <= 0, "beta_outside_lemma_range")
    a2 = rmul(rat(27), rmul(beta, beta))           # alpha bound squared
    return ("MEASURED_PASS" if rcmp(a2, ONE) < 0 else "MEASURED_FAIL"), a2


def decimal(a, digits=4):
    sc = 10 ** digits
    n = a[0] * sc // a[1]
    return str(n // sc) + "." + str(n % sc).zfill(digits)


def sqrt_decimal(a, digits=4):
    """ceil(sqrt(a) * 10^digits) as a decimal string, a >= 0 rational: an upper bound, never rounded down."""
    n = -((-a[0] * 10 ** (2 * digits)) // a[1])          # ceil(a * 10^(2 digits))
    r = isqrt(n)
    if r * r < n:
        r += 1
    s = 10 ** digits
    return str(r // s) + "." + str(r % s).zfill(digits)


def exact_receipt():
    T = lemma_T()
    P = lemma_P()
    k = kappa_check()
    rows = [
        "STRONG_END_WASSERSTEIN|criterion=Dobrushin_Kantorovich_geodesic|neighbours=18|float_used=0|json=0",
        "FLOW|parallel=exact_zonal_D_scaled_polynomials|transverse=A(u1)grad_u2_exact|cross_term=0_by_parity|K<=sqrt(max(P,T))|json=0",
        "LEMMA_T|T(z)<=1/12|z_range=[0,29/25]|orders_checked=%d|q2=%s|q4=%s|negative_coefficients=%d|tail_below_margin=YES"
        "|margin_q2_z0^2=%s|json=0" % (ORDER, rstr(T["q"][2]), rstr(T["q"][4]), len(T["negative"]), decimal(T["margin"], 6)),
        "LEMMA_P|P(z)<=1/12|z_range=[0,29/25]|orders_checked=%d|Ct_degree_top=%d|solvability=EXACT_ALL_ORDERS|q2=%s|negative_coefficients=%d"
        "|cauchy_radius=%d|tail_below_margin=YES|margin_q2_z0^2=%s|json=0"
        % (ORDER, P["degree_top"], rstr(P["q"][2]), len(P["negative"]), CAUCHY_R, decimal(P["margin"], 6)),
        "KAPPA|kappa<=1|(pi/4)^2<(8/9)^3|lhs<=%s|rhs=%s|json=0" % (decimal(k[0], 6), decimal(k[1], 6)),
        "DOBRUSHIN_W|K<=1/(2sqrt3)|alpha_W<=3sqrt3*beta|strict_alpha<1_iff=27beta^2<1|threshold=1/(3sqrt3)~0.19245|json=0",
    ]
    for p, r in ((19, 100), (24, 125), (77, 400), (193, 1000), (97, 500)):
        beta = rat(p, r)
        try:
            v, a2 = wasserstein_verdict(beta)
            rows.append("BETA|beta=%d/%d|alpha_W<=%s|verdict=%s|json=0" % (p, r, sqrt_decimal(a2), v))
        except ValueError:
            rows.append("BETA|beta=%d/%d|verdict=OUTSIDE_LEMMA_RANGE|json=0" % (p, r))
    rows.append("COMPARE|rank0_TV=1/9|rank1_TV=23/125|rank0_Wasserstein=1/(3sqrt3)|json=0")
    rows.append("SCOPE|Wilson_action_only|rank_0|consequences=NAMED_Dobrushin_1970_Kantorovich_form|finite_board_ranks_2_to_40=OPEN"
                "|Clay_mass_gap=OPEN|json=0")
    return rows


if __name__ == "__main__":
    print("\n".join(exact_receipt()))
