#!/usr/bin/env python3
"""Review 121: the audit's serious items counted correctly, and Review 118's count withdrawn.

Review 118 was registered with a receipt line reading

    B5|review_117_receipt_last_of_the_audit_open_items=WITHDRAWN
      |serious_items_in_the_findings_on_105_106_107=6|closed_by_review_117=1|remaining=5

THAT COUNT IS WRONG BY ONE.  The findings file carries SEVEN serious items, not six: Review 117 closed
one and SIX remained, which is the number reported at the time and the number Reviews 118, 119 and 120
then closed.  The error is in Review 118's own arithmetic, published in the review whose subject was a
miscount -- and it is corrected here the way the project corrects such things, by a review standing
beside the frozen receipt rather than by rewriting it.

E1.  THE LEDGER.  Seven serious items, each named by the heading it carries in the findings file, each
with the review that closes it and the claim under which it is closed.  The program certifies that every
item is listed exactly once, that every item has exactly one closing review, that no review claims an
item twice, and that the counts add up both ways: 7 = 1 + 6 by review, and 7 = 1 + 2 + 3 + 1 by the
reviews that close them.

E2.  THE WITHDRAWAL.  Review 118's B5 figures 6, 1 and 5 are withdrawn and replaced by 7, 1 and 6.  The
atlas line for Reviews 118 to 120 carries the same error as closed_here=5 and is corrected to 6.  NOTHING
ELSE IN REVIEWS 118, 119 OR 120 MOVES: no theorem, no measurement, no control, and no other receipt
figure.  The withdrawal of Review 117's claim to have closed them all -- which is what B5 existed to say
-- STANDS, and is if anything stronger, since one more item was open than Review 118 recorded.

E3.  WHAT WAS NOT MISCOUNTED.  The six items Reviews 118, 119 and 120 set out to close are the six that
were reported when the error in Review 117 was found, and all six are closed.  The ledger here is
therefore complete: after this review the findings file on Reviews 105, 106 and 107 has NO open serious
item.  That is a statement about THAT FILE and about nothing else; it is not a statement that Reviews
105 to 107 are correct, still less that the open question has moved.

Integers only: no floating point, no division except exact floor division, no fractions module."""

SEED = 20261230

# (line in the findings file, review it concerns, heading, closing review, closing claim)
LEDGER = (
    (78,  105, "the requirement no longer carries N at all is false",                  120, "D1_D2_D3_D4"),
    (111, 105, "the level sum is truncated and the tail is never bounded",              117, "J2"),
    (280, 106, "V0 applied twice: the second hypothesis is assumed, not established",   119, "C1_C2"),
    (305, 106, "the O(eps^2) term is asymptotic and not load-bearing in the program",   119, "C3"),
    (338, 106, "the receipt asserts a step the program never performs",                 119, "C4"),
    (443, 107, "W2's premise contradicts W1",                                           118, "B4"),
    (501, 107, "(B1) is checked at level 1 and nowhere else",                           118, "B1_B2_B3"),
)
REVIEW_118_PUBLISHED = (6, 1, 5)
EXPECTED_BY_CLOSER = ((117, 1), (118, 2), (119, 3), (120, 1))
EXPECTED_BY_CONCERNS = ((105, 2), (106, 3), (107, 2))
CORRECTED = (7, 1, 6)
CLOSERS = (117, 118, 119, 120)


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def e1_ledger(out):
    lines = [row[0] for row in LEDGER]
    need(len(set(lines)) == len(lines), "an item is listed twice")
    need(lines == sorted(lines), "the ledger is not in file order")
    headings = [row[2] for row in LEDGER]
    need(len(set(headings)) == len(headings), "two items carry the same heading")
    by_closer = {}
    for line, concerns, heading, closer, claim in LEDGER:
        need(concerns in (105, 106, 107), "an item concerns a review outside the findings")
        need(closer in CLOSERS, "an item is closed by a review outside the chain")
        need(claim, "an item is closed under no claim")
        by_closer.setdefault(closer, []).append(line)
    need(sorted(by_closer) == list(CLOSERS), "a closing review has no item")
    for closer, count in EXPECTED_BY_CLOSER:
        need(len(by_closer[closer]) == count,
             "review %d does not close the number of items recorded for it" % closer)
    for concerns, count in EXPECTED_BY_CONCERNS:
        need(len([1 for row in LEDGER if row[1] == concerns]) == count,
             "review %d does not carry the number of items recorded against it" % concerns)
    for closer in CLOSERS:
        need(len(set(by_closer[closer])) == len(by_closer[closer]),
             "review %d claims an item twice" % closer)
        out.append("E1|closed_by=REVIEW_%d|items=%d|findings_lines=%s"
                   % (closer, len(by_closer[closer]),
                      ",".join(str(x) for x in by_closer[closer])))
    total = sum(len(v) for v in by_closer.values())
    need(total == len(LEDGER), "the closures do not cover the ledger")
    need(total == CORRECTED[0], "the ledger does not hold the corrected total")
    need(len(by_closer[117]) == CORRECTED[1], "Review 117 did not close exactly one item")
    need(total - len(by_closer[117]) == CORRECTED[2], "the remainder is not what was reported")
    out.append("E1|serious_items_in_the_findings_on_105_106_107=%d|closed_by_review_117=%d"
               "|remained_after_review_117=%d|closed_by_reviews_118_119_120=%d"
               % (total, len(by_closer[117]), total - len(by_closer[117]),
                  total - len(by_closer[117])))
    return by_closer


def e2_withdrawal(out, by_closer):
    need(REVIEW_118_PUBLISHED != CORRECTED, "the published count equals the corrected one")
    need(REVIEW_118_PUBLISHED[0] + 1 == CORRECTED[0], "the total is not short by exactly one")
    need(REVIEW_118_PUBLISHED[1] == CORRECTED[1], "the closed-by-117 figure moved")
    need(REVIEW_118_PUBLISHED[2] + 1 == CORRECTED[2], "the remainder is not short by exactly one")
    out.append("E2|review_118_B5_published=%d,%d,%d|corrected=%d,%d,%d|short_by=1"
               % (REVIEW_118_PUBLISHED + CORRECTED))
    out.append("E2|atlas_line_closed_here=5_WITHDRAWN|corrected_to=%d"
               % (CORRECTED[0] - CORRECTED[1]))
    out.append("E2|review_117_closing_claim_stays_WITHDRAWN=YES"
               "|the_withdrawal_is_if_anything_stronger=YES")
    out.append("E2|theorems_moved=NONE|measurements_moved=NONE|controls_moved=NONE"
               "|other_receipt_figures_moved=NONE|frozen_receipts_rewritten=NONE")


def e3_completeness(out, by_closer):
    open_items = [line for line, _, _, closer, _ in LEDGER if closer not in CLOSERS]
    need(open_items == [], "an item is left without a closing review")
    for line, concerns, heading, closer, claim in LEDGER:
        out.append("E3|findings_line=%d|concerns=REVIEW_%d|closed_by=REVIEW_%d|under=%s|heading=%s"
                   % (line, concerns, closer, claim, heading))
    out.append("E3|findings_file_is_outside_both_repositories=YES"
               "|line_numbers_are_a_STATED_POINTER_AND_NOT_CERTIFIED_HERE=YES"
               "|what_is_certified_here_is_the_ARITHMETIC_AND_THE_PARTITION=YES")
    out.append("E3|open_serious_items_remaining_in_that_findings_file=0"
               "|this_is_a_statement_about_that_file_only=YES"
               "|reviews_105_to_107_declared_correct=NO|open_question_moved=NO")


def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_published_count_was_right():
    """claiming Review 118's six was correct: the ledger total must reject it."""
    need(len(LEDGER) == REVIEW_118_PUBLISHED[0], "the ledger does not hold six items")


def control_an_item_counted_twice():
    """claiming the ledger may repeat an item: the uniqueness test must reject it."""
    doubled = LEDGER + (LEDGER[0],)
    lines = [row[0] for row in doubled]
    need(len(set(lines)) == len(lines), "an item is listed twice")


def control_review_117_closed_more_than_one():
    """claiming Review 117 closed two items: the ledger must reject it."""
    need(len([1 for row in LEDGER if row[3] == 117]) == 2,
         "Review 117 closed exactly one item")


def control_an_item_without_a_closer():
    """claiming an item may be left open: the coverage test must reject it."""
    stripped = tuple(row for row in LEDGER if row[3] != 120)
    need(len(stripped) == len(LEDGER), "an item has no closing review")


def control_counts_do_not_add_up():
    """claiming the parts need not sum to the whole: the arithmetic must reject it."""
    need(CORRECTED[1] + CORRECTED[2] != CORRECTED[0], "the parts sum to the whole")


def control_ledger_out_of_file_order():
    """claiming the ledger need not follow the file: the order test must reject it."""
    lines = [row[0] for row in LEDGER][::-1]
    need(lines == sorted(lines), "the ledger is not in file order")


def control_a_review_outside_the_chain_closes_an_item():
    """claiming any review may close an item: the membership test must reject it."""
    need(116 in CLOSERS, "a review outside the chain closes an item")


def control_the_withdrawal_itself_is_withdrawn():
    """claiming Review 117's closing claim stands after all: the count must reject it."""
    need(CORRECTED[0] == CORRECTED[1], "Review 117 did not close every serious item")


def control_a_closer_takes_an_extra_item():
    """claiming Review 118 closes three items: the per-closer counts must reject it."""
    moved = tuple((l, c, h, 118 if l == 305 else k, q) for l, c, h, k, q in LEDGER)
    by = {}
    for l, _, _, k, _ in moved:
        by.setdefault(k, []).append(l)
    for closer, count in EXPECTED_BY_CLOSER:
        need(len(by.get(closer, [])) == count,
             "review %d does not close the number of items recorded for it" % closer)


def control_an_item_moved_to_another_source_review():
    """claiming the item at line 443 concerns Review 106: the per-source counts must reject it."""
    moved = tuple((l, 106 if l == 443 else c, h, k, q) for l, c, h, k, q in LEDGER)
    for concerns, count in EXPECTED_BY_CONCERNS:
        need(len([1 for row in moved if row[1] == concerns]) == count,
             "review %d does not carry the number of items recorded against it" % concerns)


CONTROLS = (
    ("PUBLISHED_COUNT_WAS_RIGHT", control_published_count_was_right),
    ("AN_ITEM_COUNTED_TWICE", control_an_item_counted_twice),
    ("REVIEW_117_CLOSED_MORE_THAN_ONE", control_review_117_closed_more_than_one),
    ("AN_ITEM_WITHOUT_A_CLOSER", control_an_item_without_a_closer),
    ("COUNTS_DO_NOT_ADD_UP", control_counts_do_not_add_up),
    ("LEDGER_OUT_OF_FILE_ORDER", control_ledger_out_of_file_order),
    ("A_REVIEW_OUTSIDE_THE_CHAIN_CLOSES_AN_ITEM", control_a_review_outside_the_chain_closes_an_item),
    ("THE_WITHDRAWAL_ITSELF_IS_WITHDRAWN", control_the_withdrawal_itself_is_withdrawn),
    ("A_CLOSER_TAKES_AN_EXTRA_ITEM", control_a_closer_takes_an_extra_item),
    ("AN_ITEM_MOVED_TO_ANOTHER_SOURCE_REVIEW", control_an_item_moved_to_another_source_review),
)


def main():
    out = []
    out.append("REVIEW121|seed=%d|ledger_items=%d|closing_reviews=%s"
               % (SEED, len(LEDGER), ",".join(str(c) for c in CLOSERS)))
    by_closer = e1_ledger(out)
    e2_withdrawal(out, by_closer)
    e3_completeness(out, by_closer)
    rejected = 0
    for name, f in CONTROLS:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW121|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW121|serious_items=7|closed_by_117=1|closed_by_118_119_120=6"
               "|review_118_B5_count=WITHDRAWN|theorems_moved=NONE")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
