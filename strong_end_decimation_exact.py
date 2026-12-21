"""Rank 1 of the strong-end board: exact quarter decimation of 4D SU(2) Wilson theory.

All arithmetic is integer (float_used=0); rationals are reduced integer pairs.

Idea. A 2-periodic set S of links (one link leaving every site, a quarter of all links)
meets every plaquette of Z^4 exactly once. Each plaquette weight therefore involves exactly
one S-link, the S-links are conditionally independent given the rest R, and integrating
them out is exact:

    int_{SU(2)} exp(beta <u, x>) du = G(|x|) = 2 I1(beta |x|) / (beta |x|),

with x the sum of the six staples of the S-link. The law of R is proportional to
prod_{s in S} G(|x_s|): every plaquette has been absorbed, and the remaining interaction
is second order in beta.

Statement checked here (MEASURED): for this exactly decimated measure on R, Dobrushin's
interdependence coefficient satisfies

    alpha_R <= ((75/4) beta^2 + (693/8) beta^4) * exp(9 beta^2),

which is < 1 at beta = 9/50 and at beta = 23/125 (and fails at 37/200).

Proof outline (integer checks below, or elementary):
 1. Cover: every plaquette contains exactly one S-link (exhaustive on the 2^4 cell and on 4^4).
 2. Structure: every R-link lies in 6 plaquettes with 6 distinct S-links; for each such s,
    the 18 links of s's six staples are R-links, 2 share e's staple and 15 lie in the others;
    all are within 2 lattice units of e (exhaustive over the 48 R-links of the cell).
 3. Single-link integral: uniform S^3 moments E[u1^(2k)] = Catalan(k)/4^k match the series
    of 2 I1(z)/z coefficient by coefficient.
 4. With g = log G and h(r) = g'(r)/r = beta^2 * I2(z)/(z I1(z)), z = beta r:
    Lemma H1 (4 I2 <= z I1, termwise) gives h <= beta^2/4; Lemma H2 (96 I2 >= (24 - z^2) z I1,
    termwise) gives h >= beta^2 (1/4 - z^2/96), so on r <= 6 the oscillation of h is at most
    (3/8) beta^4, and g' <= (3/2) beta^2.
 5. The conditional law of e is p(u) proportional to exp(Phi(u)), Phi = sum_{j=1..6} g(|c_j + A_j u|),
    and osc(Phi) <= 6 * 2 * (3/2) beta^2 = 18 beta^2, so sup dp/du <= exp(18 beta^2).
 6. Changing one neighbour e' changes one staple; interpolate that staple linearly. Then
    TV <= (1/2) sup_t sqrt(Var_{p_t}(d/dt Phi_t)) <= (1/2) exp(9 beta^2) sqrt(Var_unif(.)),
    and d/dt g = h(r) <x, d/dt x>:
      other staple: sqrt(Var_unif) <= (beta^2/4)*|d|/2 + |<c,d>| osc(h)/2 <= beta^2/4 + 5 osc(h);
      same staple:  sqrt(Var_unif) <= (beta^2/4)*|c||a'-a|/2 + |<a_t,a'-a>| osc(h)/2 <= (5/4) beta^2 + osc(h).
 7. alpha_R <= 6 * (1/2) exp(9 beta^2) * [2 ((5/4) beta^2 + osc h) + 15 (beta^2/4 + 5 osc h)]
            = exp(9 beta^2) * ((75/4) beta^2 + 231 osc h)  <=  the displayed bound.

CLASSICAL, NAMED: Dobrushin uniqueness and the Dobrushin-Foellmer covariance estimate for
the law of R; conditional independence of S given R carries the decay to the full measure.
"""
from itertools import product
from math import factorial

from frame_matrix_exact import need
from strong_end_dobrushin_exact import (
    SCALE, activity, bessel_coeff, plaquette_links, radd, rat, rcmp, rmul, rneg, rstr, show,
)

# one S-link leaves every site: COVER[x mod 2] is its direction
COVER = {
    (0, 0, 0, 0): 3, (0, 0, 0, 1): 3, (0, 0, 1, 0): 0, (0, 0, 1, 1): 1,
    (0, 1, 0, 0): 2, (0, 1, 0, 1): 0, (0, 1, 1, 0): 2, (0, 1, 1, 1): 1,
    (1, 0, 0, 0): 1, (1, 0, 0, 1): 2, (1, 0, 1, 0): 0, (1, 0, 1, 1): 2,
    (1, 1, 0, 0): 1, (1, 1, 0, 1): 0, (1, 1, 1, 0): 3, (1, 1, 1, 1): 3,
}
PLANES = tuple((m, n) for m in range(4) for n in range(m + 1, 4))


def is_S(link):
    x, mu = link
    return COVER[tuple(c % 2 for c in x)] == mu


def _shift(x, mu, s, L=None):
    y = list(x)
    y[mu] += s
    if L is not None:
        y[mu] %= L
    return tuple(y)


def torus_plaquettes(L):
    for x in product(range(L), repeat=4):
        for mu, nu in PLANES:
            yield ((x, mu), (_shift(x, mu, 1, L), nu), (_shift(x, nu, 1, L), mu), (x, nu))


def cover_check(L):
    """(number of plaquettes, number with exactly one S-link) on the periodic L^4 torus, L even."""
    need(type(L) is int and L >= 2 and L % 2 == 0, "torus_side_must_be_even")
    total = exact = 0
    for pl in torus_plaquettes(L):
        total += 1
        exact += sum(1 for l in pl if is_S(l)) == 1
    return total, exact


def plaquettes_through(link):
    """The 6 plaquettes of Z^4 containing a link, as 4-tuples of links."""
    x, mu = link
    out = []
    for nu in range(4):
        if nu == mu:
            continue
        for base in (x, _shift(x, nu, -1)):
            a, b = min(mu, nu), max(mu, nu)
            pl = plaquette_links(base, a, b)
            if link in pl:
                out.append(pl)
    need(len(out) == 6, "plaquette_count_not_6")
    return out


def staples(s):
    """For each plaquette through s: the 3 other links (all R-links by the cover)."""
    return [tuple(l for l in pl if l != s) for pl in plaquettes_through(s)]


def _mid2(link):
    x, mu = link
    return tuple(2 * c + (1 if k == mu else 0) for k, c in enumerate(x))


def structure_check():
    """Exhaustive over the R-links leaving the 16 sites of the cell."""
    r_links = [(x, mu) for x in product((0, 1), repeat=4) for mu in range(4) if not is_S((x, mu))]
    max_d2 = 0
    for e in r_links:
        ss = []
        for pl in plaquettes_through(e):
            sl = [l for l in pl if is_S(l)]
            need(len(sl) == 1, "plaquette_without_exactly_one_S_link")
            ss.append(sl[0])
        need(len(set(ss)) == 6, "S_links_of_e_not_distinct")
        for s in ss:
            st = staples(s)
            links = [l for t in st for l in t]
            need(len(set(links)) == 18 and not any(is_S(l) for l in links), "staple_links_not_18_R_links")
            mine = [t for t in st if e in t]
            need(len(mine) == 1, "e_not_in_exactly_one_staple")
            same = [l for l in mine[0] if l != e]
            other = [l for t in st if e not in t for l in t]
            need(len(same) == 2 and len(other) == 15, "neighbour_counts_wrong")
            me = _mid2(e)
            for l in same + other:
                ml = _mid2(l)
                max_d2 = max(max_d2, sum((a - b) ** 2 for a, b in zip(me, ml)))
    return len(r_links), 6, 2, 15, max_d2          # max_d2 in doubled units: 16 means distance 2


# --------------------------------------------------------- exact integral
def semicircle_moments(n):
    """E[u1^(2k)] for u uniform on S^3: density (2/pi) sqrt(1 - t^2), recursion m_(k+1) = m_k (2k+1)/(2k+4)."""
    m = [rat(1)]
    for k in range(n - 1):
        m.append(rmul(m[-1], rat(2 * k + 1, 2 * k + 4)))
    return m


def integral_identity(n=60):
    """E[exp(z u1)] = sum m_k z^(2k)/(2k)! equals 2 I1(z)/z = sum (z/2)^(2k) / (k! (k+1)!) coefficientwise,
    and m_k = Catalan(k)/4^k."""
    m = semicircle_moments(n)
    for k in range(n):
        need(rcmp(rmul(m[k], rat(1, factorial(2 * k))), rat(1, 4 ** k * factorial(k) * factorial(k + 1))) == 0,
             "moment_series_mismatch")
        catalan = factorial(2 * k) // (factorial(k) * factorial(k + 1))
        need(m[k] == rat(catalan, 4 ** k), "catalan_mismatch")
    return n


# --------------------------------------------------------- lemmas H1, H2
def lemma_H1(orders=400):
    """z I1 - 4 I2 >= 0: coefficient of (z/2)^(2k+2) is 2/(k!(k+1)!) - 4/(k!(k+2)!) = 2k/(k!(k+2)!)."""
    eq = []
    for k in range(orders):
        c = radd(rmul(rat(2), bessel_coeff(1, k)), rneg(rmul(rat(4), bessel_coeff(2, k))))
        need(rcmp(c, rat(2 * k, factorial(k) * factorial(k + 2))) == 0, "H1_closed_form_mismatch")
        need(rcmp(c, rat(0)) >= 0, "H1_negative_coefficient")
        if c[0] == 0:
            eq.append(k)
    return orders, tuple(eq)


def lemma_H2(orders=400):
    """96 I2 - 24 z I1 + z^3 I1 >= 0: coefficient of (z/2)^(2k+2), times k!(k+2)!, is 8k(k+4)(k-1)."""
    eq = []
    for k in range(orders):
        c = radd(rmul(rat(96), bessel_coeff(2, k)), rneg(rmul(rat(48), bessel_coeff(1, k))))
        if k >= 1:
            c = radd(c, rmul(rat(8), bessel_coeff(1, k - 1)))
        need(rcmp(c, rat(8 * k * (k + 4) * (k - 1), factorial(k) * factorial(k + 2))) == 0, "H2_closed_form_mismatch")
        need(rcmp(c, rat(0)) >= 0, "H2_negative_coefficient")
        if c[0] == 0:
            eq.append(k)
    return orders, tuple(eq)


# --------------------------------------------------------- the bound
def exp_upper(y, terms=40):
    """Rational upper bound on exp(y) for rational 0 <= y < 1: partial sum plus the geometric tail."""
    need(rcmp(y, rat(0)) >= 0 and rcmp(y, rat(1)) < 0, "exp_argument_out_of_range")
    s, t = rat(0), rat(1)
    for k in range(terms):
        s = radd(s, t)
        t = rmul(t, rmul(y, rat(1, k + 1)))
    # remaining terms <= t * sum (y/(terms+1))^i <= t / (1 - y/(terms+1))
    return radd(s, rmul(t, rat((terms + 1) * y[1], (terms + 1) * y[1] - y[0])))


def decimated_alpha_bound(beta):
    need(type(beta) is tuple and beta[0] >= 0 and beta[1] > 0, "bad_beta")
    b2 = rmul(beta, beta)
    poly = radd(rmul(rat(75, 4), b2), rmul(rat(693, 8), rmul(b2, b2)))
    return rmul(poly, exp_upper(rmul(rat(9), b2)))


def decimated_verdict(beta):
    a = decimated_alpha_bound(beta)
    return ("MEASURED_PASS" if rcmp(a, rat(1)) < 0 else "MEASURED_FAIL"), a


def decimal(a, digits=4):
    sc = 10 ** digits
    n = a[0] * sc // a[1]
    return str(n // sc) + "." + str(n % sc).zfill(digits)


# --------------------------------------------------------- receipt
def exact_receipt():
    cell = cover_check(2)
    big = cover_check(4)
    need(cell == (96, 96) and big == (1536, 1536), "cover_failed")
    st = structure_check()
    need(st == (48, 6, 2, 15, 16), "structure_disagrees")
    need(integral_identity(60) == 60, "integral_identity_failed")
    h1, h2 = lemma_H1(400), lemma_H2(400)
    need(h1 == (400, (0,)) and h2 == (400, (0, 1)), "lemma_H_disagrees")
    rows = [
        "COVER|period=2|S_links_per_site=1|density=1/4|cell_plaquettes=96|exactly_one_S=96"
        "|torus_4^4_plaquettes=1536|exactly_one_S=1536|exhaustive=1|verdict=MEASURED_PASS|json=0",
        "STRUCTURE|R_links_per_cell=48|S_links_per_R_link=6_distinct|staple_links_per_S=18_R_links"
        "|same_staple_neighbours=2|other_staple_neighbours=15|max_neighbour_distance=2|exhaustive=1|json=0",
        "INTEGRAL|int_SU2_exp(beta<u,x>)=2I1(beta|x|)/(beta|x|)|moments=Catalan(k)/4^k|orders_checked=60"
        "|verdict=MEASURED_PASS|json=0",
        "LEMMA_H1|4I2<=zI1|orders_checked=400|closed_form=2k/(k!(k+2)!)|equality_orders=0|verdict=MEASURED_PASS|json=0",
        "LEMMA_H2|96I2>=(24-z^2)zI1|orders_checked=400|closed_form=8k(k+4)(k-1)/(k!(k+2)!)|equality_orders=0,1"
        "|verdict=MEASURED_PASS|json=0",
        "BOUND|osc_h<=(3/8)beta^4|osc_Phi<=18beta^2|tv_other<=(1/2)e^(9b^2)(b^2/4+5osc_h)"
        "|tv_same<=(1/2)e^(9b^2)((5/4)b^2+osc_h)|alpha_R<=((75/4)b^2+(693/8)b^4)e^(9b^2)|json=0",
    ]
    for p, r in ((1, 9), (9, 50), (23, 125), (37, 200)):
        v, a = decimated_verdict(rat(p, r))
        rows.append("RANK1_POINT|beta=" + rstr(rat(p, r)) + "|check=alpha_R_bound<1|alpha_R_bound~" +
                    decimal(a) + "|verdict=" + v + "|json=0")
    rows.append("ACTIVITY|u(9/50)=" + show(activity(9, 50)) + "|u(23/125)=" + show(activity(23, 125)) +
                "|rank0_threshold=1/9|classical=1/18|json=0")
    rows.append("BOUNDARY|Wilson_action_only|one_exact_decimation_step|decay_per_unit>=-log(alpha_R)/2"
                "|uniqueness_and_covariance_decay=CLASSICAL_NAMED|blocked_spatial_actions=NOT_TESTED"
                "|finite_board_ranks_2_to_40=OPEN|Clay_mass_gap=OPEN|float_used=0|json=0")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    print(exact_receipt(), end="")
