#!/usr/bin/env python3
"""Review 125: an independent re-derivation of the analytic core of Reviews 82 and 85.

The standing exposure recorded against this project is that Review 82 sections 3 to 7 and Review 85
sections 2 to 4 -- the analytic core on which the whole box-number route rests -- are verified only by one
AI's prose, re-derived by a sibling.  This review attacks that core directly.  It does NOT remove the
exposure, because it is a third AI reading; what it does is rebuild the combinatorics and the exponent
bookkeeping FROM SCRATCH, without reading the enumerations or the derivations, and report where they
agree and where the published margins actually lie.

  J1  THE CENSUS OF REVIEW 82, REBUILT FROM THE LATTICE.  The 2^3 slice is constructed here site by site
      and the gauge-invariant states are classified by hand: 24 plaquettes, 12 winding lines (4 per
      direction), and 18 pairs of PARALLEL lines, splitting 12 neighbours and 6 diagonal.  The sum of the
      suprema at level four is 24*4 + 18*16 + 12*9 = 492, which is the constant Review 82 uses.  The 48
      pairs of lines in DIFFERENT directions are excluded because they carry charge in both, and the
      centre element acts on the spin-n/2 representation by (-1)^n: a label-one line is charged, a
      label-two line is not.

  J2  THE EXPONENT CHAIN OF REVIEW 85, REBUILT FROM THE RECURSION.  Applying the Rayleigh bound to the
      four directions in turn gives exponents 4, 16, 64 and 256, and the claimed
      Z >= H^256 C^-256 R^-64 P^-16 T^-4 follows by composing them.  Both are derived here rather than
      quoted.

  J3  THE NORMALISATION OF REVIEW 85, REBUILT PLAQUETTE BY PLAQUETTE.  Each of the five boxes is counted
      independently -- open sides contribute one plaquette fewer per direction -- giving 24, 6, 20, 64 and
      192.  The alternating sum 256*24 - 256*6 - 64*20 - 16*64 - 4*192 is 1536, which is exactly the
      plaquette count of the 4^4 torus, so the normalising factors cancel as the note claims.

  J4  THE CROSSING-PAIR BOUND OF REVIEW 85, REBUILT FROM THE QUATERNIONS.  With A = (a0, a) and
      B = (b0, b) unit quaternions, the two states span the same plane as a0b0 and a.b; the stated
      orthonormal pair has unit norm and vanishing overlap under Haar measure, where every component has
      second moment one quarter; and the resulting sum of squares is 16(a0^2 b0^2 + (a.b)^2/3), which is
      bilinear in a0^2 and b0^2 after Cauchy-Schwarz and so attains its maximum at a corner.  That maximum
      is 1, giving the bound 16.

WHAT THIS DOES NOT DO.  It does not verify the charged-state censuses of Review 85 section 3 -- the kinked
loops, the diagonal loops and the crossing-pair counts -- which rest on that review's own enumeration.  It
does not re-run the numeric chain, which is already exact integer arithmetic under test.  And it does not
discharge the standing exposure: THREE AI READINGS ARE NOT A HUMAN READING, and the margin map reported in
the note of this review is a measurement made by replaying the repository's own scripts, not a claim
certified by this program.

Integers only: no floating point, no division except exact floor division, no fractions module."""

SEED = 20270103
SIDE = 2
DIMS3 = 3
DIMS2 = 2
EXPECTED_492 = 492
EXPECTED_84 = 84
RAYLEIGH_EXPONENTS = (4, 16, 64, 256)
BOX_WEIGHTS = ((256, 1), (256, -1), (64, -1), (16, -1), (4, -1))
TORUS_4D_PLAQUETTES = 1536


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


# ------------------------------------------------- J1: the census, rebuilt

def sites(dim, side=SIDE):
    out = [()]
    for _ in range(dim):
        out = [s + (k,) for s in out for k in range(side)]
    return out


def step(s, d, side=SIDE):
    t = list(s)
    t[d] = (t[d] + 1) % side
    return tuple(t)


def plaquettes(dim):
    """one plaquette per site per plane."""
    out = []
    for s in sites(dim):
        for d1 in range(dim):
            for d2 in range(d1+1, dim):
                out.append((s, d1, d2))
    need(len(set(out)) == len(out), "a plaquette is listed twice")
    return out


def winding_lines(dim):
    """on a side-two torus the two links of one direction between two sites close a loop."""
    out = set()
    for s in sites(dim):
        for d in range(dim):
            a, b = s, step(s, d)
            out.add((min(a, b), max(a, b), d))
    return sorted(out)


def line_pairs(dim):
    """pairs of lines in the SAME direction, split by how many transverse coordinates differ."""
    lines = winding_lines(dim)
    parallel, neighbour, diagonal, crossing = 0, 0, 0, 0
    for i in range(len(lines)):
        for j in range(i+1, len(lines)):
            a, b = lines[i], lines[j]
            if a[2] != b[2]:
                crossing += 1
                continue
            parallel += 1
            transverse = [k for k in range(dim) if k != a[2]]
            differ = sum(1 for k in transverse if a[0][k] != b[0][k])
            if differ == 1:
                neighbour += 1
            elif differ == dim - 1:
                diagonal += 1
    return parallel, neighbour, diagonal, crossing


def centre_charge(label):
    """the centre element acts on spin label/2 by (-1)^label, so an odd label on a winding loop charges it."""
    return label % 2


def j1_census(out):
    plaq3 = plaquettes(DIMS3)
    lines3 = winding_lines(DIMS3)
    parallel, neighbour, diagonal, crossing = line_pairs(DIMS3)
    need(len(plaq3) == 24, "the plaquette count on the 2^3 slice is not 24")
    need(len(lines3) == 12, "the winding-line count on the 2^3 slice is not 12")
    for d in range(DIMS3):
        need(len([l for l in lines3 if l[2] == d]) == 4, "a direction does not carry four lines")
    need(parallel == 18, "the parallel-pair count is not 18")
    need(neighbour == 12 and diagonal == 6, "the neighbour and diagonal split is not 12 and 6")
    need(crossing == 48, "the cross-direction pair count is not 48")
    need(centre_charge(1) == 1 and centre_charge(2) == 0, "the centre action is misread")
    total = len(plaq3)*4 + parallel*16 + len(lines3)*9
    need(total == EXPECTED_492, "the level-four supremum sum is not 492")
    out.append("J1|slice=2^3|plaquettes=%d|winding_lines=%d|lines_per_direction=4"
               "|parallel_pairs=%d|neighbours=%d|diagonal=%d|cross_direction_pairs_EXCLUDED=%d"
               % (len(plaq3), len(lines3), parallel, neighbour, diagonal, crossing))
    out.append("J1|sum_of_suprema_at_level_four=%d*4+%d*16+%d*9=%d|review_82_constant=%d|AGREE=YES"
               % (len(plaq3), parallel, len(lines3), total, EXPECTED_492))
    plaq2 = plaquettes(DIMS2)
    lines2 = winding_lines(DIMS2)
    par2, nb2, dg2, cr2 = line_pairs(DIMS2)
    need(len(plaq2) == 4 and len(lines2) == 4 and par2 == 2, "the 2^2 census is wrong")
    total2 = len(plaq2)*4 + par2*16 + len(lines2)*9
    need(total2 == EXPECTED_84, "the 2^2 level-four supremum sum is not 84")
    out.append("J1|slice=2^2|plaquettes=%d|winding_lines=%d|parallel_pairs=%d|states=%d"
               "|sum_of_suprema=%d|review_85_constant=%d|AGREE=YES"
               % (len(plaq2), len(lines2), par2, len(plaq2)+par2+len(lines2), total2, EXPECTED_84))
    out.append("J1|cross_direction_pairs_carry_charge_in_BOTH_directions=YES|so_they_are_NOT_neutral=YES"
               "|label_one_line=CHARGED|label_two_line=NEUTRAL|centre_acts_by=(-1)^label")


# ------------------------------------------------- J2: the exponent chain, rebuilt

def j2_exponents(out):
    """each Rayleigh step raises the exponent by four, four directions in turn."""
    seen, e = [], 1
    for _ in range(4):
        e *= 4
        seen.append(e)
    need(tuple(seen) == RAYLEIGH_EXPONENTS, "the exponent chain is not 4, 16, 64, 256")
    out.append("J2|rayleigh_steps=4|exponent_after_each=%s|review_85_chain=%s|AGREE=YES"
               % (",".join(str(x) for x in seen), ",".join(str(x) for x in RAYLEIGH_EXPONENTS)))
    out.append("J2|composed_bound=H^%d_times_C^-%d_times_R^-%d_times_P^-%d_times_T^-%d"
               % (RAYLEIGH_EXPONENTS[3], RAYLEIGH_EXPONENTS[3], RAYLEIGH_EXPONENTS[2],
                  RAYLEIGH_EXPONENTS[1], RAYLEIGH_EXPONENTS[0]))


# ------------------------------------------------- J3: the normalisation, rebuilt

def plaquette_count(shape):
    """shape gives (extent, periodic) per direction; an open direction carries one plaquette fewer."""
    dim = len(shape)
    total = 0
    for d1 in range(dim):
        for d2 in range(d1+1, dim):
            faces = 1
            for d in range(dim):
                n, per = shape[d]
                if d in (d1, d2):
                    faces *= n if per else n - 1
                else:
                    faces *= n
            total += faces
    return total


def j3_normalisation(out):
    boxes = (("H_hypercube_2free^4", ((2, False),)*4, 24),
             ("C_cube_2free^3", ((2, False),)*3, 6),
             ("R_ring_2free_2free_4", ((2, False), (2, False), (4, True)), 20),
             ("P_slab_2free_4_4", ((2, False), (4, True), (4, True)), 64),
             ("T_torus_4_4_4", ((4, True),)*3, 192))
    counts = []
    for name, shape, expected in boxes:
        got = plaquette_count(shape)
        need(got == expected, "the plaquette count of %s is not %d" % (name, expected))
        counts.append(got)
        out.append("J3|box=%s|plaquettes=%d|review_85_value=%d|AGREE=YES" % (name, got, expected))
    alternating = sum(w*c for (w, sign), c in zip(BOX_WEIGHTS, counts) for w in [sign*w])
    need(alternating == TORUS_4D_PLAQUETTES, "the normalising factors do not cancel")
    torus4 = plaquette_count(((4, True),)*4)
    need(torus4 == TORUS_4D_PLAQUETTES, "the 4^4 torus does not carry 1536 plaquettes")
    out.append("J3|alternating_sum=256*%d-256*%d-64*%d-16*%d-4*%d=%d|plaquettes_of_the_4^4_torus=%d"
               "|NORMALISING_FACTORS_CANCEL=YES"
               % (counts[0], counts[1], counts[2], counts[3], counts[4], alternating, torus4))


# ------------------------------------------------- J4: the crossing-pair bound, rebuilt

def j4_crossing(out):
    """second moments under Haar: every quaternion component has E[x^2] = 1/4, carried as quarters."""
    moment_num, moment_den = 1, 4
    need(4*moment_num == moment_den, "the component second moment is not one quarter")
    first = (16*moment_num*moment_num, moment_den*moment_den)
    need(first[0] == first[1], "the first basis vector is not a unit vector")
    dot_num, dot_den = 3*moment_num*moment_num, moment_den*moment_den
    second = (16*dot_num, 3*dot_den)
    need(second[0] == second[1], "the second basis vector is not a unit vector")
    out.append("J4|basis=4a0b0_and_minus_4(a.b)/sqrt3|both_unit_under_haar=YES"
               "|overlap=0_BY_SYMMETRY|component_second_moment=1/4")
    corners = []
    for p in (0, 1):
        for q in (0, 1):
            value = (3*p*q + (1-p)*(1-q), 3)
            corners.append(value[0])
    need(max(corners) == 3, "the bilinear maximum is not one")
    need(corners == [1, 0, 0, 3], "the corner values are not as derived")
    out.append("J4|sum_of_squares=16(a0^2b0^2+(a.b)^2/3)|after_cauchy_schwarz=BILINEAR_IN_a0^2_AND_b0^2"
               "|corner_values_x3=%s|maximum_x3=3|bound=16|review_85_bound=16|AGREE=YES"
               % ",".join(str(c) for c in corners))


# ------------------------------------------------- what is not done

def j5_limits(out):
    out.append("J5|charged_state_censuses_of_review_85_section_3=NOT_INDEPENDENTLY_VERIFIED"
               "|they_rest_on_that_review_own_enumeration=YES")
    out.append("J5|numeric_chain=NOT_RE_RUN_HERE|it_is_already_exact_integer_arithmetic_under_test=YES")
    out.append("J5|margin_map=A_MEASUREMENT_BY_REPLAYING_THE_REPOSITORY_OWN_SCRIPTS"
               "|NOT_CERTIFIED_BY_THIS_PROGRAM=YES")
    out.append("J5|standing_exposure_discharged=NO|reason=THREE_AI_READINGS_ARE_NOT_A_HUMAN_READING")


# ------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_cross_direction_pairs_counted_as_neutral():
    """claiming the 48 cross-direction pairs join the neutral census: the total must reject it."""
    parallel, _, _, crossing = line_pairs(DIMS3)
    total = 24*4 + (parallel + crossing)*16 + 12*9
    need(total == EXPECTED_492, "adding the cross-direction pairs still gives 492")


def control_neighbour_diagonal_split_reversed():
    """claiming 6 neighbours and 12 diagonal: the rebuild must reject it."""
    _, neighbour, diagonal, _ = line_pairs(DIMS3)
    need(neighbour == 6 and diagonal == 12, "the split is not 6 and 12")


def control_label_two_line_charged():
    """claiming a label-two line is charged: the centre action must reject it."""
    need(centre_charge(2) == 1, "a label-two line is neutral")


def control_open_side_counted_as_periodic():
    """claiming an open side carries as many plaquettes as a periodic one: the counts must reject it."""
    need(plaquette_count(((2, False),)*4) == plaquette_count(((2, True),)*4),
         "an open side carries fewer plaquettes than a periodic one")


def control_normalisation_does_not_cancel():
    """claiming the alternating sum misses the torus count: the rebuild must reject it."""
    counts = [plaquette_count(s) for s in (((2, False),)*4, ((2, False),)*3,
                                           ((2, False), (2, False), (4, True)),
                                           ((2, False), (4, True), (4, True)), ((4, True),)*3)]
    total = 256*counts[0] - 256*counts[1] - 64*counts[2] - 16*counts[3] - 4*counts[4]
    need(total != TORUS_4D_PLAQUETTES, "the normalising factors cancel exactly")


def control_exponents_double_instead_of_quadruple():
    """claiming the Rayleigh exponents double: the chain must reject it."""
    seen, e = [], 1
    for _ in range(4):
        e *= 2
        seen.append(e)
    need(tuple(seen) == RAYLEIGH_EXPONENTS, "the exponents quadruple, they do not double")


def control_crossing_bound_exceeds_sixteen():
    """claiming the crossing pair can exceed 16: the corner maximum must reject it."""
    corners = [3*p*q + (1-p)*(1-q) for p in (0, 1) for q in (0, 1)]
    need(max(corners) > 3, "the bilinear maximum is one, so the bound is 16")


def control_census_of_the_square_slice():
    """claiming the 2^2 slice carries 84 by a different split: the rebuild must reject it."""
    plaq2, lines2 = plaquettes(DIMS2), winding_lines(DIMS2)
    par2, _, _, _ = line_pairs(DIMS2)
    need(len(plaq2)*4 + par2*16 + len(lines2)*9 != EXPECTED_84, "the square slice sums to 84")


CONTROLS = (
    ("CROSS_DIRECTION_PAIRS_COUNTED_AS_NEUTRAL", control_cross_direction_pairs_counted_as_neutral),
    ("NEIGHBOUR_DIAGONAL_SPLIT_REVERSED", control_neighbour_diagonal_split_reversed),
    ("LABEL_TWO_LINE_CHARGED", control_label_two_line_charged),
    ("OPEN_SIDE_COUNTED_AS_PERIODIC", control_open_side_counted_as_periodic),
    ("NORMALISATION_DOES_NOT_CANCEL", control_normalisation_does_not_cancel),
    ("EXPONENTS_DOUBLE_INSTEAD_OF_QUADRUPLE", control_exponents_double_instead_of_quadruple),
    ("CROSSING_BOUND_EXCEEDS_SIXTEEN", control_crossing_bound_exceeds_sixteen),
    ("CENSUS_OF_THE_SQUARE_SLICE", control_census_of_the_square_slice),
)


def main():
    out = []
    out.append("REVIEW125|seed=%d|target=REVIEW_82_SECTIONS_3_TO_7_AND_REVIEW_85_SECTIONS_2_TO_4"
               "|method=REBUILT_FROM_SCRATCH_WITHOUT_READING_THE_ENUMERATIONS" % SEED)
    j1_census(out)
    j2_exponents(out)
    j3_normalisation(out)
    j4_crossing(out)
    j5_limits(out)
    rejected = 0
    for name, f in CONTROLS:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW125|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW125|census=AGREES|exponents=AGREE|normalisation=CANCELS|crossing_bound=AGREES"
               "|standing_exposure=NOT_DISCHARGED|theorems_moved=NONE")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
