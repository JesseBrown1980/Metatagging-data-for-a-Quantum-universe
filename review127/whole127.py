#!/usr/bin/env python3
"""Review 127, part two: the whole blocked weight at strong coupling, a limit on Review 112, and errata.

The written argument is docs/REVIEW127.md.  This program certifies its arithmetic and nothing more.
Conventions: weight exp(b chi_1), b = beta/2, straight decimation by B links, boxes (TB, 4B, 4B, 4B).

  Theorem S.  For b <= 1/54 and b <= 1/30, B = 2 and 3, T = 2 and 4, the blocked weight W_T is within the
  stated relative error of the product D_T of corrected disk densities, UNIFORMLY in the coarse links and
  with every representation, surface and interaction kept.  The box number e(2B) is bounded as stated.

  Theorem N.  The relative form of the remainder that Reviews 109 to 111 use cannot hold for every
  representation of the real coarse plaquette.  At b = 1/55, B = 2, on the 4 x 8^3 lattice, the coefficient
  at n = 2^34 is more than 2.9 times the disk value, and Review 110 allows 1.152.

  Errata E.  Corrections to Review 126.

WHAT IS NOT CLAIMED.  Theorem S covers beta <= 1/15, INSIDE the checked range beta <= 17/50, so no endpoint
moves.  It does not prove either decade constant of Review 110's Theorem Z1.  Theorem N leaves the sixteen
representations in use undecided.
The proofs are written by an AI and read by an AI.  THE CONTINUUM MASS GAP REMAINS OPEN.

Integers only: no floating point, no division except exact floor division, no square roots, no solver."""

UNIT = 10**12
COUNTS = {2: ((4, 1), (6, 4), (8, 20), (9, 24)), 3: ((6, 4), (9, 1))}      # enum127.hbp, R127_G1
PREFIX = {2: 2066508, 3: 1974692}
CASES = ((54, 37), (30, 17))
ROWS = ((109, 2, (1000, 500, 439, 200, 100)), (110, 2, (55, 60, 80, 120, 200, 439)),
        (111, 3, (60, 80, 120, 200, 439, 1000)))
REGISTERED = (359, 10000)
ONE_STEP = (48222192390625, 3064871461641601562500)                        # disk126.hbp, R126_D5_TABLE
SLICE, LABEL, INVERSE = 3*8*8*8, 34, 55
OLD_CAP, NEW_CAP = (3436565, 16000000), (3244683, 16000000)
R108 = (3, 14, 205, 504, 1635, 9131)
R109 = (510305516049633, 16680662966416408, 32164623268260851, 1747263265591303178,
        65178265168143005805)                                             # four109c.hbp


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


# ------------------------------------------------------- exact fractions as integer pairs

def cut(n, d):
    need(d > 0, "a denominator is not positive")
    a, b = abs(n), d
    while b:
        a, b = b, a % b
    return n//a, d//a


def add(*xs):
    n, d = 0, 1
    for x in xs:
        n, d = cut(n*x[1] + x[0]*d, d*x[1])
    return n, d


def mul(*xs):
    n, d = 1, 1
    for x in xs:
        n, d = cut(n*x[0], d*x[1])
    return n, d


def less(x):
    """1 - x"""
    return cut(x[1]-x[0], x[1])


def over(x, y):
    need(y[0] > 0, "division by a number that is not positive")
    return cut(x[0]*y[1], x[1]*y[0])


def power(x, k):
    return x[0]**k, x[1]**k


def le(x, y):
    return x[0]*y[1] <= y[0]*x[1]


def lt(x, y):
    return x[0]*y[1] < y[0]*x[1]


def ceil(x, unit):
    return -(-x[0]*unit//x[1])


# ------------------------------------------------------- Theorem S

def prefixes(counts):
    """H_1 = 1, H_(m+1) = 5 H_m + (8m-5) C_m: ways to grow a set to ten faces through one face."""
    h, c = 1, dict(counts)
    for m in range(1, 10):
        h = 5*h + (8*m-5)*c.get(m, 0)
    return h


def norms(b):
    """upper bounds on the L2, L4 and L6 norms of the normalised weight minus one."""
    q2 = over(b, less(mul((2, 1), b)))
    half = mul(b, (1, 2))
    return q2, mul(q2, add((119, 100), half)), mul(q2, add((131, 100), half))


def theorem_s(block, inverse, occupation):
    b, p = (1, inverse), (1, occupation)
    q2, q4, q6 = norms(b)
    area = block*block
    delta = mul(power(q2, area), (1, 2**(area-2)))
    need(lt(delta, (1, 1)), "the disk density could vanish")
    lift = over((1, 1), power(less(delta), 4))
    for q, h in ((q2, 8), (q4, 4), (q6, 1)):
        need(le(mul(q, lift), mul(p, power(less(p), h))), "an activity is not dominated")
    x = mul(q6, lift)
    small = add(*[mul((c, m), power(x, m)) for m, c in COUNTS[block] if m != area])
    large = mul((prefixes(COUNTS[block]), 10), power(p, 10))
    u = mul((6*4*64*block**4, 1), add(small, large))
    need(lt(mul((2, 1), u), (1, 1)), "the expansion is not under control")
    relative = over(u, less(u))
    box = mul((2, 1), add(over(u, less(mul((2, 1), u))), mul((6*4*64, 1), over(delta, less(delta)))))
    return relative, box


# ------------------------------------------------------- Theorem N

def lower_ratio(label):
    """(n+1)^2 b^6 / 256 * 3^(-15), below the true ratio because e < 3 and the exponent is below 15."""
    need((28*SLICE+3) < 15*INVERSE*INVERSE, "the exponent is not below fifteen")
    return cut((label+1)**2, 256*INVERSE**6*3**15)


def allowance():
    b = (1, INVERSE)
    return add((1, 1), b, mul((20, 1), power(b, 2)), mul((590, 1), power(b, 3)),
               over(mul((20540, 1), power(b, 4)), less(mul((54, 1), b))))


def rejects(claim):
    try:
        claim()
    except ArithmeticError:
        return True
    return False


def run():
    out = []
    need(119**4 > 2*100**4 and 131**6 > 5*100**6, "a moment constant is too small")
    for j, h in ((2, 8), (3, 4), (4, 4), (5, 1), (6, 1)):
        need(4*(6-j) <= h*j, "a boundary charge is too small")
    need(all(prefixes(COUNTS[b]) == PREFIX[b] for b in (2, 3)), "the prefix count moved")
    out.append("R127_S1 statement=THE_WHOLE_BLOCKED_WEIGHT_IS_CLOSE_TO_THE_CORRECTED_DISK_PRODUCT"
               "|evidence=WRITTEN_PROOF_WITH_CERTIFIED_ARITHMETIC|keeps=ALL_REPRESENTATIONS,ALL_SURFACES,"
               "ALL_INTERACTIONS|uniform_in_the_coarse_links=YES|ten_face_prefixes=B2:%d,B3:%d"
               "|activity_bound=INDEPENDENT_FACE_OCCUPATION|json=0" % (PREFIX[2], PREFIX[3]))
    table, value = [], {}
    for inverse, occupation in CASES:
        for block in (2, 3):
            rel, box = theorem_s(block, inverse, occupation)
            need(lt(box, REGISTERED) and lt(box, (1, 25)), "a box bound is above the registered threshold")
            value[block, inverse] = rel, box
            table.append("beta_at_most_1/%d_B%d:relative_error=%d/10^12:box_number=%d/10^12:below_359/10000=YES"
                         % (inverse//2, block, ceil(rel, UNIT), ceil(box, UNIT)))
    out.append("R127_S2_TABLE %s|json=0" % "|".join(table))
    rows = [(block, d) for _, block, ds in ROWS for d in ds]
    need(len(rows) == 17 and len(set(rows)) == 15 and all(d > 54 for _, d in rows), "a row is not covered")
    need(lt((1, 55), mul((1, 54), less((1, 2*54*54)))), "the region of Review 110 is not inside b <= 1/54")
    out.append("R127_S3 statement=EVERY_COUPLING_PROBED_BY_REVIEWS_109_TO_111_IS_COVERED"
               "|evidence=CERTIFIED|rows=17|distinct=15|largest_b=1/55|covered_to=1/54"
               "|form=ONE_BOUND_ON_THE_WHOLE_WEIGHT_NOT_ONE_PER_REPRESENTATION|json=0")
    rel = value[2, 54][0]
    times = rel[0]*ONE_STEP[1]//(rel[1]*ONE_STEP[0])
    need(times >= 100, "the bound is fine enough to test the first decade")
    out.append("R127_S4 statement=THIS_DOES_NOT_PROVE_THE_DECADES_OF_REVIEW_110"
               "|evidence=CERTIFIED|the_bound_is_larger_than_the_one_step_value_by_at_least=%d"
               "|10^-7_and_10^-32_REMAIN=CONDITIONAL_ON_THE_REMAINDER_REVIEW_112_RECORDS_AS_OPEN"
               "|second_step_input_is_not_a_plaquette_weight=NOT_COVERED"
               "|endpoint_moved=NO|1/15_is_inside=17/50|json=0" % times)

    n = 2**LABEL
    ratio, room = lower_ratio(n), allowance()
    need(lt(room, ratio), "the detour does not exceed the allowance")
    need(not lt(room, lower_ratio(2**(LABEL-1))), "a smaller power of two already suffices")
    need(lt(lower_ratio(16), (1, 1)), "the bound decides a representation in use")
    out.append("R127_N1 statement=THE_RELATIVE_REMAINDER_CANNOT_HOLD_FOR_EVERY_REPRESENTATION"
               "|evidence=WRITTEN_PROOF_WITH_CERTIFIED_ARITHMETIC|lattice=4x8x8x8|B=2|b=1/%d|n=2^%d"
               "|true_over_disk_is_above=%d/1000|review_110_allows_at_most=%d/10^6"
               "|unbounded_in_n=YES|the_16_representations_in_use=UNDECIDED|json=0"
               % (INVERSE, LABEL, ratio[0]*1000//ratio[1], ceil(room, 10**6)))

    old = [NEW_CAP[0]*10**6//(NEW_CAP[1]*d) for d in R108]
    new = [NEW_CAP[0]*10**30//(NEW_CAP[1]*d) for d in R109]
    need(min(old+new) == min(old) == 22, "the smallest headroom of Review 117 moved")
    pair = tuple(c[0]*10**30//(c[1]*R109[-1]) for c in (OLD_CAP, NEW_CAP))
    need(pair == (3295351785, 3111354482), "the two headrooms at 1/100 moved")
    out.append("R127_E1 corrects=REVIEW_126|the_corrected_review_111_receipt_prints=rho^9_over_(n+1)^12"
               "|it_should_print=rho^9_over_(n+1)^8|its_numbers_are_right=YES|fixed_copy=sharp111d.py|json=0")
    out.append("R127_E2 corrects=REVIEW_126|claimed=ONE_LINE_CHANGED_AND_NOTHING_ELSE"
               "|also_changed=THE_PINNED_SELF_TESTS_OF_ALL_THREE_AND_THE_TWO_DECADES_OF_REVIEW_110|json=0")
    out.append("R127_E3 corrects=REVIEW_126|claimed=EVERY_STRIP_CHECK_IN_THE_THREE_PROGRAMS_PASSES"
               "|there_is_no_strip_check_in_them=YES|their_self_tests_used_the_2x2_AND_3x3_PATCHES"
               "|and_pinned_the_values_the_wrong_formula_gives=YES|json=0")
    out.append("R127_E4 corrects=REVIEW_126|claimed=REVIEW_117_SMALLEST_HEADROOM_MOVES|it_is=%d"
               "|it_comes_from=REVIEW_108|smallest_among_the_review_109_values=%d|it_moves=NO|json=0"
               % (min(old), min(new)))
    out.append("R127_E5 corrects=REVIEW_126|claimed=ALL_HEADROOM_COLUMNS_MATCH_THE_AUDIT"
               "|review_109_at_1/100=%d_AGAINST_3436565/16000000|audit=%d_AGAINST_3244683/16000000"
               "|departures_match=YES|json=0" % pair)

    names = ("OCCUPATION_ONE_NINETEENTH", "B3_IS_WITHIN_ONE_PER_CENT", "SIZE_NINE_SETS_DO_NOT_MATTER",
             "FIRST_DECADE_PROVED", "SIXTEEN_IS_ALREADY_ABOVE", "HALF_THE_REPRESENTATION_SUFFICES",
             "REVIEW_109_SETS_THE_SMALLEST_HEADROOM")
    claims = (
        lambda: theorem_s(2, 30, 19),
        lambda: need(lt(value[3, 30][0], (1, 100)), "above one per cent"),
        lambda: need(prefixes(COUNTS[2][:-1]) == PREFIX[2], "the prefix count needs size nine"),
        lambda: need(lt(rel, (1, 10**7)), "the bound is above the decade"),
        lambda: need(lt(room, lower_ratio(16)), "sixteen is below the allowance"),
        lambda: need(lt(room, lower_ratio(n//2)), "half is below the allowance"),
        lambda: need(min(new) == min(old+new), "Review 108 sets it"))
    rejected = sum(1 for c in claims if rejects(c))
    need(rejected == len(claims) == len(names), "a control did not bite")
    out.append("R127_CONTROLS rejected=%d/%d|names=%s|json=0" % (rejected, len(claims), ",".join(names)))
    out.append("R127_SCOPE integer_only=YES|written_by=AI|read_by=AI|human_review=NONE|external_review=NONE"
               "|supplied_checker_imported=NO|supplied_mutual_information_target=NOT_REGISTERED"
               "|status_change=NONE|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")
    return out


if __name__ == "__main__":
    for line in run():
        print(line)
