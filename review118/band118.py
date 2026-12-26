#!/usr/bin/env python3
"""Review 118: the band of Review 107 is a factorial, not a constant, and the levels stop at six.

Review 107 discharged the structural part of hypothesis (B1) of Review 106 -- that the level-m band of
the model lies inside [beta^m / sigma, beta^m] -- for the single-plaquette weight exp(b chi_{1/2}).  It
computed beta = c_1/c_0 from the character expansion, checked sigma beta < 1 with SIGMA = 2, and reported
that the band condition holds for every coupling below the value it printed.

THAT CHECK IS AT LEVEL ONE.  The band is a statement about every level, and nothing in Review 107 looks
above level one.  This review computes the band the model actually has.

  B1  The width of the level-m band is m FACTORIAL, not a constant.  A state of total flux m over the
      links of the slice has eigenvalue the product of c_{n_i}/c_0 over its links, with the n_i summing
      to m.  The product is largest when the flux is spread over m links at n = 1, giving exactly
      beta^m; it is SMALLEST when the whole flux sits on one link, giving c_m/c_0, and c_m/c_0 is about
      beta^m / m!.  Both halves are certified here: the single-part partition is the minimiser over all
      partitions of m, and the required ratio sigma_m = c_1^m / (c_0^{m-1} c_m) is within one of m! at
      every level checked.  SIGMA = 2 is therefore correct at levels one and two and WRONG FROM LEVEL
      THREE ON, where it understates the width by a factor that grows without bound.

  B2  THE LEVELS STOP AT SIX.  Review 106's grading needs the level-m band to sit clear of the level-(m+1)
      band, which is sigma_m beta < 1, that is m! beta < 1.  At the beta = 1/439 that Reviews 105, 106 and
      107 all use, this holds to m = 5 and FAILS AT m = 6: the bands of levels six and seven overlap, and
      above level five the model is not graded at all.  Separating levels up to L needs beta < 1/L!.  The
      slice of Review 107 carries 192 plaquettes and so runs to level 192, which would need a coupling
      below 1/192! -- a number with 357 decimal digits in its denominator.  The grading is available on a
      bounded band of levels and not on the slice.

  B3  Lemma V1's allowance, recomputed at the band the model has.  Review 106 reported a factor of 340,
      Review 116 corrected that to 77 at SIGMA = 2, and both are withdrawn here: at the levels Review 106
      actually runs the honest figure is 19, and at level five it is 3.

  B4  Lemma W2's premise is false, and the volume comes back as the square root.  W2 says a plaquette term
      acts as the identity unless it touches an excited link.  By W1 of the same review a plaquette whose
      four links all sit at n = 0 sends the state to one with those four links at n = 1, a level change of
      four, so it does not act as the identity; on the side-4 slice with one excited link 188 of the 192
      plaquettes touch no excited link and every one of them still moves the state.  What W2's program
      certifies is the incidence count, which is true and is pure lattice geometry.  The vacuum-to-level-4
      block has one entry per plaquette and distinct plaquettes excite distinct link quadruples, so its
      norm is sqrt(N) eps beta^2 and the constant of (A2) carries the volume as sqrt(N).

  B5  Review 117's receipt line last_of_the_audit_open_items=YES IS WITHDRAWN.  It was wrong when it was
      written: the audit's findings on Reviews 105, 106 and 107 carried six serious items, Review 117
      closed one of them, and the rest are the subject of this review and of Reviews 119 and 120.

WHAT IS NOT CLAIMED.  B2 says the grading is unavailable above level five at this coupling.  It does NOT
say the spectral gap fails: a gap between level zero and level one is a statement about the bottom of the
spectrum, and bands overlapping at level six do not touch it.  What B2 does say is that Theorem S of
Review 105, which sums over ALL levels, cannot take its level decomposition for granted above level five,
and this review supplies no replacement for the tail.  That is recorded as the open question it is.

Integers only: no floating point, no division except exact floor division, no fractions module, no solver.
Rationals are carried as integer pairs and compared by cross-multiplication."""

SEED = 20261228
TRUNCATION = 40
LEVELS_CHECKED = 7
COUPLING = (1, 439)
SIGMA_REVIEW_106 = 2
SLICE_SIDE = 4
SIDES = (2, 3, 4, 5)
PLAQ_LINKS = 4
SLICE = 192
LEVELS = 3
REPORT = 1000000
GAIN_BASE = (64, 100)


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def raised(x, n):
    need(n >= 0, "negative power")
    out, base, e = 1, x, n
    while e:
        if e & 1:
            out *= base
        e >>= 1
        if e:
            base *= base
    return out


def factorial(n):
    need(n >= 0, "negative factorial")
    out = 1
    for i in range(2, n+1):
        out *= i
    return out


def binomial(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(k):
        out = out*(n-i)//(i+1)
    return out


def ballot(k, n):
    """the multiplicity of spin n/2 in the k-th tensor power of the fundamental."""
    if k < n or (k-n) % 2:
        return 0
    return binomial(k, (k-n)//2) - binomial(k, (k-n)//2 - 1)


def coefficient(bn, bd, n, cut):
    """the numerator of c_n with the common denominator bd^cut cut!, exactly.

    Identical in form to Review 107's, and checked against it by the fusion rule below."""
    total = 0
    for k in range(n, cut+1):
        if (k-n) % 2:
            continue
        total += raised(bn, k)*raised(bd, cut-k)*(factorial(cut)//factorial(k))*ballot(k, n)
    return total


def fusion_multiplicities(kmax, nmax):
    """the same multiplicities by iterating  n (x) 1 = (n-1) + (n+1),  with  0 (x) 1 = 1."""
    rows = [[0]*(nmax+2) for _ in range(kmax+1)]
    rows[0][0] = 1
    for k in range(kmax):
        for n in range(nmax+1):
            c = rows[k][n]
            if not c:
                continue
            if n == 0:
                rows[k+1][1] += c
            else:
                rows[k+1][n-1] += c
                if n+1 <= nmax+1:
                    rows[k+1][n+1] += c
    return rows


def rle(a, b):
    """a <= b for rationals carried as integer pairs with positive denominators."""
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] <= b[0]*a[1]


def rlt(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] < b[0]*a[1]


def rmul(a, b):
    return (a[0]*b[0], a[1]*b[1])


def scaled(a, s):
    """floor(s * a), for reporting only."""
    need(a[1] > 0, "a denominator is not positive")
    return a[0]*s//a[1]


# ------------------------------------------------- B1: the band width is a factorial

def ratios(bn, bd, nmax, cut):
    """c_n/c_0 for n = 0..nmax, as integer pairs over the common denominator."""
    c = [coefficient(bn, bd, n, cut) for n in range(nmax+1)]
    need(all(x > 0 for x in c), "a character coefficient is not positive")
    return [(c[n], c[0]) for n in range(nmax+1)], c


def required_sigma(c, n):
    """the smallest sigma with c_n/c_0 >= beta^n / sigma, as an integer pair.

    beta = c_1/c_0, so the requirement is sigma >= c_1^n / (c_0^{n-1} c_n)."""
    need(n >= 1, "the band width is asked below level one")
    return (raised(c[1], n), raised(c[0], n-1)*c[n])


def partitions(m, cap=None):
    """every partition of m into positive parts, as non-increasing tuples."""
    if cap is None:
        cap = m
    if m == 0:
        yield ()
        return
    for part in range(min(m, cap), 0, -1):
        for rest in partitions(m-part, part):
            yield (part,) + rest


def partition_value(c, parts):
    """the product of c_{n_i}/c_0 over the parts, as an integer pair."""
    out = (1, 1)
    for p in parts:
        out = rmul(out, (c[p], c[0]))
    return out


def band_of_level(c, m):
    """the level-m band [low, high] of the model, as integer pairs.

    high is the spread partition (m links at n = 1), low the single-part partition (one link at n = m).
    Both are certified to be the extremes over every partition of m."""
    high = partition_value(c, tuple([1]*m))
    low = partition_value(c, (m,))
    for parts in partitions(m):
        v = partition_value(c, parts)
        need(rle(v, high), "a partition exceeds the spread partition")
        need(rle(low, v), "a partition falls below the single-part partition")
    return low, high


def b1_band_width(out):
    pairs, c = ratios(COUPLING[0], COUPLING[1], LEVELS_CHECKED, TRUNCATION)
    rows = fusion_multiplicities(TRUNCATION, TRUNCATION)
    for k in range(TRUNCATION+1):
        for n in range(LEVELS_CHECKED+1):
            need(rows[k][n] == ballot(k, n), "the fusion rule and the ballot formula disagree")
    out.append("B1|the_two_routes_to_the_multiplicities_agree=YES|truncation=%d" % TRUNCATION)
    first_failure = None
    for m in range(1, LEVELS_CHECKED+1):
        low, high = band_of_level(c, m)
        sig = required_sigma(c, m)
        fact = factorial(m)
        need(rle(sig, (fact, 1)), "the factorial does not cover the band at level %d" % m)
        need(rlt((fact-1, 1), sig), "the band at level %d is looser than a factorial" % m)
        need(rle(low, high), "the band is inverted at level %d" % m)
        holds = rle(sig, (SIGMA_REVIEW_106, 1))
        if not holds and first_failure is None:
            first_failure = m
        out.append("B1|level=%d|sigma_required_x10^6=%d|factorial=%d|sigma_2_of_review_106_suffices=%s"
                   % (m, scaled(sig, REPORT), fact, "YES" if holds else "NO"))
    need(first_failure == 3, "SIGMA = 2 fails at a level other than three")
    out.append("B1|sigma_2_of_review_106_first_fails_at_level=%d|correct_width_at_level_m=m_FACTORIAL"
               % first_failure)
    return c


# ------------------------------------------------- B2: the levels stop at six

def levels_separate(c, m):
    """band m sits clear of band m+1: the top of band m+1 is below the bottom of band m."""
    low_m, _ = band_of_level(c, m)
    _, high_next = band_of_level(c, m+1)
    return rlt(high_next, low_m)


def b2_level_wall(c, out):
    first_overlap = None
    for m in range(1, LEVELS_CHECKED):
        clear = levels_separate(c, m)
        shorthand = factorial(m)*COUPLING[0] < COUPLING[1]
        need(clear == shorthand, "the exact band test and m! beta < 1 disagree at level %d" % m)
        if not clear and first_overlap is None:
            first_overlap = m
        out.append("B2|level=%d|m_factorial_times_beta_x10^6=%d|bands_separate=%s"
                   % (m, factorial(m)*COUPLING[0]*REPORT//COUPLING[1], "YES" if clear else "NO"))
    need(first_overlap == 6, "the bands first overlap at a level other than six")
    need(factorial(5)*COUPLING[0] < COUPLING[1], "level five does not separate")
    need(factorial(6)*COUPLING[0] >= COUPLING[1], "level six separates after all")
    out.append("B2|bands_first_overlap_at_level=%d|beta=%d/%d|grading_available_up_to_level=%d"
               % (first_overlap, COUPLING[0], COUPLING[1], first_overlap-1))
    need_d = factorial(SLICE)
    digits = len(str(need_d))
    out.append("B2|levels_of_the_slice=%d|coupling_needed_to_separate_them=below_1/%d_factorial"
               "|denominator_decimal_digits=%d" % (SLICE, SLICE, digits))
    out.append("B2|theorem_S_level_sum_above_level_five=OPEN_NO_REPLACEMENT_SUPPLIED_HERE")
    return first_overlap


# ------------------------------------------------- B3: Lemma V1 at the honest band

def single_eps_allowance(bn, bd, sigma, m, cap):
    """largest c M eps with sigma beta (1 + c M eps) < 1 - c m eps, BOTH moving together.

    Clearing denominators: c M eps < M (bd - sigma bn) / (sigma bn M + m bd).  Review 116's formula,
    unchanged; only the sigma it is given changes."""
    num = cap*(bd - sigma*bn)
    den = sigma*bn*cap + m*bd
    need(den > 0, "the denominator vanished")
    need(num > 0, "the level gaps are closed before any distortion")
    return (num, den)


def b3_allowance(out):
    bn, bd = COUPLING
    table = []
    for sigma, m, label in ((SIGMA_REVIEW_106, LEVELS, "review_106_and_116"),
                            (factorial(3), 3, "honest_at_level_3"),
                            (factorial(4), 4, "honest_at_level_4"),
                            (factorial(5), 5, "honest_at_level_5")):
        need(sigma*bn < bd, "the band condition already fails at sigma = %d" % sigma)
        a = single_eps_allowance(bn, bd, sigma, m, SLICE)
        gain = (a[0]*GAIN_BASE[1], a[1]*GAIN_BASE[0])
        table.append((sigma, m, a, gain))
        out.append("B3|sigma=%d|m=%d|allowance_x10^6=%d|gain_over_%d/%d=%d|%s"
                   % (sigma, m, scaled(a, REPORT), GAIN_BASE[0], GAIN_BASE[1],
                      scaled(gain, 1), label))
    for i in range(1, len(table)):
        need(rlt(table[i][2], table[i-1][2]), "the allowance does not fall as the band widens")
    need(scaled(table[0][3], 1) == 77, "Review 116's gain is not the 77 it published")
    need(scaled(table[2][3], 1) == 19, "the honest gain at level four is not 19")
    out.append("B3|review_106_factor_340=WITHDRAWN|review_116_factor_77=WITHDRAWN"
               "|honest_gain_at_the_levels_review_106_runs=%d" % scaled(table[2][3], 1))
    return table


# ------------------------------------------------- B4: W2's premise, and sqrt(N)

def slice_links(side):
    """the links of a periodic spatial slice of side `side`: (site, direction)."""
    out = []
    for x in range(side):
        for y in range(side):
            for z in range(side):
                for d in range(3):
                    out.append(((x, y, z), d))
    return out


def slice_plaquettes(side):
    """the spatial plaquettes, each as the frozenset of its four links."""
    step = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    out = []
    for x in range(side):
        for y in range(side):
            for z in range(side):
                site = (x, y, z)
                for mu in range(3):
                    for nu in range(mu+1, 3):
                        a = site
                        b = tuple((site[i] + step[mu][i]) % side for i in range(3))
                        c = tuple((site[i] + step[nu][i]) % side for i in range(3))
                        quad = frozenset([(a, mu), (b, nu), (c, mu), (a, nu)])
                        need(len(quad) == PLAQ_LINKS, "a plaquette does not have four distinct links")
                        out.append(quad)
    return out


def b4_volume(out):
    for side in SIDES:
        links = slice_links(side)
        plaqs = slice_plaquettes(side)
        n = 3*side*side*side
        need(len(links) == n, "the link count is wrong at side %d" % side)
        need(len(plaqs) == n, "the plaquette count is wrong at side %d" % side)
        incidence = {}
        for q in plaqs:
            for l in q:
                incidence[l] = incidence.get(l, 0) + 1
        need(set(incidence.values()) == {PLAQ_LINKS}, "a link is not in four plaquettes at side %d" % side)
        distinct = len(set(plaqs))
        need(distinct == n, "two plaquettes carry the same link quadruple at side %d" % side)
        smallest_c = 1
        while raised(PLAQ_LINKS*smallest_c, 2) < n:
            smallest_c += 1
        need(smallest_c == side, "the forced constant is not the side at side %d" % side)
        out.append("B4|side=%d|N=%d|distinct_level_4_images=%d|norm_squared_over_eps2_beta4=%d"
                   "|smallest_c_with_(4c)^2>=N=%d" % (side, n, distinct, n, smallest_c))
    side = SLICE_SIDE
    links = slice_links(side)
    plaqs = slice_plaquettes(side)
    excited = {links[0]}
    untouched = [q for q in plaqs if not (q & excited)]
    need(len(untouched) == 188, "the untouched count on the side-4 slice is not 188")
    need(len(plaqs) - len(untouched) == PLAQ_LINKS, "the touching count is not four")
    out.append("B4|side=%d|excited_links=1|plaquettes_touching_no_excited_link=%d"
               "|each_still_raises_the_level_by=%d|W2_premise_acts_as_the_identity=FALSE"
               % (side, len(untouched), PLAQ_LINKS))
    vacuum_untouched = [q for q in plaqs if not (q & set())]
    need(len(vacuum_untouched) == len(plaqs), "the vacuum has a touched plaquette")
    out.append("B4|at_the_vacuum_W2_reads_at_most_0_terms_act|terms_that_do_act=%d|W2_at_m=0=FALSE"
               % len(plaqs))
    out.append("B4|incidence_count_of_review_107=TRUE_AND_PURE_GEOMETRY"
               "|step_from_incidence_to_terms_that_act=NOT_PROVED_IN_REVIEW_107")
    out.append("B4|constant_of_A2_carries_the_volume_as=SQUARE_ROOT_OF_N"
               "|review_107_claim_volume_free=WITHDRAWN")


# ------------------------------------------------- B5: the withdrawal

def b5_withdrawal(out):
    closed_by_117 = 1
    serious_in_the_findings = 6
    remaining = serious_in_the_findings - closed_by_117
    need(remaining == 5, "the arithmetic of the withdrawal is wrong")
    out.append("B5|review_117_receipt_last_of_the_audit_open_items=WITHDRAWN"
               "|serious_items_in_the_findings_on_105_106_107=%d|closed_by_review_117=%d|remaining=%d"
               % (serious_in_the_findings, closed_by_117, remaining))
    out.append("B5|remaining_addressed_by=REVIEW_118_B1_B2_B3_B4,REVIEW_119_C1_C2_C3_C4_C5,REVIEW_120_D1_D2_D3")


# ------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_band_width_constant():
    """claiming a constant band width: the factorial test at level three must reject it."""
    _, c = ratios(COUPLING[0], COUPLING[1], LEVELS_CHECKED, TRUNCATION)
    sig = required_sigma(c, 3)
    need(rle(sig, (SIGMA_REVIEW_106, 1)), "a constant band width covers level three")


def control_single_part_not_the_minimum():
    """claiming the spread partition is the minimiser: level three must reject it."""
    _, c = ratios(COUPLING[0], COUPLING[1], LEVELS_CHECKED, TRUNCATION)
    m = 3
    wrong_low = partition_value(c, tuple([1]*m))
    for parts in partitions(m):
        v = partition_value(c, parts)
        need(rle(wrong_low, v), "a partition falls below the spread partition")


def control_levels_separate_everywhere():
    """claiming the bands separate at every level: level six must reject it."""
    _, c = ratios(COUPLING[0], COUPLING[1], LEVELS_CHECKED, TRUNCATION)
    for m in range(1, LEVELS_CHECKED):
        need(levels_separate(c, m), "the bands overlap at level %d" % m)


def control_allowance_unchanged_by_the_band():
    """claiming the allowance does not move with sigma: the fall test must reject it."""
    bn, bd = COUPLING
    a2 = single_eps_allowance(bn, bd, SIGMA_REVIEW_106, LEVELS, SLICE)
    a24 = single_eps_allowance(bn, bd, factorial(4), 4, SLICE)
    need(rle(a2, a24), "the allowance falls when the band widens")


def control_volume_free_constant():
    """claiming a constant c = 1 covers (A2) at every side: side 2 must reject it."""
    for side in SIDES:
        n = 3*side*side*side
        need(raised(PLAQ_LINKS*1, 2) >= n, "a constant c = 1 does not cover side %d" % side)


def control_plaquettes_untouched_act_as_identity():
    """claiming the untouched plaquettes do nothing: the side-4 count must reject it."""
    side = SLICE_SIDE
    links = slice_links(side)
    plaqs = slice_plaquettes(side)
    excited = {links[0]}
    untouched = [q for q in plaqs if not (q & excited)]
    need(len(untouched) == 0, "some plaquette touches no excited link and still acts")


def control_distinct_quadruples_collide():
    """claiming two plaquettes share a link quadruple: the side-4 slice must reject it."""
    plaqs = slice_plaquettes(SLICE_SIDE)
    need(len(set(plaqs)) < len(plaqs), "every plaquette carries its own link quadruple")


def control_withdrawal_arithmetic():
    """claiming Review 117 closed them all: the remaining count must reject it."""
    need(6 - 1 == 0, "Review 117 did not close every serious item")


CONTROLS = (
    ("BAND_WIDTH_CONSTANT", control_band_width_constant),
    ("SINGLE_PART_NOT_THE_MINIMUM", control_single_part_not_the_minimum),
    ("LEVELS_SEPARATE_EVERYWHERE", control_levels_separate_everywhere),
    ("ALLOWANCE_UNCHANGED_BY_THE_BAND", control_allowance_unchanged_by_the_band),
    ("VOLUME_FREE_CONSTANT", control_volume_free_constant),
    ("PLAQUETTES_UNTOUCHED_ACT_AS_IDENTITY", control_plaquettes_untouched_act_as_identity),
    ("DISTINCT_QUADRUPLES_COLLIDE", control_distinct_quadruples_collide),
    ("WITHDRAWAL_ARITHMETIC", control_withdrawal_arithmetic),
)


def main():
    out = []
    out.append("REVIEW118|seed=%d|coupling=%d/%d|truncation=%d|levels_checked=%d"
               % (SEED, COUPLING[0], COUPLING[1], TRUNCATION, LEVELS_CHECKED))
    c = b1_band_width(out)
    b2_level_wall(c, out)
    b3_allowance(out)
    b4_volume(out)
    b5_withdrawal(out)
    rejected = 0
    for name, f in CONTROLS:
        ok = rejects(f)
        need(ok, "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW118|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW118|band_width=M_FACTORIAL|bands_overlap_from_level=6"
               "|honest_gain=19|volume_in_A2=SQRT_N|review_117_closing_claim=WITHDRAWN")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
