"""Strong-end heat-bath R1: integrated gradient energy for the retained heat bath after one exact quarter decimation.

All arithmetic is integer (float_used=0). Predictions frozen at 6810271 before this file existed.
Source: part B of the outside review the user forwarded on 21 December 2026 (developed after 1c976b1).

CLAIM. For the 4D SU(2) Wilson action with t = beta^2 <= 1/10, after the quarter decimation of
STRONG-END-DECIMATION-V1, the weighted gradient energy E_w(P_tau f) = sum_j w_j mu |grad_j P_tau f|^2 of the retained
rate-one heat bath P_tau = exp(tau sum_i (K_i - I)) satisfies E_w(P_tau f) <= exp(-2 gamma_w tau) E_w(f) with
    gamma_w = 1 - rho* A(beta),  A(beta) = sqrt(3) t (25/4 - 7t/2) exp(25 t^2/16),
where rho* >= 1 bounds w_j/w_i for interacting links. At beta = 31/100: A < 998740/10^6, gamma > 63/50000 (rho* = 1)
and gamma > 1/4000 (rho* = 1001/1000). On even tori of side >= 4 the rate-one single-link heat bath on all links then
has spectral gap > 1/600001. These are STOCHASTIC (dynamics) gaps, not the transfer-matrix gap.

MEASURED here (exact): the Z_2 differential equation, the Riccati equation's two derivatives and the integrating-factor
identity behind 0 <= a'' <= 1/768; cosh(3/4) < 4/3; Haar fourth moments; d = 6/7; the ranges of F, F', N'; J' > 0;
J(5) <= 25/4 - (38425/10752) t; the verdicts; gamma; e^(93/25) < 42; the inverse gap 600001.
WRITTEN PROOF, NOT FORMALIZED (re-derived by reading): eq. (6) (direct-derivative term -mu Var_i(grad_j f) <= 0, score
term via (4)-(5), Young's inequality with H(B_i) and eta independent of x_i, incoming far coefficients equal to F(5)),
the spectral-theorem lift to a gap, the weighted covariance decay and the star comparison on even tori.
"""
from math import comb, factorial

from strong_end_dobrushin_exact import need, radd, rat, rcmp, rmul, rneg, rstr
from strong_end_wasserstein_r1_exact import deduced_bounds, zc

ZERO, ONE = rat(0), rat(1)
T_MAX = rat(1, 10)
D_FACTOR = rat(6, 7)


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


# --------------------------------------------------------------------- symbolic identities (integer polynomials)
class MP:
    """Integer polynomial in named variables; monomials are sorted strings of single-letter variables."""

    def __init__(self, terms):
        self.t = {k: v for k, v in terms.items() if v}

    @staticmethod
    def of(x):
        return x if isinstance(x, MP) else MP({"": x})

    def __add__(self, o):
        o = MP.of(o)
        out = dict(self.t)
        for k, v in o.t.items():
            out[k] = out.get(k, 0) + v
        return MP(out)

    __radd__ = __add__

    def __neg__(self):
        return MP({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-MP.of(o))

    def __rsub__(self, o):
        return MP.of(o) + (-self)

    def __mul__(self, o):
        o = MP.of(o)
        out = {}
        for k, v in self.t.items():
            for l, w in o.t.items():
                key = "".join(sorted(k + l))
                out[key] = out.get(key, 0) + v * w
        return MP(out)

    __rmul__ = __mul__

    def __eq__(self, o):
        return self.t == MP.of(o).t

    def d(self, x):
        return MP({k.replace(x, "", 1): v * k.count(x) for k, v in self.t.items() if x in k})


def symbolic_identities():
    s, a, p, q, k, Z = (MP({x: 1}) for x in "sapqkZ")

    def ds(f):  # total s-derivative with a' = p, p' = q, q' = k, Z' = a Z / 2 (doubled where needed)
        return f.d("s") + p * f.d("a") + q * f.d("p") + k * f.d("q")

    ric = 2 * s * p + 4 * a + s * a * a - 1                                   # 2 s a' = 1 - 4a - s a^2
    need(ds(ric) == 2 * s * q + (6 + 2 * s * a) * p + a * a, "Riccati, first derivative")
    need(ds(ds(ric)) == 2 * s * k + (8 + 2 * s * a) * q + 4 * a * p + 2 * s * p * p, "Riccati, second derivative")
    # so 2 s q' + (8 + 2 s a) q = -4 a p - 2 s p^2 = -2 p (2a + s p)
    need(-4 * a * p - 2 * s * p * p == -2 * p * (2 * a + s * p), "forcing factorisation")
    # integrating factor: 2 * d/ds(s^4 Z^2 q) = s^3 Z^2 (2 s q' + (8 + 2 s a) q), using Z' = a Z / 2
    lhs = 2 * (4 * s * s * s * Z * Z * q + s * s * s * s * Z * Z * a * q * 1 + s * s * s * s * Z * Z * k)   # 2(4s^3Z^2q + 2s^4 Z Z' q + s^4 Z^2 q')
    rhs = s * s * s * Z * Z * (2 * s * k + (8 + 2 * s * a) * q)
    need(lhs == rhs, "integrating factor")
    return 5


def z2_ode(order=60):
    """s Z'' + 2 Z' = Z/4 coefficientwise: (k+1)(k+2) c_(k+1) = c_k / 4."""
    for kk in range(order):
        need(rmul(rat((kk + 1) * (kk + 2)), zc(2, kk + 1)) == rmul(zc(2, kk), rat(1, 4)), "Z_2 differential equation")
    return order


def curvature_bound():
    b = deduced_bounds()
    two_a_sp_min = rsub(rmul(rat(2), b["a_min"]), rmul(rat(4), b["slope_max"]))          # 2a + s a' >= 6/14 - 4/96
    need(rcmp(two_a_sp_min, ZERO) > 0, "2a + s a' > 0")
    forcing_max = rmul(rmul(rat(2), b["slope_max"]), rat(1, 2))                           # -2a' (2a + s a') <= 2/96 * 1/2
    need(forcing_max == rat(1, 96), "forcing <= 1/96")
    # s^4 Z^2 q = int_0^s (sigma^3 Z^2 / 2) forcing  <=  (1/96)(Z(s)^2/2)(s^4/4)  =>  q <= 1/768
    q_max = rmul(forcing_max, rat(1, 8))
    need(q_max == rat(1, 768), "a'' <= 1/768")
    return two_a_sp_min, q_max


# --------------------------------------------------------------------- moments and constants
def cosh_cap():
    x2 = rmul(rat(3, 4), rat(3, 4))
    cap = radd(ONE, rmul(rmul(x2, rat(1, 2)), rinv(rsub(ONE, rmul(x2, rat(1, 12))))))   # term ratios <= x^2/12
    need(rcmp(cap, rat(4, 3)) < 0, "cosh(3/4) < 4/3")
    return cap


def fourth_moments():
    m4 = rat(comb(4, 2), 3 * 4 ** 2)                       # E y1^4 = Cat(2)/16 = 1/8
    need(m4 == rat(1, 8), "E y1^4 = 1/8")
    m22 = rmul(rsub(ONE, rmul(rat(4), m4)), rat(1, 12))    # 4 E y1^4 + 12 E y1^2 y2^2 = E|y|^4 = 1
    need(m22 == rat(1, 24) and m4 == rmul(rat(3), m22), "E y1^2 y2^2 = 1/24 and isotropy")
    cap = rat(4, 3)
    need(rcmp(rmul(cap, rat(3, 24)), rmul(rat(5, 12), rat(5, 12))) <= 0, "general product L2 <= 5/12")
    need(rcmp(rmul(cap, rat(1, 24)), rmul(rat(1, 4), rat(1, 4))) <= 0, "perpendicular product L2 <= 1/4")
    return m4, m22


def N_of(B, t, d=D_FACTOR):
    return radd(rmul(B, rat(1, 4)), rmul(rmul(t, rat(1, 96)), rsub(rmul(B, B), rmul(rmul(d, B), radd(ONE, rmul(B, B))))))


def F_of(B, t, d=D_FACTOR):
    cubic = radd(B, rmul(rmul(t, rpow(B, 3)), rat(1, 8)))
    inner = radd(rneg(rmul(d, radd(ONE, rmul(B, B)))), rmul(rat(5, 3), cubic))
    return radd(rat(1, 4), rmul(rmul(t, rat(1, 96)), inner))


def J_of(B, t, d=D_FACTOR):
    f5 = F_of(rat(5), t, d)
    fb = F_of(B, t, d)
    return radd(rmul(rat(2), N_of(B, t, d)), rmul(rat(15, 2), radd(rmul(rmul(fb, fb), rinv(f5)), f5)))


def constants(d=D_FACTOR):
    need(rcmp(rmul(rat(96), rinv(radd(rat(96), rmul(rat(6), rat(26, 10))))), d) > 0, "d = 6/7 from s0 <= 26/10")
    need(rcmp(rmul(rmul(rat(2), T_MAX), rat(25, 96)), rat(3, 14)) < 0, "far matrix PSD")
    f_min = rsub(rat(1, 4), rmul(rmul(T_MAX, rat(1, 96)), rmul(d, rat(26))))
    f_max = radd(rat(1, 4), rmul(rmul(T_MAX, rat(1, 96)), rmul(rat(5, 3), radd(rat(5), rmul(T_MAX, rat(125, 8))))))
    need(rcmp(rat(1, 5), f_min) < 0 and rcmp(f_max, rat(3, 10)) < 0, "1/5 < F < 3/10")
    fprime_min = rneg(rmul(rmul(T_MAX, rat(1, 96)), rmul(rat(2), rmul(d, rat(5)))))
    need(fprime_min == rat(-1, 112), "F' >= -1/112")
    nprime_min = rsub(rat(1, 4), rmul(rmul(T_MAX, rat(1, 96)), rmul(d, rat(76))))
    jprime_min = rsub(rmul(rat(2), nprime_min), rmul(rmul(rat(15), rat(3, 2)), rat(1, 112)))
    need(rcmp(jprime_min, ZERO) > 0, "J' > 0")
    # J(5) as 25/4 + c1 t + c2 t^2 with t^2 <= t/10
    c1 = radd(rmul(rat(2, 96), rsub(rat(25), rmul(d, rat(130)))), rmul(rat(15, 96), radd(rmul(d, rat(-26)), rat(25, 3))))
    c2 = rmul(rmul(rat(15, 96), rat(5, 3)), rat(125, 8))
    loss = rneg(radd(c1, rmul(c2, T_MAX)))
    need(loss == rat(38425, 10752) and rcmp(rat(7, 2), loss) < 0, "J(5) <= 25/4 - (38425/10752) t")
    for t in (ZERO, rat(1, 20), T_MAX):          # the polynomial form agrees with J_of at B = 5
        need(J_of(rat(5), t, d) == radd(radd(rat(25, 4), rmul(c1, t)), rmul(c2, rmul(t, t))), "J(5) expansion")
    return {"f_min": f_min, "f_max": f_max, "nprime_min": nprime_min, "jprime_min": jprime_min, "loss": loss}


# --------------------------------------------------------------------- verdicts and gaps
def a_squared(beta, upper=True, loss=rat(7, 2)):
    t = rmul(beta, beta)
    need(rcmp(beta, ZERO) >= 0 and rcmp(t, T_MAX) <= 0, "beta outside t <= 1/10")
    u = rmul(rat(25, 16), rmul(t, t))
    eu = rinv(rsub(ONE, u)) if upper else radd(ONE, u)
    core = rmul(t, rsub(rat(25, 4), rmul(loss, t)))
    return rmul(rat(3), rmul(rmul(core, core), rmul(eu, eu)))


def exp_upper(x, degree=7):
    """Upper bound on e^x (0 <= x < degree + 2): partial sum to `degree`, tail with ratio x/(degree + 2)."""
    term = total = ONE
    for j in range(1, degree + 1):
        term = rmul(term, rmul(x, rat(1, j)))
        total = radd(total, term)
    nxt = rmul(term, rmul(x, rat(1, degree + 1)))
    ratio = rmul(x, rat(1, degree + 2))
    need(rcmp(ratio, ONE) < 0, "exp tail ratio")
    return radd(total, rmul(nxt, rinv(rsub(ONE, ratio))))


def gaps(beta=rat(31, 100)):
    a2 = a_squared(beta)
    alpha = rat(998740, 1000000)
    need(rcmp(a2, rmul(alpha, alpha)) < 0, "A(31/100) < 0.998740")
    gamma = rsub(ONE, alpha)
    need(gamma == rat(63, 50000), "gamma > 63/50000")
    need(rcmp(rat(1, 4000), rsub(ONE, rmul(rat(1001, 1000), alpha))) < 0, "rho* = 1001/1000: gamma > 1/4000")
    e12 = exp_upper(rmul(rat(12), beta))
    need(rcmp(e12, rat(42)) < 0, "e^(12 beta) < 42")
    inverse_gap = radd(ONE, rmul(rat(18 * 42), rinv(gamma)))
    need(inverse_gap == rat(600001), "full inverse gap 600001")
    return a2, gamma, e12, inverse_gap


def decimal(a, digits=6, up=False):
    sc = 10 ** digits
    n = -((-a[0] * sc) // a[1]) if up else a[0] * sc // a[1]
    return str(n // sc) + "." + str(n % sc).zfill(digits)


def exact_receipt():
    nsym = symbolic_identities()
    order = z2_ode()
    two_a, q_max = curvature_bound()
    cc = cosh_cap()
    m4, m22 = fourth_moments()
    k = constants()
    a2, gamma, e12, inv = gaps()
    ctrl = a_squared(rat(79, 250), upper=False)
    need(rcmp(ctrl, ONE) > 0, "control beta = 79/250 must fail")
    return [
        "STRONG_END_HEAT_BATH_R1|construction=exact_quarter_decimation_then_retained_heat_bath_gradient_energy|float_used=0|json=0",
        "SYMBOLIC|Riccati_2sa'=1-4a-sa^2|two_derivatives=EXACT|integrating_factor=EXACT|identities=%d|Z2_ode_orders=%d|json=0" % (nsym, order),
        "CURVATURE|2a+sa'>=%s>0|forcing<=1/96|0<=a''<=%s|json=0" % (rstr(two_a), rstr(q_max)),
        "MOMENTS|cosh(3/4)<=%s<4/3|E_y1^4=%s|E_y1^2y2^2=%s|tilted_L2<=5/12_general|<=1/4_perpendicular|json=0" % (decimal(cc, 6, up=True), rstr(m4), rstr(m22)),
        "CONSTANTS|d=6/7|F_in_(%s,%s)|F'>=-1/112|N'>=%s|J'>=%s>0|J(5)<=25/4-%s*t|7/2<%s|json=0"
        % (decimal(k["f_min"]), decimal(k["f_max"], up=True), rstr(k["nprime_min"]), rstr(k["jprime_min"]), rstr(k["loss"]), rstr(k["loss"])),
        "VERDICT|beta=31/100|A^2<=%s|A<998740/1000000|verdict=MEASURED_PASS|json=0" % decimal(a2, 6, up=True),
        "VERDICT|beta=79/250|A^2>=%s|verdict=MEASURED_FAIL|json=0" % decimal(ctrl, 6),
        "GAPS|retained_gamma>63/50000|rho*=1001/1000_gamma>1/4000|e^(12beta)<=%s<42|full_inverse_gap<=%s|full_gap>1/600001|json=0"
        % (decimal(e12, 4, up=True), rstr(inv)),
        "SCOPE|stochastic_heat_bath_gap_not_transfer_gap|eq6_and_lift=WRITTEN_PROOF_NOT_FORMALIZED|ranks_2_to_40=OPEN|Clay_mass_gap=OPEN|json=0",
    ]


if __name__ == "__main__":
    print("\n".join(exact_receipt()))
