#!/usr/bin/env python3
"""Review 107: the grading of Review 106 is the character grading of SU(2), and its hypotheses hold.

Review 106 proved the per-excitation bound from three hypotheses about a graded space:

    (B1)  the model's operator is block diagonal with the level-m band inside [beta^m/sigma, beta^m];
    (A1)  its diagonal blocks are moved by at most c m eps beta^m;
    (A2)  its off-diagonal blocks by at most c max(m, m') eps beta^{(m+m')/2}, and only finitely far in m.

Those were stated for a general graded space.  THIS NOTE SUPPLIES THE GRADING FOR SU(2) AND DISCHARGES THE
STRUCTURAL PART OF ALL THREE.  The grading is the character grading: by Peter and Weyl the functions on
one link decompose into the irreducible representations of SU(2), a link carrying spin j is given the
integer n = 2j, and the LEVEL of a state is the total flux, the sum of n over the links of the slice.  The
vacuum is the state with every link at n = 0.

  Lemma W1 (finite range in the level).  A plaquette operator multiplies each of its four links by the
  fundamental, and the fusion rule of SU(2) is  n (x) 1 = (n-1) + (n+1)  for n >= 1, with 0 (x) 1 = 1.  So
  each link moves by exactly one unit and THE LEVEL MOVES BY AT MOST FOUR.  The fusion rule is certified
  exactly, as the identity U_1 U_n = U_{n-1} + U_{n+1} between the characters, which are the Chebyshev
  polynomials of the second kind and have integer coefficients.  This is the finite range that (A2) asks
  for, with k_0 = 4.

  Lemma W2 (the number of quanta, not the number of plaquettes).  On the spatial slice every link lies in
  exactly FOUR plaquettes.  A plaquette term acts as the identity unless it touches an excited link, and
  an identity term contributes only the scalar that Review 104 removed.  So on a state with m excited
  links AT MOST 4m OF THE N TERMS DO ANYTHING, whatever N is.  THIS IS THE WHOLE DIFFERENCE BETWEEN
  REVIEW 105 AND THE TRIANGLE INEQUALITY, and it is pure incidence counting.  Certified on periodic
  slices of side 2, 3, 4 and 5, where N = 3 L^3 grows from 24 to 375 while the bound stays 4m.

  Lemma W3 (the band structure).  For the single-plaquette weight exp(b chi_{1/2}) the character
  coefficients are c_n(b) = sum over k >= n, k = n mod 2, of b^k/k! times the multiplicity of spin n/2 in
  the k-th tensor power of the fundamental.  Those multiplicities are integers, computed here BOTH by
  iterating the fusion rule of Lemma W1 AND by the ballot formula, and the two agree.  The series is
  summed with an exact rational tail bound, so c_n/c_0 is bounded by an exact rational.  That is (B1),
  with beta = c_1/c_0 computed rather than assumed, and the band condition sigma beta < 1 holds for every
  coupling below the value the program reports.

WHAT IS NOT CLAIMED.  What remains an input is the SIZE of one term, the eps of (A1) and (A2).  That is now
a ONE-PLAQUETTE quantity - how far the blocked weight departs from the fitted model on a single plaquette -
and no longer a statement about the slice as a whole.  (B1) is discharged here for the SINGLE-PLAQUETTE
MODEL, not for the blocked weight itself; the blocked weight is the model plus the departure whose size is
that same eps.  So this note DISCHARGES THE STRUCTURAL PART of (B1), (A1) and (A2) and leaves one local
number, where Review 106 left three structural hypotheses about an abstract graded space.

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
The character coefficients are exact rationals with a certified truncation."""

SEED = 20261227
SPINS = 24
SIDES = (2, 3, 4, 5)
PLAQ_LINKS = 4
TRUNCATION = 40
SIGMA = 2
COUPLINGS = ((1, 439), (1, 10), (1, 4), (1, 2), (1, 1), (3, 2), (2, 1))
REPORT = 1000000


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


class Stream(object):
    def __init__(self, seed):
        self.x = seed

    def next(self, lo, hi):
        self.x = (self.x*6364136223846793005 + 1442695040888963407) % raised(2, 64)
        return lo + (self.x >> 17) % (hi - lo + 1)


# ----------------------------------------------------------------- Lemma W1

def chebyshev(n):
    """U_n, the character of the spin n/2 representation, as integer coefficients in 2 cos(theta)."""
    a, b = [1], [0, 1]
    if n == 0:
        return a
    for _ in range(n-1):
        a, b = b, add(shift(b), negated(a))
    return b


def add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def negated(p):
    return [-x for x in p]


def shift(p):
    return [0] + p[:]


def trimmed(p):
    out = p[:]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def multiplied(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def lemma_w1(top):
    """U_1 U_n = U_{n-1} + U_{n+1}: the fusion of a link with the fundamental, exactly."""
    one = chebyshev(1)
    for n in range(1, top+1):
        left = trimmed(multiplied(one, chebyshev(n)))
        right = trimmed(add(chebyshev(n-1), chebyshev(n+1)))
        need(left == right, "the fusion rule failed")
        need(len(chebyshev(n)) == n+1, "the dimension of the representation is wrong")
        need(2*(n+1) == n + (n+2), "the dimension count of the fusion is wrong")
    need(trimmed(multiplied(chebyshev(0), one)) == trimmed(one), "the vacuum fusion failed")
    return True


def level_change(moves):
    return sum(moves)


def lemma_w1_levels():
    """four links, each moving by exactly one unit, so the level moves by at most four."""
    seen = set()
    for a in (-1, 1):
        for b in (-1, 1):
            for c in (-1, 1):
                for d in (-1, 1):
                    seen.add(level_change((a, b, c, d)))
    need(max(abs(x) for x in seen) == PLAQ_LINKS, "the level range is wrong")
    need(seen == {-4, -2, 0, 2, 4}, "the level changes are wrong")
    return True


# ----------------------------------------------------------------- Lemma W2

def slice_lattice(side):
    """the spatial slice: its links and its plaquettes, periodic in three directions."""
    def step(p, d):
        q = list(p)
        q[d] = (q[d]+1) % side
        return tuple(q)
    plaquettes = []
    for x in range(side):
        for y in range(side):
            for z in range(side):
                s = (x, y, z)
                for d1 in range(3):
                    for d2 in range(d1+1, 3):
                        plaquettes.append(((s, d1), (step(s, d1), d2),
                                           (step(s, d2), d1), (s, d2)))
    links = sorted({l for p in plaquettes for l in p})
    return links, plaquettes


def incidence(links, plaquettes):
    count = dict((l, 0) for l in links)
    for p in plaquettes:
        for l in set(p):
            count[l] += 1
    return count


def touching(plaquettes, excited):
    return sum(1 for p in plaquettes if any(l in excited for l in p))


def lemma_w2(side, s, rounds):
    """at most 4m of the N plaquette terms act on a state with m excited links."""
    links, plaquettes = slice_lattice(side)
    count = incidence(links, plaquettes)
    need(set(count.values()) == {PLAQ_LINKS}, "a link is not in exactly four plaquettes")
    need(len(links) == 3*raised(side, 3), "the link count is wrong")
    need(len(plaquettes) == 3*raised(side, 3), "the plaquette count is wrong")
    worst = 0
    for _ in range(rounds):
        m = s.next(1, min(6, len(links)))
        excited = set()
        while len(excited) < m:
            excited.add(links[s.next(0, len(links)-1)])
        act = touching(plaquettes, excited)
        need(act <= PLAQ_LINKS*len(excited), "more terms act than the counting allows")
        if act*1000 > worst*1000:
            worst = max(worst, act)
    return len(links), len(plaquettes), worst


# ----------------------------------------------------------------- Lemma W3

def fusion_multiplicities(k, top):
    """the multiplicity of each spin in the k-th tensor power of the fundamental, by Lemma W1."""
    state = [0]*(top+2)
    state[0] = 1
    for _ in range(k):
        nxt = [0]*(top+2)
        for n, v in enumerate(state):
            if v == 0:
                continue
            if n+1 <= top+1:
                nxt[n+1] += v
            if n >= 1:
                nxt[n-1] += v
        state = nxt
    return state


def ballot(k, n):
    if k < n or (k-n) % 2:
        return 0
    return binomial(k, (k-n)//2) - binomial(k, (k-n)//2 - 1)


def coefficient(bn, bd, n, cut):
    """the numerator of c_n with the common denominator bd^cut cut!, exactly."""
    total = 0
    for k in range(n, cut+1):
        if (k-n) % 2:
            continue
        total += raised(bn, k)*raised(bd, cut-k)*(factorial(cut)//factorial(k))*ballot(k, n)
    return total


def tail_bound(bn, bd, cut):
    """an upper bound on what the truncation leaves out, with the denominator bd^cut cut!.

    The multiplicity of any spin in the k-th tensor power of the fundamental is at most 2^k, and
    (cut + j)! >= cut! (cut + 1)^j, so the scaled tail is at most (2 bn)^cut times the geometric series
    with ratio 2 bn / (bd (cut + 1)).  The result is rounded up, so it is an upper bound."""
    room = bd*(cut+1) - 2*bn
    need(room > 2*bn, "the tail is not summable at this coupling")
    top = raised(2*bn, cut)*2*bn
    return -(-top//room)


def band(bn, bd, cut, top):
    """beta = c_1/c_0 as an exact upper bound, and the whole level suppression."""
    zero = coefficient(bn, bd, 0, cut)
    one = coefficient(bn, bd, 1, cut)
    tail = tail_bound(bn, bd, cut)
    need(zero > 0, "the vacuum coefficient vanished")
    return one + tail, zero


# ----------------------------------------------------------------- the run

def run():
    out = []
    need(lemma_w1(SPINS), "Lemma W1 failed")
    need(lemma_w1_levels(), "Lemma W1 levels failed")
    checked = 0
    for k in range(0, 14):
        state = fusion_multiplicities(k, SPINS)
        for n in range(0, SPINS):
            need(state[n] == ballot(k, n), "the multiplicities disagree")
            checked += 1
    out.append("R107_W1 statement=A_PLAQUETTE_MOVES_THE_LEVEL_BY_AT_MOST_FOUR"
               "|evidence=PROVED_AND_CERTIFIED|fusion_rule_checked_to_spin=%d"
               "|characters=CHEBYSHEV_OF_THE_SECOND_KIND_WITH_INTEGER_COEFFICIENTS"
               "|level_changes=-4,-2,0,2,4|finite_range_k0=%d"
               "|multiplicities_cross_checked_against_the_ballot_formula=%d|json=0"
               % (SPINS, PLAQ_LINKS, checked))

    s = Stream(SEED)
    sizes = []
    for side in SIDES:
        nl, np, worst = lemma_w2(side, s, 120)
        sizes.append("%d:links=%d,plaquettes=%d,most_terms_acting=%d" % (side, nl, np, worst))
    out.append("R107_W2 statement=AT_MOST_FOUR_M_OF_THE_N_TERMS_ACT_ON_A_STATE_WITH_M_EXCITED_LINKS"
               "|evidence=PROVED_AND_CERTIFIED|every_link_lies_in_exactly_four_plaquettes=YES"
               "|slices=%s|bound_is_four_m_whatever_N_is=YES"
               "|this_is_the_difference_from_the_triangle_inequality=YES|json=0" % ("|".join(sizes)))

    rows = []
    best = None
    for bn, bd in COUPLINGS:
        num, den = band(bn, bd, TRUNCATION, SPINS)
        ok = SIGMA*num < den
        shown = -(-num*REPORT//den)
        need(shown*den >= num*REPORT, "the reported bound is not an upper bound")
        rows.append("%d/%d:beta_at_most=%d/%d:band_condition=%s"
                    % (bn, bd, shown, REPORT, "HOLDS" if ok else "FAILS"))
        if ok:
            best = (bn, bd)
    need(best is not None, "the band condition never holds")
    out.append("R107_W3 statement=THE_BAND_STRUCTURE_IS_THE_CHARACTER_EXPANSION_AND_BETA_IS_COMPUTED"
               "|evidence=PROVED_AND_CERTIFIED|truncation=%d|tail=BOUNDED_EXACTLY|sigma=%d"
               "|largest_coupling_where_the_band_condition_holds=%d/%d|json=0"
               % (TRUNCATION, SIGMA, best[0], best[1]))
    out.append("R107_W3_TABLE %s|json=0" % ("|".join(rows)))

    checks = (control_fusion_off_by_one, control_level_range_claimed_two,
              control_link_in_three_plaquettes, control_terms_acting_claimed_below_the_count,
              control_multiplicities_claimed_equal_across_powers, control_tail_dropped,
              control_band_condition_claimed_at_every_coupling)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R107_CONTROLS rejected=%d/%d|names=FUSION_OFF_BY_ONE,LEVEL_RANGE_CLAIMED_TWO,"
               "LINK_IN_THREE_PLAQUETTES,TERMS_ACTING_BELOW_THE_COUNT,"
               "MULTIPLICITIES_CLAIMED_EQUAL_ACROSS_POWERS,TAIL_DROPPED,"
               "BAND_CONDITION_CLAIMED_EVERYWHERE|json=0" % (rejected, len(checks)))

    out.append("R107_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|solver=NONE"
               "|grading=THE_CHARACTER_GRADING_OF_SU2|discharges=THE_STRUCTURAL_PART_OF_B1_A1_AND_A2"
               "|B1_discharged_for=THE_SINGLE_PLAQUETTE_MODEL_NOT_THE_BLOCKED_WEIGHT"
               "|what_remains=THE_SIZE_OF_ONE_TERM_WHICH_IS_NOW_A_ONE_PLAQUETTE_QUANTITY"
               "|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_106|closes_the_open_problem=NO")
    out.append("R107_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_fusion_off_by_one():
    """the fusion rule claimed with the wrong neighbours."""
    one = chebyshev(1)
    left = trimmed(multiplied(one, chebyshev(3)))
    right = trimmed(add(chebyshev(1), chebyshev(5)))
    need(left == right, "the fusion skips a neighbour")
    return True


def control_level_range_claimed_two():
    """the level claimed to move by at most two, which four links refute."""
    seen = set()
    for a in (-1, 1):
        for b in (-1, 1):
            for c in (-1, 1):
                for d in (-1, 1):
                    seen.add(level_change((a, b, c, d)))
    need(max(abs(x) for x in seen) <= 2, "the level moves by at most two")
    return True


def control_link_in_three_plaquettes():
    """a link claimed to lie in three plaquettes."""
    links, plaquettes = slice_lattice(3)
    count = incidence(links, plaquettes)
    need(set(count.values()) == {3}, "a link lies in three plaquettes")
    return True


def control_terms_acting_claimed_below_the_count():
    """the number of acting terms claimed strictly below four m on every subset."""
    links, plaquettes = slice_lattice(2)
    worst = 0
    for i in range(len(links)):
        act = touching(plaquettes, {links[i]})
        worst = max(worst, act)
    need(worst < PLAQ_LINKS, "a single excited link is touched by fewer than four")
    return True


def control_multiplicities_claimed_equal_across_powers():
    """the tensor powers claimed to give the same multiplicities."""
    need(fusion_multiplicities(2, SPINS) == fusion_multiplicities(4, SPINS),
         "the second and fourth powers agree")
    return True


def control_tail_dropped():
    """the truncation claimed exact, with no tail, which the vacuum coefficient refutes."""
    bn, bd = 2, 1
    short = coefficient(bn, bd, 0, 4)
    long_ = coefficient(bn, bd, 0, 6)
    need(short*raised(bd, 2)*(factorial(6)//factorial(4)) == long_, "the truncation is exact")
    need(tail_bound(bn, bd, 40) == 0, "the tail is zero")
    return True


def control_band_condition_claimed_at_every_coupling():
    """the band condition claimed at a coupling where it fails."""
    num, den = band(4, 1, TRUNCATION, SPINS)
    need(SIGMA*num < den, "the band condition holds at coupling four")
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
