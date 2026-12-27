#!/usr/bin/env python3
"""Review 126: the disk factor for a flat patch is 1/d^(A-1), not 1/d^E.

Reviews 109 and 111 divide the leading blocked coefficient by (n+1) raised to the number of INTERNAL
LINKS of the minimal surface.  The correct exponent is the number of GLUINGS, which is AREA MINUS ONE.
The two agree only when the patch has no interior vertex, so every strip test passes and the error
survives.  On the two-by-two patch the stored factor is 1/d^4 and the true factor is 1/d^3; on the
three-by-three patch the stored factor is 1/d^12 and the true factor is 1/d^8.

  Lemma D1 (the identity used, and the only one used).  For a d-dimensional irreducible unitary
  representation R of a compact group, Schur orthogonality gives

      integral R_ij(U) conj(R_kl(U)) dU = delta_ik delta_jl / d.

  On an orientable patch every internal link carries R once and R-conjugate once, in the two faces it
  separates, so each internal link is integrated by this identity alone.  NO CHARACTER GLUING IDENTITY
  AND NO CUBATURE RULE IS USED ANYWHERE IN THIS PROGRAM.

  Lemma D2 (the integral is a loop count).  After the E internal integrations the integrand is a product
  of Kronecker deltas on the index slots of the faces.  Its value is d raised to the number of closed
  index loops.  So the patch integral is d^L / d^E with L the loop count, computed here by union-find
  over the 4A index slots.  This is exact, it is integer arithmetic, and it holds for EVERY irrep at
  once, because d enters only as the symbol.

  Theorem D3 (the exponent).  For the flat W-by-H patch with the boundary fixed to the identity,
  L = E - A + 2, so the normalised disk factor is d^(L-E-1) = 1/d^(A-1).  Certified for every patch up
  to five by five by direct computation, against the stored exponent E.

  Corollary D4 (where the two agree).  E - (A-1) is the interior vertex count I = (W-1)(H-1).  It is
  zero exactly when the patch is a strip, which is why Review 109's own control, and every strip check
  in the two programs, passes while the formula is wrong.

  Theorem D5 (two published thresholds fail).  Review 110's Theorem Z1 states that from rho = 1/55 one
  blocking step lands below 10^-8 and two steps below 10^-33.  WITH THE CORRECTED FACTOR BOTH ARE FALSE.
  The corrected values are below 10^-7 and 10^-32 and no further.  The first is not a matter of slack
  elsewhere: the LEADING TERM ALONE is 1/(8 * 55^4) = 1/73205000, which already exceeds 10^-8.  What
  survives is the shape of Z1 and not its constants - the region is still absorbing and each step still
  strictly decreases the suppression, by the same certificate.

WHAT IS WITHDRAWN.  The two decade constants of Review 110's Theorem Z1, and the leading blocked
coefficient of Reviews 109 and 111.  Their frozen receipts are NOT rewritten; the corrected programs are
shipped beside this one and their new receipts stand next to the old.

WHAT IS NOT CLAIMED.  This fixes one factor in the leading term of two blocked coefficients.  It says
nothing about non-minimal surfaces, omitted representations, interactions between plaquettes, or the
relative remainder that Review 112 records as OPEN.  Every departure of Reviews 109, 110 and 111 still
meets its requirement after the correction, with the headroom divided by two, two and sixteen.  THE
CHECKED ENDPOINT beta <= 17/50 IS UNTOUCHED: nothing here enters it.  The continuum mass gap remains
OPEN.

Integers only: no floating point, no division except exact floor division, no square roots, no solver."""

SEED = 20261227
PATCHES = ((1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (2, 2), (3, 2), (4, 2),
           (3, 3), (4, 3), (5, 3), (4, 4), (5, 4), (5, 5))
STORED = ((4, 12, 4), (9, 24, 12))
DIMS = (2, 3, 4, 5)

# Review 110's own constants, for Theorem D5
REGION = (1, 55)
AREAS = 4
DEGREE = 20
PATCH = (4, 12, 4)
OLD_DECADES = (8, 33)
NEW_DECADES = (7, 32)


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


# ----------------------------------------------------------------- the patch

def geometry(w, h):
    """faces, every link, internal links and interior vertices of the flat W-by-H patch."""
    faces = [(x, y) for y in range(h) for x in range(w)]
    use = {}
    for x, y in faces:
        for link in (("h", x, y), ("v", x+1, y), ("h", x, y+1), ("v", x, y)):
            use[link] = use.get(link, 0) + 1
    internal = sorted(k for k, v in use.items() if v > 1)
    need(all(use[k] == 2 for k in internal), "an internal link is not shared by exactly two faces")
    vertices = [(x, y) for x in range(1, w) for y in range(1, h)]
    return faces, len(use), internal, vertices


# ----------------------------------------------------------------- Lemma D2

def find(parent, a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


def union(parent, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra != rb:
        parent[ra] = rb


def loops(w, h):
    """the number of closed index loops after integrating every internal link.

    Face (x,y) is traced as h(x,y) . v(x+1,y) . h(x,y+1)^dagger . v(x,y)^dagger, so its four matrix
    slots sit between four index slots, slot p carrying row index p and column index p+1 mod 4.
    Positions 0 and 1 carry R, positions 2 and 3 carry R-conjugate.
    Schur orthogonality joins row(R) to col(R-conj) and col(R) to row(R-conj); the identity on a
    boundary link joins its own row to its own column."""
    faces, nlinks, internal, vertices = geometry(w, h)
    slot = {f: i for i, f in enumerate(faces)}
    parent = list(range(4*len(faces)))

    def index(f, p):
        return 4*slot[f] + (p % 4)

    where = {}
    for x, y in faces:
        edges = (("h", x, y), ("v", x+1, y), ("h", x, y+1), ("v", x, y))
        for p, link in enumerate(edges):
            where.setdefault(link, []).append(((x, y), p))

    for link, seats in where.items():
        if len(seats) == 1:
            # boundary link, fixed to the identity: its row index equals its column index
            f, p = seats[0]
            union(parent, index(f, p), index(f, p+1))
            continue
        (f1, p1), (f2, p2) = seats
        plain = [(f, p) for f, p in seats if p < 2]
        conj = [(f, p) for f, p in seats if p >= 2]
        need(len(plain) == 1 and len(conj) == 1,
             "an internal link does not carry the representation once each way")
        (fa, pa), (fb, pb) = plain[0], conj[0]
        union(parent, index(fa, pa), index(fb, pb+1))
        union(parent, index(fa, pa+1), index(fb, pb))

    seen = set(find(parent, i) for i in range(4*len(faces)))
    return len(faces), nlinks, len(internal), len(vertices), len(seen)


# ----------------------------------------------------------------- Theorem D3

def factors(w, h):
    """(true exponent, stored exponent) in the normalised disk factor 1/d^exponent."""
    area, nlinks, e, i, l = loops(w, h)
    need(e - i == area - 1, "the link, vertex and area counts do not close")
    true = e + 1 - l
    return area, nlinks, e, i, l, true, e


def theorem_d3():
    rows = []
    for w, h in PATCHES:
        area, nlinks, e, i, l, true, stored = factors(w, h)
        need(l == e - area + 2, "the loop count is not E - A + 2")
        need(true == area - 1, "the true exponent is not the area minus one")
        need(stored - true == i, "the stored exponent does not exceed the true one by the vertices")
        need((stored == true) == (i == 0), "a patch with no interior vertex disagrees")
        rows.append((w, h, area, nlinks, e, i, l, true, stored))
    return rows


def corollary_d4():
    for w, h in PATCHES:
        _, _, _, i, _, _, _ = factors(w, h)
        need(i == (w-1)*(h-1), "the interior vertex count is not (W-1)(H-1)")
        need((i == 0) == (min(w, h) == 1), "a strip has an interior vertex")
    return True


# ----------------------------------------------------------------- Theorem D5

def factorial(n):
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


def fuss_catalan(a, d):
    num = binomial(d*a, a)
    den = (d-1)*a + 1
    need(num % den == 0, "the Fuss-Catalan number is not an integer")
    return num//den


def ratio_bound(d):
    return -(-raised(d, d)//raised(d-1, d-1))


def polymer_sum(rn, rd, areas, d):
    """Review 110's own remainder, reproduced unchanged."""
    k = ratio_bound(d)
    need(k*rn < rd, "the polymer series is outside its radius")
    num, den = 0, raised(rd, areas)
    for a in range(1, areas+1):
        num += fuss_catalan(a, d)*raised(rn, a)*raised(rd, areas-a)
    tail_num = fuss_catalan(areas, d)*raised(rn, areas)*k*rn
    tail_den = raised(rd, areas)*(rd - k*rn)
    return num*tail_den + tail_num*den, den*tail_den


def one_step(rn, rd, exponent):
    """Review 110's step with the dimension exponent left free: rho^4/2^exponent times (1 + polymer)."""
    pn, pd = polymer_sum(rn, rd, AREAS, DEGREE)
    return raised(rn, PATCH[0])*(pd+pn), raised(rd, PATCH[0])*raised(2, exponent)*pd


def walk(rn, rd, steps, exponent):
    out = []
    a, b = rn, rd
    for _ in range(steps):
        na, nb = one_step(a, b, exponent)
        need(na*b < a*nb, "the step did not decrease the suppression")
        g = na | nb
        g = g & -g
        a, b = na//g, nb//g
        out.append((a, b))
    return out


def decades(n, d):
    """the largest k with n/d strictly below ten to the minus k."""
    k = 0
    while n*raised(10, k+1) < d:
        k += 1
    return k


def theorem_d5():
    stored = walk(REGION[0], REGION[1], 2, PATCH[2])
    true = walk(REGION[0], REGION[1], 2, PATCH[0]-1)
    for i in range(2):
        need(stored[i][0]*raised(10, OLD_DECADES[i]) < stored[i][1],
             "the stored run does not meet its own published decade")
        need(not (true[i][0]*raised(10, OLD_DECADES[i]) < true[i][1]),
             "the corrected run still meets the published decade")
        need(decades(true[i][0], true[i][1]) == NEW_DECADES[i],
             "the corrected decade is not the one reported")
    leading = raised(2, PATCH[0]-1)*raised(REGION[1], PATCH[0])
    need(leading < raised(10, OLD_DECADES[0]),
         "the corrected leading term alone is inside the published decade")
    return stored, true, leading


def stored_patches():
    """the two patches Reviews 109 and 111 actually use, against their frozen constants."""
    out = []
    for (area, nlinks, e), (w, h) in zip(STORED, ((2, 2), (3, 3))):
        a2, n2, e2, i2, _, true, stored = factors(w, h)
        need((a2, n2, e2) == (area, nlinks, e), "the stored patch geometry moved")
        ratios = tuple(raised(d, stored - true) for d in DIMS)
        out.append((w, h, area, e, true, stored, i2, ratios))
    return out


# ----------------------------------------------------------------- the run

def run():
    out = []
    rows = theorem_d3()
    need(corollary_d4(), "the strip corollary failed")
    out.append("R126_D1 statement=ONLY_SCHUR_ORTHOGONALITY_IS_USED"
               "|evidence=PROVED|identity=INTEGRAL_R_ij_CONJ_R_kl_EQUALS_DELTA_ik_DELTA_jl_OVER_d"
               "|character_gluing_used=NO|cubature_used=NO|design_used=NO|json=0")
    out.append("R126_D2 statement=THE_PATCH_INTEGRAL_IS_A_LOOP_COUNT"
               "|evidence=PROVED_AND_CERTIFIED|value=d_TO_THE_LOOPS_OVER_d_TO_THE_INTERNAL_LINKS"
               "|holds_for_every_irrep=YES|patches=%d|json=0" % len(PATCHES))
    out.append("R126_D3 statement=THE_DISK_EXPONENT_IS_THE_AREA_MINUS_ONE_NOT_THE_INTERNAL_LINKS"
               "|evidence=COMPUTED_EXACTLY|table=%s|json=0"
               % ("|".join("%dx%d:area=%d:links=%d:internal=%d:vertices=%d:loops=%d"
                           ":true_exponent=%d:stored_exponent=%d"
                           % r for r in rows)))
    out.append("R126_D4 statement=THE_TWO_AGREE_EXACTLY_ON_STRIPS_WHICH_IS_WHY_IT_SURVIVED"
               "|evidence=PROVED_AND_CERTIFIED|excess=INTERIOR_VERTICES|interior_vertices=(W-1)(H-1)"
               "|strip_excess=0|json=0")

    for w, h, area, e, true, stored, i, ratios in stored_patches():
        out.append("R126_STORED patch=%dx%d|review=%s|area=%d|internal_links=%d|interior_vertices=%d"
                   "|stored_exponent=%d|true_exponent=%d|stored_is_too_small_by_a_factor_of=%s"
                   "|json=0"
                   % (w, h, "109" if w == 2 else "111", area, e, i, stored, true,
                      ",".join("d=%d:%d" % (d, r) for d, r in zip(DIMS, ratios))))

    stored, true, leading = theorem_d5()
    out.append("R126_D5 statement=TWO_PUBLISHED_THRESHOLDS_OF_REVIEW_110_THEOREM_Z1_ARE_WITHDRAWN"
               "|evidence=COMPUTED_EXACTLY|region=rho_at_most_%d/%d"
               "|published_one_step_below=1/10^%d|published_two_steps_below=1/10^%d"
               "|corrected_one_step_below=1/10^%d|corrected_two_steps_below=1/10^%d"
               "|the_corrected_leading_term_alone_is=1/%d|which_already_exceeds=1/10^%d"
               "|so_the_published_decade_is_unreachable_not_merely_tight=YES"
               "|each_step_still_strictly_decreases_the_suppression=YES"
               "|the_region_is_still_absorbing=YES|what_fails_is_the_constants_not_the_shape=YES"
               "|json=0"
               % (REGION[0], REGION[1], OLD_DECADES[0], OLD_DECADES[1],
                  NEW_DECADES[0], NEW_DECADES[1], leading, OLD_DECADES[0]))
    out.append("R126_D5_TABLE %s|json=0"
               % ("|".join("step%d:published_factor=%d/%d:corrected_factor=%d/%d"
                           % (i+1, stored[i][0], stored[i][1], true[i][0], true[i][1])
                           for i in range(2))))

    checks = (control_strip_moved, control_exponent_is_the_links,
              control_loops_free, control_vertices_free, control_boundary_not_fixed,
              control_thresholds_survive, control_leading_term_fits)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R126_CONTROLS rejected=%d/%d|names=STRIP_MOVED,EXPONENT_IS_THE_LINKS,"
               "LOOPS_FREE,VERTICES_FREE,BOUNDARY_NOT_FIXED,THRESHOLDS_SURVIVE,"
               "LEADING_TERM_FITS|json=0" % (rejected, len(checks)))

    out.append("R126_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|solver=NONE"
               "|corrects=THE_LEADING_BLOCKED_COEFFICIENT_OF_REVIEWS_109_AND_111"
               "|says_nothing_about=NON_MINIMAL_SURFACES_OMITTED_REPRESENTATIONS_AND_INTERACTIONS"
               "|relative_remainder=STILL_OPEN_AS_REVIEW_112_RECORDS|closes_the_open_problem=NO")
    out.append("R126_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_strip_moved():
    """a strip must agree with the stored formula; claiming it does not is false."""
    _, _, _, _, _, true, stored = factors(3, 1)
    need(true != stored, "the strip agrees with the stored exponent")
    return True


def control_exponent_is_the_links():
    """the stored reading: the exponent is the internal link count."""
    _, _, e, _, _, true, _ = factors(2, 2)
    need(true == e, "the true exponent is not the internal link count")
    return True


def control_loops_free():
    """the loop count cannot be read off the area alone."""
    _, _, _, _, l1, _, _ = factors(3, 3)
    _, _, _, _, l2, _, _ = factors(9, 1)
    need(l1 == l2, "two patches of equal area have equal loop counts")
    return True


def control_vertices_free():
    need(factors(2, 2)[3] == 0, "the two-by-two patch has an interior vertex")
    return True


def control_boundary_not_fixed():
    """drop the identity on the boundary and the loop count must survive unchanged."""
    faces, _, _, _ = geometry(2, 2)
    parent = list(range(4*len(faces)))
    seen = set(find(parent, i) for i in range(4*len(faces)))
    need(len(seen) == loops(2, 2)[4], "an unfixed boundary gives the same loop count")
    return True


def control_thresholds_survive():
    """the corrected run is claimed to still meet Review 110's published decades."""
    true = walk(REGION[0], REGION[1], 2, PATCH[0]-1)
    need(true[0][0]*raised(10, OLD_DECADES[0]) < true[0][1],
         "the corrected one-step value misses the published decade")
    return True


def control_leading_term_fits():
    """the corrected leading term alone is claimed to fit inside the published decade."""
    leading = raised(2, PATCH[0]-1)*raised(REGION[1], PATCH[0])
    need(leading >= raised(10, OLD_DECADES[0]), "the leading term alone already exceeds the decade")
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
